"""Tests of the one-sentence-per-line rule."""

from __future__ import annotations

import unittest

from lib.report.sentences import split_sentences


class SentenceTest(unittest.TestCase):
    def test_each_sentence_gets_its_own_line_with_the_same_indentation(self):
        line = "    A reader borrows a book. The loan is saved! \\gls{router} decides? ``Yes.'' It ends."
        self.assertEqual(
            split_sentences(line).split("\n"),
            [
                "    A reader borrows a book.",
                "    The loan is saved!",
                "    \\gls{router} decides?",
                "    ``Yes.''",
                "    It ends.",
            ],
        )

    def test_abbreviations_initials_and_numbers_do_not_end_a_sentence(self):
        for line in (
            "Tools, e.g. Git and others, are used.",
            "Smith et al. Report this in Fig. A of J. Doe.",
            "Version 2.5.1 is used by Assoc. Prof. Tran.",
        ):
            with self.subTest(line):
                self.assertEqual(split_sentences(line), line)

    def test_places_where_a_break_would_change_or_clutter_the_source_are_left_alone(self):
        for text in (
            "% One. Two.",
            "A name & First. Second. \\\\ \\hline",
            "\\newcommand{\\x}{First. Second.}",
            "Run \\verb|a. B| now. Then stop.",
            "\\begin{lstlisting}\nprint(x). Done\nMore. Text\n\\end{lstlisting}",
            "% tex-fmt: off\nOne. Two.\n% tex-fmt: on",
            "One. Two. % tex-fmt: skip",
        ):
            with self.subTest(text):
                self.assertEqual(split_sentences(text), text)

    def test_only_real_verbatim_text_stops_the_splitting(self):
        self.assertEqual(split_sentences("% see \\begin{verbatim}\nOne. Two."), "% see \\begin{verbatim}\nOne.\nTwo.")
        code = "\\begin{verbatim}\nrate = 5 % One. Two. \\end{verbatim}\n"
        self.assertEqual(split_sentences(code + "Three. Four."), code + "Three.\nFour.")

    def test_a_comment_stays_with_the_last_sentence_and_a_second_run_changes_nothing(self):
        once = split_sentences("One. Two. % About Three. Four.")
        self.assertEqual(once, "One.\nTwo. % About Three. Four.")
        self.assertEqual(split_sentences(once), once)
