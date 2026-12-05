"""Tests of the text read from diagrams and of its wording check."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from lib.checks import check_figures
from lib.figures import labels
from tests.helpers import diagram_folder


class LabelTest(unittest.TestCase):
    def test_sequence_labels_leave_out_aliases_and_commands(self):
        source = "\n".join(
            [
                "@startuml",
                "' manage",
                'participant ":Web app" as data',
                "data -> api : start%n()a run",
                "activate data",
                "alt accepted",
                "note over data, api : kept",
                "end",
            ]
        )
        self.assertEqual(
            [text.strip() for _, text in labels.sequence_labels(source)],
            [":Web app", "start a run", "accepted", "kept"],
        )

    def test_drawio_labels_are_checked(self):
        cell = "<mxCell id='a' value='Manage&lt;br&gt;books' vertex='1' parent='1'/>"
        text = f"<mxfile><diagram name='p'><mxGraphModel><root>{cell}</root></mxGraphModel></diagram></mxfile>"
        with tempfile.TemporaryDirectory() as folder:
            source = diagram_folder(Path(folder)) / "x.drawio"
            source.write_text(text, encoding="utf-8")
            problems = check_figures.check_labels(Path(folder))
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("x.drawio [p]: 'Manage'", problems[0])

    def test_inexact_words_are_reported_and_longer_words_are_not(self):
        with tempfile.TemporaryDirectory() as folder:
            source = diagram_folder(Path(folder)) / "x.puml"
            source.write_text("a -> b : handle the data\na -> b : open loan management database\n", encoding="utf-8")
            problems = check_figures.check_labels(Path(folder))
        self.assertEqual(len(problems), 2, problems)
        self.assertTrue(all("x.puml:1" in problem for problem in problems), problems)
