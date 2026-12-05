"""Put each sentence of a LaTeX source on its own line. Standard library only.

A line break counts as a space in LaTeX, so breaking at the space after a sentence leaves the
output as it was. Where that does not hold, or where a break would hurt reading, a line is left
alone: comments, verbatim text, definitions, table rows and lines that tex-fmt is told to skip.
"""

from __future__ import annotations

import re

from lib.report import report_text

# The punctuation that ends a sentence, with closing marks, then the start of the next one: a
# capital letter or a command, possibly after an opening quote or parenthesis.
SENTENCE_BREAK = re.compile(r"""([.?!](?:''|[)}"'])*)[ \t]+(?=(?:``|\()?(?:[A-Z]|\\[A-Za-z]))""")
# A period after one of these, or after a single capital letter, does not end a sentence.
ABBREVIATION = re.compile(
    r"(?:\b(?:e\.g|i\.e|cf|vs|al|resp|approx|Fig|Figs|Tab|Sec|Eq|No|Dr|Prof|Assoc|Mr|Mrs|Ms|St|ThS|TS|PGS)"
    r"|(?<![A-Za-z\\])[A-Z])\.$"
)
VERBATIM = r"(?:verbatim|Verbatim|lstlisting|minted|alltt|comment|filecontents)\*?"
VERBATIM_BEGIN = re.compile(rf"\\begin\{{{VERBATIM}\}}")
VERBATIM_END = re.compile(rf"\\end\{{{VERBATIM}\}}")
KEPT_LINE = re.compile(
    r"^\s*\\(?:(?:re)?new(?:command|environment)|def|newacronym|newglossaryentry)\b"  # definitions
    r"|\\(?:verb|lstinline|mintinline)\b"  # inline verbatim text
    r"|\\\\|(?<!\\)&"  # table rows and forced line breaks
)
SKIP_MARK = "% tex-fmt: skip"
OFF_MARK = "% tex-fmt: off"
ON_MARK = "% tex-fmt: on"


def _split_line(line: str) -> list:
    """The sentences of one line, each with the indentation of the line."""
    comment = report_text.COMMENT.search(line)
    code = line[: comment.start()] if comment else line
    indent = line[: len(line) - len(line.lstrip())]
    pieces, start = [], 0
    for found in SENTENCE_BREAK.finditer(code):
        if ABBREVIATION.search(code[: found.start(1) + 1]):
            continue
        pieces.append(line[start : found.end(1)])
        start = found.end()
    pieces.append(line[start:])
    return [pieces[0], *(indent + piece for piece in pieces[1:])]


def split_sentences(text: str) -> str:
    lines, verbatim, off = [], False, False
    for line in text.split("\n"):
        if verbatim or VERBATIM_BEGIN.search(report_text.COMMENT.sub("", line)):
            # "%" is an ordinary character in verbatim text, so its end is sought in the whole line.
            verbatim = not VERBATIM_END.search(line)
            lines.append(line)
            continue
        off = off or OFF_MARK in line
        if off or SKIP_MARK in line or KEPT_LINE.search(line):
            lines.append(line)
        else:
            lines += _split_line(line)
        if ON_MARK in line:
            off = False
    return "\n".join(lines)
