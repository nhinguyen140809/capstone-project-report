"""The kinds of diagram of the report, their sources, and the rendering of those the build draws.

Each kind of diagram is a module with
    SUFFIX                      the suffix of its sources
    problems(source, root)      what breaks the rules in one source, as messages
    shown_labels(source, root)  (place, text) of every label that the wording check reads
Both functions raise project.SourceError for a source that cannot be read. A kind that the build
draws also has
    STYLE_FILE                  a change of this file makes every export outdated
    draw(source, folder)        the PDF drawn in `folder`, and the factor that gives it print size
To add a kind, write such a module and list it below.
"""

from __future__ import annotations

import collections
import tempfile
from pathlib import Path

from lib import project
from lib.figures import dbml, plantuml
from lib.figures.drawio import kind as drawio_kind

# The build draws these; draw.io sources are exported by hand.
RENDERED = (plantuml, dbml)
KINDS = (drawio_kind, *RENDERED)
RENDERERS = {kind.SUFFIX: kind for kind in RENDERED}


def kind_sources(root: Path = project.ROOT) -> list:
    """(kind, source) of every diagram source of the report."""
    return [(kind, source) for kind in KINDS for source in project.diagram_sources(kind.SUFFIX, root)]


def sources(root: Path = project.ROOT) -> list:
    """Every diagram source of the report."""
    return [source for _, source in kind_sources(root)]


def export_clashes(root: Path = project.ROOT) -> list:
    """Sources that would overwrite each other's export, as problem messages."""
    by_export = collections.defaultdict(list)
    for source in sources(root):
        by_export[project.export_of(source)].append(source.relative_to(root).as_posix())
    return [
        f"{' and '.join(names)} export to the same file {export.relative_to(root).as_posix()}"
        for export, names in by_export.items()
        if len(names) > 1
    ]


def outdated(source: Path) -> bool:
    export = project.export_of(source)
    style = RENDERERS[source.suffix[1:]].STYLE_FILE
    newest = max(source.stat().st_mtime, style.stat().st_mtime)
    return not export.exists() or export.stat().st_mtime < newest


def rescale(source_pdf: Path, target: Path, factor: float) -> None:
    import fitz  # PyMuPDF, only needed when something is rendered

    with fitz.open(source_pdf) as original, fitz.open() as scaled:
        size = original[0].rect
        page = scaled.new_page(width=size.width * factor, height=size.height * factor)
        page.show_pdf_page(page.rect, original, 0)
        scaled.save(target, garbage=3, deflate=True, no_new_id=True)


def render(source: Path) -> list:
    """Render one source; return the problems found."""
    name = source.relative_to(project.ROOT).as_posix()
    with tempfile.TemporaryDirectory() as folder:
        try:
            drawing, factor = RENDERERS[source.suffix[1:]].draw(source, Path(folder))
        except project.RenderError as error:
            return [f"{name}: {error}"]
        rescale(drawing, project.export_of(source), factor)
    print(f"rendered {name}")
    return []
