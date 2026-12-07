---
name: design-writing
description: Writes, revises and reviews the system design of this capstone report - architecture, design decisions with their alternatives and trade-offs, components and modules, behavior, database, interfaces, deployment, and traceability from requirements to design. Applies whenever a task touches the system design chapter, whenever the report has to say why one thing was chosen over another (an architectural style, a technology, a data model, a protocol), and whenever the user asks whether a design is justified, complete, consistent or traceable to the requirements, even when the user only says "explain why we use this". Not for drawing the diagrams (uml-diagrams) or writing the requirements (requirements-writing).
---

# Design writing

CLAUDE.md states the rules, and the textbook-writing skill gives the method for prose. This
skill adds what a design needs. Where they differ, CLAUDE.md wins.

The committee judges this part most closely. A reader should be able to follow every part of the
design back to a requirement and see why it has this form and what that costs.

## Pick the mode

| Request | Mode | What changes |
|---|---|---|
| A new part or decision | Write | The passage, its tables and the traceability rows it affects |
| "Make this clearer", "justify this" | Revise | The smallest edits, with the design kept |
| "Review", "check" | Review | Nothing; report findings with a suggested rewrite |

## 1. Read first

- The requirements chapter, the use cases, the design chapter as it is and its traceability
  tables.
- The source repository of the system, without changing it. Its planning and architecture
  documents (such as `docs/PLANNING.md` and `docs/architecture/`) record decisions and their
  drivers; the code decides what the prototype does.
- `python3 scripts/check.py identifiers terms floats`

## 2. Take reasons from the record, and raise what is missing

Options, criteria and reasons come from the team, the records of the repository, a measurement
or a source (use citing-sources). A reason written after the fact reads well and fails at the
first question. The same holds for options: leave out any that nobody would have chosen and that
only makes the choice look good. For each judgment, make clear whether it was measured, is
documented by a source or is the team's own estimate.

The repository holds only part of what the team decided and may be out of date. Compare its
documents with the code, and treat a missing or contradicting record as a question, not as proof
that there is no reason. Raise a question wherever the reader would need an answer that nothing gives: why this choice,
why an option was rejected, where a limit or number comes from, what the choice costs. Keep the
guessed answer out of the text and put a `@need` note at the place (CLAUDE.md, Missing content):
`cover` holds what the explanation has to address, such as the criteria that decide, `suggest`
and `draft` your best proposal, and `checked` the documents and code you read. Write the
answered notes first (`python3 scripts/check.py --notes`).

## 3. Order the chapter

Keep the order the chapter already has. For a new chapter, follow the order in which an architect
reasons. The table gives it, and the rules under it say why.

| Part | Question it answers |
|---|---|
| Drivers | Which requirements shape the design most? |
| Building blocks | What are the logical parts, and what is each responsible for? |
| Architecture style | How are the building blocks cut into units of code and units of deployment? |
| Decisions inside the style | One passage for each question that the style leaves open, such as how a long job executes, where data lives, how the client learns of progress |
| Behavior | How do the parts work together, also when something fails? |
| Data | What is stored, how is it related and how is it kept correct? |
| Interfaces | How do people and other systems reach it? |
| Deployment | Where does it run, given the decisions above? |
| Traceability | Is every requirement realized? |

Reasoning rules:

1. **Components before style.** Name the building blocks first, by responsibility and without
   a technology, and assign every requirement to one of them. Identify initial components,
   assign requirements to them, check roles and responsibilities, check the architecture
   characteristics that the parts need, restructure, and repeat. The style is then the way the
   components are grouped into code and into deployed units. Decide first whether the parts need
   the same characteristics (one deployable monolith is enough) or different ones (distribution
   is worth its cost); that is the first determination of the style.
2. **One question, one kind of option.** A style decision compares ways to cut the system, such
   as a layered structure, a modular monolith, a service-based structure and microservices. A
   decision on execution compares ways to run one component, such as inside the request, as a
   background task, in a pool of workers or on a hosted platform. A hosted product is an answer
   to the second question, not a style. Never put both kinds in one table: the reader cannot
   tell which criteria apply.
3. **Say which way the influence runs.** An earlier decision limits the later ones. State the
   limit in the text of the later decision ("the style allows one build with several process
   roles, so the options below may differ in the roles they need"). When a later decision needs
   what the style forbids, go back and change the style, and say so. Two decisions that
   influence each other get one sentence each: what the second assumes of the first, and what the
   first would cost if the second changed.
4. **Decisions are a series.** Architecture design is a sequence of decisions on structure,
   distribution, patterns, decomposition, control and documentation, not a fixed procedure.
   Work in iterations: take the drivers that matter most, choose the patterns and tactics that
   answer them, place them in the building blocks, record the decision, then check what is
   left.
5. **Criteria come from the drivers, not from the options.** For a style, the criteria are the
   domain, the architecture characteristics that affect structure, the data, the organization
   and its process, and operations. Criteria that fit only one option (for example "one machine")
   are a constraint to state, not a reason to choose.
6. **A plan is not a decision.** A draft or a dated note that the team has not approved is
   material. Check its date and compare it with the code.

## 4. Choose what to write out

A decision matters when it affects the structure, a quality requirement (an architecture
characteristic), a dependency between parts, an interface, or the way the system is built. It gets its own passage when it is also
hard to reverse, had several credible options or is likely to be questioned. Write the hardest
to reverse first.
Smaller decisions share one table. A choice that had no alternative is a constraint: state it
and where it comes from.

## 5. Write one decision

1. **Problem.** What has to be decided and what depends on it.
2. **Drivers.** The requirements and constraints, cited with `\ref`, turned into criteria.
   State them before the options so that every option is judged the same way.
3. **Options.** At least two credible ones that answer the same question (section 3), each
   explained before it is judged.
4. **Evaluation.** Every option against every criterion, in a table from three options or three
   criteria on, with benefits and costs for each, the chosen one included. Where each option
   suits a different situation, say which.
5. **Choice.** The option and the criteria that decide it.
6. **Trade-off.** What is given up, which risk remains, how it is limited and which change would
   make the team decide again. A comparison that shows only the strengths of the choice gives the
   reader no reason to believe it.
7. **Confirmation.** How the team checks that the system follows the decision, such as a test, a
   review or a rule in continuous integration.

Do not say whether the prototype implements the choice; the implementation chapter states that.

## 6. Describe the parts

- Give each part one name across text, diagrams, tables and traceability.
- Components and modules: a table of name, responsibility and the requirements served.
- Behavior: for each diagram, the question it answers, the main path, the decisions and what
  happens on failure.
- Data: the tables and relations the text relies on, the constraints, and a decision for each
  modeling choice a reader would question.
- Interfaces: operations, inputs, results and errors. Endpoint names belong only here.
- A part that serves no requirement is a finding: remove it or say why it exists.

## 7. Trace in both directions

- Every functional requirement leads to its use cases and to the modules, diagrams and tables
  that realize it.
- Every non-functional requirement leads to the decisions or parts that realize it and to the
  way it will be verified.
- A requirement without design, or a part without a requirement, is closed or explained in the
  text.
- Cite identifiers with `\ref`. Update the rows whenever a requirement or a part changes.

LaTeX forms for sections 5 to 7: [references/templates.md](references/templates.md).

## 8. Review

Copy this list into your working notes and tick each line:

- [ ] Each decision shows its problem, criteria, options, choice, cost and confirmation.
- [ ] The building blocks are named before the style; the options of each decision answer one
      question; the direction of influence between decisions is stated.
- [ ] The choice follows from the evaluation; the same table would not support another one.
- [ ] Every requirement is traced and every part is needed.
- [ ] Names agree in text, diagrams and tables, and with the system.
- [ ] Planned work is written as planned, and claims about technology are cited.
- [ ] Every missing reason has a `@need` note and is listed in the report to the user.
- [ ] The report builds and `python3 scripts/check.py` was run.

## 9. Report

- Review mode: a table of section, `file:line`, problem and suggested fix, most harmful first:
  unsupported or false claims, then missing options, trade-offs or traces, then wording.
- Write and revise modes: first the notes that wait for the team (section 2), then what changed,
  what could not be verified, and the questions the committee is likely to ask.

## 10. Sources of this method

The reasoning is adapted from these sources. The report needs no citation for the method; cite
one only after checking it with citing-sources, and only for a statement that depends on it.

- Richards and Ford, *Fundamentals of Software Architecture* (O'Reilly, 2020): chapter 8 on the
  component identification flow and on partitioning by domain or by technology, chapter 18 on the
  criteria and the first determinations of an architecture style (monolith or distributed, where
  data lives, synchronous or asynchronous), chapter 19 on architecturally significant decisions
  (structure, nonfunctional characteristics, dependencies, interfaces, construction techniques),
  on justifying a decision technically and by business value, and on decision records.
- Sommerville, *Software Engineering*, 10th edition, section 6.1: architectural design is a series
  of decisions, and figure 6.2 lists the questions.
- Cervantes and Kazman, *Designing Software Architectures* (Addison-Wesley, 2016), on
  Attribute-Driven Design 3.0 and its iterations (the SEI page
  <https://sei.cmu.edu/library/add-30-rethinking-drivers-and-decisions-in-the-design-process/>
  describes it; the step list itself is in the book).
- arc42, section 9 on decisions (<https://docs.arc42.org/section-9/>), and Markdown
  Architectural Decision Records (<https://adr.github.io/madr/>) for the form of one decision.
