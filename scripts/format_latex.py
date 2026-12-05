"""Format the LaTeX and BibTeX files: one sentence per line, then tex-fmt for the indentation.

    python3 scripts/format_latex.py                      the files changed since the last commit
    python3 scripts/format_latex.py chapters/x.tex ...   these files
    python3 scripts/format_latex.py --all                every file
    python3 scripts/format_latex.py --check [...]        change nothing, list the files that would change
    python3 scripts/format_latex.py --stdin              standard input to standard output, for editors

styles/ is never formatted, and neither is a line that ends with "% tex-fmt: skip". Settings are
in tex-fmt.toml; scripts/setup_tools.py installs tex-fmt. Standard library only.
"""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path

from lib import project
from lib.report import latex_format


def main(arguments=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("files", nargs="*", type=Path, help="files to format")
    parser.add_argument("--all", action="store_true", help="every file")
    parser.add_argument("--check", action="store_true", help="change nothing, list the files that would change")
    parser.add_argument("--stdin", action="store_true", help="format standard input, for editors")
    args = parser.parse_args(arguments)
    if not project.tex_fmt().exists():
        print(latex_format.MISSING, file=sys.stderr)
        return 1
    if args.stdin:
        return latex_format.format_input(Path.cwd())
    if args.files:
        files = latex_format.formattable((path.resolve() for path in args.files), project.ROOT)
    else:
        files = latex_format.all_files(project.ROOT) if args.all else latex_format.changed_files(project.ROOT)
    if args.check:
        found = latex_format.unformatted(files)
        for path in found:
            print(os.path.relpath(path))
        return 1 if found else 0
    if not files:
        print("nothing to format")
        return 0
    return latex_format.format_files(files)


if __name__ == "__main__":
    sys.exit(main())
