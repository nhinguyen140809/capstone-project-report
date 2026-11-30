# Worked example

A bullet from the overview section of the proposed approach. The text is illustrative: check
the facts against the current report and the system before reusing any of them.

## Before

```latex
\item \textbf{Incremental intent.} Every run starts at the intent router, the first one
included. A message the user sends while the run works, or in a later run, is routed by it to
the node that should handle it.
```

## Problems

- "Intent router" is used before anything says what it is; the explanation comes four sections
  later.
- "Run" and "node" look like plain words but have special meanings.
- The heading names a mechanism instead of what the user gets.
- No example, so the reader cannot picture a message or where it goes.

## After

```latex
\item \textbf{New requests at any time.} The user can send a request at any point, for example
``Students must not book more than two rooms per week''. A request about the requirements goes
to the \term{intent router}, an agent that decides which step of the workflow has to act on it;
while the system is working, the request waits until the current step has finished. Here the
router sends it to the requirement engineer, the agent that writes the specification, which
adds it as a constraint. Every \term{run}, that is, every pass of the system through its workflow,
starts at the router, the first one included.
```

## What changed

- The need comes first, then the example, then the term, marked with `\term` in the sentence
  that defines it.
- "Node" became "step", the word this passage can use without explanation. "Run" is defined
  because later sections need it.
- The condition "a request about the requirements" was added: other questions are answered
  elsewhere in the system. A simpler sentence that dropped it would be wrong.
- The text is longer. A definition that saves the reader a search is worth its lines; a
  sentence that only repeats is not.
