"""Tests of the checks of the report text."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path
from unittest import mock

from lib import project
from lib.checks import check_text
from lib.report import report_text
from tests.helpers import make_report


class ReportTest(unittest.TestCase):
    def setUp(self):
        self.folder = tempfile.TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)

    def report(self, one: str, two: str = "") -> Path:
        return make_report(Path(self.folder.name), one, two)

    def with_glossary(self, one: str, two: str = "") -> Path:
        root = self.report(one, two)
        (root / report_text.GLOSSARY).write_text(
            "\\newacronym[description={a model}]{llm}{LLM}{Large Language Model}\n"
            "\\newglossaryentry{router}{name={intent router}, description={a step}}\n",
            encoding="utf-8",
        )
        return root

    def test_glossary_entries_are_read(self):
        entries = report_text.glossary(self.with_glossary(""))
        self.assertEqual(entries["llm"], ("LLM", "Large Language Model"))
        self.assertEqual(entries["router"], ("intent router", None))

    def test_abbreviation_typed_by_hand_is_reported(self):
        root = self.with_glossary("An LLM reads text. \\gls{llm} \\glspl{llm} \\section{LLM Basics}\n")
        self.assertEqual(len(check_text.check_abbreviations(root)), 1)
        self.assertEqual(check_text.check_abbreviations(self.with_glossary("Use \\glspl{llm}.\n")), [])

    def test_undeclared_abbreviation_is_reported_once_at_its_first_use(self):
        root = self.with_glossary("The LLMs call two APIs over IoT.\n", "\\section{The API}\n")
        found = check_text.check_undeclared(root)
        self.assertEqual(len(found), 2)
        self.assertIn("chapters/one.tex:1 uses API,", found[0])
        self.assertIn("uses IoT,", found[1])

    def test_code_formulas_identifiers_and_names_are_not_abbreviations(self):
        root = self.with_glossary(
            "Run \\texttt{GET} on LangGraph in phase II, see FR-01 and $QK$.\n"
            "\\verb|SQL| \\LaTeX{} A4 table \\\\[2pt] \\(AB\\)\n",
            "\\begin{lstlisting}\nSELECT JSON\n\\end{lstlisting}\n"
            "\\begin{equation}\n\\mathrm{VS} = 1\n\\end{equation}\n\\[ XY \\]\n",
        )
        self.assertEqual(check_text.check_undeclared(root), [])

    def test_text_after_a_code_block_is_checked_again(self):
        root = self.with_glossary("\\begin{verbatim}\nSQL\n\\end{verbatim} then DNS\n")
        found = check_text.check_undeclared(root)
        self.assertEqual(len(found), 1)
        self.assertIn("uses DNS,", found[0])

    def test_gls_counts_as_a_use_of_a_term(self):
        root = self.with_glossary("The \\gls{router} decides.\n", "An \\term{\\gls{router}} is a step.\n")
        self.assertIn("intent router", check_text.check_terms(root)[0])

    def test_vague_words_and_open_lists_in_requirement_rows_are_reported(self):
        root = self.report(
            "\\defid{fr}{import} & The user can quickly import files, such as CSV. \\\\ \\hline\n"
            "\\defid{nfr}{time} & A search ends within 2 s\n"
            "in at least 95\\% of requests. \\\\ \\hline\n"
            "Plain prose may say that the system is fast.\n"
        )
        found = check_text.check_requirements(root)
        self.assertEqual(len(found), 2)
        self.assertIn("'quickly'", found[0])
        self.assertIn("'such as'", found[1])

    def test_a_requirement_row_may_span_lines_and_is_read_once(self):
        root = self.report(
            "FR-01 & The user can open a file\n of an appropriate type. \\\\ \\hline\n",
            "FR-01 & UC-01 & A module that handles files \\\\ \\hline\n",
        )
        found = check_text.check_requirements(root)
        self.assertEqual(len(found), 1)
        self.assertIn("chapters/one.tex:1 FR-01: 'appropriate'", found[0])

    def test_term_used_before_its_definition_is_reported(self):
        root = self.report("The routers decide.\n", "An \\term{router} is a step.\n")
        self.assertEqual(len(check_text.check_terms(root)), 1)
        self.assertIn("chapters/one.tex:1", check_text.check_terms(root)[0])

    def test_word_in_a_skipped_file_does_not_count_as_a_use(self):
        root = self.report("The routers decide.\n", "An \\term{router} is a step.\n")
        config = {"terms": {"skipped_files": ["chapters/one.tex"]}}
        with mock.patch.object(project, "tools_config", return_value=config):
            self.assertEqual(check_text.check_terms(root), [])

    def test_term_defined_first_is_accepted(self):
        root = self.report("A \\term{router} is a step.\n", "The router decides.\n")
        self.assertEqual(check_text.check_terms(root), [])

    def test_labels_comments_and_file_names_do_not_count_as_uses(self):
        one = "\\label{sec:router} % router\nSee \\ref{sec:router}.\nA \\term{router} decides.\n"
        self.assertEqual(check_text.check_terms(self.report(one)), [])

    def test_typed_identifier_is_reported_and_macro_is_accepted(self):
        root = self.report("\\defid{fr}{login} logs in, as FR-07 says. See \\ref{fr:login}.\n")
        self.assertEqual(len(check_text.check_identifiers(root)), 1)
        self.assertIn("FR-07", check_text.check_identifiers(root)[0])

    def test_figure_without_reference_is_reported(self):
        root = self.report("\\label{fig:a} \\label{tab:b} Table~\\ref{tab:b}.\n")
        self.assertEqual(check_text.check_floats(root), ["fig:a is never referred to in the text"])

    def test_identifiers_come_from_the_macros(self):
        pattern = report_text.identifier_pattern(project.ROOT)
        self.assertEqual(pattern.findall("UC-01, NFR-12, RQ1, UTF-8"), ["UC-01", "NFR-12", "RQ1"])
