# Batch coordination

Read this reference when working the active epic in batches, claiming or dispatching
batch tasks, delegating to workers, using integration-branch batch mode or integrating
worker results. It is part of the cycle Skill; the cycle workflow steps still apply.

## Active epic and batch

Treat roadmap outcomes, epic capabilities, user-story behavior and executable tasks
as different levels. Keep distant work coarse and detail the ready frontier only.
Keep exactly one active epic across runs and sessions; an epic may need several runs.
Pull work only from its descendants (`bd ready --parent <epic>`). Switch the active
epic only on an explicit user decision, never because another epic has ready work.
Work in progress is the active batch: only its tasks are claimed or in_progress.
The coordinator owns the batch and each worker owns one task, not one phase or commit.
Give each task one primary deliverable and its exit criteria; each action or contribution
must serve it or follow an explicit authorized objective switch. Do not start
several tasks sequentially and leave them in progress: multiple active tasks
require actual active workers with distinct assignments, not intended delegation.
Distinguish planned/selected work, verified claims and observed execution in the
existing tracker/checkpoint; a claim alone proves neither a running delegate nor
permission. Keep contributions under their batch task unless independently resumable
outcomes require separate authorized tickets; no ticket per file or phase.
Before writes, verify that the task ID leads to goal, requirement, scope, dependencies,
checks and restart context. In Beads, parents express hierarchy, blocking edges express
prerequisites; claim is not a file lock. Repair missing task context, not a second tracker.

## Delegation and dispatch

Use delegation only if available and useful, subject to required isolation or
independence. Coordinator baseline verification and bounded questions from
sufficient available sources need no worker; deeper Research investigations
follow that phase's dispatch policy. Form the batch from all ready, unblocked,
mutually independent tasks of the active epic. Bound it only by the host's subagent
concurrency limit, never by a plugin cap. Dispatch one subagent per task with disjoint
writable paths; use an approved worktree only when tasks would collide, with current authority. For useful independent contributions with
ready inputs, available capability and exclusive writable paths, launch the ready
workers before awaiting their results. Record the dependency, capability, isolation
or proportionality reason when serialization is necessary; do not manufacture
parallelism by adding trivial work or splitting one coherent outcome.
Record actual invocation handles/worker identifiers and observed status separately
from proposed assignments; unavailable lifecycle evidence remains unknown, never
simulated. One coordinator updates each issue; workers return evidence unless a
distinct, currently authorized tracker responsibility was explicitly assigned.
Give each worker the objective,
acceptance criteria, contract, approved scope, input artifacts and exclusive
writable paths, as pointers to where they are saved; copy an item only when it
has no saved locator. Workers cannot coordinate implicitly. Parallel writers must
never share a file. Workers return result, exact changes, evidence, limitations
and next action; the coordinator integrates these, not their unsupported claims.
Name each contribution's required output and integration/join responsibility;
do not write a live worker's owned paths or begin work depending on its return.
Typical pointers, not copies: the task ID and, when saved, the research report,
specification and relevant commits; start each worker in a fresh context.

## Integration-branch batch mode

Integration-branch batch mode is optional and used only when the user requests
it or approves it for this epic; the default above stays non-mutating. It needs
current scoped authority for each Git action: creating the integration branch,
one worktree and branch per worker based on it, each worker commit, each merge
or rebase that brings the integration tip into a worker branch, merging each
finished worker into the integration branch, and removing each worktree. Each
worker confirms its base, implements its one task test-first and, when authorized,
brings in the current integration tip before returning. Merge finished work one
worker at a time, then dispatch any tasks that the merge made ready. The
integration branch is the candidate for Test and Judge. Never merge it into
the target branch or any protected branch, push it, or remove a worktree without
that action's own authority. A missing grant stops only the affected action and
falls back to the default.

## Worker integration

Verify applicable worker completion status, exact changes, candidate/evidence identity
and result locator before integration. Reconcile conflicts; failed or partial results
remain provisional, not accepted gates. Preserve valid proof and expose invalidated
evidence; source-only checks remain static.
Before dependent edits, checks or dispatch, join and verify the required worker
contributions, candidate identity and integration compatibility. A required live,
failed or incomplete worker leaves that dependent action pending; independent
authorized batch tasks may continue. Partial returns are not accepted inputs. Record
remaining worker dispositions rather than assuming completion or cancellation.
Do not pull or claim tasks outside the active batch until every batch task is
closed or released with a named blocker.
