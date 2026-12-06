---
name: requirements-writing
description: Writes, revises and reviews the requirements of this capstone report - stakeholders and their needs, user journeys, functional and non-functional requirements, priority, use case specifications and traceability. Applies whenever a task touches the requirements analysis chapter, a requirement, a use case specification or a traceability table, whenever the user asks whether a requirement is clear, measurable, testable, complete or consistent, and whenever a new or changed feature must appear in the report, even when the user only says "add this feature". Not for drawing use case diagrams (uml-diagrams) or for other report text (textbook-writing).
---

# Requirements writing

CLAUDE.md states the rules, including what every requirement must satisfy. This skill is the
method for meeting them. Where the two differ, CLAUDE.md wins.

## Pick the mode

| Request | Mode | What changes |
|---|---|---|
| A new or changed feature | Write | Its rows and every use case, table, trace and count they affect |
| "Make this clearer", "make it measurable" | Revise | Only the named requirements, with the meaning kept |
| "Review", "check" | Review | Nothing; report findings with a suggested rewrite |

## 1. Read first

- The whole requirements chapter, the traceability table, and the design passages that mention
  the affected requirements.
- The facts: the system's source repository and real runs decide what the prototype does.
- `python3 scripts/check.py requirements identifiers terms`

## 2. Keep the chain

Stakeholder, need, requirement, use case, design element, verification: write in this order and
keep every link traceable in both directions. A requirement without a need, a need without a
requirement, or a functional requirement without a use case is a finding. Close it, or say in
the text why it stays open.

## 3. Leave decisions to the team

Thresholds, priorities and scope belong to the team. When one is missing, propose a value with
its reason, and put a `@need` note of kind `decision` above the row, with the question in `ask`
and the value and its reason in `suggest` (CLAUDE.md, Missing content). A question without a
value to propose gets a note too. List every note in your report, and never present a proposed
number as agreed or measured. Write the answered notes first
(`python3 scripts/check.py --notes`).

## 4. Stakeholders and needs

For each stakeholder: who they are, their role toward the system, and their needs. A need says
what they want to achieve, not how the system does it. A user journey tells one main goal from
start to end and cites its use cases with `\ref`.

## 5. Functional requirements

One row states one capability that can be accepted or rejected on its own.

| Situation | Sentence form |
|---|---|
| Something a user can do | The user can <verb> <object> <limits>. |
| Always true | The system <response>. |
| After an event | When <event>, the system <response>. |
| While a state lasts | While <state>, the system <response>. |
| Unwanted input or failure | If <condition>, the system <response>. |
| Optional feature | Where <feature> is included, the system <response>. |

The conditional forms follow EARS (Easy Approach to Requirements Syntax), which writes "shall".
Keep the wording the report already uses ("can" and the present tense) in all rows; change the
convention only when the user asks, and then in all rows.

## 6. Non-functional requirements

A row needs: the quality it belongs to, what is observed, a threshold or a pass/fail
condition, the conditions under which it holds, and how it is verified.

The examples use a library system; their numbers are not values for this report.

| Weak | Problem | Better |
|---|---|---|
| The search is fast. | No measure | A search shows its first page of results within 2 s in 95% of requests with 50 users at the same time. |
| Data is secure and backed up. | Two requirements; "secure" cannot be tested | A request without a valid session is rejected. / All loan records are backed up every 24 hours. |
| Books can be imported from CSV, Excel, etc. | Open list | A librarian can import books from a CSV or XLSX file. |
| Reports are generated using a task queue. | Names a design | A report request does not block other actions of the user. |

Group rows by quality characteristic and keep the grouping and the verification methods the
report already defines.

Where a number comes from decides whether it can be defended. Before proposing a threshold,
read [references/thresholds.md](references/thresholds.md): it lists the sources in order of
preference (a published figure, a limit of perception, a need turned into a figure, the
expected load, a limit that bounds a cost) and says why a web application has no store to set
them. The `suggest` field of the note names the source.

## 7. Priority

- Define each priority level with a criterion before the table that uses it.
- The requirement tables have no status column. The implementation chapter states which
  requirements the prototype meets, as `Done`, `Partial` (the text says what is missing) or
  `Planned`, verified in the source repository.

## 8. Use cases

- One use case is one goal of one primary actor, reached in one sitting. Two goals, such as
  registering and logging in, are two use cases.
- Name it with a verb and an object, the same name as in the use case diagram.
- The normal flow is numbered steps that say what the actor and the system do, not what the
  screen looks like. An alternative flow reaches the goal another way; an exception flow ends
  without reaching it. Number both after the step where they start (3a, 3e).
- Every functional requirement is realized by a use case, or the text says why not.

## 9. Traceability

The design chapter traces every requirement to its use cases and design elements, as
design-writing describes. Update those tables whenever a requirement or use case is added,
removed or changed in meaning.

LaTeX forms for sections 4 to 9: [references/templates.md](references/templates.md).

## 10. Review

Each requirement:

- Can a tester decide pass or fail from this sentence alone?
- Does it have only one reading, and is it only one requirement?
- Which need does it serve, and can the project build it?
- Is it free of products, libraries and design choices?
- Are its terms defined, and are its lists complete?

The whole set:

- No two rows contradict or repeat each other.
- Every need is covered and every row has a priority.
- One name per concept, matching the glossary.
- Counts written in the text, such as "eighteen functional requirements", are still true.

Then build the report and run `python3 scripts/check.py`. Its `requirements` check reports vague
words and open lists in requirement rows; the words are listed in `scripts/config/tools.json`. It only
warns, so judge each hit.

## 11. Report

- Review mode: a table of requirement, `file:line`, problem and suggested rewrite, most harmful
  first: untestable or contradicting rows, then missing links, then wording.
- Write and revise modes: what changed, the proposed values that await the team, the statuses
  you could not verify, and the tables and counts you updated.

Method sources, to cite in the report only after checking them as CLAUDE.md requires: EARS
(<https://alistairmavin.com/ears/>) and ISO/IEC/IEEE 29148 on requirements engineering.
