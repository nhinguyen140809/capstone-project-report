"""Check draw.io diagrams against the report's style, size and labeling rules. Reads only.

    python3 scripts/check_drawio.py figures/<chapter>/src/<name>.drawio [...]

For every page it reports:
  - text of another size than the common one, or another font
  - a diagram too wide or too high for the page at the common scale
  - hand-numbered identifiers in labels
  - colors other than black, white and gray, line widths other than 1 px, shadows, gradients
  - long labels that nothing wraps

A file whose name contains "activity" also needs one initial node, one activity final node and
connector letters that appear exactly twice on their page. A file whose name ends in
"-landscape" is measured against a landscape page.

Exit status 1 when any problem is found. Needs only the Python standard library.
"""

from __future__ import annotations

import argparse
import collections
import re
import sys
from pathlib import Path

import drawio
import layout
import project
import report_text

ACTIVITY_MARK = "activity"
# The shared style of the report's diagrams.
FONT_FAMILY = "Helvetica"
FONT_SIZE = layout.TEXT_PX
LINE_WIDTH = 1.0
# Shapes whose own line width is part of the symbol.
HEAVY_SHAPES = ("umlDestroy", "line")
# Longest line of a label that nothing wraps: a line label, or a shape without whiteSpace=wrap.
MAX_UNWRAPPED_LINE = 30
# A draw.io export adds a margin around the shapes.
EXPORT_MARGIN_PX = 10
# draw.io's own defaults when a style names no font size.
DEFAULT_FONT_SIZE = {"vertex": 12.0, "edge": 11.0}
COLOR_KEYS = ("fillColor", "strokeColor", "fontColor", "swimlaneFillColor", "labelBackgroundColor")
CONNECTOR_LABEL = re.compile(r"[A-Z]")
INLINE_FONT_SIZE = re.compile(r"font-size:\s*([\d.]+)\s*(px|pt)", re.IGNORECASE)
LINE_BREAK = re.compile(r"<br\s*/?>|</div>|</p>|<hr\s*/?>|\n", re.IGNORECASE)
PX_PER_PT = 96 / 72


def number(element, name: str) -> float:
    return float(element.get(name) or 0)


def origin(cell_id, table, seen=()):
    """Absolute position of the coordinate system inside the cell `cell_id`."""
    if cell_id not in table or cell_id in seen:
        return 0.0, 0.0
    cell = table[cell_id][0]
    x, y = origin(cell.get("parent"), table, (*seen, cell_id))
    geometry = cell.find("mxGeometry")
    if cell.get("vertex") == "1" and geometry is not None and geometry.get("relative") != "1":
        x, y = x + number(geometry, "x"), y + number(geometry, "y")
    return x, y


def bounds(table):
    xs, ys = [], []
    for cell, _ in table.values():
        geometry = cell.find("mxGeometry")
        if geometry is None:
            continue
        base_x, base_y = origin(cell.get("parent"), table)
        if cell.get("vertex") == "1" and geometry.get("relative") != "1":
            x, y = base_x + number(geometry, "x"), base_y + number(geometry, "y")
            xs += [x, x + number(geometry, "width")]
            ys += [y, y + number(geometry, "height")]
        elif cell.get("edge") == "1":
            for point in geometry.iter("mxPoint"):
                if point.get("as") != "offset":
                    xs.append(base_x + number(point, "x"))
                    ys.append(base_y + number(point, "y"))
    if not xs:
        return None
    return max(xs) - min(xs), max(ys) - min(ys)


def font_sizes(cell, label):
    kind = "edge" if cell.get("edge") == "1" else "vertex"
    yield float(drawio.style_of(cell).get("fontSize") or DEFAULT_FONT_SIZE[kind])
    for size, unit in INLINE_FONT_SIZE.findall(label):
        yield float(size) * (PX_PER_PT if unit.lower() == "pt" else 1)


def is_gray(color: str) -> bool:
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        return color in ("none", "default", "")
    return color[1:3].lower() == color[3:5].lower() == color[5:7].lower()


def style_problems(cell, label, name):
    """Departures of one cell from the shared style."""
    style = drawio.style_of(cell)
    text = drawio.plain_text(label)
    if text:
        family = style.get("fontFamily", FONT_FAMILY)
        if family != FONT_FAMILY:
            yield f"font {family} on cell {name}; use {FONT_FAMILY}"
        for size in sorted(set(font_sizes(cell, label))):
            if size != FONT_SIZE:
                yield f"text size {size:g} px on cell {name}; use {FONT_SIZE:g} px"
    for key, value in style.items():
        if key in COLOR_KEYS and not is_gray(value):
            yield f"color {key}={value} on cell {name}"
    width = float(style.get("strokeWidth") or LINE_WIDTH)
    if width != LINE_WIDTH and style.get("shape") not in HEAVY_SHAPES:
        yield f"line width {width:g} on cell {name}; use {LINE_WIDTH:g}"
    if style.get("shadow") == "1":
        yield f"shadow on cell {name}"
    if style.get("gradientColor", "none") != "none":
        yield f"gradient on cell {name}"
    if style.get("whiteSpace") != "wrap" or cell.get("edge") == "1":
        longest = max((drawio.plain_text(part) for part in LINE_BREAK.split(label)), key=len)
        if len(longest) > MAX_UNWRAPPED_LINE:
            yield f"long label does not wrap on cell {name}: '{longest[:40]}'"


def activity_problems(table):
    """One start, one end, and connectors in pairs on the same page."""
    starts = ends = 0
    connectors = collections.Counter()
    for cell, label in table.values():
        style = drawio.style_of(cell)
        if cell.get("vertex") != "1" or "ellipse" not in style:
            continue
        if style.get("shape") == "endState":
            ends += 1
        elif "shape" not in style and style.get("fillColor") == "#000000":
            starts += 1
        elif CONNECTOR_LABEL.fullmatch(drawio.plain_text(label)):
            connectors[drawio.plain_text(label)] += 1
    if starts != 1:
        yield f"{starts} initial nodes; the report uses exactly one per activity diagram"
    if ends != 1:
        yield f"{ends} activity final nodes; the report uses exactly one per activity diagram"
    for letter, count in sorted(connectors.items()):
        if count != 2:
            yield f"connector {letter} appears {count} times; it must appear twice on the same page"


def check_page(model, limits_px, identifiers=None, activity: bool = False):
    """Return (problems, one-line summary) for one page."""
    table = drawio.cells(model)
    problems = list(activity_problems(table)) if activity else []
    for cell_id, (cell, label) in table.items():
        problems.extend(style_problems(cell, label, cell_id))
        text = drawio.plain_text(label)
        for found in identifiers.findall(text) if identifiers else []:
            problems.append(f"identifier {found} in label '{text[:40]}'")
    size = bounds(table)
    if size is None:
        return problems, "empty page"
    for label, value, limit in zip(("wide", "high"), size, limits_px):
        if value > limit:
            problems.append(f"too {label}: {value:.0f} px, at most {limit:.0f} px. Rearrange or split")
    return problems, f"{size[0]:.0f} x {size[1]:.0f} px"


def check_file(path: Path, root: Path = project.ROOT):
    """Yield (page name, summary, problems) for every page of a draw.io file."""
    landscape = path.stem.endswith(layout.LANDSCAPE_SUFFIX)
    limits_px = [limit / layout.BP_PER_PX - EXPORT_MARGIN_PX for limit in layout.diagram_limits_bp(root, landscape)]
    identifiers = report_text.identifier_pattern(root)
    for name, model in drawio.models(path):
        problems, summary = check_page(model, limits_px, identifiers, ACTIVITY_MARK in path.stem)
        yield name, summary, problems


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    failed = False
    for path in args.files:
        try:
            pages = list(check_file(path))
        except (project.SourceError, OSError, ValueError) as error:
            print(f"{path}: cannot check: {error}")
            failed = True
            continue
        if not pages:
            print(f"{path}: no diagram found")
            failed = True
        for name, summary, problems in pages:
            print(f"{path} [{name}]: {summary}: {'FAIL' if problems else 'ok'}")
            for problem in problems:
                print(f"  - {problem}")
            failed = failed or bool(problems)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
