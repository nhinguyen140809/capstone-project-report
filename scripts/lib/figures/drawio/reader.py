"""Read draw.io sources. Standard library only."""

from __future__ import annotations

import base64
import html
import re
import urllib.parse
import xml.etree.ElementTree as ET
import zlib
from pathlib import Path

from lib import project

SUFFIX = "drawio"


def models(path: Path) -> list:
    """(page name, mxGraphModel element) of every page, compressed or not."""
    try:
        root = ET.parse(path).getroot()
        if root.tag == "mxGraphModel":
            return [(path.stem, root)]
        pages = []
        for number, diagram in enumerate(root.iter("diagram"), 1):
            model = diagram.find("mxGraphModel")
            if model is None and diagram.text and diagram.text.strip():
                raw = zlib.decompress(base64.b64decode(diagram.text.strip()), -15)
                model = ET.fromstring(urllib.parse.unquote(raw.decode("utf-8")))
            if model is not None:
                pages.append((diagram.get("name") or f"page {number}", model))
        return pages
    except (OSError, ET.ParseError, ValueError, zlib.error) as error:
        raise project.SourceError(str(error)) from error


def cells(model):
    """Return {id: (cell element, label)}; an <object> wrapper keeps the id and label."""
    found = {}
    container = model.find("root")
    for element in list(container) if container is not None else []:
        if element.tag == "mxCell":
            found[element.get("id")] = (element, element.get("value") or "")
        else:
            cell = element.find("mxCell")
            if cell is not None:
                found[element.get("id")] = (cell, element.get("label") or "")
    return found


def style_of(cell) -> dict:
    pairs = (part.partition("=") for part in (cell.get("style") or "").split(";") if part)
    return {key: value for key, _, value in pairs}


def plain_text(label: str) -> str:
    return html.unescape(re.sub(r"<[^>]+>", " ", label)).strip()
