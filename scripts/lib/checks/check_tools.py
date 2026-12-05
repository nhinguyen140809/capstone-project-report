"""Checks that run an external tool, used by scripts/check.py. Reads only."""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

from lib import project
from lib.report import latex_format, report_text

PROSE_FOLDERS = ("chapters", "frontmatter", "backmatter")
# chktex warnings that only add noise here: spacing after commands, before page references,
# and vertical rules in tables.
CHKTEX_IGNORED = (1, 24, 44)


def check_spelling(root: Path) -> list:
    """Spelling mistakes and British spellings, found by codespell."""
    # refs.bib is left out: author names and venue abbreviations are not prose.
    targets = [name for name in (*PROSE_FOLDERS, report_text.GLOSSARY) if (root / name).exists()]
    # Word lists and exceptions are set in .codespellrc.
    result = subprocess.run([sys.executable, "-m", "codespell_lib", *targets], capture_output=True, text=True, cwd=root)
    if "No module named" in result.stderr:
        return ["codespell not found: run python3 scripts/setup_tools.py"]
    return [line for line in result.stdout.splitlines() if line.strip()]


def check_format(root: Path) -> list:
    """Files that scripts/format_latex.py would change."""
    if not project.tex_fmt().exists():
        return [latex_format.MISSING]
    names = [path.relative_to(root).as_posix() for path in latex_format.unformatted(latex_format.all_files(root))]
    return [f"{name} is not formatted: run python3 scripts/format_latex.py {name}" for name in names]


def check_latex(root: Path) -> list:
    """Warnings of chktex."""
    if shutil.which("chktex") is None:
        return ["chktex not found: install it to lint the LaTeX sources"]
    files = [str(path.relative_to(root)) for name in PROSE_FOLDERS for path in sorted((root / name).rglob("*.tex"))]
    ignored = [f"-n{code}" for code in CHKTEX_IGNORED]
    result = subprocess.run(["chktex", "-q", "-v0", "-I0", *ignored, *files], capture_output=True, text=True, cwd=root)
    return [line for line in result.stdout.splitlines() if line.strip()]
