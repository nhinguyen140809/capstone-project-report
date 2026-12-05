---
name: uml-diagrams
description: Draws, redraws, edits, reviews and exports the diagrams of this capstone report in UML 2.5.1 notation, in one shared visual style and readable on a printed A4 page, with sequence diagrams in PlantUML, database diagrams in DBML and every other type in draw.io. Applies whenever a task involves a drawn figure - a use case, activity, state machine, sequence, class, component, package, deployment, ER or database schema diagram, converting an existing TikZ diagram, checking whether a diagram follows UML, making diagrams look alike, or enlarging text that is too small in a figure - even when the user only says "draw", "figure", "diagram" or asks why a diagram looks the way it does. Not for screenshots or data charts.
---

# UML diagrams

CLAUDE.md states the rules: tools, file locations, one style, no identifiers in labels, no
generator scripts, never overwrite the user's edits, minimum printed text size. This skill is
the method for meeting them.

| Type | Tool | Source in `figures/<chapter>/src/` | Export to `figures/<chapter>/` |
|---|---|---|---|
| Sequence | PlantUML | `<name>.puml` | `<name>.pdf` |
| Database | DBML | `<name>.dbml` | `<name>.pdf` |
| All others | draw.io | `<name>.drawio` | `<name>.pdf` |

## 1. Choose the type

A diagram answers one question.

| Question | Type |
|---|---|
| Who can achieve what with the system? | Use case |
| In which order do steps happen, with decisions and parallel work? | Activity |
| Which states can one object be in, and what moves it? | State machine |
| Which messages are exchanged over time? | Sequence |
| Which concepts exist and how are they related? | Class |
| Which parts make up the software, through which interfaces? | Component |
| How is the code grouped, and which group depends on which? | Package |
| Where does the software run? | Deployment |
| Which tables does the database have, and how do they refer to each other? | Database |

Before drawing, tell the user the type, the elements and any split, unless the request already
settles them. The committee asks why a diagram has its form, so the choice must have a reason.

## 2. Collect the content

Take elements from the text of the section and the source of the system. Never add an element
to fill a gap in the layout. When an element or relation is unclear or no source shows it, ask,
and put a `@need` note above the figure in the `.tex` file (CLAUDE.md, Missing content). When
redrawing a TikZ diagram, its `.tex` file is the source of content: keep every element and
relation unless the user agrees to drop it, fix notation errors and report them, and keep the
old file until the user approves the new one.

## 3. Protect existing work

Check `git status` and the modification time of the file. The user edits diagrams by hand:
change the smallest part of the source, and stop to ask if the file changed unexpectedly.

## 4. Keep one style

| Property | Value |
|---|---|
| Color | Black lines and text on white; light gray only to group |
| Font | Helvetica |
| Text size | One size, 12 px, for every label; bold only for names of boundaries, classes, packages and nodes |
| Lines | 1 px; dashed only where UML requires it |
| Corners | Rounded for actions and states, square elsewhere |
| Effects | No shadow, gradient or decorative fill |
| Long text | Wraps onto several lines of at most about 30 characters; never widens a shape or runs along a line |

In draw.io the style comes from the cells of the gallery, in PlantUML from the shared file
`styles/sequence.puml`, and for DBML from `scripts/lib/figures/dbml.py`. Change the style there, not
in one diagram.

## 5. Draw

Read first the section for the type in [references/notation.md](references/notation.md) (symbols)
and [references/style.md](references/style.md) (wording of labels and layout).

### Sequence diagrams

```plantuml
@startuml
!include ../../../styles/sequence.puml
actor User
participant ":Web app" as web
participant ":API" as api

User ->> web : click Start
web -> api : start a run
alt accepted
    api -->> web : run identifier
else rejected
    api -->> web : reason
end
@enduml
```

Break long participant names and notes by hand with `%n()`; messages wrap through the shared
style. A sequence diagram that is too wide usually has too many participants: split it.

### Other diagrams

Copy element styles from [assets/uml-elements.drawio](assets/uml-elements.drawio), which has
one page per type; its cell ids are the names used in the notation reference. Write the XML by
hand. A script that generates or rewrites diagram content is not allowed.

```xml
<mxfile>
  <diagram id="name" name="name">
    <mxGraphModel grid="1" gridSize="10">
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <!-- vertices and edges, each with a readable unique id -->
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

### Database diagrams

```dbml
Table readers {
  id uuid [pk]
}

Table loans {
  id uuid [pk]
  reader_id uuid [not null, ref: > readers.id]
}
```

- Take tables, columns and relations from the schema of the system, and check them against its
  source repository. The report holds its own copy: say which version it was taken from, and
  never edit the system's repository from here.
- A whole schema never fits a page. Write one file per question, with a few tables and only the
  columns the text relies on; even the key columns of a group of six tables can be too wide.
  Repeat a shared table with its key column. A reference to a table that is not in the file is
  an error.
- The renderer chooses the layout, from left to right. Change what the file contains, not the
  picture. Notes are not drawn, and colors set in the source are replaced.
- Explain the marks once in the text: bold column is the primary key, italic is the type, `(!)`
  means the column cannot be empty, `1` and `*` count the rows at each end. The optional mark
  `?` of a relation is not drawn; the missing `(!)` on the column shows it.

## 6. Size for print

Every diagram is included at one common scale (`\diagramscale` in
`styles/preamble/macros/diagrams.tex`), so its text prints at about 10 pt in every figure. A diagram is
therefore never shrunk to fit: it has to be small enough itself, at most about 490 px wide and
760 px high in draw.io units. A file whose name ends in `-landscape` is measured against a
landscape page and is included inside a `landscape` environment.

When it does not fit: turn the layout, shorten labels, or split into an overview and detail
diagrams that name the same elements the same way. Split with the means UML provides: call
behavior actions for activities (see the notation reference), `ref` frames for sequences,
subject areas for the other types.

## 7. Export, check and look

draw.io, exported by hand and committed together with the source:

```bash
drawio -x -f pdf --crop -o figures/<chapter>/<name>.pdf figures/<chapter>/src/<name>.drawio
drawio -x -f png -s 2 -o <temporary folder>/<name>.png figures/<chapter>/src/<name>.drawio
```

PlantUML and DBML, rendered by the build (and committed together with the source):

```bash
python3 scripts/diagrams.py
```

`scripts/setup_tools.py` installs PlantUML and the DBML renderer, and `--force` renders every
source again. While drawing, `python3 scripts/diagrams.py --check <file>.drawio` checks one file.
Then check every diagram:

```bash
python3 scripts/check.py diagrams labels
```

It checks the style and labels of draw.io sources, that every source has an export that fits
the page, the shared style include of PlantUML sources, and that the text includes diagrams
with `\diagram`. Name an activity diagram so that it contains `activity`; the start, the end and
the connectors are then checked too. `labels` warns about inexact words in draw.io and
PlantUML labels; it cannot judge the form of a name, so check that against
[references/style.md](references/style.md). After a build, `python3 scripts/check.py fonts`
reports figure text that prints below 9 pt.

Open the picture and look for: clipped or overlapping text, a label on a line or far from its
own, a line crossing a shape, lines that merge, an unclear end of a line, text that did not
wrap, uneven gaps. In PlantUML a long guard can cross an activation bar: shorten it. Fix by
rearranging before nudging, then export again. Without the tool, say that the picture was not
looked at.

Then ask of every element, relation and label: would the reader lose anything without it?

## 8. Include and explain

```latex
\begin{figure}[H]
    \centering
    \diagram{<chapter>/<name>.pdf}
    \caption{UML <type> diagram of <subject>.}
    \label{fig:<chapter prefix>-<name>}
\end{figure}
```

In the text, say why the diagram is there and walk through it briefly.

## 9. Report

List the files, the result of the check, whether the picture was looked at, content that could
not be verified, and each choice the user may have to defend (type, split, a relation that
could also be modeled differently, anything left out).
