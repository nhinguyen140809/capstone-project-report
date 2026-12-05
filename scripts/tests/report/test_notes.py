"""Tests of the notes about missing content."""

from __future__ import annotations

import contextlib
import io
import tempfile
import unittest
from pathlib import Path

import check
from lib import project
from lib.checks import check_text
from lib.report import latex_format, notes
from tests.helpers import make_report


def block(name: str, *lines: str, priority: str = "low") -> str:
    fields = [f"priority: {priority}", "kind: reason", "need: a reason", "why: to judge", "ask: Why daily?", *lines]
    return "".join(f"% {line}\n" for line in [f"@need {name}", *fields, "@end"])


class NoteTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.folder = Path(folder.name).resolve()

    def report(self, one: str, two: str = "") -> Path:
        return make_report(self.folder, one, two)

    def test_fields_are_read_and_a_continued_line_joins_its_field(self):
        root = self.report("Text.\n" + block("daily-job", "draft: Sent daily,", "  because of dates."))
        found, problems = notes.read(root)
        self.assertEqual(problems, [])
        self.assertEqual((found[0].name, found[0].place), ("daily-job", "chapters/one.tex:2"))
        self.assertEqual(found[0].fields["draft"], "Sent daily, because of dates.")

    def test_open_notes_are_listed_most_urgent_first_and_answers_are_pointed_out(self):
        root = self.report(block("second"), block("first", "answer: Mail limit.", priority="high"))
        self.assertEqual(
            check_text.check_open(root),
            [
                "chapters/two.tex:1 first [reason, high] answered, ready to write: Mail limit.",
                "chapters/one.tex:1 second [reason, low] Why daily?",
            ],
        )
        self.assertEqual(check_text.check_notes(root), [])

    def test_broken_notes_are_reported(self):
        cases = {
            "is not closed": "% @need a\n% kind: reason\n",
            "so it prints": "% @need a\nprinted text\n% @end\n",
            "@end without @need": "% @end\n",
            "lacks the field ask": "% @need a\n% kind: reason\n% @end\n",
            "unknown field because": block("a", "because: x"),
            "use one of": block("a", priority="urgent"),
            "repeats the field kind": block("a", "kind: fact"),
            "needs a short name": block("Bad Name"),
            "has the name of the note": block("a") + block("a"),
            "is not a field": block("a").replace("% @end", "% loose text\n% @end"),
        }
        for expected, text in cases.items():
            with self.subTest(expected):
                problems = check_text.check_notes(self.report(text))
                self.assertTrue(any(expected in problem for problem in problems), problems)

    def test_one_broken_note_gives_one_problem(self):
        problems = check_text.check_notes(self.report("% @need a\nprinted text\n% @end\n"))
        self.assertEqual(len(problems), 1, problems)

    def test_the_full_view_shows_every_field(self):
        root = self.report(block("daily-job", "suggest: dates have no hour"))
        output = io.StringIO()
        with contextlib.redirect_stdout(output):
            self.assertEqual(check.main(["--notes", "--root", str(root)]), 0)
        self.assertIn("daily-job", output.getvalue())
        self.assertIn("suggest: dates have no hour", output.getvalue())

    @unittest.skipUnless(project.tex_fmt().exists(), "needs tex-fmt")
    def test_formatting_keeps_notes_readable(self):
        root = self.report(
            "\\begin{itemize}\n" + block("daily-job", "draft: One. Two,", "  three.") + "\\end{itemize}\n"
        )
        latex_format.format_files([root / "chapters/one.tex"])
        found, problems = notes.read(root)
        self.assertEqual(problems, [])
        self.assertEqual(found[0].fields["draft"], "One. Two, three.")
