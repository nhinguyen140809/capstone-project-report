# UML 2.5.1 notation, per diagram type

Sequence diagrams use PlantUML. Every other type has one page in
`../assets/uml-elements.drawio`: the names in the "Element" column are cell ids there, so copy
the `style` of that cell. Stereotypes are written in guillemets; in draw.io XML type them as
`&#171;include&#187;`.

## Contents

- [Use case](#use-case)
- [Activity](#activity)
- [State machine](#state-machine)
- [Sequence](#sequence)
- [Class](#class)
- [Component](#component)
- [Package](#package)
- [Deployment](#deployment)
- [Diagrams outside UML](#diagrams-outside-uml)

## Use case

| Element | Rule |
|---|---|
| `uc-subject` | The system boundary: a rectangle with the system name at the top left. Use cases inside, actors outside |
| `uc-actor` | A role, not a person. An external system is an actor too, marked with the keyword `system` |
| `uc-usecase` | A goal of an actor, named as verb and object |
| `uc-association` | Actor to use case: solid line, **no arrowhead** |
| `uc-include` | Dashed open arrow from the **base** use case to the **included** one: the base always performs it |
| `uc-extend` | Dashed open arrow from the **extending** use case to the **base** one: it adds behavior only under a condition |
| `uc-generalization` | Solid line, hollow triangle at the general actor or use case. Route it so it crosses no label |

Often wrong: arrows on associations, reversed `extend`, use cases that are single steps or
screens (that is an activity diagram), `include` used to show order.

Be ready to explain: why each actor is separate, and why a relation is `include`, `extend` or
generalization.

## Activity

| Element | Rule |
|---|---|
| `ac-initial` | Start. **One per diagram** in this report |
| `ac-action` | Rounded rectangle, named as an instruction |
| `ac-flow` | Solid line, open arrow |
| `ac-decision` | Diamond. Every outgoing flow has a guard in `[ ]` (`ac-guard`, `ac-guard-else`); guards are exclusive and cover every case |
| `ac-merge` | The same shape joining alternative flows into one; no guards |
| `ac-fork`, `ac-join` | Bars that split into parallel flows and wait for all of them |
| `ac-final` | Activity final: ends the whole activity. **One per diagram** in this report: merge the alternative branches before it |
| `ac-flow-final` | Circle with a cross: ends one parallel flow while the others continue. It is not a second end of the activity |
| `ac-call` | Call behavior action: an action with a rake symbol (copy its child cells too). It stands for another activity drawn in its own diagram |
| `ac-connector`, `ac-connector-pair` | Circle with a letter that replaces a long line. Each letter appears exactly twice, **both in the same diagram** |
| `ac-object` | Object node: data passed between actions |
| `ac-partition` | Who performs the actions |

One start and one end is the convention of this report, chosen for clarity. UML 2.5.1 itself
allows several initial nodes (they start parallel flows) and several activity final nodes (the
first one reached ends everything), so do not call another author's diagram invalid for that.

Splitting an activity that does not fit one figure:

1. Group the steps into sub-activities. The overview diagram shows each one as `ac-call`.
2. Draw each sub-activity in its own diagram, titled exactly like the calling action, with its
   own single initial and final node.
3. When a sub-activity can end in different ways, let it finish at its one final node and
   branch on the outcome after the call in the overview.

Never continue a flow into another figure with connectors: a connector pair must be on one
diagram.

Often wrong: a join waiting for flows of which only one can run (it never continues; use a
merge), an action with several incoming flows where a merge is meant, unguarded decisions.

## State machine

| Element | Rule |
|---|---|
| `sm-initial` | Initial pseudostate; its transition has no trigger |
| `sm-state` | A condition one object stays in, named as an adjective or participle, not an action |
| `sm-composite` | A state containing states: use it to draw once a transition shared by several states |
| `sm-transition` | Label `trigger [guard] / effect`; omit the parts that do not exist |
| `sm-choice` | Choice pseudostate; outgoing transitions are guarded |
| `sm-final` | Final state; nothing leaves it |

Often wrong: states that are steps of a process (that is an activity diagram), transitions
without a trigger between ordinary states.

## Sequence

Written in PlantUML with the shared style `styles/sequence.puml`.

| Meaning | PlantUML |
|---|---|
| Lifeline, head `name:Type` or `:Type` | `actor User`, `participant ":Web app" as web` |
| Synchronous call, solid line, **filled** head; the caller waits | `web -> api : start a run` |
| Asynchronous message, **solid** line, **open** head | `User ->> web : click Start` |
| Reply, **dashed** line, open head | `api -->> web : run identifier` |
| Creation, dashed line, open head, to the new head | `create job` then `api -->> job : create` |
| Destruction | `destroy job` |
| Execution of a participant | `activate api`, `deactivate api` |
| Call to itself | `api -> api : record the event` |
| Alternatives, option, loop, parallel, break | `alt`, `opt`, `loop`, `par`, `break` with the guard after the keyword, `else` between operands, `end` |
| Interaction drawn in another diagram | `ref over web, api : Start a run` |
| Line break by hand | `%n()` |

PlantUML draws the brackets around a guard, so write the guard without them. Time runs
downward. Often wrong: `-->` for a reply (filled head), `->` for a signal nobody waits for,
frames that cover lifelines taking no part.

The sequence page of the draw.io gallery is only a fallback: use it when the user asks for
draw.io.

## Class

| Element | Rule |
|---|---|
| `cl-class` | Name, attributes, operations (`cl-attributes`, `cl-separator`, `cl-operations`). Show only members the text relies on. Visibility `+ - # ~`; abstract names in italics |
| `cl-interface` | Keyword `interface` above the name |
| `cl-enumeration` | Keyword `enumeration` and the literals |
| `cl-association` | Solid line, a multiplicity at both ends (`cl-multiplicity-whole`, `cl-multiplicity-part`) |
| `cl-navigable` | An open arrowhead only to state that the end is navigable |
| `cl-aggregation` | Hollow diamond at the **whole**; the parts live on their own |
| `cl-composition` | Filled diamond at the **whole**; a part belongs to one whole and is deleted with it |
| `cl-generalization` | Solid line, hollow triangle at the superclass |
| `cl-realization` | Dashed line, hollow triangle at the interface |
| `cl-dependency` | Dashed open arrow toward what is depended on |

Be ready to explain: every diamond (what happens to the part when the whole is deleted) and
every multiplicity.

## Component

| Element | Rule |
|---|---|
| `co-component` | A replaceable part with the keyword `component` |
| `co-provided`, `co-provided-line` | Provided interface: a ball joined to the provider |
| `co-required`, `co-required-line` | Required interface: a socket joined to the user |
| `co-port` | Interaction point on the border of a component |
| `cl-dependency` | A plain dependency when the interface does not matter |

## Package

| Element | Rule |
|---|---|
| `pk-package` | Folder shape with the package name; may contain packages or classes |
| `pk-import` | Dashed open arrow from the importing package: `import` (public) or `access` (private) |

An arrow states an allowed or real dependency. Say which in the text.

## Deployment

| Element | Rule |
|---|---|
| `dp-device`, `dp-node` | A node, drawn as a box in perspective, keyword `device` |
| `dp-environment` | A node that runs software, keyword `executionEnvironment`, nested in a device |
| `dp-artifact` | A deployable file, keyword `artifact`, nested in the node that holds it |
| `dp-deploy` | When the artifact is drawn outside: dashed arrow from artifact to node, keyword `deploy` |
| `dp-communication` | Communication path: solid line between nodes, labeled with the protocol |

Often wrong: software components drawn as nodes, arrows on communication paths.

## Diagrams outside UML

Database diagrams, timelines and sketches follow the layout, print and color rules of the
skill. Pick one notation, name it in the caption, and use it consistently. Database diagrams are
written in DBML (see the skill). A diagram that cannot be read in print is split by subject
area, each part repeating the elements it shares.
