"""A small report on disk, shared by the tests."""

from __future__ import annotations

from pathlib import Path

from lib import project
from lib.figures import layout
from lib.report import report_text

LAYOUT = r"""
\def\thesislayout{
    \newgeometry{
        % total={210mm,297mm},
        left=35mm,
        top=25mm,
        bottom=30mm,
        right=30mm
    }
}
"""
MAIN = "\\input{chapters/one}\n\\include{chapters/two}\n"


def make_report(folder: Path, one: str, two: str) -> Path:
    files = {
        "main.tex": MAIN,
        "chapters/one.tex": one,
        "chapters/two.tex": two,
        layout.LAYOUT: LAYOUT,
        **{
            name: (project.ROOT / name).read_text(encoding="utf-8")
            for name in (layout.DIAGRAMS, report_text.IDENTIFIERS)
        },
    }
    for name, text in files.items():
        (folder / name).parent.mkdir(parents=True, exist_ok=True)
        (folder / name).write_text(text, encoding="utf-8")
    return folder


def diagram_folder(root: Path) -> Path:
    """The source folder of one chapter's diagrams, created."""
    folder = root / "figures" / "a" / "src"
    folder.mkdir(parents=True, exist_ok=True)
    return folder
