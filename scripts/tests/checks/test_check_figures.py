"""Tests of the checks of diagrams and printed text size."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from lib.checks import check_figures
from lib.figures import kinds, layout
from tests.helpers import diagram_folder, make_report


class FontTest(unittest.TestCase):
    def span(self, size: float, font: str = "NimbusRomNo9L", text: str = "word", flags: int = 0) -> dict:
        return {"size": size * check_figures.PDF_PER_TEX_PT, "font": font, "text": text, "flags": flags}

    def test_small_text_is_reported_and_subscripts_are_not(self):
        self.assertEqual(len(check_figures.small_text([self.span(7)])), 1)
        self.assertEqual(check_figures.small_text([self.span(12), self.span(7, text="ft")]), [])

    def test_figure_text_has_the_higher_minimum(self):
        self.assertEqual(len(check_figures.small_text([self.span(8.5, "Helvetica")])), 1)
        self.assertEqual(len(check_figures.small_text([self.span(8.5, "NimbusSans-Regular")])), 1)
        self.assertEqual(check_figures.small_text([self.span(8.5)]), [])


class LimitsTest(unittest.TestCase):
    def test_limits_follow_margins_and_scale(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        root = make_report(Path(folder.name), "", "")
        width, _ = layout.text_area_bp(root)
        self.assertAlmostEqual(width, 145 * layout.BP_PER_MM)
        limit, _ = layout.diagram_limits_bp(root)
        self.assertAlmostEqual(limit, width / layout.diagram_scale(root))


class SourceProblemTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = make_report(Path(folder.name), "", "")
        self.sources = diagram_folder(self.root)

    def test_a_broken_drawio_file_is_reported_and_the_checks_go_on(self):
        (self.sources / "x.drawio").write_text("<mxfile><diagram>", encoding="utf-8")
        (self.sources / "y.puml").write_text("a -> b : handle it\n", encoding="utf-8")
        found = check_figures.check_labels(self.root)
        self.assertIn("x.drawio: cannot read", found[0])
        self.assertIn("y.puml:1", found[1])
        # check_diagrams reports the file too, without needing an export to measure
        self.assertTrue(any("x.drawio: cannot read" in p for p in check_figures.check_diagrams(self.root)))

    def test_sources_that_share_an_export_are_reported(self):
        for name in ("x.puml", "x.dbml", "y.drawio"):
            (self.sources / name).write_text("", encoding="utf-8")
        clashes = kinds.export_clashes(self.root)
        self.assertEqual(
            clashes, ["figures/a/src/x.puml and figures/a/src/x.dbml export to the same file figures/a/x.pdf"]
        )
