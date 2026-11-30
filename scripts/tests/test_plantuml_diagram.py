"""Tests of the drawing of PlantUML sources."""

from __future__ import annotations

import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path

import diagrams
import plantuml_diagram
import project

CAN_DRAW_PLANTUML = bool(shutil.which("java") and project.plantuml_jar().exists() and importlib.util.find_spec("fitz"))
# One message per font family and style that PlantUML can name, and a dashed reply.
EVERY_FONT = """@startuml
A -> B : <b>bold</b> <i>italic</i> ""code"" <font:Times>serif</font>
B --> A : reply
@enduml
"""


class PlantumlTest(unittest.TestCase):
    @unittest.skipUnless(CAN_DRAW_PLANTUML, "needs Java, PlantUML and PyMuPDF")
    def test_the_export_holds_its_fonts_and_looks_like_the_drawing(self):
        import fitz

        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "messages.puml"
            source.write_text(EVERY_FONT, encoding="utf-8")
            work = Path(folder) / "work"
            work.mkdir()
            drawing, factor = plantuml_diagram.draw(source, work)
            export = Path(folder) / "messages.pdf"
            diagrams.rescale(drawing, export, factor)
            with fitz.open(work / "messages.pdf") as raw, fitz.open(drawing) as embedded:
                same = raw[0].get_pixmap(dpi=150).samples == embedded[0].get_pixmap(dpi=150).samples
            with fitz.open(export) as document:
                extensions = [font[1] for font in document[0].get_fonts()]
        self.assertTrue(same, "embedding changed the picture")
        self.assertTrue(extensions)
        self.assertNotIn(plantuml_diagram.NOT_EMBEDDED, extensions)
