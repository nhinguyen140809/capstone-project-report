"""Tests of the check of one draw.io file."""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import diagrams
from lib.figures.drawio import rules


class DiagramTest(unittest.TestCase):
    def check(self, cells: str, file_name: str = "x") -> list:
        text = (
            "<mxfile><diagram name='p'><mxGraphModel><root><mxCell id='0'/>"
            f"<mxCell id='1' parent='0'/>{cells}</root></mxGraphModel></diagram></mxfile>"
        )
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / f"{file_name}.drawio"
            path.write_text(text, encoding="utf-8")
            return [problem for _, _, found in rules.check_file(path) for problem in found]

    def box(self, style: str, width: int = 100, label: str = "Box") -> str:
        return (
            f"<mxCell id='a' value='{label}' style='whiteSpace=wrap;fontSize=12;{style}' vertex='1' "
            f"parent='1'><mxGeometry width='{width}' height='40' as='geometry'/></mxCell>"
        )

    def test_the_command_fails_for_a_file_it_cannot_check(self):
        with tempfile.TemporaryDirectory() as folder, contextlib.redirect_stdout(io.StringIO()) as output:
            path = Path(folder) / "x.drawio"
            path.write_text("<mxfile><diagram>", encoding="utf-8")
            status = diagrams.main(["--check", str(path)])
        self.assertEqual(status, 1)
        self.assertIn("cannot check", output.getvalue())

    def test_plain_box_passes(self):
        self.assertEqual(self.check(self.box("")), [])

    def test_style_size_width_and_identifier_are_reported(self):
        problems = self.check(self.box("fillColor=#dae8fc;shadow=1;", width=900, label="UC-01"))
        for expected in ("color", "shadow", "too wide", "identifier UC-01"):
            self.assertTrue(any(expected in problem for problem in problems), expected)

    def test_activity_needs_one_start_and_one_end(self):
        problems = self.check(self.box(""), file_name="review-activity")
        self.assertEqual(sum("exactly one" in problem for problem in problems), 2)
