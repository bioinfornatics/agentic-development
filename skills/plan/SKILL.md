---
name: plan
description: Defines software roadmaps, specifications, user stories and ready task graphs with acceptance criteria, dependencies and verification gates. Use when planning from established research, decomposing a user story into test-first tasks, or recording an approved plan in the tracker.
---

# Plan

## Select the action from the intent

Before planning, verify research coverage and freshness for the product purpose,
user outcome, current behavior and constraints relevant to the objective.
A clear request is not a substitute for research. If this baseline is absent or
a decision-critical gap remains, return the targeted prerequisite to Research;
for a phase-only request report that prerequisite rather than execute another
phase without permission. Reuse verified context and carry nonblocking assumptions
explicitly. Then resolve planning level, tracker and current write permissions.

| Intent / condition | Execute | Required result |
|---|---|---|
| Create or refine a roadmap | Define outcomes, success evidence, ordering and major dependencies; detail only the near-term frontier | Proposed or currently approved roadmap, with approval status and next outcome |
| Structure an epic or user story | Define capability or observable user behavior, Goals/Non-goals and requirement-derived criteria; for an epic, plan its adversarial review | Epic/US scope, relevant error paths, measurable NFRs and verification matrix |
| Turn research or a US into executable tasks | Decompose by independently reviewable result, assign exclusive ownership and prerequisite edges | Ready task graph with inputs, outputs, permissions, checks and task-ID-only restart context |
| Create or update tickets in the agreed tracker | Inspect existing issues, reuse matching work and perform only authorized writes; read back each changed issue | Actual IDs, verified fields/edges and next ready task; failed writes remain failed |

Use the workflow below for the selected planning level. Loading this Skill is not authorization
for tracker writes, Git operations, installation or production effects.

## Workflow

A phase report is the result of this Skill, not a file to find before execution.
Collect its facts during work; deliver them inline by default at the delivery step.
Save a report only with an explicit destination and permission to write, following
the common output contract loaded at that step. Required evidence inputs and tracker
updates retain their own gates; an inline response does not replace task truth.

Apply contracts before their governed actions, even before the step that links them.
Read a reference only when it is absent, incomplete or outdated in the active context.
Reuse identical copies from another Skill. The same ID/version with different content
is a conflict, not proof of identity; resolve it before the affected action.
A loaded marker or earlier read does not prove availability. After compaction, a new
session or worker, reload missing required instructions. After workspace changes,
recheck applicability. Reused authorization guidance never renews a permission.
This is an agent instruction, not a runtime cache.

1. [ ] **Verify planning inputs and authority**

   Read the objective and cited research context; verify coverage and freshness
   before planning. Missing decision-critical context routes to Research, not
   speculative implementation. Verify approval status and inspect root, branch,
   dirty files and dependencies; do not invent roadmap approval or accepted outcomes.

   Apply [the communication contract](references/communication-contract.md) before
   the first mutation and before preparing the first checkpoint or a Git/session transition,
   for ownership, transition, evidence and conditional UI reporting safeguards, not an
   up-front load of response templates. Apply these safeguards in standalone use too.
   Respond in the user's language. Verify tools and permissions; unavailable
   capabilities produce an explicit blocker, never simulated execution evidence.
   When acting as a delegated worker, use the coordinator's verified slice state; do not fabricate execution or acceptance.

   Before creating or repairing task descriptions or acceptance criteria, verify
   current scope and write authority. Conditionally Load `agentic-development:task-authoring`
   using the host's available Skill-loading mechanism (not a shell command), with
   established goal, scope, criteria, native tracker context and current authority.
   Reuse its guidance when already available and current; do not load both routes
   normally. If the optional capability is unavailable, apply contained
   [ticket authoring](references/ticket-authoring.md) directly and report direct
   reading, not activation; do not retry loading or block routine work on its absence.
   For routine reads, claims, progress updates or closure, do not load task-authoring.
   Resume this caller after verified ticket readback or an explicit proposal/error;
   retain this phase's scope, ownership, review and evidence gates.

   If the repository uses Beads, apply [the Beads integration](references/beads-integration.md)
   before choosing work or mutating task state. Run `bd prime` only when Beads context is missing or stale;
   retain task ownership, readback and phase gates;
   evaluate commit suitability after each confirmed closure without inferring Git authority.

   Apply [the authorization policy](references/authorization-policy.md) before
   resuming artifact claims or executing consequential actions; verify current
   permission for the intended action, not historical approval.

2. [ ] **Define the requested outcome and scope**

   Apply [the requirements baseline](references/requirements-baseline.md) before
   defining or changing scope, criteria, checks or verification, and before running checks.
   Resolve the approved task baseline; retain verified Goals/Non-goals, FR/GWT and relevant
   quantified NFRs without inventing targets; keep missing requirements explicit.

   Plan at the requested level: roadmap outcomes, epic capability, user story
   behavior or independently reviewable tasks. Define in/out scope, observable
   criteria and milestones; detail the ready frontier, not all distant work.
   Separate mock/local acceptance from installed-package,
   real-provider or production requirements. Keep open criteria visible.

   Apply the depth pass to the specification and to every epic, user story or task
   you draft (the [ticket authoring table](references/ticket-authoring.md#depth-pass)
   details it when you author tickets): state the outcome
   the request serves beyond its literal deliverable, the job in verbs, the practitioner methods and raw material,
   and for each decision-critical criterion an oracle other than the implementer or
   requester. Keep higher-altitude options and stretch targets as labeled proposals;
   they enter scope only when approved.

   When defining an epic, plan its adversarial review: fill the Epic review section of
   the specification template and, when tracker
   writes are authorized, create one epic review task blocked by every implementation
   task of the epic. Review completion is a condition for closing the epic; fixes it
   triggers join the epic plan through Iterate.

3. [ ] **Set verification and review gates**

   Apply [candidate identity](references/candidate-identity.md) before planning checks,
   freezing or comparing inputs or reusing evidence; include staged, untracked and binary inputs
   and explicitly defined output-only exclusions.
   For exact-candidate proof, use the contained [capture/validate/compare CLI](scripts/candidate_identity.py) with the [scope example](references/candidate-scope.example.json); consult the [manifest schema](references/candidate-identity.schema.json) and [manifest example](references/candidate-identity.example.json) when preparing or validating its JSON. Follow the candidate procedure above; equality is not acceptance.

   Apply [the review policy](references/review-policy.md) before setting or reporting
   acceptance/review requirements, before implementation, and before proposing or agreeing
   acceptance, judging or closing a task/US. Independence and closure requirements are
   set at plan time, before implementation; a missing capability does not waive them.

   Apply [the default judgment rubric](references/judgment-rubric.md) before agreeing
   acceptance unless an explicitly approved replacement is supplied. Record its
   version and the review-policy independence/closure decision in the plan.

   Select weighted or predefined small-task review mode before implementation; retain
   any user-required numeric score. Map each criterion to a test or observation and required capability. Include
   negative paths, cancellation/error states, regressions and risk-based security.
   Agree rubric identity/version, required independence and closure authority
   before implementation. Use proportional checks for a narrow task without
   claiming broader US or release acceptance.

   Specify before implementing. A user story or epic delivered by more than one task,
   or across sessions, needs a written specification; apply
   [the specification template](references/specification-template.md): goals and
   non-goals, user stories pointing to criterion IDs, error and boundary cases,
   quality targets, decisions, test approach and open questions. For a single small
   task, its approved ticket criteria are the specification; the user or designated
   owner approves them, and until then ask one approval question and stop. The
   specification states behavior and decisions; file paths and code go in near-term
   tasks, since they change with every refactor while the agreed behavior does not.
   Build it from settled research and decisions; return any unsettled blocking
   decision to Research rather than invent it.
   Record the specification's approval status, approver and date where the tracker
   keeps durable context, and link it from every task that implements it; a drafted
   or proposed specification is not approval. A task is implementation-ready only
   when its specification is approved and its criteria are unchanged since approval.
   When a drafted specification awaits approval, present it with one approval question
   and stop; do not hand off to Implement until the user or designated owner approves.
   When the specification covers an epic or a user story, or the plan records
   specialist-decided assumptions, ADR candidates or nonblocking open questions, offer grill mode
   in that same approval question: approve, change, or grill it first. Also list
   depth-pass proposals in that same question, for any task size, so each is accepted or declined. A small task
   with clear criteria and no recorded assumption gets the approval question alone.
   The user decides whether to spend time on grill mode; never run grill mode unasked.

4. [ ] **Build the ready task frontier**

   Plan from verifiable roadmap outcomes to an epic capability, user-story behavior,
   then coherent tasks. US is a convention, not an assumed tracker type. Detail the
   next executable frontier; retain distant needs, risks and major dependencies.
   Size a task by the session that will execute it: a worker holding only its task
   ID can make one reviewable change and leave checks green before that session
   ends. File count is not the measure. The first task of a story is a
   tracer-bullet: the thinnest path that makes the story's outer acceptance check
   reachable, so later tasks extend a working path instead of assembling layers.
   If existing code obstructs that path, cleaning it up is its own task, ordered
   before it. When old and new forms must coexist while callers move, for example
   a configuration key read across the codebase is renamed, use expand-contract
   (parallel change) and model it as a dependency graph, not one task. The
   introduce task adds the new form beside the old. Migrate tasks move callers,
   each with a dependency on the introduce task and sized as above. One remove task
   depends on all migrate tasks and deletes the old form. Every one of these tasks
   leaves checks green; a migrate task that cannot means the introduce task is
   incomplete, so extend it, for example with an adapter serving both forms, and
   replan instead of accepting a red intermediate state. Do not split by function,
   file or phase mechanically.
   Identify the primary deliverable and exit criteria, then select the bounded ready
   execution frontier sufficient to produce it. Planning selects that frontier only;
   it grants no permission to create tickets, claim tasks or start work. A ticket is not
   active merely because it exists or has no blockers. Keep future needs coarse; do not
   turn a bounded delivery request into speculative detailed tickets.

   Create tasks only for the active epic and the next epic in line. Other epics
   hold goal, outcomes and rough scope with no child tasks. Write detailed tasks for
   a distant epic only when the user explicitly asks in the current request; that
   requested backlog is planning, not active work. Refine one batch ahead: detail
   the next batch while the current one runs, not the whole epic.

   For useful parallel contributions to this deliverable, name available inputs,
   separately verifiable outputs, dependencies, exclusive paths, proposed owners
   and the coordinator's integration/join. Only independently ready contributions
   belong in the concurrent group; dependent work waits for verified mandatory
   results. An assignment is not an observed delegate. Keep distant work coarse
   and avoid fixed task/concurrency quotas or delegation of trivial work.

   Present the problem, expected user change, observable success and open decisions
   before technical detail. Do not copy general work instructions into each ticket;
   keep task-specific execution inputs below the product explanation and use native
   tracker fields/shared-policy references for common metadata and procedures.
   For each task record: Goal; Parent outcome/specification; Scope and exclusions;
   Inputs and expected output; Observable acceptance/error paths; Blocking dependencies;
   Verification and public seams; Ownership and permissions; Durable context and restart.
   Research tasks instead state the question and evidence-producing deliverable.
   Distinguish parent hierarchy from dependency direction; bd dep add A B means A
   waits on B when Beads applies. A fresh session with only the task ID must be able
   to recover what, why, boundaries and checks. Fill gaps before declaring ready.

   Agree meaningful behavior seams before tests; reuse an already authorized seam
   without repetitive confirmation. For each guarantee, name the seam where a wrong
   result would be visible to its consumer: prefer a public seam the code already
   has, the outermost one that can still observe it. A new seam is a cost; add one
   only when no existing seam observes the guarantee, and say why in the task.
   For each product guarantee, identify a concrete incorrect behavior, independent
   oracle and cheapest valid check; record what the seam would detect and which it
   cannot. Plan distinct risk coverage, not one test per function, file or
   implementation variation. For each rule plan an allowed and a refused example,
   then only the cases the specification distinguishes; choose the seam level by the
   guarantee, a domain outcome for a rule or status and error code for a public API
   contract. Existing suite size is neither a preservation obligation nor a target;
   authorized rationalization may retain, merge, remove or replace checks without
   weakening acceptance. Prefer representative integration
   journeys plus cheap direct rule cases; justify expensive repetitions by a distinct
   risk/confidence question, budget and stop rule. Define required CI jobs and any
   approved time/cost target separately from local summed test durations; unknown
   end-to-end CI measurements remain unresolved, not inferred from parallel runs.

   Make each behavioral task test-first: its first step names the failing check
   (new or existing) for every criterion ID it owns, and its exit requires that check
   green. This test list (criterion, behavior, seam, oracle) is planned here; the test
   code is written in Implement, one test immediately before the code it drives, not
   all tests in advance. For each user story, name one outer acceptance check at the
   highest agreed seam that passes only when the whole story works; slice checks are
   the inner loop beneath it. Assign writing it to the story's first task, which the
   story's other tasks depend on, and making it pass to the story's last task.
   Deliver a criterion -> task -> check trace so every criterion has an owner and a
   check, and every task serves a criterion or a named verifiable deliverable.
   Propose a short ADR candidate (context, decision, reason) as a planning output
   when a choice is costly to undo (data model, public API, dependency, deployment
   shape), its rationale will not be visible in the code, and alternatives were
   actually weighed; skip it when any of these is missing.
   When criteria or tasks need a new or disputed domain term, or an ADR must be
   written, Conditionally Load `agentic-development:domain-modeling` using the host's
   available Skill-loading mechanism, with the question, sources and current write
   authority. If it is unavailable, keep the term or ADR as a labeled planning
   proposal and report direct reasoning, not activation. Resume this caller after
   its proposal or verified readback; use settled glossary terms in criteria and tickets.

   For the near-term implementation frontier, name the delivery mechanism (service,
   managed/self-hosted, runtime) and data/credential flow in the technical second
   layer, then ordered steps and a verified Read/Create/Modify/Preserve/Exclude
   file or asset map. Link common policies instead of repeating them; unknown
   architecture blocks execution readiness. Break work into coherent tasks with
   exact target paths, exclusive ownership, prerequisites and expected outputs.
   For distant roadmap outcomes, record needs, risks and dependencies instead;
   do not invent file paths, numeric targets, owners or approval. Multiple tasks/commits may share one
   branch. If an independent review slice needs a different branch, announce
   current branch fit, proposed base/name and permission before any Git action.

   Before declaring an individual ticket ready or approving a complete plan
   (including a roadmap-only plan), read [the Plan readiness review](references/plan-readiness-review.md)
   and apply its ticket questions to each ready ticket. Reuse
   task-authoring mechanics; this review challenges usability, not field count.

   For UI work describe objects and CRUD (or N/A), changed zones using +/~/-/=,
   an ASCII sketch and the real visual verification planned. A drawing is not
   a rendered proof. Resolve product/UX choices rather than invent approval.

5. [ ] **Prepare and verify the planning report**

   Collect planning report facts: checks, candidate identity strategy, permissions,
   unresolved decisions, rollback considerations and iteration stop budget. Deliver
   them inline by default; save only at an explicitly authorized destination.

   Create or update issues only when requested/authorized in the agreed tracker.
   Use the conditional task-authoring route above with the established planning
   baseline; do not repeat its procedure here. It must consolidate current solution/steps/files,
   preserve criteria/history and native ownership/edges, and read back actual writes.
   Supply Research's verified task-specific reading references, source identity,
   order and freshness/accessibility limits; do not invent saved resources.
   Retain planning scope, review requirements and verification proof. Distinguish
   parent hierarchy from prerequisites; report actual IDs and errors, or proposed
   tickets when writes are unavailable. Task authoring does not approve this plan.

   Before approving the complete current plan for execution, apply the global
   delegated challenge from the Plan readiness review linked in step 4. Review
   the whole graph, including implicit prerequisites; ticket readback never
   substitutes for this gate. With no worker capability (verified, not merely
   unused), run the challenge directly, record `direct, reduced independence`
   in report limits and proceed; ask the user only for a missing permission.
   Absence means the host's available tool list has no subagent or delegation tool; record that observation in report limits.

   Verify actual delegated planning completion, source identity and result locator
   before integration. Reconcile conflicts and retain unresolved decisions and missing
   proof. Failed or missing worker results remain provisional. Collect source-linked
   phase facts; source-only checks remain static, not acceptance.

   A previously authorized, unambiguous plan can proceed without a new ritual
   approval. Ask only as the decision autonomy rule of the communication contract
   allows, including for permissions not granted.
   Do not start code changes under unresolved blocking assumptions. Retain proposed commit boundaries and the plan-time independent review policy
   for the response drafted in the next step.

6. [ ] **Verify readiness and draft the phase response**

   - Verify the cited product-context baseline, requested planning level, scope and approval status; expose decision-critical gaps and carry nonblocking assumptions explicitly.
   - Check the planning artifact's criteria, verification matrix, review policy and next executable frontier; when tasks or tickets are in scope, verify inputs, outputs, dependencies, ownership, permissions and restart context. Read back actual tracker writes when applicable; distinguish proposed tickets from created ones.
   - Prepare the immediate next action and blockers; collect verified reading pointers and permissions for any proposed handoff; format them after the output-contract application below.
   - After investigation and before drafting any user-facing phase response (including blocked or unchanged results), apply [the common output contract](references/common-output.md) and [this phase's delivery contract](references/requirements-output.md); apply their checklists and selected delivery form (compact when eligible, otherwise five-section report).

   Apply [the commit report](references/commit-report.md) only for a proposed,
   performed, failed or externally observed commit. Apply
   [the session report](references/session-report.md) only for planned session end,
   explicit wrap-up or recommended context transition. The common communication
   contract governs these checkpoints; combine overlapping reports without duplication.

   After reading delivery guidance, draft the response and, at an actual handoff,
   the fenced YAML state card and copy-ready restart prompt.

7. [ ] **Execute the handoff or stop**

   Execute the next phase only when it belongs to the user's requested workflow and
   current scope/permissions cover its actions. For a phase-only request, return the
   phase result and proposed handoff, then stop; do not expand the request by loading
   or executing a new phase. If continuing is authorized, apply the routes below.

   When a task is ready and implementation is authorized, Load `agentic-development:implement`
   with its verified ID/context, scope, criteria, public seams, owned paths, checks and
   review policy. For an unresolved technical prerequisite, Load
   `agentic-development:research` with the specific question. When the user accepts the
   grill offer, Load `agentic-development:research` with the drafted specification and
   its recorded assumptions for grill mode; that acceptance is an explicit request, even
   after a phase-only request. Plan then revises the specification with the settled
   decisions and will re-present the revised specification for approval, offering grill
   again only if new assumptions were recorded. For roadmap-only
   work, return the planning artifact and next ready task; do not start implementation.

   Use the host's available Skill-loading mechanism; these identifiers are not shell
   commands. If loading is unavailable, read the selected bundled SKILL.md and its
   required contained references, and report direct reading rather than activation.
   Pass a copy-ready handoff if execution cannot continue in this context. State the
   specific missing input, permission or capability, who can supply it when known,
   and the next executable action. Do not merely say "blocked" or "continue later".
