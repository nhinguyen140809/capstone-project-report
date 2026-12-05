"""Tests of the LaTeX formatting."""

from __future__ import annotations

import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path

import format_latex
from lib import project
from lib.checks import check_tools
from lib.report import latex_format

LONG_PARAGRAPH = " ".join(["word"] * 60)
UNINDENTED = f"\\begin{{itemize}}\n\\item One\n\\end{{itemize}}\n\nFirst. Then {LONG_PARAGRAPH}.\n"


class FormatLatexTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name).resolve()

    def write(self, name: str, text: str = "") -> Path:
        path = self.root / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_macro_files_and_build_output_are_left_alone(self):
        for name in ("main.tex", "chapters/a.tex", "refs.bib", "styles/x.tex", "build/a.tex", ".x/a.tex", "a.md"):
            self.write(name)
        found = [path.relative_to(self.root).as_posix() for path in latex_format.all_files(self.root)]
        self.assertEqual(found, ["chapters/a.tex", "main.tex", "refs.bib"])

    @unittest.skipUnless(shutil.which("git"), "needs git")
    def test_changed_files_include_names_with_accents_and_spaces(self):
        names = ["chapters/ch\u01b0\u01a1ng.tex", "chapters/two words.tex"]
        for name in names:
            self.write(name, "x\n")
        identity = ["-c", "user.name=test", "-c", "user.email=test@example.com"]
        for command in (["init", "-q"], [*identity, "commit", "-q", "--allow-empty", "-m", "start"]):
            subprocess.run(["git", "-C", str(self.root), *command], check=True)
        found = [path.relative_to(self.root).as_posix() for path in latex_format.changed_files(self.root)]
        self.assertEqual(sorted(found), sorted(names))

    @unittest.skipUnless(project.tex_fmt().exists(), "needs tex-fmt")
    def test_formatting_indents_and_breaks_lines_at_sentences_only(self):
        path = self.write("chapters/a.tex", UNINDENTED)
        found = check_tools.check_format(self.root)
        self.assertEqual(len(found), 1, found)
        self.assertIn("chapters/a.tex is not formatted", found[0])
        self.assertEqual(format_latex.main([str(path)]), 0)
        self.assertEqual(check_tools.check_format(self.root), [])
        text = path.read_text(encoding="utf-8")
        self.assertIn("\n    \\item One\n", text)
        self.assertIn(f"First.\nThen {LONG_PARAGRAPH}.\n", text)
