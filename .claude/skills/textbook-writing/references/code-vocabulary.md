# Code vocabulary and how the report words it

The report is read by someone who has never seen the source code. The source code of the system
(`khoai-lang-graph`) uses ordinary English words as technical terms, such as work, run, step,
node and item. A sentence that uses such a word in the code's sense reads as plain English to
the reader and is understood wrongly or not at all. This file lists the terms, what each means in
the code, and the wording the report uses instead, so that the same word is chosen in every
chapter.

Facts below were read in the repository at `origin/main` (commit 015efbd43): the
frontend modules `run/entities/work` and `run/entities/steps`, the graph module of the
requirements engineering agents, and the README. A term marked "to confirm" was seen only by name.

## Rules

1. **A code term enters the report only where the section is about that part of the system.**
   Elsewhere, describe the behavior in plain words.
2. **Define it where it first appears**, with `\term{...}` and an entry in `glossary.tex`, then
   always use the same name (one name per concept).
3. **Two forms.** The *short form* is the name used in running text after the definition. The
   *full form* is the plain-word gloss given at the first use in the chapter and in the glossary.
   Use the full form when a reader may have skipped the definition.
4. **Do not use an everyday word in the sense of a code term**, and do not use a code term in its
   everyday sense in a passage that is about the system. "The work of the agents" says nothing a
   reader can pin down; say what the agents produce or what they do.
5. A word that two things share, one in the code and one in the literature (such as artifact),
   gets one definition in the glossary that covers how the report uses it, and the system's own
   narrower sense is stated in the chapter that describes the system.
6. Names of agent roles are written as in the table of agent roles of the proposed approach
   (Planner, Corpus builder, Stakeholder miner, ...), never as the identifiers of the code
   (`stakeholder_miner`).
7. Product names, class names, file names and function names stay out of requirements and design
   text unless the section is about them; then they are set in monospace.

## Terms of the system

| Code term | Meaning in the code | Short form in the report | Full form (first use and glossary) |
|---|---|---|---|
| workflow | The definition of the steps that the agents carry out and of the moves between them, from the product idea to the backlog, drawn as a graph; a run can return to earlier steps | the workflow of the system | a defined set of steps and of moves between them |
| run | One execution of the workflow for one product idea, with a status (queued, running, interrupted, succeeded, failed, cancelled) | run | one execution of the workflow, from an idea to its results |
| node | One unit of the workflow graph, with an agent role; a stage holds one or more nodes | step (for a node that ran) | one action of the workflow, carried out by one agent role |
| step | A node that ran in a run, with its status, model, notes and produced items | step | one action of an agent in a run |
| stage | A named part of the workflow with a title for the user, such as planning, plan review, persona generation, interviewing, analysis, specification, backlog and validation. Several nodes can share a stage (the interviewer and the persona agent are both in interviewing), a stage can have a parent, and a review is a stage of its own. Read in `definition.v2.json` | stage | a named part of the workflow in which one or more agents act, such as planning or interviewing |
| work, work entry, phase (frontend; also "the run of the work of the project" in the backend) | What the screen shows of a run: steps that follow each other on one subject in one round, joined into one line with notes; in the backend, "work" also names the run that does the main task of a project, as opposed to the run of the assistant | do not use; write "what the agents did" or "the steps of a run" | the steps that the user sees while a run goes on |
| note (of a step) | A short message of a step to the user: what it looked at and what it found (kinds include tool use, doing and thinking) | note | a short message that a step shows to the user |
| tool | A function that an agent calls, such as a search | tool | a function that an agent calls, such as a web search |
| checkpoint, interrupt | A point where the run pauses so that the user reviews a result and answers | review point | a point where the run stops until the user has reviewed a result |
| rework, iteration | A repeat of earlier steps after the user's feedback or after a failed check; a round has a number | revision round | a repeat of earlier steps to correct a result |
| artifact | A stored document of one kind (plan, personas, specification, backlog, ...), made of items | artifact | a document or diagram that is produced during requirements engineering, such as a requirements specification |
| item | One entry inside an artifact, such as a requirement, a persona or a user story | entry | one element of an artifact, such as a requirement |
| trace link | A typed link between two items, such as an item and the item it is derived from | trace link | a link that records where an item comes from |
| `derived_from`, `grounded_in` | The fields that hold such links, to items and to quoted passages | link to its source | a link from an entry to what it was made from |
| corpus | The set of documents that the personas are built on | document set | the documents that the personas are based on |
| evidence, observation | A statement about a stakeholder, kept with a word-for-word quote from a document | stakeholder statement; "quoted passage" for the quote itself | a passage of a document in which a member of a stakeholder group speaks about their own situation |
| persona catalog | The artifact that holds the personas | personas | the personas, with links to their quoted passages |
| validator, validation report | The agent that checks the specification and the backlog, and the issues it lists | check | an automatic check of the results that lists the problems it finds |
| iteration guard (`max_iterations`) | The limit on repeated checks; a run that still fails closes after it | limit on repeated checks | the number of checks after which the run ends even if a problem remains |
| prompt | The versioned instructions of an agent role | prompt | the text that tells the model of an agent what to do (glossary entry exists) |
| project, thread | A project owns threads and artifacts. A thread is one conversation of a project: its messages are in order, each written by the user, an agent (with its role) or the system, and may point to artifacts and items. The chat also shows the notes of the steps of a run between the messages; the notes belong to steps, not to the thread (`features/threads`, `run/entities/work`) | project, conversation | one conversation between the user and the agents about a project, made of messages |
| intent router | An agent that reads the waiting messages of the user and chooses the step that handles them; every run starts with it (read in `definition.v2.json`) | intent routing | the step in which an agent reads a message of the user and decides which step handles it |
| plan (planner) | The artifact with the objectives, topics, stakeholder types, opening questions and stopping conditions | elicitation plan | the plan of what the interviews have to find out and from whom |
| decision provider, decision layer | An optional model that answers three decisions with a confidence; off by default (read in `decisions.py`) | decision model | a separate model that returns a confidence with each answer |
| assistant, assistance workflow | A second workflow with one agent that answers messages about the application with read-only tools (read in `docs/architecture/assistance.md`) | assistant | an agent that answers questions about the application |
| item version | A kept earlier or current state of an item | entry version | one version of an entry of an artifact |
| human decision | What the user answered at a checkpoint | review decision | the decision of the user at a review point |
| sink, port, protocol, repository, router, schema | Parts of the software architecture | none | only in the implementation chapter, with a gloss |

## Ordinary words that the code also uses

Check these words in any passage about the system. If the word means the code's sense, replace
it; if it means the everyday sense, make sure the sentence cannot be read the other way.

| Word | Code sense | Write instead, or take care |
|---|---|---|
| work | what a run shows on the screen | "task" for a piece of work to be done, "result" for what is produced, "activity" for what people do |
| run | one execution of the workflow | "execute" or "operate" for everyday use |
| step | a node that ran | "step" is fine for a stage of a procedure; say "step of a run" for the code sense |
| item | an entry of an artifact | "entry" for the code sense; "item" only in a term of the literature, such as backlog item |
| note | a message of a step | "comment" for a remark in a document |
| stage | a part of the workflow | "phase" for a period of the project |
| agent | a model with one role (glossary entry exists) | do not use for a person or a program of another kind |
| backlog | the ordered list of features and tasks (glossary entry exists) | not "list of work" |
| workflow | the defined steps of the system and the moves between them | for a product that is compared, "its steps" or its own term with a gloss |

## Products named by the sources

A product may use a word as its own term. Give it once with its meaning at the first use, then
use it: Jira calls a task a "work item"; the report writes "tasks of a team, called work items".

## Updating this file

Add a row when a chapter introduces a new part of the system. Check the code, not the draft, for
the meaning, and mark what could not be confirmed. Do not copy identifiers from the code into the
short or full form.
