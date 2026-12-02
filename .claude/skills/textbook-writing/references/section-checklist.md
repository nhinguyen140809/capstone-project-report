# Checklist for a new section or chapter

Use it with the method of SKILL.md. CLAUDE.md wins where the two differ. Each item names the
place where its rule or its command is described; this file only collects them in the order of
the work.

## Before writing

- [ ] Load every skill that matches: textbook-writing, and citing-sources, requirements-writing,
      design-writing or uml-diagrams where the passage needs them.
- [ ] Read the lead-in and the summary of the chapter, and the sections before and after.
- [ ] Read the open notes (`python3 scripts/check.py --notes`); write the answered ones first.
- [ ] For every term the passage uses, see where it first appears
      (`python3 scripts/check.py --uses "<term>"`), also in the front matter.
- [ ] Find out what the current phase did and did not do (framework, analysis, design,
      prototype and one demonstration run; the systematic evaluation belongs to the next phase),
      and which chapters and labels exist on this branch.
- [ ] For a passage about the system, read the source repository and
      [code-vocabulary.md](code-vocabulary.md). Add a row there when the passage introduces a new
      part of the system.
- [ ] List the statements that need a source, and the facts that only the team can give.

## While writing

- [ ] Each term is defined before it is used: replace it, teach it or cut it. The defining
      sentence carries `\term{...}`, and no earlier text uses the term.
- [ ] The glossary description means the same as the defining sentence. When one changes, change
      the other in the same edit. The description is a formal noun phrase in plain words, with no
      vague noun such as "share" or "work", and no everyday word used in the sense of the code.
- [ ] A definition taken from others is checked in the source: read the passage, cite the page
      or section, and use the sense the report needs. When two sources define the term
      differently, say which sense the report uses. The citation stands at the defining
      sentence, or earlier in the same run of sentences from that source; the glossary has none.
- [ ] A number, a name or an example that the team made up is written as an illustration, never
      as a result of a source.
- [ ] A statement about status says what exists and what was measured: implemented, planned,
      demonstrated and evaluated are not interchangeable. What a demonstration covers is stated
      as it is. It stands only where SKILL.md, "Where the status of the work is stated", places
      it.
- [ ] A statement about users, scope, limits or contributions agrees with the other chapters that
      state it.
- [ ] A choice of the team is written with "we", not "the team ... it" (SKILL.md, "Which
      person to write in").
- [ ] A gap is a `@need` note, never a guess.
- [ ] Shape each sentence, and its link to the one before, by [sentences.md](sentences.md).
- [ ] Follow the machine patterns of [machine-patterns.md](machine-patterns.md).

## Before the pull request

- [ ] `python3 scripts/build.py` and `python3 scripts/check.py` pass; report what was there
      before.
- [ ] The changed `.tex` and `.bib` files are formatted, and only keyboard characters remain
      (`grep -nP '[^\x00-\x7F]'`).
- [ ] The changed pages are looked at, the glossary page and the figures included.
- [ ] The lead-in names only the sections that exist on this branch, and no `\ref` points to a
      label of a chapter that is not on this branch.
- [ ] Every new bib entry is checked on the publisher page, is cited, and has its DOI or access
      date; each preprint that remains is reported.
- [ ] Review the passage as the reader (SKILL.md, section 6) and against each skill that
      matches; fix, and list what could not be verified.
- [ ] List the new notes and the places that rest on a guess.
- [ ] A history edit has a backup ref first; the commit message is one line (CONTRIBUTING.md);
      the description of the pull request names what the pull request holds.
