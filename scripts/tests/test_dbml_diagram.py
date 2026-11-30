"""Tests of the drawing of DBML sources."""

from __future__ import annotations

import importlib.util
import shutil
import tempfile
import unittest
from pathlib import Path

import dbml_diagram
import diagrams
import layout
import project

CAN_DRAW_DBML = bool(shutil.which("node") and project.dbml_renderer().exists() and importlib.util.find_spec("fitz"))
SMALL_SCHEMA = """
Table users {
  id uuid [pk]
}
Table sessions {
  id uuid [pk]
  user_id uuid [ref: >? users.id]
}
"""


class DbmlTest(unittest.TestCase):
    def test_optional_marks_are_removed_and_notes_kept(self):
        source = "a int [ref: >? b.id, note: 'why?']\nRef name: c.id ?< d.c_id\n"
        self.assertEqual(
            dbml_diagram.without_optional_marks(source),
            "a int [ref: > b.id, note: 'why?']\nRef name: c.id < d.c_id\n",
        )

    def test_picture_turns_gray_and_marks_leave_the_tables(self):
        picture = (
            '<polygon fill="#1d71b8" stroke="transparent" points="0,0"/>'
            '<ellipse fill="none" stroke="black" stroke-width="0"/>'
            '<g id="e" class="edge"><path fill="none" stroke="#29235c" d="M100,50C150,50 160,90 200,90"/>'
            '<text x="195" y="88" font-size="10">1</text><text x="104" y="48" font-size="10">*</text></g>'
        )
        result = dbml_diagram.restyle(picture)
        self.assertIn(f'fill="{dbml_diagram.HEADER_FILL}" stroke="none"', result)
        self.assertNotIn("#29235c", result)
        self.assertNotIn('stroke="black"', result)
        self.assertIn('x="195.00" y="87.00" font-size="10">1<', result)
        self.assertIn('x="105.00" y="47.00" font-size="10">*<', result)

    @unittest.skipUnless(CAN_DRAW_DBML, "needs Node.js, the DBML renderer and PyMuPDF")
    def test_a_source_is_drawn_with_the_common_text_size(self):
        import fitz

        with tempfile.TemporaryDirectory() as folder:
            source = Path(folder) / "schema.dbml"
            source.write_text(SMALL_SCHEMA, encoding="utf-8")
            work = Path(folder) / "work"
            work.mkdir()
            drawing, factor = dbml_diagram.draw(source, work)
            export = Path(folder) / "schema.pdf"
            diagrams.rescale(drawing, export, factor)
            with fitz.open(export) as document:
                blocks = document[0].get_text("dict")["blocks"]
        sizes = {
            round(span["size"], 1) for block in blocks for line in block.get("lines", []) for span in line["spans"]
        }
        self.assertEqual(sizes, {round(layout.TEXT_PX * layout.BP_PER_PX, 1)})
