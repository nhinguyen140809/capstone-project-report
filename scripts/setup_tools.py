"""Install the tools the report needs, once per machine.

    python3 scripts/setup_tools.py            Python packages, diagram tools, formatter and TeX packages
    python3 scripts/setup_tools.py --no-tex   leave TeX alone, e.g. when it runs in a container

What is installed is declared in scripts/config/requirements.txt (Python, into .venv/),
scripts/config/tools.json (PlantUML and the LaTeX formatter tex-fmt, into .tools/), scripts/config/dbml/ (DBML
renderer, into .tools/) and scripts/config/tex-packages.txt (TeX, with tlmgr). Running it again installs
only what is missing or changed. Java, Node.js and the draw.io app are installed by hand.
"""

from __future__ import annotations

import argparse
import hashlib
import platform
import shutil
import subprocess
import sys
import tarfile
import urllib.request
import venv
import zipfile
from pathlib import Path

from lib import project

REQUIREMENTS = project.CONFIG / "requirements.txt"
TEX_PACKAGES = project.CONFIG / "tex-packages.txt"
# The processor names that platform.machine() uses, mapped to the ones in tools.json.
PROCESSORS = {"amd64": "x86_64", "aarch64": "arm64"}


def install_python_packages() -> None:
    if not project.venv_python().exists():
        venv.create(project.VENV, with_pip=True)
    pip = [str(project.venv_python()), "-m", "pip", "install", "--quiet", "--disable-pip-version-check"]
    subprocess.run([*pip, "-r", str(REQUIREMENTS)], check=True)
    print("Python packages: ready in .venv/")


def checksum(path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def download(url: str, sha256: str, target: Path) -> None:
    """Fetch `url` to `target`, keeping it only when it matches the checksum of tools.json."""
    target.parent.mkdir(parents=True, exist_ok=True)
    partial = target.with_name(f"{target.name}.part")
    urllib.request.urlretrieve(url, partial)
    if checksum(partial) != sha256:
        partial.unlink()
        sys.exit(f"{target.name}: the downloaded file does not match the checksum in tools.json")
    partial.replace(target)


def install_plantuml() -> None:
    settings = project.tools_config()["plantuml"]
    jar = project.plantuml_jar()
    if not (jar.exists() and checksum(jar) == settings["sha256"]):
        download(settings["url"].format(version=settings["version"]), settings["sha256"], jar)
    print(f"PlantUML {settings['version']}: ready in .tools/")
    if shutil.which("java") is None:
        print("Java not found: install a JDK, PlantUML needs it")


def tex_fmt_is_current(version: str) -> bool:
    program = project.tex_fmt()
    if not program.exists():
        return False
    return version in subprocess.run([str(program), "--version"], capture_output=True, text=True).stdout


def unpack_program(archive: Path, program: Path) -> None:
    """Take the one file named like `program` out of `archive` and make it executable."""
    if archive.suffix == ".zip":
        with zipfile.ZipFile(archive) as packed:
            content = packed.read(program.name)
    else:
        with tarfile.open(archive) as packed:
            content = packed.extractfile(program.name).read()
    program.write_bytes(content)
    program.chmod(0o755)


def install_tex_fmt() -> None:
    settings = project.tools_config()["tex_fmt"]
    version, program = settings["version"], project.tex_fmt()
    if not tex_fmt_is_current(version):
        processor = platform.machine().lower()
        machine = f"{platform.system().lower()}-{PROCESSORS.get(processor, processor)}"
        build = settings["builds"].get(machine)
        if build is None:
            print(f"tex-fmt: no build for {machine}, LaTeX files cannot be formatted on this machine")
            return
        archive = program.parent / build["file"]
        download(settings["url"].format(version=version, file=build["file"]), build["sha256"], archive)
        unpack_program(archive, program)
        archive.unlink()
    print(f"tex-fmt {version}: ready in .tools/")


def dbml_renderer_is_current() -> bool:
    if not project.dbml_renderer().exists():
        return False
    pairs = [(project.DBML_MANIFEST / n, project.DBML_DIR / n) for n in project.DBML_MANIFEST_FILES]
    return all(copy.exists() and checksum(copy) == checksum(wanted) for wanted, copy in pairs)


def install_dbml_renderer() -> None:
    npm = shutil.which("npm")
    if npm is None:
        print("npm not found: install Node.js, the database diagrams need it")
        return
    if not dbml_renderer_is_current():
        project.DBML_DIR.mkdir(parents=True, exist_ok=True)
        for name in project.DBML_MANIFEST_FILES:
            shutil.copyfile(project.DBML_MANIFEST / name, project.DBML_DIR / name)
        # "ci" installs exactly the locked versions and verifies their checksums.
        command = [npm, "ci", "--ignore-scripts", "--no-audit", "--no-fund"]
        if subprocess.run(command, cwd=project.DBML_DIR).returncode != 0:
            sys.exit("DBML renderer: npm reported an error, see above")
    print("DBML renderer: ready in .tools/")


def install_tex_packages() -> None:
    names = [
        line.strip()
        for line in TEX_PACKAGES.read_text(encoding="utf-8").splitlines()
        if line.strip() and not line.startswith("#")
    ]
    tlmgr = shutil.which("tlmgr")
    if tlmgr is None:
        print(f"tlmgr not found: install the packages of {TEX_PACKAGES.name} with your TeX distribution")
        return
    if subprocess.run([tlmgr, "install", *names]).returncode != 0:
        sys.exit("TeX packages: tlmgr reported an error, see above")
    print("TeX packages: ready")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--no-tex", action="store_true", help="do not install TeX packages")
    args = parser.parse_args()
    install_python_packages()
    install_plantuml()
    install_tex_fmt()
    install_dbml_renderer()
    if not args.no_tex:
        install_tex_packages()
    if shutil.which("drawio") is None:
        print("draw.io command not found: install the draw.io desktop app to export .drawio files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
