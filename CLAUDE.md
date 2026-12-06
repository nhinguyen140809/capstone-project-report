# Writing the capstone report

Instructions for agents that write or review this report. The report is a LaTeX document
written in **English** for a Software Engineering capstone project at HCMUT. It is submitted
in phases (specialized project, then capstone thesis), and the thesis presents both phases.

Repository layout, build and figure folders are described in [README.md](README.md); commit
types and scopes in [CONTRIBUTING.md](CONTRIBUTING.md).

This file holds the rules. The methods are in skills under `.claude/skills/`:
`textbook-writing` for any work on report text, `requirements-writing` for requirements, use
case specifications and traceability, `design-writing` for the system design and its decisions,
`citing-sources` for sources and the comparison of related work, and `uml-diagrams` for any
diagram. Load every skill that matches before starting such work.

## Rule priority

1. What the user asks in the conversation.
2. This file. Most of its rules come from the supervisor's feedback.
3. README.md and CONTRIBUTING.md.

Two folders that git ignores may hold local reading material: `references/` the reports of
earlier semesters, and `papers/` the papers of the literature review with its workbook. Use
the reports only to judge structure, level of detail and presentation habits. Where they
differ from this file, this file wins: some of their diagrams are unreadable. Never copy
their text or figures, and never commit the contents of either folder or the meeting notes.

## Reader

Write for a reader who has never seen the source code, has only basic computing knowledge, and
is not a specialist in any field of computer science, including AI and requirements
engineering. Such a reader must be able to read the report from the first page to the last
without looking anything up.

UML is the one exception: assume that the reader knows it. Next to a diagram, say what the diagram
shows and what to notice, not what its symbols mean. Labels and guards inside a diagram must still be
clear on their own.

## How to explain

Headings say what each part is about, a definition comes before its details, and steps follow
in order. The test of every passage is that the reader understands it without looking anything
up. Chapters may differ in layout to fit their content, so the orders below are defaults.

- Explain a **concept** in this order: its definition in plain words, its parts or
  characteristics, how it works step by step, an example, and how this project uses it.
- Explain a **design or approach** in this order: the problem, the idea, the parts, how they
  work together, an example, its limits. Skip a step only when it has nothing to say.
- Make the structure visible: numbered subsections with headings that name their content,
  short paragraphs, a table to compare, and the link to what comes next.
- **Define before use.** Explain a term in plain words where it first appears, before any
  sentence depends on it. A section must be understandable without reading a later one; a
  forward reference may add detail but must not carry the explanation. This also applies to the
  abstract and the introduction. Where a passage depends on a term defined far earlier, remind
  the reader of its meaning in a few words.
- **One name per concept.** Do not vary the name of a thing for style.
- **User and end user.** A "user" is a person who works with the system of this project. A person who
  will use the product whose requirements are being written is an "end user".
- Start a sentence from what the reader already knows and end it with what is new.
- One idea per paragraph, announced by its first sentence.
- Follow an abstract statement with a concrete example. Reuse one running example across the
  chapters where possible.
- Mark the sentence that defines a term with `\term{...}`; nothing earlier in the report may
  use the term.
- Describe behavior, not code. Leave out class, function, field and endpoint names unless the
  section is about them.
- Plain does not mean vague: keep numbers, conditions, limits and uncertainty.
- Where a reader would ask why, as for a choice, a limit or a condition, explain it as part of
  the account ("... because ...", "..., so ..."). Do not announce or count the reasons ("for
  three reasons", "the reasons are as follows").
- Use prose for reasoning and lists for parallel items.

## English style

- Formal, direct written English. American spelling.
- Headings in Title Case; captions in sentence case.
- Refer to the work as "this project" and "the system"; use "we" only for the team's own
  decisions and in the acknowledgement.
- Only characters on a normal keyboard. No `---` in prose; `--` only for ranges.
- No filler or inflated wording: no announcement before a point, no "not only X but also Y"
  built for effect, no words such as crucial, pivotal, delve, showcase, underscore, landscape
  or seamless, no closing line that only repeats the paragraph, no group of three made to
  sound complete.

## Truth and sources

- **Design is not implementation.** The requirements and design chapters present the complete,
  consistent target design, including what the next phase will build, without status marks. The
  lead-in of the requirements chapter says once that the implementation chapter states which
  requirements the prototype meets. The implementation chapter, the demonstration and the results
  describe only what exists. Planned work is written as planned, never as done.
- Report only results that were measured. Facts about the system come from its source
  repository and real runs; when they cannot be checked, ask the user.
- **No fabricated citations.** Add an entry to `refs.bib` only after checking its title,
  authors, year and venue on the publisher, DOI or arXiv page. If it cannot be checked, say so
  and do not add it. Cite only for what the source actually says.
- **Peer-reviewed sources first.** arXiv has no peer review, so cite the journal or conference
  version of a paper (look at the publisher, DBLP or ACL Anthology), or another reviewed source
  for the same statement. Cite arXiv only when neither exists, and tell the user.
- Never copy sentences from a source, another thesis or the team's paper. AI may help draft,
  including the background chapter, but the text must be in the project's own words and cited.

## Missing content

Never fill a gap with a guess. Where the report needs content, a reason, a fact, a source or a
decision that nothing on record gives, put a note above that place. The system repository may be
incomplete or out of date, so a missing record is a question for the user, not proof that there
is no answer. A note is a block of comments, so it never prints:

```latex
% @need reminder-schedule
% kind: reason
% priority: high
% need: why reminders are sent once a day
% why: without it the reader cannot judge the choice
% ask: Is the daily schedule a limit of the mail service or a choice of the team?
% cover: the limit or goal behind the schedule, and what a shorter one would cost
% suggest: a due date has no time of day, so a daily run is enough (not confirmed)
% draft: Reminders are sent once a day, because a due date has no time of day.
% checked: the architecture documents and the scheduler code give no reason
% owner: team
% @end
```

| Field | Content |
|---|---|
| after `@need` | A short unique name in lower case with hyphens, used to answer the note |
| `kind` | `content`, `reason`, `fact`, `source` or `decision` |
| `priority` | `high` (the report cannot be submitted without it), `medium` or `low` |
| `need` | What is missing |
| `why` | Why the report needs it |
| `ask` | The question that has to be answered |
| `cover` (optional) | What the missing text has to say |
| `suggest` (optional) | A possible answer, never presented as confirmed |
| `draft` (optional) | Proposed English wording, ready once an answer confirms it |
| `checked` (optional) | Where you already looked |
| `owner` (optional) | `team` or `supervisor` |
| `answer` (optional) | Filled in by the user; then write the text from it and delete the note |

A line indented by two more spaces continues a field. A guessed reason stays out of the text and
goes into `suggest` or `draft`. A value that you propose and do write into the text, such as a
threshold, gets a note of kind `decision`, and the text does not present it as agreed or
measured. `python3 scripts/check.py notes open` reports broken notes and lists the waiting ones;
`python3 scripts/check.py --notes` shows every field. List new notes in your report to the user.

## Content the report must have

The chapter order is the one in `main.tex`. The report shows that the problem is understood and
that a solution is designed (at least a software design), then the prototype, finished features,
results and experiments that exist. Software engineering analysis and design carry the most
weight.

| Part | Required content |
|---|---|
| Front matter | Cover, signature page, declaration, acknowledgement, abstract, contents, list of figures, list of tables, glossary |
| Introduction | Context and practical value, with limits that keep the topic realistic; motivation; goals; scope; contributions (cite the team's paper if there is one); related work, including similar applications and a table comparing strengths and weaknesses |
| Background | Concepts the reader needs and the technology stack (frontend and backend). Title it with "Background", without "foundation" |
| Requirements analysis | Stakeholders and needs, functional and non-functional requirements in tables, use cases |
| System design | Architecture and design diagrams, database, interfaces |
| Next-phase plan | A main chapter: implementation plan and evaluation plan, split into parts and detailed |
| Appendices | Implementation log (taken from Jira) and work distribution, with the workload of each member; an overview per work area before the detail per sprint. For the team's own paper, only its title and abstract |

Requirements:

- Every non-functional requirement has a number as threshold or a pass/fail check.
- Requirements name no product, library or design pattern; a generic role defined in the
  glossary, such as a model provider, is allowed.
- A list inside a requirement is the complete list; no "for example" or "at least".
- An optional extension is a separate item with its own complete list; drop it when the list
  cannot be completed.
- A requirement that says "configurable" or "extensible" does not add "without changing code".

## Chapter format

- Every chapter opens with a short italic paragraph that says what the chapter covers.
- Every chapter closes with a `Summary` section.

Keep both even though general writing advice treats them as repetition.

## Figures, tables, equations, code

- Table captions go above, figure captions below. Write `\caption{...}` only; number by
  chapter. A table outside the chapters is numbered `0.x`.
- The label (`Figure 4.1:`) is bold. Set that once in `styles/preamble/setup/floats.tex` with
  `\captionsetup`, never with `\textbf` in a caption.
- Refer to every figure and table in the text and say why it is there and what to notice.
- A table speaks for itself: do not explain it row by row.
- A diagram may be walked through, briefly: the main path, the decisions that matter and their
  reasons, not every element.
- Refer to figures, tables, sections and formulas with `\ref` or `\eqref`; never type their
  numbers. The same holds for requirements, use cases and research questions: create them with
  `\defid{<fr|nfr|uc|rq|evq>}{<key>}` and cite them with `\ref{<type>:<key>}`. A new kind of
  identifier is declared with `\newidentifier` in `styles/preamble/macros/identifiers.tex`.
- On the printed A4 page, after scaling, text inside a figure is **at least 9 pt**, and any
  other small text, such as a table or listing, is at least 8 pt. `\diagram` applies one scale
  to every figure, which prints its text at about 9 pt. If a figure does not fit, split it or
  use a landscape page. This includes ER and class diagrams. Report figures may differ from
  presentation slides.
- Number every displayed formula, explain every symbol next to it, and refer back with
  `\eqref` instead of repeating a formula.
- Code, commands and file names use a monospace font (`\texttt`, listings); prose does not.
- Declare every abbreviation and key term in `glossary.tex` with a short meaning, and write it
  as `\gls{key}` or `\glspl{key}`: the first use prints the long form, and the glossary lists
  the entries the text uses, in alphabetical order, marked "(continued)" on further pages.
  Mark the sentence that defines a glossary term with `\term{\gls{key}}`.
  `python3 scripts/check.py undeclared` lists the abbreviations that have no entry. A word it
  reports that needs none, such as a product name in capitals, goes into
  `undeclared_abbreviations` in `scripts/config/tools.json`.
- `\gls` is the default. `\acrshort{key}` prints only the short form and does not count as the
  first use, so a later `\gls` still prints the long form. Use it only where that long form
  would be lost or in the way:
  - the first use falls in a `tabularx` table, which loses the long form;
  - a table header cell;
  - the long form already stands right beside it;
  - a formula, or a part of a longer name.
- `\acrfull{key}` writes the long form again, for example in the first chapter when the
  abstract has used it. Headings and captions take the plain word without a command, because
  they also appear in the contents and the lists. An entry that is only a name
  (`\newglossaryentry`) is always written with `\gls`. The plural commands are `\glspl`,
  `\acrshortpl` and `\acrfullpl`.
- Keep capitalization consistent across headings, captions, tables and diagrams.

## Diagrams

Write sequence diagrams in **PlantUML** and database diagrams in **DBML**, and draw every other
diagram with **draw.io**. Keep the source in `figures/<chapter>/src/` (`<name>.puml`, `.dbml` or
`.drawio`) and export a cropped PDF to `figures/<chapter>/<name>.pdf`; commit both. Include it
with `\diagram{...}`, which applies one scale to every diagram; never set a width. Do not convert
or redraw an existing diagram made with another tool unless asked.

- Follow UML 2.5.1. The committee asks why each diagram looks as it does, so be ready to
  justify the diagram type and every symbol, and tell the user about any choice they may have
  to defend.
- All diagrams share one style: black and white or print-safe gray, Helvetica, one text size,
  one line width, no shadows or gradients. Long labels wrap onto several lines.
- Labels are in English, formal and exact, with the same names as the text. No source code
  identifiers, and no requirement or use case identifiers such as `UC-01`: name the thing
  instead. A database diagram shows table and column names as the database has them.
- An activity diagram has exactly one start node and one end node.
- Never create or rewrite diagram content with a script; write or edit the source by hand with
  the smallest change. Tools that only check, render or export are fine. Check whether the user
  edited a diagram before touching it, and never overwrite their edits.
- After exporting, look at the picture.

## Cover page and acknowledgement

- Names, titles, dates and the system name are set only in `metadata.tex`.
- Colons on the cover are aligned and the label is written `SUPERVISOR (s)`.
- Academic rank goes before a name and degree after it, in the same format for every lecturer.
  Ask when a title is unknown.
- The acknowledgement is the team's own text (AI may polish it), detailed, and thanks everyone
  who helped, including lecturers, friends and family.

## Tools

Run these from the repository root. README.md describes them in detail, in Vietnamese.

| Task | Command |
|---|---|
| Install the tools, once per machine and after a list in `scripts/config/` changes | `python3 scripts/setup_tools.py` (`--no-tex` skips the TeX packages) |
| Build `main.pdf` | `python3 scripts/build.py` (`clean` removes the output; `watch` never ends, so leave it to the user) |
| Run every check, or some | `python3 scripts/check.py`, `python3 scripts/check.py terms diagrams` (`--help` describes each one) |
| See where a term appears, in reading order | `python3 scripts/check.py --uses "<term>"` |
| List broken and waiting notes, or show them in full | `python3 scripts/check.py notes open`, `python3 scripts/check.py --notes` |
| Format `.tex` and `.bib` files | `python3 scripts/format_latex.py <files>` (`--check` changes nothing; `--all` rewrites many files and conflicts with other branches, so only when asked) |
| Render PlantUML and DBML diagrams | `python3 scripts/diagrams.py` (`--force` renders all of them) |
| Check one draw.io file | `python3 scripts/diagrams.py --check <file>.drawio` |
| After changing a script | `.venv/bin/python -m ruff format scripts`, `.venv/bin/python -m ruff check scripts`, `.venv/bin/python -m unittest discover -s scripts/tests -t scripts` |

A line that the formatter must leave alone ends with `% tex-fmt: skip`; a block goes between
`% tex-fmt: off` and `% tex-fmt: on`. Do not write `\begin{verbatim}` inside a comment: tex-fmt
then stops indenting the rest of the file. Word lists, warning-only checks and the fields of notes are
set in `scripts/config/tools.json`, spelling exceptions in `.codespellrc`. Change them only when a
finding is wrong, never just to make a check pass, and tell the user.

## Before finishing a change

For a new section or chapter, also follow
`.claude/skills/textbook-writing/references/section-checklist.md`.

1. Read the neighboring sections: terms are defined before use and named consistently.
2. Run `python3 scripts/build.py`; it renders changed PlantUML and DBML diagrams and fails on
   unresolved references and citations and on duplicate labels.
3. Run `python3 scripts/check.py`; it checks terms, identifiers, abbreviations, requirement
   wording, references, notes about missing content, diagrams and their wording, printed text
   size and spelling. Fix what the change caused and report
   what was there before.
4. Format the `.tex` and `.bib` files you changed:
   `python3 scripts/format_latex.py <files>`. It puts each sentence on its own line.
5. Look at the changed pages, figures included.
6. Report what was not verified, such as a fact, a citation or a build.

Do not commit or push unless asked. Commit messages are one line in the format of
CONTRIBUTING.md, without AI attribution.
