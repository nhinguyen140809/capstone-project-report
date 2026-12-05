"""Tests that the diagram checks work from the list of kinds alone."""

from __future__ import annotations

import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from lib import project
from lib.checks import check_figures
from lib.figures import kinds
from tests.helpers import diagram_folder, make_report


def unreadable(source, root):
    raise project.SourceError("damaged")


class KindTest(unittest.TestCase):
    def test_every_kind_has_the_parts_that_the_checks_and_the_build_use(self):
        for listed, parts in (
            (kinds.KINDS, ("SUFFIX", "problems", "shown_labels")),
            (kinds.RENDERED, ("STYLE_FILE", "draw")),
        ):
            for kind in listed:
                self.assertEqual([part for part in parts if not hasattr(kind, part)], [], kind.__name__)

    def test_a_new_kind_is_checked_once_it_is_listed(self):
        new = types.SimpleNamespace(
            SUFFIX="new",
            problems=lambda source, root: ["a rule is broken"],
            shown_labels=lambda source, root: [("here", "handle it")],
        )
        damaged = types.SimpleNamespace(SUFFIX="bad", problems=unreadable, shown_labels=unreadable)
        with tempfile.TemporaryDirectory() as folder:
            root = make_report(Path(folder), "", "")
            for name in ("a.new", "b.bad"):
                (diagram_folder(root) / name).write_text("", encoding="utf-8")
            with mock.patch.object(kinds, "KINDS", (new, damaged)):
                found, labels = check_figures.check_diagrams(root), check_figures.check_labels(root)
        self.assertIn("a rule is broken", found)
        self.assertTrue(any("b.bad: cannot read: damaged" in problem for problem in found), found)
        self.assertIn("b.bad: cannot read: damaged", labels[0])
        self.assertIn("here: 'handle'", labels[1])
