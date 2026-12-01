# Readable and restartable task tickets v1.6.0

Contract ID: agentic-development/ticket-authoring
Contract version: 1.6.0

Apply before creating or repairing task descriptions or acceptance criteria in any
agreed tracker; apply the Beads bridge when relevant. This is authoring guidance,
not an enforcement engine or permission to mutate tickets.

## Contents

- [Author and verify](#author-and-verify)
- [Depth pass](#depth-pass)
- [Concrete execution frontier](#concrete-execution-frontier)
- [Consolidate updates](#consolidate-updates-do-not-append-competing-specifications)
- [Readability gate](#readability-gate-before-writing-and-after-readback)
- [Description template](#description-template)
- [Acceptance scenario template](#acceptance-scenario-template)
- [Filled example](#filled-example)
- [Readiness checklist](#readiness-checklist)

## Author and verify

1. Inspect existing work, parent outcome, requirement sources, owner and blockers.
   Reuse matching tickets. Write a title with a verb and specific outcome, not
   "Improvements" or an implementation detail that hides the user/problem result.
2. Put Why first: observed problem, affected user, impact and desired value. Use
   short sections/bullets, one idea per paragraph; separate facts from assumptions.
   Explain the situation and what the reader will be able to do or understand
   afterward, before naming architecture, storage or fixtures. Use plain language;
   explain necessary domain terms. A commit or prior decision is context, not the problem.
   Do not paste operational preambles, transcripts or circular justification.
   Do not invent an end user for technical/non-behavioral work: identify the
   affected maintainer/system, concrete difficulty and verifiable deliverable.
3. Bound one independently reviewable result. Identify its primary outcome and exit
   criteria, or its bounded contribution to the current primary deliverable. Several
   ready tickets are choices for a coordinator batch (see below); selection alone
   does not start them. Split when outcomes need different
   prerequisites or acceptance decisions, not by file or phase mechanically.
   Technical detail comes after the problem, expected outcome, limits, success
   criteria and open decisions. How describes the approach; acceptance criteria describe results, not
   implementation steps such as "edit three files". Detail only the ready frontier;
   do not invent paths, owners, estimates, metrics or approvals.
4. For bugs, state current behavior, expected behavior, minimal reproduction and
   environment/version. A hypothesis is not an observed cause. If reproduction is
   unavailable, name the missing input and next probe, not a confirmed diagnosis.
5. Give each criterion a stable ID, source and check. Use explicit Given/When/Then
   with one observable outcome and relevant error/boundary cases. For non-behavioral
   tasks use a verifiable Deliverable/Check instead of fabricated user behavior.
   Define applicable NFR metric/approved target/unit/workload/environment/method.
   Before fixing purpose and criteria, apply the [depth pass](#depth-pass) at the
   ticket's level.
6. Record blocking questions as Decision / owner / readiness impact, with the next
   resolution action. Mark unknown owners/inputs explicitly. Resolve decision-critical
   gaps before readiness; block the affected work, not unrelated permitted work.
   Keep product decisions visible in their own section, not hidden in technical
   vocabulary or presented as settled implementation details. State which work
   can proceed and which depends on the answer; do not invent command names,
   output formats or unavailable functionality to make a ticket look ready.
7. Store current specification in the description, canonical criteria in the
   acceptance field when available (otherwise in the description), results in
   notes/comments, and status/owner/prerequisite edges in native fields. Never
   maintain divergent criteria copies. Dated notes contain criterion IDs, candidate,
   checks/results, limits and next action; use locators, not full logs or secrets.
   Distinguish planned work, selection, native claim and observed execution. A claim
   does not prove activity or a delegate launch. Reference actual delegate identity
   and observed status only when verified; do not invent workers or native states,
   or treat selection/claim as ownership-change permission.
   Do not copy general work instructions (authorization, review, Git or session
   procedure) into every ticket. Reference the applicable shared policy instead;
   retain only task-specific restrictions, review/evidence needs and exceptions.
   Keep the first restart action specific to this task, not a generic work checklist.
   Verify current facts against accessible sources before reusing technical starting
   points; mark stale or unverified facts and their readiness impact. Removing a
   promised feature or choosing a new storage contract is a scope change, not a wording repair.
   Preserve history; explain supersession in a dated note. Do not change criterion IDs,
   thresholds, scope, status or ownership merely to reformat; substantive changes
   need current scoped authority. Do not bulk-rewrite unrelated tickets or close parents.
8. Read back the rendered ticket and fields after authorized writes. Use the
   readiness checklist below. Readiness does not establish acceptance or closure.

## Depth pass

Ambition widens what is proposed and deepens how approved work is done; it never
widens what is executed without current approval. Apply this pass when drafting a
specification, when authoring any epic, user story or task, and when starting an
approved ticket, with its acceptance criteria as the measure. Answer only the
questions that apply; skip one with a short reason rather than padding the ticket.

| Lever | Question | Where the answer goes |
|---|---|---|
| Altitude | What outcome does this request serve beyond itself, and what would keep it true without repeated requests? | Why and expected outcome; a higher-altitude option or durable instrument (reproduction, logs, version-to-commit mapping) as a labelled proposal |
| Range | What is the deliverable as verbs (what it must let people or systems do), and which neighbouring fields' methods change the result (security, accessibility, operations, data, writing)? | Scope or checks when inside scope; otherwise a labelled proposal |
| Depth: method | What would a leading practitioner do here that the request does not ask, with which methods and instruments? | Approach and verification |
| Depth: raw material | Which rawest material would they start from instead of summaries: logs, data, transcripts, actual code and behavior? | Reading references and technical starting point |
| Depth: challenge | Which belief stated in the request is decision-critical and can be reproduced from that material? | Hypothesis with its deciding probe |
| Depth: oracle | What, other than the implementer or requester, will show the result is right: an executable check, real data, an independent judge? | The check of each criterion; a criterion without such an oracle is not ready |
| Depth: stretch | Which target would a leading practitioner aim for? | A stretch target labelled proposed beside the requested one |

An epic weighs altitude and durable instruments; a user story weighs range and the
job in verbs; a task weighs methods, raw material and oracle. Then write the
specification, ticket or first check to ask for exactly that depth, not a bigger scope.

- Use fields for their methods, not as personas: do what a security reviewer does to
  test the change instead of writing like one. No role play.
- An answer that would widen scope is a labelled proposal for the approver (the
  approval question or a follow-up ticket under current authority), not new work.
  Inside approved scope, prefer the deeper method when it fits the agreed budget.
- Do not call a target infeasible without a failed deciding probe; state what was tried.
- The pass grants no permission, invents no target, owner or approval, and adds no
  section when nothing applies.

## Concrete execution frontier

For implementation work, explain the delivery mechanism in the technical second
layer: named service or technology, managed versus self-hosted, execution environment,
and what code creates/configures versus what an operator/runtime injects or executes.
Spell out necessary domain abbreviations. For credentials or data, show the
producer → transport → consumer path and bootstrap/recovery boundary without values.
"Inject externally" or "configure securely" is not a complete How. Unknown provider
capabilities need a decision/probe, not an invented implementation; use a small
text diagram only when it clarifies the flow.

Detail the bounded ready frontier serving the selected primary deliverable, not
every distant roadmap item. Create tickets only for the active epic and the next
epic in line; other epics keep goal, outcomes and rough scope with no child tasks.
Detail a distant epic only when the user explicitly asks in the current request;
that requested backlog is planning, not active work.
Do not expand a bounded request into speculative detailed tickets merely to populate
a roadmap. Before calling an implementation ticket ready, provide a verified
file/asset map:

| Action | Required content |
|---|---|
| Read | Repository-relative existing path, relevant symbol/section, why, reading order |
| Create | Exact proposed path, responsibility, expected inputs/outputs; confirm no equivalent exists |
| Modify | Existing path and bounded change; identify shared-file coordination |
| Preserve | User changes, shared infrastructure/state, credentials and compatibility contracts |
| Exclude | Adjacent work owned by another ticket, with the relevant dependency |

Existing inputs must be inspected; distinguish inspected paths from suggested or
unavailable references. Proposed files are not existing assets or automatically
approved architecture. Resolve architecture/ownership prerequisites before fixing
new paths; use a bounded decision/research ticket when they are unknown. Non-code
or provider-side tasks name the exact documents/resources/operations instead of
inventing source files to satisfy the table. A broad folder list and "read the
repository" are not a restart plan.

Use ordered steps with an observable intermediate result and dependencies, not
an exhaustive script or generic phase boilerplate. The first restart action must
name its input, operation and expected result; "inspect inputs then implement" is
insufficient. Scope and estimated size follow one reviewable outcome; split when
bootstrap, runtime integration and production rollout require different inputs,
authority or acceptance. Do not duplicate all consumer implementations in a
foundation ticket. Choose task names that expose the delivered capability.

When useful independent contributions are relevant, keep their names, required
inputs, expected outputs, actual owners and integration/join prerequisites
recoverable through native fields or small resolvable references. Distinguish
proposed assignments from actual delegates; required live, failed or partial
contributions leave dependent work unready until their verified join, without
blocking other permitted batch work. Do not force delegation or add a universal
metadata block; the caller retains dispatch and integration procedures. A
coordinator batch may run several independent ready tickets with one task per
worker; one agent still works one ticket at a time.

## Consolidate updates, do not append competing specifications

Read the current description, criteria and native dependency edges before editing.
When a decision or audit changes the design, rewrite the affected current sections
into one consistent specification. Put dated findings, previous decisions and
execution history in notes/comments or a linked evidence artifact. Do not append
successive "architecture update" blocks that contradict How, exclusions or criteria.
Preserve prior history and stable criterion IDs; explain supersession, deduplicate
checks and obtain authority for substantive scope/target changes. Never silently
weaken acceptance or archive away evidence still needed to prove it.

Recompute prerequisite edges when scope changes. Keep native edges and text
consistent, reject cycles, and do not make architecture selection depend on the
implementation whose design it must select. Parent/epic hierarchy is not a blocker
edge. Record actual owner/claim in native fields; do not retain "owner unassigned"
boilerplate that contradicts the tracker. A new current user authorization may
supersede a ticket's historical planning-only grant for the bounded action;
verify and record it, without inferring deployment, rotation or Git permission.

## Readability gate before writing and after readback

A human unfamiliar with this conversation must be able to answer in a quick scan:
why, what replaces what, which service runs where, how data/credentials flow,
which files/assets change, what stays untouched, the first step and the success check.
Prefer a short summary, ordered implementation steps and a file table over repeated
policy paragraphs. Link common security/review contracts and specialize only the
risks of this task; never use a word limit to omit decision-critical facts.
Follow the project's content-language policy; otherwise author in the user's
language while keeping identifiers/API names exact.

If these answers are missing, repair the ticket before implementation or clearly
mark the exact unresolved input and its decision owner. Do not declare a roadmap
item execution-ready merely because it has no native blockers. Readback checks
meaning and contradictions, not only nonempty fields or a passing JSON schema.

## Description template

Preserve the required facts; combine headings for small tasks. Omit non-applicable
optional detail with a reason; do not leave unexplained placeholders. The product
questions come first; technical detail is a short second layer, not another work
protocol. Use native fields for owner, status, parent and prerequisite edges; when
unavailable, add a compact task-specific ownership/dependencies section below.

~~~markdown
## Why
<Who encounters what problem, in which situation, with what consequence/value?>
<Requirement source; observed facts versus assumptions>

## Expected outcome
<What the reader can do or understand afterward; one reviewable result>
<For non-behavioral work: concrete deliverable and who/what benefits>

## Scope and non-goals
- In: <covered outcomes and relevant environment>
- Out: <excluded behavior, including adjacent features not yet delivered>

## Acceptance criteria
<Canonical acceptance field pointer, or criteria here if no separate field>
<Observable situations/results; stable IDs, sources, errors and boundaries>

## Open decisions
<Decision / owner / readiness impact / next resolution action, or none>
<Which work depends on this answer? Unknown decision owners stay explicit.>

## Technical starting point
<Named service/technology, managed/self-hosted, runtime and data/credential flow>
<Ordered approach with inputs, prerequisites and observable intermediate results>
<Short verified approach, relevant paths/constraints and parent/specification locator>
<Proposal versus existing facts; task-specific restrictions or shared-policy pointer>

## File / asset map
<Read → Create → Modify → Preserve → Exclude; inspected inputs and proposed outputs>
<Decision-only/distant work: unresolved assets and exact resolving probe instead>

## Reading references
1. <required/supporting; root-relative file or canonical URL; section/symbol;
   reason; source identity/version, freshness/accessibility; inspected or unread>

## Verification
<Criterion ID -> check/seam and independent expected result>
<Task-specific review and evidence level: source, mock, installed or real; gaps>

## Restart
<First task-specific executable action, required input/prerequisite and expected result>
<Current observations and remaining work: canonical notes locator, not copied history>
~~~

If criteria live in a separate acceptance field, read the description and that field
as one ticket; do not duplicate or hide them behind a technical report. Necessary
execution metadata remains recoverable through native fields and resolvable references,
not repeated policy text in the product explanation.

Keep references small and ordered. Separate source, product/specification docs and
external references; explain each reading decision. Include canonical URLs for
local captures; mark ephemeral/local-only availability and source freshness.
Suggested unread references are not evidence. Do not auto-capture web content or
assume an installed package/current page matches a recorded source identity.

## Acceptance scenario template

~~~markdown
### <stable ID> — <behavior>
Source: <verified requirement/request>
Given: <state/data/preconditions>
When: <one action/event>
Then: <independently observable expected result>
Check: <test/observation and evidence level; not-run until observed>
~~~

For non-behavioral criteria use Deliverable and Check. Missing facts/proof remain
unresolved or N/A with reason, never passed.

## Filled example

Hypothetical ticket, not execution evidence. This example keeps one result narrow;
inline output and missing-destination behavior would need separate criteria if in scope.

~~~markdown
Title: Preserve the previous report when its destination already exists

## Why
A user saving a new report to an occupied destination could lose an earlier report
without choosing to replace it.

## Expected outcome
The user receives an explicit conflict message and keeps the earlier report intact.

## Scope and non-goals
In: saving to an existing report destination without overwrite approval.
Out: approved replacement, renaming, inline output and missing destinations.

## Acceptance criteria
### REPORT-1 — Preserve existing content
Source: This hypothetical task's no-implicit-overwrite requirement.
Given: The requested destination already contains an earlier report.
When: The user requests saving a new report without explicit overwrite permission.
Then: The earlier report's bytes remain unchanged.
Check: Compare the original bytes after the attempt; execution not-run.

### REPORT-2 — Explain the conflict
Source: This hypothetical task's explicit-conflict-message requirement.
Given: The requested destination already contains an earlier report.
When: The user requests saving a new report without explicit overwrite permission.
Then: The response identifies the occupied destination as the reason saving was refused.
Check: Inspect the response for that destination and reason; execution not-run.

## Open decisions
Exact conflict-message wording -> owner unknown -> decide before message-specific
assertions; REPORT-1 does not depend on that wording.

## Technical starting point
Locate the existing report-saving entrypoint; its path is not yet verified.
A conflict check is a proposed approach, not the acceptance criterion.

## Restart
Locate the saving entrypoint and a conflict-reproduction seam before implementation.
Native fields: owner unknown; no verified parent or prerequisite issue IDs.
~~~

"Add a conflict-check function" belongs in technical detail, not in Then. Do not
turn an uncertain approach into a product promise or mix future scoring/replacement
capabilities into a read-only/preservation result.

## Readiness checklist

- [ ] With only the ticket and its resolvable references, a new reader can explain
      the problem, expected change, how success is observed and what remains to decide
      without technical vocabulary or generic work instructions obscuring them.
- [ ] Limits precede technical detail; the task-specific starting point is short,
      current or explicitly unverified, and identifies where to start.
- [ ] Title/outcome and task size are coherent; bug facts/reproduction are separated
      from hypotheses when applicable.
- [ ] The depth pass was applied at the ticket's level: each criterion's oracle is
      independent of implementer and requester, and wider ideas are labelled proposals.
- [ ] Criterion IDs/sources map to independent checks; relevant errors/boundaries
      and approved NFR definitions are present, without implementation-only acceptance.
- [ ] File/asset map separates inspected inputs, proposed outputs, modifications,
      preserved work and exclusions; service/runtime and delivery flow are explicit
      where relevant, with ordered steps or an exact design prerequisite.
- [ ] Current sections are consolidated, criteria/history preserved, native owner
      and prerequisites consistent and cycle-free; no unblocked-but-undesigned readiness.
- [ ] Required inputs resolve; owner, parent/prerequisite direction, permissions
      and blocking decisions are explicit. Missing mandatory facts block readiness.
- [ ] The primary outcome or contribution and exit criteria are clear; the bounded
      ready frontier is distinct from distant backlog. Selection, claim and observed
      execution are not conflated; applicable contribution/join references resolve.
- [ ] Readback confirms fields/links, preserved history and unchanged criteria;
      first restart action is executable or names its exact prerequisite.
