"""Checks of diagrams and printed text size, used by scripts/check.py. Reads only."""

from __future__ import annotations

import re
from pathlib import Path

from lib import project
from lib.figures import kinds, layout
from lib.report import report_text

# Smallest printed text, in TeX points.
MIN_FIGURE_PT = 9.0
MIN_TEXT_PT = 8.0
# Fonts that only diagrams use; the LaTeX text of the report uses other families. NimbusSans is
# the name of the Helvetica that the rendered diagrams embed.
DIAGRAM_FONTS = ("Helvetica", "Arial", "NimbusSans")
# Fonts in which TeX shrinks subscripts on purpose.
MATH_FONTS = re.compile(r"(CMMI|CMSY|CMEX|CMR\d|MSAM|MSBM|rsfs|Symbol)", re.IGNORECASE)
# A span this much smaller than the largest one on its line is a subscript, a superscript or a
# footnote mark, which TeX shrinks on purpose.
SCRIPT_RATIO = 0.8
PDF_PER_TEX_PT = 72 / 72.27
ROUNDING_PT = 0.05


def read_sources(root: Path, reader):
    """Apply `reader(kind)` to every diagram source; return what it finds, and a problem for each
    source that cannot be read.
    """
    found, unreadable = [], []
    for kind, source in kinds.kind_sources(root):
        try:
            found += reader(kind)(source, root)
        except project.SourceError as error:
            unreadable.append(f"{source.relative_to(root)}: cannot read: {error}")
    return found, unreadable


def check_diagrams(root: Path) -> list:
    """Style, export and size of the diagrams, and how the text includes them."""
    found, unreadable = read_sources(root, lambda kind: kind.problems)
    problems = [*unreadable, *found, *kinds.export_clashes(root)]
    exports = {}
    for source in kinds.sources(root):
        export = project.export_of(source)
        if export.exists():
            exports[export.relative_to(root / "figures").as_posix()] = export
        else:
            problems.append(f"{source.relative_to(root)}: not exported to {export.relative_to(root)}")
    if exports:
        problems += export_size_problems(root, exports.values())
    for name, number, text in report_text.reading_order(root):
        for included in re.findall(r"\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}", text):
            if included in exports or f"{included}.pdf" in exports:
                problems.append(f"{report_text.where(name, number)} includes a diagram without \\diagram")
    return problems


def check_labels(root: Path) -> list:
    """Inexact words in the labels of diagrams."""
    config = project.tools_config()
    wording = config["requirement_wording"]
    expressions = [*wording["vague"], *wording["open_list"], *config["label_wording"]]
    patterns = [report_text.word_pattern(expression) for expression in expressions]
    found, unreadable = read_sources(root, lambda kind: kind.shown_labels)
    return unreadable + [
        f"{place}: '{match.group(0)}' in label '{text[:40]}' is not exact; use a precise word or name the items"
        for place, text in found
        for pattern in patterns
        for match in pattern.finditer(text)
    ]


def export_size_problems(root: Path, exports) -> list:
    import fitz  # PyMuPDF

    problems = []
    for export in sorted(exports):
        landscape = export.stem.endswith(layout.LANDSCAPE_SUFFIX)
        limits = layout.diagram_limits_bp(root, landscape)
        with fitz.open(export) as document:
            size = document[0].rect
        for label, value, limit in zip(("wide", "high"), (size.width, size.height), limits):
            if value > limit:
                problems.append(
                    f"{export.relative_to(root)}: too {label} for the page at the common scale, "
                    f"{value:.0f} pt of {limit:.0f} pt"
                )
    return problems


def is_figure_font(span) -> bool:
    return any(family in span["font"] for family in DIAGRAM_FONTS)


def small_text(line_spans: list) -> list:
    """The spans of one line of the built PDF that are printed below the minimum for their kind."""
    visible = [span for span in line_spans if span["text"].strip()]
    largest = max((span["size"] for span in visible), default=0)
    found = []
    for span in visible:
        superscript = span["flags"] & 1
        script = not is_figure_font(span) and span["size"] < SCRIPT_RATIO * largest
        if superscript or script or MATH_FONTS.search(span["font"]):
            continue
        minimum = MIN_FIGURE_PT if is_figure_font(span) else MIN_TEXT_PT
        if span["size"] / PDF_PER_TEX_PT < minimum - ROUNDING_PT:
            found.append(span)
    return found


def check_fonts(root: Path) -> list:
    """Text printed too small in main.pdf; build first."""
    pdf = root / "main.pdf"
    if not pdf.exists():
        return ["main.pdf not found: run python3 scripts/build.py first"]
    import fitz  # PyMuPDF

    problems = []
    with fitz.open(pdf) as document:
        for number, page in enumerate(document, 1):
            found = [
                span
                for block in page.get_text("dict")["blocks"]
                for line in block.get("lines", [])
                for span in small_text(line["spans"])
            ]
            if found:
                smallest = min(found, key=lambda span: span["size"])
                problems.append(
                    f"main.pdf page {number}: {len(found)} pieces of small text, smallest "
                    f"{smallest['size'] / PDF_PER_TEX_PT:.1f} pt ('{smallest['text'].strip()[:30]}')"
                )
    return problems
