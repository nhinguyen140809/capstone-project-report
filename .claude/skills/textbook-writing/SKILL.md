---
name: textbook-writing
description: Writes, rewrites, restructures and reviews the text of this capstone report so that a reader without the source code or specialist knowledge can follow it from start to end. Applies whenever a task touches report prose in a .tex file - drafting a chapter or section, the abstract, a chapter lead-in or summary, a figure or table discussion - and whenever the user says a passage is hard to understand, dense, too technical, badly ordered or sounds AI-written, or asks to proofread, edit or review it. Not for drawing diagrams (uml-diagrams).
---

# Textbook writing

CLAUDE.md states the rules: reader, order of explanation, style, truth and required content.
This skill is the method for meeting them. Where the two differ, CLAUDE.md wins.

## Pick the mode

| Request | Mode | What changes |
|---|---|---|
| New text | Write | The new passage and the definitions it needs |
| "Improve", "rewrite", "make clearer" | Revise | The smallest edits that fix the problems |
| "Review", "check", "is this clear?" | Review | Nothing; report problems with a suggested rewrite |

Revising or rewriting keeps every statement. When one looks wrong or contradicts another
passage, leave it as it is, list it and ask.

For a new section or chapter, follow
[references/section-checklist.md](references/section-checklist.md) from the start to the
pull request.

## 1. Read before writing

- The whole section, the chapter's lead-in and summary, and the passages before and after.
- Where each term of the passage first appears, in reading order:

  ```bash
  python3 scripts/check.py --uses "intent router"
  ```

- The facts: the system's source repository, real runs and the cited sources. Ask for what
  cannot be found, put a `@need` note at the place (CLAUDE.md, Missing content), and keep a list
  of what could not be checked.
- The notes already there (`python3 scripts/check.py --notes`): write the answered ones first.
- For a passage about the system: [references/code-vocabulary.md](references/code-vocabulary.md),
  which lists the words that the code uses as terms (work, run, step, item) and how the report
  words them.

## 2. State the goal

Write one sentence for yourself: "After this passage the reader can ...". Cut or move whatever
does not serve it. Spend the most words on the one idea that makes the rest follow.

## 3. Decide each term

| Choice | When |
|---|---|
| Replace | A plain phrase means the same: "at the same time" for "concurrently" |
| Teach | The reader meets the term again: define it where it first appears, then always use it |
| Cut | This reader does not need it |

Mark the sentence that defines a taught term with `\term{...}`. A term used before that line
is a defect, which `python3 scripts/check.py terms` reports: move the definition up. Never drop
a mark or an explanation to make a check pass; when the earlier use lies outside the requested
passage, report it.
A named approach of another work is introduced where its name first appears, by what it is and
whose it is. A name that is not an abbreviation needs no entry in `glossary.tex`.
An abbreviation, and a key term the reader may want to look up again, also gets an entry in
`glossary.tex` with a meaning in plain words; write it as `\gls{key}` or `\glspl{key}`, and
at its definition as `\term{\gls{key}}`. Watch
ordinary words with a special meaning in this project, such as the names of parts of the
system; a reader cannot tell that they need a definition.

## 4. Outline the order

| Passage | Order |
|---|---|
| A concept (background) | Definition in plain words, parts or characteristics, how it works, example, use in this project |
| A design or approach | Problem, idea, parts, how they work together, example, limits |

Chapters may use different layouts. Choose the one that lets the reader understand the content
without looking anything up:

| Chapter | Layout that usually fits |
|---|---|
| Introduction | Context, motivation, goals, scope, contributions, related work that ends in a comparison table (use citing-sources) |
| Background | One subsection per concept, in the concept order |
| Requirements analysis | Short lead text, tables and use case specifications (use requirements-writing) |
| System design | Per view: the question it answers, the diagram, its main path, the decisions and reasons (use design-writing) |
| Next-phase plan | Work parts with their order and time, then evaluation questions and how each is measured |
| Appendices | An overview table before the detail |

Give each step that needs more than a paragraph its own numbered subsection, with a heading that
names what it holds. For a new section or a reordering, show the outline to the user before
drafting.

### Where the status of the work is stated

State what is built, planned or not yet measured only where a reader would otherwise take
something as done or measured, and state each point once. Everywhere else, write a design or an
aim as such ("is designed to", "aims to", "In the design, ..."), never as done.

| Passage | Status it states |
|---|---|
| Motivation, objectives, contributions, chapter summaries | None: state the aim and the contribution |
| Scope | What this phase covers and demonstrates, and what it leaves to the next phase |
| Comparison of related work or applications | The row of this project is marked, and the text below the table says what its marks rest on |
| Requirements and design | The whole target design, without status marks; the lead-in of the requirements chapter points once to the implementation chapter |
| Technology of the system | In the role and limitations of the technology concerned |
| Implementation and demonstration | Only what exists, and which requirements the prototype meets |
| Next-phase plan | Everything that is still missing |

When a status is removed from a passage, check that its place in this table states it. If that
place is not written yet, record it in the `cover` field of a note.

## 5. Draft

- Begin with what the reader knows and end with what is new, so each sentence leads into the
  next.
- Follow [references/sentences.md](references/sentences.md) for the shape of each sentence and
  for the link between sentences.
- Say who acts: "the analyst extracts the requirements".
- Word each statement directly and formally, and use a literal expression rather than an image
  whenever the reader understands it at once (references/sentences.md, Direct wording).
- Use verbs rather than noun phrases ("evaluates", not "performs an evaluation of") and break
  long chains of modifiers.
- Give one concrete instance after an abstract claim. Prefer the product idea used in the
  demonstration of the implementation chapter as the running example.
- Use an analogy only when its relations match, and say where it stops matching.
- Keep numbers, conditions and uncertainty. Never turn "can" into "does", or "planned" into
  "done", to make a sentence simpler.
- Keep `\label`, `\ref` and `\cite` intact. Number a new requirement, use case or research
  question with `\defid{<fr|nfr|uc|rq|evq>}{<key>}` and cite it with `\ref`.

### Which person to write in

The report is written by the team, so the team is never a third party in it.

| What the sentence is about | Write | Example |
|---|---|---|
| A choice, action, preference or accepted cost of the team | "we" and "our" | "We compared Next.js with a plain React application", not "The team compared ... It chose ..." |
| What the system or one of its parts does | "the system", or the name of the part | "The server program stores all results" |
| The work as a whole: its goal, scope and contributions | "this project", "this phase" | "This project studies grounded personas" |
| The work of others | the authors or the name of their work | "Gotel and Finkelstein found ..." |
| Acknowledgement and declaration | "we" | |

- "We" never means the writer together with the reader ("we now present"), and never stands for
  what the system does.
- Do not write "I" or "you".
- "Team" stays as a fact about the project ("our team of three members") or as another team (a
  product team that uses the system).
- A `@need` note may say "the team", because it asks the team a question.

Before finishing, read every hit of `grep -rnE '[Tt]he team' chapters` outside the comments.

[references/example.md](references/example.md) shows a passage of this report before and after.

## 6. Review in four passes

1. **As the reader.** From the top, at each sentence: is there an unknown word? Does it rely on
   a later section, or on an earlier one the reader may not remember? Which question would the
   reader ask here? Answer it in place, in a few words where the full explanation is elsewhere;
   a reference only adds detail.
2. **For truth.** Compare every claim with its source, using citing-sources for cited ones.
   Numbers and citations are unchanged, unless the user asked for a correction.
3. **For sentences.** Apply [references/sentences.md](references/sentences.md) to every sentence
   over 25 words and to every sentence that needs a second reading. Check every sentence, short
   ones too, for images that a literal expression can replace. Then read each paragraph from
   its start and name the relation of each sentence to the one before.
4. **For machine patterns.** Follow
   [references/machine-patterns.md](references/machine-patterns.md).

Then build the report, run `python3 scripts/check.py`, and check the changed files for
characters outside a normal keyboard.

## 7. Report

- Review mode: a table of `file:line`, problem and suggested rewrite, most harmful first:
  wrong or unverifiable claims, then missing definitions and order, then wording.
- Write and revise modes: what changed, the word count of the passage before and after, which
  terms are now defined and where, and what could not be verified.

Plain-language techniques adapted in part from the
[plain-language skill](https://github.com/arjunprabhulal/agent-skills) (MIT).
