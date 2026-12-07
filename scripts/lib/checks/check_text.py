"""Checks of the report text, used by scripts/check.py. Reads only."""

from __future__ import annotations

import re
from pathlib import Path

from lib import project
from lib.report import notes, report_text

# Titles and captions also feed the table of contents and the lists, where \gls is not used.
TITLES = re.compile(r"\\(?:chapter|section|subsection|subsubsection|paragraph|caption)\*?\{(?:[^{}]|\{[^{}]*\})*\}")


def check_terms(root: Path) -> list:
    r"""Terms used before the sentence that defines them with \term.

    The files in `terms.skipped_files` of tools.json are not content of the report (the thanks of the team,
    the declaration, the cover), so a word of ordinary use there does not count as a use of a term.
    """
    skipped = project.tools_config().get("terms", {}).get("skipped_files", [])
    lines = [line for line in report_text.reading_order(root) if line[0] not in skipped]
    return [
        f"{report_text.where(*used)} uses '{term}' before its definition at {report_text.where(*defined)}"
        for term, used, defined in report_text.early_uses(lines, report_text.glossary(root))
    ]


def check_identifiers(root: Path) -> list:
    r"""Identifiers typed by hand instead of cited with \ref."""
    pattern = report_text.identifier_pattern(root)
    if pattern is None:
        return []
    return [
        f"{report_text.where(name, number)} types {found} by hand; use \\defid and \\ref"
        for name, number, text in report_text.reading_order(root)
        for found in pattern.findall(report_text.visible_text(text))
    ]


def check_abbreviations(root: Path) -> list:
    r"""Glossary abbreviations typed by hand instead of written with \gls."""
    typed = [
        (re.compile(rf"(?<![A-Za-z\-]){re.escape(short)}s?(?![A-Za-z\-])"), short, key)
        for key, (short, long) in report_text.glossary(root).items()
        if long
    ]
    problems = []
    for name, number, text in report_text.reading_order(root):
        shown = report_text.visible_text(TITLES.sub(" ", text))
        problems += [
            f"{report_text.where(name, number)} types {short} by hand; use \\gls{{{key}}} or \\glspl{{{key}}}"
            for pattern, short, key in typed
            if pattern.search(shown)
        ]
    return problems


def check_undeclared(root: Path) -> list:
    """Abbreviations that glossary.tex does not declare, each at its first use."""
    config = project.tools_config()["undeclared_abbreviations"]
    declared = sorted((name for name, _ in report_text.glossary(root).values()), key=len, reverse=True)
    # Declared names and numbered identifiers are the subject of other checks.
    known = [re.compile(rf"(?<![A-Za-z]){re.escape(name)}s?(?![A-Za-z])") for name in declared]
    known += filter(None, [report_text.identifier_pattern(root)])
    first = {}
    for name, number, text in report_text.outside_symbol_blocks(report_text.reading_order(root)):
        if name in config["skipped_files"]:
            continue
        words = report_text.NOT_WORDS.sub(" ", report_text.visible_text(text))
        for pattern in known:
            words = pattern.sub(" ", words)
        for word in report_text.abbreviations_in(words):
            if word not in config["allowed"]:
                first.setdefault(word, report_text.where(name, number))
    return [f"{place} uses {word}, which glossary.tex does not declare" for word, place in first.items()]


def check_requirements(root: Path) -> list:
    """Vague words and open lists in requirement rows."""
    wording = project.tools_config()["requirement_wording"]
    advice = {
        "vague": "is vague; state a measure or a pass/fail condition",
        "open_list": "leaves the list open; name every item",
    }
    patterns = [
        (report_text.word_pattern(expression), message)
        for kind, message in advice.items()
        for expression in wording[kind]
    ]
    entries = report_text.glossary(root)
    lines = report_text.reading_order(root)
    return [
        f"{report_text.where(name, number)} {identifier}: '{match.group(0)}' {message}"
        for identifier, name, number, text in report_text.requirement_rows(root, lines)
        for pattern, message in patterns
        for match in pattern.finditer(report_text.visible_text(text, entries))
    ]


def check_notes(root: Path) -> list:
    """Notes about missing content that are written wrongly."""
    return notes.read(root)[1]


def check_open(root: Path) -> list:
    """Notes that wait for an answer or for their content."""
    found = []
    for note in notes.read(root)[0]:
        fields = note.fields
        answer = fields.get("answer")
        state = f"answered, ready to write: {answer}" if answer else fields.get("ask", "")
        tags = ", ".join(fields[key] for key in ("kind", "priority") if fields.get(key))
        found.append(f"{note.place} {note.name} [{tags}] {state}")
    return found


def check_floats(root: Path) -> list:
    """Figures and tables that the text never refers to."""
    text = "\n".join(line for _, _, line in report_text.reading_order(root))
    float_labels = set(re.findall(r"\\label\{((?:fig|tab):[^}#]+)\}", text))
    referred = {
        key.strip()
        for group in re.findall(r"\\(?:ref|pageref|autoref|[cC]ref)\*?\{([^}]+)\}", text)
        for key in group.split(",")
    }
    return [f"{label} is never referred to in the text" for label in sorted(float_labels - referred)]


def check_bibliography(root: Path) -> list:
    """Entries of refs.bib that are never cited."""
    entries = re.findall(
        r"^\s*@(?!comment|string|preamble)\w+\s*\{\s*([^,\s]+)\s*,",
        (root / "refs.bib").read_text(encoding="utf-8"),
        re.M | re.I,
    )
    text = "\n".join(line for _, _, line in report_text.reading_order(root))
    cited = {
        key.strip()
        for group in re.findall(r"\\\w*cite\w*\*?(?:\[[^\]]*\])*\{([^}]+)\}", text)
        for key in group.split(",")
    }
    if "*" in cited:
        return []
    return [f"refs.bib entry {key} is never cited" for key in entries if key not in cited]
