"""Format the LaTeX and BibTeX files: one sentence per line, then tex-fmt for the indentation.

    python3 scripts/format_latex.py                      the files changed since the last commit
    python3 scripts/format_latex.py chapters/x.tex ...   these files
    python3 scripts/format_latex.py --all                every file
    python3 scripts/format_latex.py --check [...]        change nothing, list the files that would change
    python3 scripts/format_latex.py --stdin              standard input to standard output, for editors

styles/ is never formatted, and neither is a line that ends with "% tex-fmt: skip". Settings are
in tex-fmt.toml; scripts/setup_tools.py installs tex-fmt. Standard library only.
"""

from __future__ import annotations

import argparse
import os
import subprocess
import sys
from pathlib import Path

import project
import sentences

SUFFIXES = (".tex", ".bib")
CONFIG = project.ROOT / "tex-fmt.toml"
MISSING = "tex-fmt not found: run python3 scripts/setup_tools.py"


def command(*options: str) -> list:
    return [str(project.tex_fmt()), "--config", str(CONFIG), *options]


def formattable(paths, root: Path) -> list:
    """The files to format. styles/ is left out also because a line break that the formatter adds
    inside a macro definition prints as a space.
    """
    return [path for path in paths if path.suffix in SUFFIXES and not project.is_skipped(path.parent, root)]


def all_files(root: Path) -> list:
    return sorted(formattable((path for suffix in SUFFIXES for path in root.rglob(f"*{suffix}")), root))


def changed_files(root: Path) -> list:
    """The files that differ from the last commit, new ones included."""
    # With -z git writes each name as it is, also one with accents, and ends it with a null byte.
    queries = (
        ["diff", "-z", "--name-only", "--diff-filter=d", "HEAD"],
        ["ls-files", "-z", "--others", "--exclude-standard"],
    )
    names = []
    for query in queries:
        result = subprocess.run(["git", "-C", str(root), *query], capture_output=True, encoding="utf-8", check=True)
        names += result.stdout.split("\0")
    return formattable((root / name for name in names if name), root)


def with_sentences_split(path: Path) -> str:
    text = path.read_text(encoding="utf-8")
    return sentences.split_sentences(text) if path.suffix == ".tex" else text


def unformatted(files) -> list:
    return [
        path
        for path in files
        if with_sentences_split(path) != path.read_text(encoding="utf-8")
        or subprocess.run(command("--check", "--quiet", str(path)), capture_output=True).returncode != 0
    ]


def format_files(files) -> int:
    for path in files:
        split = with_sentences_split(path)
        if split != path.read_text(encoding="utf-8"):
            path.write_text(split, encoding="utf-8")
    return subprocess.run(command(*map(str, files))).returncode


def format_input(folder: Path) -> int:
    """Format standard input. An editor runs this in the folder of the file it formats."""
    if project.is_skipped(folder, project.ROOT):
        sys.stdout.buffer.write(sys.stdin.buffer.read())
        return 0
    text = sentences.split_sentences(sys.stdin.buffer.read().decode("utf-8"))
    return subprocess.run(command("--stdin"), input=text.encode("utf-8")).returncode


def main(arguments=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="*", type=Path, help="files to format")
    parser.add_argument("--all", action="store_true", help="every file")
    parser.add_argument("--check", action="store_true", help="change nothing, list the files that would change")
    parser.add_argument("--stdin", action="store_true", help="format standard input, for editors")
    args = parser.parse_args(arguments)
    if not project.tex_fmt().exists():
        print(MISSING, file=sys.stderr)
        return 1
    if args.stdin:
        return format_input(Path.cwd())
    if args.files:
        files = formattable((path.resolve() for path in args.files), project.ROOT)
    else:
        files = all_files(project.ROOT) if args.all else changed_files(project.ROOT)
    if args.check:
        found = unformatted(files)
        for path in found:
            print(os.path.relpath(path))
        return 1 if found else 0
    if not files:
        print("nothing to format")
        return 0
    return format_files(files)


if __name__ == "__main__":
    sys.exit(main())
