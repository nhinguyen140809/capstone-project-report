"""Read the text that a reader sees in draw.io and PlantUML sources. Standard library only."""

from __future__ import annotations

import re
from pathlib import Path

from lib.figures.drawio import reader

# PlantUML lines that show no text of their own: comments, directives and lifeline commands.
SILENT = re.compile(
    r"(?:['!@]|(?:skinparam|hide|show|autonumber|activate|deactivate|destroy|newpage|scale)\b"
    r"|end(?:\s*(?:note|ref|box|group))?$)"
)
ARROW = re.compile(r"<[<|]?-|-(?:\[[^\]]*\])?-?[>\\/]")
DECLARATION = re.compile(r"(?:create\s+)?(?:participant|actor|boundary|control|entity|database|collections|queue)\s+")
# The first line of a note or reference: only what follows its colon is shown.
NOTE_HEAD = re.compile(r"(?:[hr]?note|ref)\s+(?:left|right|over|across)\b")
KEYWORD = re.compile(r"(?:alt|else|opt|loop|par|break|critical|group|box|title|return)\b")
LINE_BREAK = re.compile(r"%n\(\)|\\n")


def drawio_labels(path: Path):
    """Yield (page name, text) for every labeled cell of a draw.io file."""
    for page, model in reader.models(path):
        for _, label in reader.cells(model).values():
            text = reader.plain_text(label)
            if text:
                yield page, text


def _shown(line: str) -> str:
    arrow = ARROW.search(line)
    if arrow:
        target = re.sub(r'^\s*"[^"]*"', "", line[arrow.end() :])
        return target.partition(":")[2]
    declaration = DECLARATION.match(line)
    if declaration:
        rest = line[declaration.end() :]
        quoted = re.search(r'"([^"]*)"', rest)
        return quoted.group(1) if quoted else rest.partition(" ")[0]
    if NOTE_HEAD.match(line):
        return line.partition(":")[2]
    return KEYWORD.sub("", line, count=1)


def sequence_labels(source: str):
    """Yield (line number, text) for the text a PlantUML sequence diagram shows."""
    in_comment = False
    for number, line in enumerate(source.splitlines(), 1):
        line = line.strip()
        if in_comment or line.startswith("/'"):
            in_comment = "'/" not in line
            continue
        if not line or SILENT.match(line):
            continue
        text = LINE_BREAK.sub(" ", _shown(line)).strip()
        if text:
            yield number, text
