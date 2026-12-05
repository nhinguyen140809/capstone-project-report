"""DBML as a kind of diagram, see lib/figures/kinds.py: draws it in the style of the report.

The renderer, installed into .tools/ by scripts/setup_tools.py,
cannot read optional relationships, has fixed colors and puts the cardinality marks on the
tables. So it gets a prepared copy of the source, and its picture is restyled afterwards. The
source file is never changed. Needs Node.js, and PyMuPDF to turn the picture into a PDF.
"""

from __future__ import annotations

import math
import re
import shutil
import subprocess
from pathlib import Path

from lib import project
from lib.figures import layout

SUFFIX = "dbml"
# This file holds the style; changing it outdates every export.
STYLE_FILE = Path(__file__)
# The report's style: black on white, light gray for table names and to group.
INK = "#000000"
HEADER_FILL = "#d9d9d9"
ROW_FILL = "#ffffff"
GROUP_FILL = "#f2f2f2"
# Fill colors the renderer writes; any other fill behind a cell belongs to a table or enum name.
RENDERER_ROW_FILL = "#e7e2dd"
RENDERER_GROUP_FILL = "#dddddd"
# Distance of a cardinality mark from the end of its line, in parts of the text size.
MARK_ALONG = 0.5
MARK_ABOVE = 0.3

# "?" marks an optional side of a relationship, as in "ref: >? users.id". The column itself
# still shows whether it may be empty.
REF_SETTING = re.compile(r"(\bref\s*:\s*)\??(<>|[<>-])\??")
REF_LINE = re.compile(r"^([ \t]*Ref\b[^\n]*?[ \t])\??(<>|[<>-])\??(?=[ \t])", re.MULTILINE)

SHAPE = re.compile(r"<(text|polygon|path|ellipse)\b[^>]*>")
HEX_COLOR = re.compile(r'(fill|stroke)="(#[0-9a-fA-F]{6})"')
EDGE = re.compile(r'<g [^>]*class="edge"[^>]*>.*?</g>', re.DOTALL)
LINE_DATA = re.compile(r'<path [^>]*\bd="([^"]+)"')
POINT = re.compile(r"(-?[\d.]+),(-?[\d.]+)")
PLACED_TEXT = re.compile(r'x="(-?[\d.]+)" y="(-?[\d.]+)"([^>]*?font-size="([\d.]+)")')
FONT_SIZE = re.compile(r'font-size="([\d.]+)"')


def without_optional_marks(text: str) -> str:
    return REF_LINE.sub(r"\1\2", REF_SETTING.sub(r"\1\2", text))


def _restyle_shape(shape) -> str:
    tag, kind = shape.group(0), shape.group(1)
    behind_cell = 'stroke="transparent"' in tag

    def color(found) -> str:
        attribute, old = found.group(1), found.group(2).lower()
        if kind == "text" or attribute == "stroke":
            new = INK
        elif behind_cell:
            new = ROW_FILL if old == RENDERER_ROW_FILL else HEADER_FILL
        else:  # a group box, or the head of an arrow
            new = GROUP_FILL if old == RENDERER_GROUP_FILL else INK
        return f'{attribute}="{new}"'

    tag = HEX_COLOR.sub(color, tag)
    # Outlines meant to be invisible; the PDF conversion would draw them.
    if behind_cell or 'stroke-width="0"' in tag:
        tag = re.sub(r'stroke="[^"]*"', 'stroke="none"', tag)
    return tag


def _place_marks(edge) -> str:
    """Move the cardinality marks of one line off the tables, just above the ends of the line."""
    group = edge.group(0)
    line = LINE_DATA.search(group)
    points = [(float(x), float(y)) for x, y in POINT.findall(line.group(1))] if line else []
    if not points:
        return group
    start, end = points[0], points[-1]

    def move(found) -> str:
        spot = (float(found.group(1)), float(found.group(2)))
        size = float(found.group(4))
        at_start = math.dist(spot, start) <= math.dist(spot, end)
        x, y = start if at_start else end
        x += size * MARK_ALONG if at_start else -size * MARK_ALONG
        return f'x="{x:.2f}" y="{y - size * MARK_ABOVE:.2f}"{found.group(3)}'

    return PLACED_TEXT.sub(move, group)


def restyle(svg: str) -> str:
    return EDGE.sub(_place_marks, SHAPE.sub(_restyle_shape, svg))


def problems(source: Path, root: Path) -> list:
    return []  # the style comes from this module, so a source cannot break it


def shown_labels(source: Path, root: Path) -> list:
    return []  # the names are those of the database, which the wording rules do not cover


def draw(source: Path, folder: Path):
    """Draw `source` in `folder`; return the PDF and the factor that gives it the print size."""
    node, renderer = shutil.which("node"), project.dbml_renderer()
    if node is None or not renderer.exists():
        missing = "Node.js" if node is None else "DBML renderer"
        raise project.RenderError(f"{missing} not found: run python3 scripts/setup_tools.py")
    prepared = folder / source.name
    prepared.write_text(without_optional_marks(source.read_text(encoding="utf-8")), encoding="utf-8")
    picture = folder / f"{source.stem}.svg"
    command = [node, str(renderer), "-i", str(prepared), "-f", "svg", "-o", str(picture)]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0 or not picture.exists():
        raise project.RenderError(f"DBML renderer failed: {(result.stderr or result.stdout).strip()}")
    svg = restyle(picture.read_text(encoding="utf-8"))
    sizes = {float(size) for size in FONT_SIZE.findall(svg)}
    if len(sizes) != 1:
        raise project.RenderError(f"expected one text size in the picture, found {sorted(sizes)}")

    import fitz  # PyMuPDF, only needed when something is rendered

    export = folder / f"{source.stem}.pdf"
    with fitz.open("svg", svg.encode("utf-8")) as drawing:
        export.write_bytes(drawing.convert_to_pdf())
    return export, layout.TEXT_PX * layout.BP_PER_PX / sizes.pop()
