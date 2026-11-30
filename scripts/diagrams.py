"""The kinds of diagram of the report, their sources, and the rendering of those the build draws.

    python3 scripts/diagrams.py            render the sources that changed since their PDF
    python3 scripts/diagrams.py --force    render every source

figures/<chapter>/src/<name>.<suffix> becomes figures/<chapter>/<name>.pdf. The build rescales a
rendered PDF so that its text prints like draw.io text, and every diagram can be included at the
same scale. The tools come from .tools/ (scripts/setup_tools.py); PlantUML needs Java and the
DBML renderer needs Node.js.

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

import argparse
import collections
import sys
import tempfile
from pathlib import Path

import dbml_diagram
import drawio_diagram
import plantuml_diagram
import project

# The build draws these; draw.io sources are exported by hand.
RENDERED = (plantuml_diagram, dbml_diagram)
KINDS = (drawio_diagram, *RENDERED)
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


def main(arguments=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--force", action="store_true", help="render every source")
    args = parser.parse_args(arguments)
    # Nothing is rendered while a rendered export could overwrite another source's export.
    problems = export_clashes()
    if not problems:
        wanted = [s for s in sources() if s.suffix[1:] in RENDERERS and (args.force or outdated(s))]
        problems = [problem for source in wanted for problem in render(source)]
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    project.use_project_python()
    sys.exit(main())
