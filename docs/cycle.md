# Steering the development cycle

Choose a coherent slice: an outcome you can verify and resume independently. Do not create one task per file or per phase.

## Stages and their outputs

| Stage | Action | Expected output |
|---|---|---|
| Research | Establish product context before planning, then explore relevant sources | Purpose, users/outcome, current behavior, constraints, facts and unknowns |
| Plan | Define scope, criteria, ownership and verification | Executable plan, dependencies and permissions |
| Implement | Make the smallest coherent change | Explained diff, preserved work and targeted tests |
| Test | Run checks on the identified candidate | Commands, results, environment and limits |
| Judge | Compare evidence, requirements and standards | Verdict, findings, applicable score and independence |
| Iterate | Correct a defect or resolve a prerequisite | Bounded correction and evidence to rerun |

Begin every new development objective with Research, even for a clear request or familiar code. Research → Plan → Implement (RPI) prevents plans from relying on unchecked product assumptions. The coordinator chooses the next step and finalizes traceability. Reuse research only after checking its context coverage and freshness; reuse a plan that is still valid. Do not restart the whole cycle on every resumption, but do not skip a necessary check.

## Work one epic in batches

1. Keep one active epic across sessions; only you decide to switch it.
2. Pull ready work from that epic only, for example `bd ready --parent <epic>`.
3. Form the batch from all ready, independent tasks; the host's subagent limit sets its size.
4. Give each worker one task and its own files; the coordinator owns the batch.
5. Close or release every batch task before pulling the next batch.
6. When no ready task remains, refine the next batch through Research → Plan (a proposal; tracker writes need your authority).

## Develop with rapid feedback

For executable behavior:
1. Start from the approved specification or ticket criteria; for a story, see its acceptance check fail first.
2. Write or reuse one test at a public interface, just before the code it drives.
3. Observe a failure that shows the missing behavior or reproduces the defect (**red**).
4. Make the minimal correction and observe success (**green**).
5. Refactor inside the slice without changing behavior, then rerun the same tests.
6. Move to the next behavior and relevant regressions.

Expected results come from the requirement or an independent oracle, not the tested code. A documentation-format check does not prove agent behavior.

Write tests as living documentation: a reader who never opens the implementation should learn the rule from them. The name states the rule, the setup holds only the conditions that decide the outcome, one action runs, and the assertions show the result and its effects. For example, `test_site_without_approval_cannot_be_published` uses an authorized publisher, so the refusal can only come from the missing approval, and checks that the site stays ready.

Same branch is not a new test. Before adding a case that differs from another only in an input value, check that the code or the specification treats that value differently. A case the specification names but the code ignores is worth writing: its failure reveals a gap. See [test value](../skills/test/references/test-value.md) for the full rules.

## Read each stage's report

A short reply replaces the full report for a read-only or unchanged result, or for a small verified change confined to one source file and its tests, when there is no commit, handoff, judgment or session end. It still states the goal, result, evidence, changed paths and next action.

The full report uses five sections, in order:
1. **current goal {step: …}**: the outcome addressed and actual phase, with the verified task ID.
2. **roadmap position**: verified roadmap/epic/US references, a compact cycle visual, next action and blocker/status.
3. **modified files**: changed paths, or N/A when none changed.
4. **closed tasks**: confirmed closed task IDs, or N/A.
5. **explanation**: what was done and why, evidence, limits and next gate.

States such as blocked, done and loop again are not phases; keep them in roadmap position. Do not invent roadmap progress. If it is unavailable, say so and show known cycle progress only. For example: `Research [reused] → Plan [active] → Implement [pending] → Test [pending] → Judge [pending]`. The roadmap describes outcomes; the cycle describes phases. Explain nonstandard transitions with current proof or missing prerequisites. Labels remain fixed; values use the user's language. Preserve relevant Goals/Non-goals, criteria, checks and verdict in explanation. A blocked or unchanged result at a commit, handoff, judgment or session end still uses all five sections.

Read requirements before the actions they govern. Read the common output and phase delivery contracts after investigation, before drafting the response.

A proposed commit has no hash. A recommended session has not been launched. The report distinguishes modified files from files actually committed.

## Decide, ask and grill

Agents make routine decisions themselves. Before asking you, they check whether an experienced specialist could decide from the available context, sources and established practice; if so, they decide, state any assumption that materially affects the result and continue.
They ask only for information or a preference that only you hold, or for your authorization, with the most focused question, and keep working on what does not depend on your answer.

When Plan asks you to approve an epic or story specification, or a plan with recorded assumptions, the same question offers grill mode: approve, change, or grill it first.
Grill mode walks every open decision with a proposed answer until you confirm the list is complete; it never starts unasked, and you can request it at any time, for example *"grill this plan"*.

## Close an epic with an adversarial review

1. When tracker writes are authorized, Plan adds an epic review task that waits for every implementation task of the epic.
2. When only that task remains, Judge reviews the whole epic diff through three read-only lenses: code, roadmap and functional behavior; each lens challenges its own conclusions. The lenses run as independent subagents when the host offers them; otherwise the verdict stays indeterminate unless you waive that independence.
3. Each finding states severity, criterion, evidence and fix; blocking findings go through Iterate, and only the affected checks and lenses rerun.
4. The epic closes once its criteria are verified, blocking findings are resolved and every follow-up has an owner and a tracking item, and only with your closure authority.

## Aim higher without drifting
Agents apply a depth pass, adapted from Felix Rieseberg's [ambition tutorial](https://felixrieseberg.com/how-to-be-more-ambitious-a-tutorial-for-humans-with-models/), at three moments: when Plan drafts a specification, whenever an epic, story or task ticket is written, and when Implement starts a ticket, with its acceptance criteria as the measure.
They ask what outcome the request serves, what the deliverable must let people do, what a leading practitioner would do and with which methods, which raw material to start from, and what other than themselves will show the result is right.
A deeper method or a stronger check inside the approved scope is simply applied. A wider idea, such as a durable instrument or a stretch target, comes back as a proposal in the approval question or a follow-up ticket; nothing outside the agreed scope is built without your approval.
For example, for *"fix this crash"* the agent reproduces it from the real crash report, proves the fix with a test that fails first, and proposes a follow-up to keep the app crash-free.

## Judge and correct without changing the rules

Freeze the candidate and criteria before judgment. Tests are evidence, not acceptance. Required but unavailable independence remains a limit. Choose the scoring mode before implementation; a requested numerical score does not disappear because the task is small.

Correct the most precise defect, then rerun its checks and regressions. Keep evidence that remains valid; invalidate evidence whose inputs have changed. Do not lower a threshold or remove a test to obtain success. The default budget is three authorized attempts; waiting and diagnosis do not consume an attempt. When blocked or out of attempts, stop and prepare the handoff. Close only the scope actually verified and authorized.

See [how the Skills chain together](skill-flow.md) for the routing map.

Next: [manage tasks, commits and sessions](integrations.md).
