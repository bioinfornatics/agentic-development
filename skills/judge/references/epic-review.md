# Adversarial epic review

Use when the epic review task is the only open work of an epic. A deferred
implementation task must first leave the epic as an owned follow-up, its blocking edge
removed with current tracker authority; until then the review is not ready. This is
Judge's acceptance review for the whole
epic, not a new phase. It reuses the review policy, finding verification and candidate
identity already linked from Judge. Reviewers never edit the candidate, the tracker
or Git; acceptance is not closure authority.

## Contents

- [1. Assemble one review packet](#1-assemble-one-review-packet)
- [2. Dispatch three lenses in parallel](#2-dispatch-three-lenses-in-parallel)
- [3. Self-challenge each conclusion](#3-self-challenge-each-conclusion)
- [4. Record findings](#4-record-findings)
- [5. Consolidate, correct and decide](#5-consolidate-correct-and-decide)

## 1. Assemble one review packet

Read the epic specification and its Epic review section: acceptance criteria, key
assumptions, evidence that would verify or refute them and the epic base commit.
Build the epic diff from that base commit to the frozen candidate and bind it with
candidate identity; list unrelated merged changes, such as tracker snapshots, as
explicit exclusions. Collect verification results recorded by Test for the epic's
tasks and reuse one only when candidate identity shows its inputs unchanged on the
epic candidate; otherwise it is a missing check. A missing base commit, criterion or
result is a named gap, not an invented input: report it as indeterminate and name its
supplier (Test for a check, Plan for a criterion); Cycle routes the gap.

Give every reviewer the same epic brief, acceptance criteria, epic diff and
verification results, plus read access to the repository, tests, project documents
and tracker. Do not pass the builder's private reasoning or an expected verdict.

## 2. Dispatch three lenses in parallel

Launch three independent read-only reviewers in parallel, one focus each:

- **Code**: correctness, regressions, maintainability and gaps in test coverage.
- **Roadmap**: sequencing, dependencies, scope, and whether remaining work is
  correctly prioritized and tracked in the tracker.
- **Functional behavior**: whether delivered behavior meets every acceptance criterion
  across typical user journeys, edge cases and failure states.

Verify each reviewer's actual completion, candidate identity and result locator.
A reviewer that failed or did not finish leaves its lens provisional. Without a
verified subagent capability, run the three lenses yourself in sequence, record
`direct, reduced independence` and apply the review policy's epic acceptance rule.

## 3. Self-challenge each conclusion

Self-challenge is the reviewer interrogating its own conclusions; it is not the user
interview of grill mode. For each conclusion, ask the pointed question that would
break it, challenge its premises and look for evidence that could overturn it.
Resolve questions yourself from the repository, tests, project documents and tracker.
When an assumption depends on external facts, use web research with dated primary
sources. Seek supporting and contradicting evidence, and cite every source used.
Escalate to the user only as the decision autonomy rule of the communication
contract allows: information or a preference only the user holds, or a required
authorization that materially affects the outcome.

## 4. Record findings

For each finding record: severity justified by impact, the affected criterion or
assumption, supporting evidence with its locator, and the proposed fix or follow-up.
Mark every material claim that remains unverified, with the check that would settle
it. Apply finding verification before publishing a finding; keep observed and
inferred evidence separate.

## 5. Consolidate, correct and decide

Consolidate findings across the three lenses: merge duplicates, resolve conflicts
with the evidence and keep any unresolved conflict as a named uncertainty. Derive one
scoped verdict for the epic:

- `needs-correction` when a blocking finding exists: hand it to Iterate. Each
  blocking finding is a correction slice of the epic review task with Iterate's
  budget; its corrective work stays under the epic. After the repair, Test and this
  review rerun the affected checks and lenses only.
- `indeterminate` when mandatory evidence or required independence is missing.
- `accepted` when every acceptance criterion is verified on the frozen candidate,
  no blocking finding remains and every non-blocking finding has a proposed
  follow-up with an owner.

Reviewers and Judge never edit the candidate; Judge proposes follow-up tickets and
the coordinator creates them when authorized. An accepted epic review lets Cycle close the epic
under its closure rule; it grants no closure, merge or release authority itself.
