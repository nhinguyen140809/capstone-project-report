"""draw.io as a kind of diagram, see lib/figures/kinds.py. Its sources are exported by hand.

Standard library only.
"""

from __future__ import annotations

from pathlib import Path

from lib.figures import labels
from lib.figures.drawio import reader, rules

SUFFIX = reader.SUFFIX


def problems(source: Path, root: Path) -> list:
    name = source.relative_to(root)
    pages = rules.check_file(source, root)
    return [f"{name} [{page}]: {problem}" for page, _, found in pages for problem in found]


def shown_labels(source: Path, root: Path) -> list:
    name = source.relative_to(root)
    return [(f"{name} [{page}]", text) for page, text in labels.drawio_labels(source)]
