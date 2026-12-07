"""Notes in the LaTeX sources about content that is still missing. Standard library only.

A note is a block of comment lines, so it never appears in the PDF:

    % @need reminder-schedule
    % kind: reason
    % priority: high
    % need: why reminders are sent once a day
    % why: without it the reader cannot judge the choice
    % ask: Is the schedule a limit of the mail service or a choice of the team?
    %   A line indented by two more spaces continues the field above it.
    % @end

The fields of a note and their allowed values are under "notes" in scripts/config/tools.json.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from pathlib import Path

from lib import project
from lib.report import report_text

START = re.compile(r"^\s*%\s*@need\b\s*(.*?)\s*$")
END = re.compile(r"^\s*%\s*@end\s*$")
COMMENT_LINE = re.compile(r"^\s*% ?(.*)$")
FIELD = re.compile(r"^([a-z]+):\s*(.*)$")
NAME = re.compile(r"[a-z0-9]+(?:-[a-z0-9]+)*")
CONTINUATION = "  "


@dataclass
class Note:
    name: str
    file: str
    line: int
    fields: dict = field(default_factory=dict)

    @property
    def place(self) -> str:
        return report_text.where(self.file, self.line)


def _add_line(note: Note, text: str, last: str):
    """Add a comment line to the note; return the field that a next line may continue, and what
    is wrong with the line.
    """
    if not text.strip():
        return last, None
    if last and text.startswith(CONTINUATION):
        note.fields[last] = f"{note.fields[last]} {text.strip()}".strip()
        return last, None
    found = FIELD.match(text.strip())
    if not found:
        return last, "is not a field of the form 'key: value'"
    key, value = found.group(1), found.group(2).strip()
    if key in note.fields:
        return last, f"repeats the field {key}"
    note.fields[key] = value
    return key, None


def _read_file(path: Path, name: str):
    """The notes of one file, and the problems that keep a block from being read."""
    notes, problems = [], []
    # `abandoned` holds from a line that breaks a note until the @end that belonged to it.
    note, last, abandoned = None, None, False

    def unclosed():
        return f"{note.place} @need {note.name} is not closed with @end"

    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        here = report_text.where(name, number)
        start = START.match(line)
        if start:
            if note:
                problems.append(unclosed())
            note, last, abandoned = Note(start.group(1), name, number), None, False
        elif END.match(line):
            if note:
                notes.append(note)
            elif not abandoned:
                problems.append(f"{here} @end without @need")
            note, abandoned = None, False
        elif note:
            comment = COMMENT_LINE.match(line)
            if comment:
                last, wrong = _add_line(note, comment.group(1), last)
                if wrong:
                    problems.append(f"{here} {wrong}")
            else:
                problems.append(
                    f"{here} is inside @need {note.name} but is not a comment, so it prints; is '% @end' missing?"
                )
                note, abandoned = None, True
    if note:
        problems.append(unclosed())
    return notes, problems


def _invalid(note: Note, schema: dict) -> list:
    problems = []
    if not NAME.fullmatch(note.name):
        problems.append("needs a short name in lower case with hyphens after @need")
    problems += [f"lacks the field {key}" for key in schema["required"] if not note.fields.get(key)]
    known = (*schema["required"], *schema["optional"])
    problems += [f"has the unknown field {key}" for key in note.fields if key not in known]
    for key, allowed in schema["values"].items():
        value = note.fields.get(key)
        if value and value not in allowed:
            problems.append(f"has {key} '{value}'; use one of: {', '.join(allowed)}")
    return [f"{note.place} @need {note.name} {problem}" for problem in problems]


def read(root: Path):
    """Every note of the report, most urgent first, and the problems of the notes."""
    schema = project.tools_config()["notes"]
    notes, problems = [], []
    for path in sorted(root.rglob("*.tex")):
        if not project.is_skipped(path.parent, root):
            found, broken = _read_file(path, path.relative_to(root).as_posix())
            notes += found
            problems += broken
    first_places = {}
    for note in notes:
        problems += _invalid(note, schema)
        if note.name in first_places:
            problems.append(f"{note.place} @need {note.name} has the name of the note at {first_places[note.name]}")
        first_places.setdefault(note.name, note.place)
    order = schema["values"]["priority"]
    notes.sort(key=lambda n: order.index(n.fields["priority"]) if n.fields.get("priority") in order else len(order))
    return notes, problems
