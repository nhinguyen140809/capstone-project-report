"""draw.io as a kind of diagram, see scripts/diagrams.py. Its sources are exported by hand.

Standard library only.
"""

from __future__ import annotations

from pathlib import Path

import check_drawio
import drawio
import labels

SUFFIX = drawio.SUFFIX


def problems(source: Path, root: Path) -> list:
    name = source.relative_to(root)
    pages = check_drawio.check_file(source, root)
    return [f"{name} [{page}]: {problem}" for page, _, found in pages for problem in found]


def shown_labels(source: Path, root: Path) -> list:
    name = source.relative_to(root)
    return [(f"{name} [{page}]", text) for page, text in labels.drawio_labels(source)]
