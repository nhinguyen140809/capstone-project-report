"""Render the diagrams of the report that the build draws, or check draw.io files.

    python3 scripts/diagrams.py            render the sources that changed since their PDF
    python3 scripts/diagrams.py --force    render every source
    python3 scripts/diagrams.py --check figures/<chapter>/src/<name>.drawio [...]
                                           check these draw.io files and render nothing

figures/<chapter>/src/<name>.<suffix> becomes figures/<chapter>/<name>.pdf. The build rescales a
rendered PDF so that its text prints like draw.io text, and every diagram can be included at the
same scale. The tools come from .tools/ (scripts/setup_tools.py); PlantUML needs Java and the
DBML renderer needs Node.js.

The kinds of diagram are listed in lib/figures/kinds.py. --check prints the size of every page and
what breaks the rules in lib/figures/drawio/rules.py, and exits with status 1 on a problem.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from lib import project
from lib.figures import kinds
from lib.figures.drawio import rules


def check_drawio(files) -> int:
    """Print the result of every page of the draw.io files."""
    failed = False
    for path in files:
        try:
            pages = list(rules.check_file(path))
        except (project.SourceError, OSError, ValueError) as error:
            print(f"{path}: cannot check: {error}")
            failed = True
            continue
        if not pages:
            print(f"{path}: no diagram found")
            failed = True
        for name, summary, problems in pages:
            print(f"{path} [{name}]: {summary}: {'FAIL' if problems else 'ok'}")
            for problem in problems:
                print(f"  - {problem}")
            failed = failed or bool(problems)
    return 1 if failed else 0


def main(arguments=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    action = parser.add_mutually_exclusive_group()
    action.add_argument("--force", action="store_true", help="render every source")
    action.add_argument("--check", nargs="+", type=Path, metavar="FILE", help="check draw.io files, render nothing")
    args = parser.parse_args(arguments)
    if args.check:
        return check_drawio(args.check)
    # Nothing is rendered while a rendered export could overwrite another source's export.
    problems = kinds.export_clashes()
    if not problems:
        wanted = [s for s in kinds.sources() if s.suffix[1:] in kinds.RENDERERS and (args.force or kinds.outdated(s))]
        problems = [problem for source in wanted for problem in kinds.render(source)]
    for problem in problems:
        print(problem, file=sys.stderr)
    return 1 if problems else 0


if __name__ == "__main__":
    project.use_project_python()
    sys.exit(main())
