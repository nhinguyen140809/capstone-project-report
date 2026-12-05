"""Paths and tool locations shared by the report scripts. Standard library only."""

from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "scripts"
# What the scripts install and how the checks are set up.
CONFIG = SCRIPTS / "config"
VENV = ROOT / ".venv"
TOOLS_DIR = ROOT / ".tools"
SOURCE_FOLDER = "src"
# Folders whose LaTeX files hold no text of the report: macros, and the output of latexmk.
SKIPPED_FOLDERS = ("styles", "build")
# The npm manifest of the DBML renderer, and the folder it is installed into.
DBML_MANIFEST = CONFIG / "dbml"
DBML_MANIFEST_FILES = ("package.json", "package-lock.json")
DBML_DIR = TOOLS_DIR / "dbml"


class SourceError(Exception):
    """A diagram source cannot be read."""


class RenderError(Exception):
    """A diagram source could not be turned into its PDF."""


def tools_config() -> dict:
    return json.loads((CONFIG / "tools.json").read_text(encoding="utf-8"))


def venv_python() -> Path:
    return VENV / ("Scripts/python.exe" if os.name == "nt" else "bin/python")


def use_project_python() -> None:
    """Run the current script again with the Python of .venv, when there is one."""
    python = venv_python()
    if python.exists() and Path(sys.prefix).resolve() != VENV.resolve():
        sys.exit(subprocess.call([str(python), *sys.argv]))


def is_skipped(folder: Path, root: Path) -> bool:
    """Whether the sources in `folder` are left alone: macros, build output and hidden folders."""
    try:
        parts = folder.resolve().relative_to(root.resolve()).parts
    except ValueError:  # outside the repository
        return False
    return any(part in SKIPPED_FOLDERS or part.startswith(".") for part in parts)


def plantuml_jar() -> Path:
    return TOOLS_DIR / f"plantuml-{tools_config()['plantuml']['version']}.jar"


def tex_fmt() -> Path:
    """The LaTeX formatter. The path has no version in it, so that editor settings can name it."""
    return TOOLS_DIR / "tex-fmt" / ("tex-fmt.exe" if os.name == "nt" else "tex-fmt")


def dbml_renderer() -> Path:
    package = DBML_DIR / "node_modules" / "@softwaretechnik" / "dbml-renderer"
    return package / "lib" / "index.js"


def diagram_sources(suffix: str, root: Path = ROOT) -> list:
    """Every diagram source figures/<chapter>/src/<name>.<suffix>."""
    return sorted((root / "figures").glob(f"**/{SOURCE_FOLDER}/*.{suffix}"))


def export_of(source: Path) -> Path:
    """The PDF a diagram source is exported to: one folder up, same name."""
    return source.parent.parent / f"{source.stem}.pdf"
