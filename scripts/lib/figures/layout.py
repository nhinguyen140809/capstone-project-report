"""Page geometry of the report and the size limits it puts on diagrams.

The margins and the diagram scale are read from the LaTeX sources, so changing either one
changes the limits. Standard library only.
"""

from __future__ import annotations

import re
from pathlib import Path

from lib.report import report_text

LAYOUT = "styles/preamble/setup/layout.tex"
DIAGRAMS = "styles/preamble/macros/diagrams.tex"
A4_MM = (210, 297)
BP_PER_MM = 72 / 25.4
# One draw.io pixel in PDF points, measured on cropped draw.io exports. PlantUML exports are
# rescaled to the same ratio, so both kinds print alike at one scale.
BP_PER_PX = 0.716
# The one text size of every diagram, in draw.io pixels.
TEXT_PX = 12.0
# A diagram whose file name ends so is measured against, and included on, a landscape page.
LANDSCAPE_SUFFIX = "-landscape"
# Height kept free under a full-page figure for its caption.
CAPTION_BP = 45


def diagram_scale(root: Path) -> float:
    macros = report_text.uncommented(root / DIAGRAMS)
    found = re.search(r"\\newcommand\{\\diagramscale\}\{([\d.]+)\}", macros)
    if not found:
        raise ValueError(f"\\diagramscale is not defined in {DIAGRAMS}")
    return float(found.group(1))


def text_area_bp(root: Path):
    """Width and height of the text area of the chapters, in PDF points."""
    block = re.search(r"\\def\\thesislayout\{.*?\\newgeometry\{(.*?)\}", report_text.uncommented(root / LAYOUT), re.S)
    margins = dict(re.findall(r"(left|right|top|bottom)\s*=\s*([\d.]+)mm", block.group(1) if block else ""))
    if len(margins) != 4:
        raise ValueError(f"the margins of \\thesislayout were not found in {LAYOUT}")
    width = A4_MM[0] - float(margins["left"]) - float(margins["right"])
    height = A4_MM[1] - float(margins["top"]) - float(margins["bottom"])
    return width * BP_PER_MM, height * BP_PER_MM


def diagram_limits_bp(root: Path, landscape: bool = False):
    """Largest width and height of an exported diagram, before the common scale is applied."""
    width, height = text_area_bp(root)
    if landscape:
        width, height = height, width
    scale = diagram_scale(root)
    return width / scale, (height - CAPTION_BP) / scale
