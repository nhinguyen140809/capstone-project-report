"""Check the report against its writing and diagram rules. Reads only.

    python3 scripts/check.py                          run every check
    python3 scripts/check.py terms identifiers        run some of them
    python3 scripts/check.py --uses "intent router"   show where a term appears, in reading order
    python3 scripts/check.py --notes                  show the notes about missing content in full

--help describes every check. A check is a function that takes the root of the repository and
returns its problems as messages; the first line of its docstring is its description. List a new
one in CHECKS.

Exit status 1 when a check finds a problem, except the checks that scripts/config/tools.json lists as
warning only.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from lib import project
from lib.checks import check_figures, check_text, check_tools
from lib.report import notes, report_text

SHOWN_PER_CHECK = 25

CHECKS = {
    "terms": check_text.check_terms,
    "identifiers": check_text.check_identifiers,
    "abbreviations": check_text.check_abbreviations,
    "undeclared": check_text.check_undeclared,
    "requirements": check_text.check_requirements,
    "notes": check_text.check_notes,
    "open": check_text.check_open,
    "floats": check_text.check_floats,
    "bibliography": check_text.check_bibliography,
    "diagrams": check_figures.check_diagrams,
    "labels": check_figures.check_labels,
    "fonts": check_figures.check_fonts,
    "spelling": check_tools.check_spelling,
    "format": check_tools.check_format,
    "latex": check_tools.check_latex,
}


def show_uses(root: Path, term: str) -> int:
    lines = report_text.reading_order(root)
    found = report_text.uses_of(lines, term, report_text.glossary(root))
    print(f"{term}: {len(found)} lines")
    for name, number, text in found[:SHOWN_PER_CHECK]:
        position = report_text.term_pattern(term).search(text).start()
        around = text[max(0, position - 60) : position + 80].strip()
        print(f"  {report_text.where(name, number)}  ...{around}...")
    return 0


def show_notes(root: Path) -> int:
    found, problems = notes.read(root)
    print(f"{len(found)} notes about missing content")
    for note in found:
        print(f"\n{note.name}  {note.place}")
        for key, value in note.fields.items():
            print(f"  {key}: {value}")
    for problem in problems:
        print(f"\nbroken: {problem}")
    return 0


def descriptions() -> str:
    width = max(map(len, CHECKS)) + 2
    return "\n".join(f"  {name:{width}}{check.__doc__.splitlines()[0]}" for name, check in CHECKS.items())


def main(arguments=None) -> int:
    parser = argparse.ArgumentParser(
        description=__doc__.splitlines()[0],
        epilog=f"checks:\n{descriptions()}",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("checks", nargs="*", help="the checks to run; all of them when none is named")
    parser.add_argument("--uses", metavar="TERM", help="show where a term appears")
    parser.add_argument("--notes", action="store_true", help="show the notes about missing content")
    parser.add_argument("--root", type=Path, default=project.ROOT, help="repository root")
    args = parser.parse_args(arguments)
    root = args.root.resolve()
    if args.uses:
        return show_uses(root, args.uses)
    if args.notes:
        return show_notes(root)
    unknown = [name for name in args.checks if name not in CHECKS]
    if unknown:
        parser.error(f"unknown check: {', '.join(unknown)}")
    warning_only = set(project.tools_config()["warning_only_checks"])
    failed = False
    for name in args.checks or CHECKS:
        problems = CHECKS[name](root)
        level = "ok" if not problems else "warning" if name in warning_only else "FAIL"
        print(f"{name}: {level}" + (f" ({len(problems)})" if problems else ""))
        for problem in problems[:SHOWN_PER_CHECK]:
            print(f"  - {problem}")
        if len(problems) > SHOWN_PER_CHECK:
            print(f"  - ... and {len(problems) - SHOWN_PER_CHECK} more")
        failed = failed or level == "FAIL"
    return 1 if failed else 0


if __name__ == "__main__":
    project.use_project_python()
    sys.exit(main())
