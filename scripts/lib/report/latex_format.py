"""Format LaTeX and BibTeX files: one sentence per line, then tex-fmt for the indentation.

Settings are in tex-fmt.toml. Standard library only.
"""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from lib import project
from lib.report import sentences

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
