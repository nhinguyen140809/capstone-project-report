# Wording and layout of diagrams

Which symbol to use is in [notation.md](notation.md). This file says what to write on it and
where to put it. Apply the general rules first, then the rows of the diagram type.

## Contents

- [Wording of labels](#wording-of-labels)
- [Layout of every diagram](#layout-of-every-diagram)
- [Layout per type](#layout-per-type)

## Wording of labels

Every label:

- Formal English as in the report, American spelling.
- The same name as in the text, the other diagrams and the glossary. One concept, one name.
- Complete words. An abbreviation only when the glossary has it.
- Precise words. Not "manage", "handle", "process", "data", "info", "misc" or "etc." where a
  more exact word exists. No slang, no question marks for open points.
- Capitalize only the first word and proper names. No final period, except in a note that is a
  sentence.
- As short as the meaning allows. Move explanations to the text.
- Database diagrams are the exception: table and column names are written as in the database.

The examples use a library system.

| Element | Form | Avoid | Write |
|---|---|---|---|
| System boundary | Name of the system | System | Library system |
| Actor | Singular noun for a role | Users, John | Librarian |
| Use case | Clear verb and object, a goal of the actor | Book management | Add a book |
| Activity action | Verb and object, as an instruction | Processing | Check the loan limit |
| Object node | Singular noun, with its state if it matters | Stuff to send | Loan request |
| Guard | Short condition; guards of one decision do not overlap and cover every case | OK? | `[limit not reached]`, `[else]` |
| Partition | Role or part that acts | Side A | Librarian |
| State | Adjective or participle | Check book | Overdue |
| Transition | Trigger as an event, effect as an action | click | `return requested / close the loan` |
| Message | A call is a verb phrase; a reply names what comes back | do it, data | request a loan, loan record |
| Lifeline | Role and kind as `name:Type` or `:Type` | obj1 | `:Loan service` |
| Class | Singular noun | Loans data | Loan |
| Attribute | Noun | doIt | due date |
| Operation | Verb | data() | renew() |
| Association | Verb phrase in active voice, read from left to right; add a role name when two classes are linked twice | relation | borrows |
| Component, package | Noun for its responsibility | Module 1 | Loan management |
| Node | What the machine or environment is | Server2 | Database server |
| Communication path | Protocol | connection | HTTPS |

## Layout of every diagram

- One main reading direction, left to right or top to bottom. The element the reader should see
  first is at the top left.
- Positions and sizes on a grid of 10. Equal sizes and spacing for elements of equal rank, with
  white space between groups.
- Lines at right angles where possible (`edgeStyle=orthogonalEdgeStyle`), without needless
  bends; no diagonal or curved lines in draw.io.
- Each line has its own attach point (`exitX`, `entryX`) and never shares a path.
- A line never runs behind a shape it does not connect. Avoid crossings by moving shapes; where
  one remains, let one line hop over the other (`jumpStyle=arc`).
- Labels sit beside their line, never on it and never over another label.
- Shapes that hold text keep `whiteSpace=wrap`; break a long line label with `&lt;br&gt;`.
- A large diagram becomes an overview and detail diagrams.

## Layout per type

| Type | Placement |
|---|---|
| Use case | Actors outside the boundary, primary actor and primary use case at the top left. Included use case to the right of the one that includes it, extending and specialized ones below. Stack use cases that usually come earlier above later ones. No boundary box without a meaning |
| Activity | Start at the top left, end at the bottom or right. Every fork has a matching join. Partitions in the order the work passes through them, at most four |
| State machine | Initial state at the top left, final state at the bottom right. A transition label near its source: above a line to the right, below a line to the left |
| Sequence | Messages run from left to right as far as possible. People and systems that start the work on the left, systems that only answer on the right. Do not draw object destruction unless it matters |
| Class | Superclass above subclass, whole left of part, other relations horizontal. Draw generalizations to one superclass as one tree. End a list that leaves members out with `...` |
| Component | Dependencies point from left to right; a child component below its parent |
| Package | Subpackages below their parent; layers stacked top to bottom |
| Deployment | Devices outermost, environments and artifacts nested; the user's device on the left |
| Database | The renderer places the tables. Control it by choosing the tables and columns of each file |

Layout and naming rules are adapted in part from Scott Ambler's UML style guidelines
(<https://agilemodeling.com/style.htm>) and from
[diagram-design](https://github.com/cathrynlavery/diagram-design) (MIT).
