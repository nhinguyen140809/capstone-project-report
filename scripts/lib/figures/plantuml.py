"""PlantUML as a kind of diagram, see lib/figures/kinds.py.

PlantUML names the fonts in its PDF without putting them inside, so they are embedded afterwards.
Needs Java and the PlantUML that scripts/setup_tools.py installs into .tools/, and PyMuPDF.
"""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

from lib import project
from lib.figures import labels, layout

SUFFIX = "puml"
# The shared style that every source includes; changing it outdates every export.
STYLE_INCLUDE = "styles/sequence.puml"
STYLE_FILE = project.ROOT / STYLE_INCLUDE
# What PyMuPDF reports as the file type of a font that is named but not embedded.
NOT_EMBEDDED = "n/a"


def problems(source: Path, root: Path) -> list:
    if STYLE_INCLUDE in source.read_text(encoding="utf-8"):
        return []
    return [f"{source.relative_to(root)}: does not include {STYLE_INCLUDE}"]


def shown_labels(source: Path, root: Path) -> list:
    name = source.relative_to(root)
    found = labels.sequence_labels(source.read_text(encoding="utf-8"))
    return [(f"{name}:{number}", text) for number, text in found]


def draw(source: Path, folder: Path):
    """Draw `source` in `folder`; return the PDF and the factor that gives it the print size."""
    java, jar = shutil.which("java"), project.plantuml_jar()
    if java is None or not jar.exists():
        missing = "Java" if java is None else jar.name
        raise project.RenderError(f"{missing} not found: run python3 scripts/setup_tools.py")
    command = [java, "-Djava.awt.headless=true", "-jar", str(jar), "-tpdf", "-o", str(folder), str(source)]
    result = subprocess.run(command, capture_output=True, text=True)
    outputs = sorted(folder.glob("*.pdf"))
    if result.returncode != 0:
        raise project.RenderError(f"PlantUML failed: {(result.stderr or result.stdout).strip()}")
    if len(outputs) != 1:
        raise project.RenderError(f"expected one diagram per file, PlantUML wrote {len(outputs)}")
    return _with_fonts_embedded(outputs[0]), layout.BP_PER_PX


def _with_fonts_embedded(drawing: Path) -> Path:
    """Copy a PDF with the fonts it only names put inside.

    Only the font objects are replaced: drawing the page again would change the dashed lines.
    """
    import fitz  # PyMuPDF, only needed when something is rendered

    builtin = {name.lower() for name in fitz.Base14_fontnames}
    target = drawing.with_name(f"{drawing.stem}-embedded.pdf")
    with fitz.open(drawing) as document:
        fonts = document[0].get_fonts()
        named = [(xref, family) for xref, kind, _, family, *_ in fonts if kind == NOT_EMBEDDED]
        # PyMuPDF embeds a font only by adding it to a page: add it to a spare one, copy it over
        # the object that names the font, then remove the spare page.
        spare = document.new_page()
        for xref, family in named:
            if family.lower() not in builtin:
                raise project.RenderError(f"cannot embed the font {family}: use the font of {STYLE_INCLUDE}")
            program = fitz.Font(family).buffer
            added = spare.insert_font(fontname=f"F{xref}", fontbuffer=program, set_simple=True)
            document.xref_copy(added, xref)
        document.delete_page(-1)
        document.save(target, garbage=3, deflate=True)
    return target
