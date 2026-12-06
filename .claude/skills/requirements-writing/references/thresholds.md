# Choosing the number of a non-functional requirement

A number in a requirement is a decision of the team, so it needs a source that the team can
defend. Name the source in the `suggest` field of the `decision` note (CLAUDE.md, Missing
content) and never present the number as agreed or measured. This file says where a number can
come from and in which order to look.

## Why the web differs from a mobile application

A mobile application has to pass the review of a store, and the store sets thresholds that the
submission must meet. A web application has no such gatekeeper. It has published guidance: field
thresholds for page performance, perception limits for interaction, a conformance level for
accessibility. Nobody forces a team to adopt them, so the team picks one and says why.

## Steps

1. **Name the quality and the measure**: what is observed and in which unit. Typical measures:
   response time of a user action, throughput, time to restart after a failure, probability of
   unavailability, training time (Sommerville, Figure 4.5). If no measure can be named, the row
   states a pass/fail condition instead of a number.
2. **Choose the statistic and the load.** A mean hides slow requests, so state a percentile
   (the 95th for requests of a server) and the number of users or runs at the same time. A
   requirement without its load cannot be tested.
3. **Take the level from a source**, in this order:
   1. a published threshold for the same measure (table below);
   2. a limit of human perception or of the task, such as how long a user waits before the flow
      of thought breaks;
   3. a stakeholder need turned into a figure, such as how long a person accepts to wait, which
      the team answers;
   4. a figure derived from the design or from the expected load, such as the number of users
      the planned study or demonstration needs;
   5. a limit that bounds a cost or a risk, set by the team; the row says what it bounds;
   6. a measurement of the prototype, used only to check that the level can be reached and as
      the starting point of a loose first target, never as the target itself.
4. **Start loose.** A target that is later tightened costs less than one that is later relaxed.
5. **Make it verifiable**: the method (T, I, D, U), the tool and the load. When verifying a
   number costs more than the requirement is worth, use a pass/fail condition.
6. **Record and revisit.** The note names the source. After the first real measurement, confirm or
   change the number, and say so in the note.

A scale (the unit) and a meter (the way to measure it) are the two parts that Gilb asks of every
quantified quality, so a requirement that names both is complete.

## Published figures for a web application

| Measure | Figure | Source |
|---|---|---|
| Page loading, main content visible (LCP) | good: 2.5 s or less; poor: above 4 s; at the 75th percentile of page loads | web.dev, Core Web Vitals |
| Response to a user input (INP) | good: 200 ms or less; poor: above 500 ms; 75th percentile | web.dev, Core Web Vitals |
| Visual stability (CLS) | good: 0.1 or less; poor: above 0.25; 75th percentile | web.dev, Core Web Vitals |
| Feeling of a direct reaction | 0.1 s | Nielsen, 1993 |
| Uninterrupted flow of thought | 1 s; the user notices a delay but keeps the flow | Nielsen, 1993 |
| Attention kept on the task | 10 s; beyond it show progress and a way to cancel | Nielsen, 1993 |
| Perceived usability of the whole system | mean System Usability Scale score 68 | Sauro and Lewis, through Hyzy et al. (2022) |
| Accessibility | conformance level AA of WCAG 2.2 | W3C |
| Availability, error rate, run duration | no published figure: derive from what users need | Google SRE book, chapter 4 |

How the Core Web Vitals figures were chosen is itself an example to follow: perception research
gives a candidate range, then real sites show which candidate a well-built site can meet
consistently, and the 75th percentile is used because most visits (3 of 4) then meet the target
and outliers weigh less than at the 95th percentile.

## Rules from the sources

- Do not choose a target from current performance, because it can lock the team into a level
  that needs heroic effort (SRE book).
- Start from what users care about, not from what is easy to measure (SRE book).
- Prefer percentiles to the mean; the mean of 200 ms can hide 5% of requests at 3 s
  (Fundamentals of Software Architecture, chapter 6; SRE book).
- Keep few numbers, and tie each to a need (SRE book).
- A number that serves a limit of the design, such as a maximum of steps or attempts, says what
  it bounds; its value is a decision, not a measurement.

## What was read

| Source | State |
|---|---|
| web.dev, "How the Core Web Vitals metrics thresholds were defined" (updated 7 May 2025) | read on 6 December 2026; the values are the ones stated in the text of the Web Vitals article of web.dev (Walton) |
| Nielsen, "Response Times: The 3 Important Limits", from Usability Engineering (1993) | the excerpt on the site of the Nielsen Norman Group was read on 6 December 2026; the book itself was not |
| Beyer, Jones, Petoff and Murphy (eds.), Site Reliability Engineering, chapter 4 "Service Level Objectives" (2017) | read on 6 December 2026 |
| Sommerville, Software Engineering, 10th ed. (2016), Figure 4.5 | read in `papers/downloaded` |
| Richards and Ford, Fundamentals of Software Architecture, chapter 6 | read in the iceberg project |
| Gilb, "How to Quantify Quality: Finding Scales of Measure", Overload 70 (2005) | seen in a search result only |
| W3C, WCAG 2.2 (Recommendation of 12 December 2024) | the specification was read on 6 December 2026 for the meaning of Level AA; the laws that require a level were not read |

Cite one of these in the report only after reading it and checking the statement
(citing-sources).
