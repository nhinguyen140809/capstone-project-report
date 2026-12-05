"""Read the LaTeX sources of the report in the order a reader meets them. Standard library only."""

from __future__ import annotations

import re
from pathlib import Path

MAIN_FILE = "main.tex"
# Files that set up the document and hold no text the reader reads.
SKIPPED_PREFIXES = ("styles/", "metadata")
IDENTIFIERS = "styles/preamble/macros/identifiers.tex"
GLOSSARY = "glossary.tex"
INCLUDE = re.compile(r"\\(?:input|include)\{([^}#\\]+)\}")
COMMENT = re.compile(r"(?<!\\)%.*")
# Commands whose argument names a label, a source or a file instead of showing words.
HIDDEN = re.compile(
    r"\\(?:label|ref|eqref|pageref|autoref|cite\w*|input|include|includegraphics|diagram|url)"
    r"\*?(?:\[[^\]]*\])*\{[^}]*\}|\\defid\{[^}]*\}\{[^}]*\}"
)
TERM = re.compile(r"\\term\{((?:[^{}]|\{[^{}]*\})+)\}")
ENTRY = re.compile(r"\\newglossaryentry\{([^{}]+)\}\s*\{\s*name\s*=\s*\{([^{}]*)\}")
ACRONYM = re.compile(r"\\newacronym(?:\[(?:[^\[\]{}]|\{[^{}]*\})*\])?\{([^{}]+)\}\s*\{([^{}]*)\}\s*\{([^{}]*)\}")
GLOSSARY_USE = re.compile(r"\\(?:[Gg]ls(?:pl)?|[Aa]cr(short|long|full)(?:pl)?)\*?(?:\[[^\]]*\])?\{([^{}]+)\}")
NEW_IDENTIFIER = re.compile(r"^\s*\\newidentifier\{(\w+)\}\{([^}]*)\}", re.M)
# The identifier counters whose table rows state a requirement.
REQUIREMENT_COUNTERS = ("fr", "nfr")
ROW_END = "\\\\"
# Where a block of code or a displayed formula starts and ends: environments, and \[ ... \].
SYMBOL_BLOCK = re.compile(
    r"\\(begin|end)\{(?:lstlisting|verbatim|equation|align|gather|multline|displaymath)\*?\}"
    r"|(?<!\\)\\([\[\]])"
)
# What a line holds besides words: inline formulas, monospace text, link targets and command names.
NOT_WORDS = re.compile(
    r"(?<!\\)\$[^$]*(?<!\\)\$|\\\(.*?\\\)"
    r"|\\(?:texttt|lstinline|nolinkurl|href)\{(?:[^{}]|\{[^{}]*\})*\}"
    r"|\\(?:lstinline|verb\*?)(?:\[[^\]]*\])?([^A-Za-z{\[ ]).*?\1"
    r"|\\(?:begin|end)\{[^{}]*\}|\\[A-Za-z@]+\*?"
)
# A word with a capital first letter; it is an abbreviation when it has a second capital and no
# two lower-case letters in a row, such as the plural of one or a mixed form like IoT.
CAPITALIZED = re.compile(r"(?<![A-Za-z0-9])[A-Z][A-Za-z0-9]*(?![A-Za-z0-9])")


def uncommented(path: Path) -> str:
    return "\n".join(COMMENT.sub("", line) for line in path.read_text(encoding="utf-8").splitlines())


def where(name: str, number: int) -> str:
    return f"{name}:{number}"


def word_pattern(expression: str):
    """A listed word or phrase, not as part of a longer word."""
    return re.compile(rf"(?<![A-Za-z])(?:{expression})(?![A-Za-z])", re.IGNORECASE)


def reading_order(root: Path) -> list:
    """(file, line number, text without comments) for the whole document, as typeset."""
    seen = set()

    def walk(relative: str):
        name = relative if relative.endswith(".tex") else relative + ".tex"
        path = root / name
        if name in seen or not path.is_file():
            return
        seen.add(name)
        for number, raw in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            line = COMMENT.sub("", raw)
            start = 0
            for match in INCLUDE.finditer(line):
                yield name, number, line[start : match.start()]
                start = match.end()
                target = match.group(1).strip()
                if not target.startswith(SKIPPED_PREFIXES):
                    yield from walk(target)
            yield name, number, line[start:]

    return list(walk(MAIN_FILE))


def glossary(root: Path) -> dict:
    """{key: (name, long form)} of glossary.tex; the long form is None for a plain term."""
    path = root / GLOSSARY
    if not path.is_file():
        return {}
    text = uncommented(path)
    entries = {key: (name, None) for key, name in ENTRY.findall(text)}
    entries.update({key: (short, " ".join(long.split())) for key, short, long in ACRONYM.findall(text)})
    return entries


def visible_text(line: str, entries: dict = None) -> str:
    """The words a line shows; \\gls{key} is replaced by the name of the entry in `entries`."""

    def shown(match):
        name, long = (entries or {}).get(match.group(2), (" ", None))
        return long if match.group(1) == "long" and long else name

    return HIDDEN.sub(" ", GLOSSARY_USE.sub(shown, line)).replace("~", " ")


def outside_symbol_blocks(lines: list):
    """The lines without the code blocks and displayed formulas."""
    inside = False
    for name, number, text in lines:
        kept, position = [], 0
        for edge in SYMBOL_BLOCK.finditer(text):
            if not inside:
                kept.append(text[position : edge.start()])
            inside = edge.group(1) == "begin" or edge.group(2) == "["
            position = edge.end()
        if not inside:
            kept.append(text[position:])
        yield name, number, " ".join(kept)


def abbreviations_in(text: str) -> list:
    """The words of a text that look like abbreviations, in the singular."""
    return [
        re.sub(r"(?<=[A-Z])s$", "", word)
        for word in CAPITALIZED.findall(text)
        if len(re.findall("[A-Z]", word)) > 1 and not re.search("[a-z]{2}", word)
    ]


def term_pattern(term: str):
    """Match a term in any case, in singular or plural."""
    words = r"\s+".join(re.escape(word) for word in term.split())
    return re.compile(rf"(?<![A-Za-z]){words}(?:e?s)?(?![A-Za-z])", re.IGNORECASE)


def uses_of(lines: list, term: str, entries: dict = None) -> list:
    """(file, line number, text) of every line that shows the term."""
    pattern = term_pattern(term)
    shown = ((name, number, visible_text(text, entries)) for name, number, text in lines)
    return [(name, number, text) for name, number, text in shown if pattern.search(text)]


def early_uses(lines: list, entries: dict = None) -> list:
    """Terms used on a line before the line that first defines them with \\term{...}."""
    defined = {}
    for index, (name, number, text) in enumerate(lines):
        for match in TERM.finditer(text):
            term = " ".join(visible_text(match.group(1), entries).split())
            defined.setdefault(term.lower(), (index, term, name, number))
    found = []
    for index, term, name, number in sorted(defined.values()):
        pattern = term_pattern(term)
        for used_name, used_number, text in lines[:index]:
            same_place = (used_name, used_number) == (name, number)
            if not same_place and pattern.search(visible_text(text, entries)):
                found.append((term, (used_name, used_number), (name, number)))
                break
    return found


def identifier_prefixes(root: Path) -> dict:
    """{counter: prefix} of the identifiers declared with \\newidentifier."""
    return dict(NEW_IDENTIFIER.findall((root / IDENTIFIERS).read_text(encoding="utf-8")))


def requirement_rows(root: Path, lines: list) -> list:
    """(identifier, file, line number, text) of every table row that states a requirement.

    Such a row starts with \\defid{fr}{...} or \\defid{nfr}{...}, or with a number typed by hand.
    Later rows that start with the same number, as in a traceability table, are not statements.
    """
    prefixes = identifier_prefixes(root)
    typed = "|".join(re.escape(prefixes[c]) for c in REQUIREMENT_COUNTERS if c in prefixes)
    defined = rf"\\defid\{{(?:{'|'.join(REQUIREMENT_COUNTERS)})\}}\{{[^{{}}]*\}}"
    start = re.compile(rf"^\s*({defined}|(?:{typed or '(?!)'})\d+)\s*&")
    rows, seen, row = [], set(), None
    for name, number, text in lines:
        if row is None:
            match = start.match(text)
            if not match or match.group(1) in seen:
                continue
            seen.add(match.group(1))
            row = [match.group(1), name, number, ""]
            text = text[match.end() :]
        text, end, _ = text.partition(ROW_END)
        row[3] = f"{row[3]} {text.strip()}".strip()
        if end:
            rows.append(tuple(row))
            row = None
    return rows


def identifier_pattern(root: Path):
    """Match the numbered identifiers declared with \\newidentifier, e.g. a prefix and digits."""
    prefixes = list(identifier_prefixes(root).values())
    if not prefixes:
        return None
    joined = "|".join(re.escape(prefix) for prefix in sorted(prefixes, key=len, reverse=True))
    return re.compile(rf"(?<![A-Za-z])(?:{joined})\d+(?![A-Za-z0-9])")
