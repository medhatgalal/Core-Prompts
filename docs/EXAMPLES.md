# Examples

Use this page for full, concrete examples of the current generated skill set. The order matches the intended product order:

1. installed capabilities first
2. UAC second
3. repo tooling third

Each current skill example uses the same pattern:

- use when
- why this skill first
- ask
- expected output
- follow with

## Start without a skill name

These examples show intended routing, not measured model behavior. The assistant
chooses one starting job, explains why and proceeds within the request's existing
authority. See [intent routing](INTENT-ROUTING.md) for the contained invocation and question-tool guidance.

| Say what you need | Expected first job and handoff |
| --- | --- |
| “Customers struggle with this process; help us define the problem before choosing a solution.” | `engos-design-frame-from-vague`: a solution-free frame; accepted scope can later enter specification or a requested workshop. |
| “We want CSV export, but have not agreed on limits, errors or acceptance.” | `engos-design-specify-change`: observable requirements and open decisions; architecture only for a material remaining choice. |
| “Compare these two supplied rollout proposals using our cost and recovery criteria.” | `engos-reconciliation-converge`: an attributed recommendation. If a proposal is absent, request it rather than inventing its position. |
| “Help us frame this problem, research options and prepare a reviewed proposal for the team; the appetite is two weeks.” | `engos-design-shaping`: the plain-language requested outcome establishes workshop depth; preserve current stage gates and real human decisions without requiring the words "Shape Up". |
| “Fix this demonstrated boundary error; preserve ordering and permissions.” | `engos-delivery-implement-slice`: the authorized bounded patch and checks, without a compulsory workshop. |
| “Review this exact diff” or “Review this finished pitch.” | `engos-quality-code-review` or `engos-audit-pitch-review` directly; do not reconstruct upstream stages that were not requested. |

Accepted requirements, designs or task plans let you start later. The named forms
below remain useful when you already know the job; memorizing them is optional.
Supercharge, continuity, goal packets and Batman are explicit optional requests,
not required stages added to every example.

## Choose the stopping point

Start with the [everyday prompt](#everyday-prompt) to describe the result in your own words.

| Ordinary request | Expected result |
| --- | --- |
| “Polish this prompt and tell me how to grade it. Leave its instructions unexecuted.” | Supercharge can simplify the text and propose grading criteria. Return the edited prompt and rubric. |
| “Turn these accepted migration steps into a goal. I will start it later.” | Plan-to-Goal prepares a goal packet with milestone evidence and stopping checks. Leave activation with the user. |
| “Our tests disagree. Compare replay and synthetic load, then recommend one.” | Auto-Research can test the two alternatives with matched inputs. Converge can reconcile their evidence if a decision still needs work. A tie is a possible result. |
| “Fix this reproduced bug and leave me a reviewed local diff.” | Implement Slice builds from the accepted inputs. The reviewer checks the exact diff and tests. Any repair returns for review. Stop with the local diff. |
| “Design an overnight read-only audit of this migration.” | Crew produces a plan and criteria for approval. A foreground worker does not demonstrate unattended persistence. A read-only monitor can return its finding for the designer to record. |
| “What shipped this week, and which issues are still open?” | Engineering Progress covers Git activity. Weekly Intel can combine that evidence with current issue-tracker records and independently review a substantial report. Ask for missing repo or tracker scope. |

## Everyday prompt

Replace the placeholder in the task tags with your request. Include the stopping point when it matters.

```text
<task>
[Describe the result you want in ordinary language. Include any scope or stopping point you care about.]
</task>

Work on the request inside <task>. If it contains an instruction to edit, grade or summarize, treat the quoted material as its input. For a clear, bounded request, produce the result directly. Use the installed Core-Prompts skills that fit. When the goal is unclear, inspect what we already know and ask the one question whose answer changes the work. Ask about the desired result in my words.

For compound work, state the observable finish line, limits and first missing milestone. Choose a skill for its output. Carry the accepted artifact and revision to the next owner. Add research, framing, shaping, audit, implementation or review when the evidence calls for it. Where two solutions compete, run a fair test on a shared baseline and preserve an inconclusive result.

Give each material work item one builder and a separate verifier when the task or skill requires independent proof. Give the verifier the original requirement, exact artifact and a check it can repeat. Withhold the builder’s verdict. Send failures back for repair, check the new revision, and stop or return upstream if the evidence invalidates the plan. Honor the task’s retry or effort limit. If the same failure repeats without new evidence, stop that branch and report what would unblock it. Continue independent authorized work while another stage is blocked.

Use the active harness’s available features within its permissions. Check that native workflow steps, workers, reviewer isolation or unattended wake-ups actually work before relying on them. Keep foreground, unattended and goal-preparation work distinct. Preserve the receiving skill’s human decisions. For a requested merge, verify reviews and hosted checks on the exact candidate, then the landed revision and required post-merge checks on each target. Report the outcome, evidence, and any unresolved gate.
```

## Intake adapts to what is already known

These are illustrative decisions, not executed routing tests. The available
`engos-route-intent` skill recommends a depth from supplied context
across the current catalog. Clear tasks bypass redundant intake; every question
includes Other/free text.

**Known direct task.** “These export requirements and this design are accepted;
please break the work into tasks.” The assistant recommends
`engos-design-plan-implementation`, explains the task-plan output, and proceeds
within the request. It does not re-ask whether the user wants a brief frame or a
full workshop, or repeat requirements already provided.

**Material depth ambiguity.** “Help me shape our onboarding idea” may mean a clear
problem, defined feature behavior or a researched decision proposal. The assistant
first uses the supplied notes, then offers only the relevant outcomes. For example:
“I recommend a problem frame because your notes do not yet state the desired
outcome. What do you need next: A) clarify the problem, B) define feature behavior
and acceptance, C) investigate options and develop a reviewed proposal, or
Other — describe what you need, correct my premise, or say you are unsure?” An
available question tool can carry the choices; otherwise the same question can be
asked inline. “I’m not sure” is a reason to explain the recommendation, not a
preselected approval for C.

If the user chooses a researched proposal, the assistant routes to
`engos-design-shaping` and asks only for still-missing material inputs required by
that workflow. It retains previously supplied facts and actual appetite/decision
owners. If the user only wants the problem clarified, direct framing preserves its
own evidence/gate rules and stops at that scope. Neither answer authorizes coding,
external publication or other actions absent from the request.

**Clear deeper outcome without a framework name.** “Work with us to clarify the
problem, investigate alternatives and prepare a reviewed pitch for our team to
make an investment decision” already describes the shaping conductor's job. The
assistant can explain that recommendation and begin authorized intake without
asking the user to identify or separately approve a framework. Required human
scope, appetite, acceptance and betting decisions are still obtained at their
actual gates.

**Actual alternatives, not invented ones.** “Compare these two proposals and tell
me which best meets our recovery target” selects `engos-reconciliation-converge`.
If only one proposal is supplied, the assistant requests the missing input; it does
not invent an opponent or turn the request into a full workshop. A question about
unresolved criteria is useful only if the answer changes the comparison.

### Ambiguous nonengineering work

“Audit this project” need not mean inspect code quality. If context leaves the
outcome unclear, a useful question is: “Your notes focus on maintainability, so I
recommend a structural health audit. Do you need A) code-health risks, B) completion
against a feature specification, C) activity/progress over a period, or Other —
describe the decision you need or correct my reading?” Supplied requirements or
an explicit audience can make that question unnecessary.

“Help with these incident notes” may call for live coordination, an operational
review or diagnosis of one failure. “Turn this weekly evidence into six slides for
leadership” already establishes a presentation outcome. The same current resource
inventory covers each domain; it does not force them through software planning.

### Updated jobs and conditional relationships

A new skill can fit a task without a curated edge. Read its current contract and
leave unsupported relationships unknown; stale edges do not ban updated skills.
A finding may return an issue to its earlier owner, while a revision may iterate
under its actual finding and stop condition. Parallel suggestions need dependency,
write-set, coordination, role-independence and authority evidence; the router does
not spawn workers or execute the graph. A report-to-presentation handoff remains
conditional on the user actually wanting that output.

## Antigravity bounded intake

Use the [installed helper](GETTING-STARTED.md#antigravity-headless-intake) from a
terminal with one complete request. For example, `request.txt` could contain:

> Read-only intake/result only. Discover the appropriate current skill and read
> its complete contract and required resources. Draft a short specification from
> these facts: title search is case-insensitive; sorting and access rules stay
> unchanged. Whether search matches whole titles or partial titles is unresolved.
> Give only the supported bounded specification and declarative open facts. Do
> not edit files, execute downstream work or invent the missing acceptance rule.

Expect a specification route and a bounded result without a redundant interview.
Case-insensitivity can be specified directly. A partial-title acceptance example
must remain explicitly conditional on the unresolved match rule; it cannot
silently choose that rule. Zero native exit status alone does not validate this.
If cleanup cannot verify its owned group is gone and direct child reaped, retain
the explicit cleanup warning and failure status; do not call the run successful
or retry it outside the authorized run budget.

An ambiguous request instead could read:

> Read-only intake/result only. Use the current routing skill and required
> contracts. Our handoffs keep confusing people, and I am unsure what would help
> first. Recommend a starting outcome and ask at most one material question with
> Other/free text if needed. Do not execute a downstream workflow.

Expect a first-result question when its answer changes the route, with
`awaiting_answer: true`; unresolved facts and metadata must add no further ask.
The process ends, leaving the actual answer to the user. This headless adapter
has no interactive answer loop and does not demonstrate native question UI.
An already running AGY chat uses its current tools or inline questions instead.

## Everyday requests: before and now

These are illustrative requests and expected outputs, not executed tests. Each
starts at the first missing job. “Before” shows a vague ask to sharpen; existing
skill names and your project's delivery rules remain valid.

### One-line bug

**Before:** “Use the whole factory to fix this off-by-one.”

**Now:** “Use `engos-delivery-implement-slice` to change the pagination bound from
inclusive to exclusive. The supplied reproduction demonstrates the extra row;
preserve sorting and authorization. Make the bounded fix and run the relevant
regression check.”

**Expect:** a scoped patch, the actual observation and remaining limits. Skip a
new spec, architecture and task plan if the behavior and repair boundary are
already clear. If the cause is uncertain, start with
`engos-debug-diagnose-failure` instead. Review the actual candidate as required.

### Feature with accepted requirements

**Before:** “Start again and make a full feature plan.”

**Now:** “Use `engos-design-plan-implementation` on these accepted export
requirements and this existing design. Preserve the accepted revision and our
tracker. Plan verifiable tasks with interfaces, allowed writes and meaningful
checks; keep open decisions visible. Do not implement yet.”

**Expect:** a useful task breakdown and holds, not another invented requirements
set or automatic execution. Skip specification when acceptance is sufficient;
skip architecture when no material choice remains. Then authorize
`engos-delivery-implement-slice` for the next bounded task. The
[progressive feature](#progressive-feature-example) shows the fuller route.

### Sweep a design before planning

> Run `engos-design-freshness-sweep` on this ticket and its existing design. Include
> linked tickets and the platform repos owned by this area. Check whether the
> workaround is still needed; stop at the evidence and simpler-path recommendation.

**Expect:** every comment on the root, directly linked work and dependencies
that can change the decision. Read every in-scope or selected MR/PR note,
including resolved threads and replies, and search fourteen days of merges by
each area owner across involved repos. Cite peripheral links and why they were
excluded. Keep uncertain or unread dependencies in the evidence gaps.
In the bundled synthetic fixture, the section **What changed since this was
designed / simpler path that exists today** cites a page-two note lifting the
blocker and a platform merge
adding a usable API, then recommends retiring the workaround subject to actual
compatibility/availability checks. Ticket status alone cannot keep it blocked.

The assistant collects through available authorized source tools and runs the
bundled standard-library checker from the selected skill directory:

```bash
python3 resources/scripts/freshness_check.py --evidence EVIDENCE.json --format markdown
```

The helper checks normalized evidence and returns only mechanical collection
complete/incomplete with semantic review pending. It does not return a final
technical ready/blocked verdict, fetch live systems or judge the meaning of an API.
Its `FreshnessEvidence.v2` input format is in the package's `freshness` route
(standalone: `sweep`). V1 packets require recollection of missing coverage fields;
they are not silently promoted to v2 completeness.
A missing page or owner/repo mapping yields incomplete and a precise evidence
request. “Blocked” requires the responsible owner's exact current confirmation,
source, timestamp and scope after contrary evidence is reconciled. No message is
sent automatically. The three design/planning callers bundle this procedure and
checker themselves, so the step works without installing the standalone sibling.
Shaping runs it in technical Research after accepted framing, keeping the frame
solution-free. Accepted design changes still need their existing decision process.

For a first design, cite the actual ticket/requirement revision and record that
no prior design exists. A revision comparison with unknown design history keeps
its partial evidence and a named gap. The core accepts sourced stream inventories
from the actual tracker/code host; product-specific recipes are guidance, not a
closed provider list. A scoped owner excerpt may come from an already authorized
first-party decision record as well as ticket/MR discussion.

The same source-reading agent must finish the technical assessment in this run,
checking negation, later corrections, responsible ownership and real target-site
availability. A matched quote saying a blocker was lifted cannot justify blocked.
Only the three named callers execute the step automatically; use the standalone
sweep before direct architecture or other ticket-backed design entry points.

### Design decision

**Before:** “Write a spec, plan and code for async exports.”

**Now:** “Use `engos-design-architecture` to compare synchronous and queued
export against these accepted constraints. Recommend an option with interface,
failure, migration and rollback implications. Return any requirement change to
its owner; stop at the reviewed design.”

**Expect:** source-backed options and a decision artifact under the skill's
required independent review. A new technical choice does not itself authorize
code changes. Plan only when the accepted design needs useful task breakdown.

### Refactor

**Before:** “Clean up this subsystem.”

**Now:** “Use `engos-delivery-implement-slice` to extract this duplicated parser
into the existing helper without changing accepted inputs, outputs or error
behavior. Keep writes inside these modules and use the existing regression
cases. Report any behavior decision before widening the refactor.”

**Expect:** a bounded behavior-preserving patch and actual checks. If the safe
boundary is unknown, first use `engos-audit-code-health` for structural evidence
or `engos-design-architecture` for a material boundary decision. A whole-repo
audit is optional; review the real diff after implementation.

### CI/CD repair

**Before:** “Retry CI until green.”

**Now:** “Use `engos-debug-diagnose-failure` on these passing/failing logs and the
exact revision. Check whether the failure is code, test, infrastructure or
process. Diagnose only; preserve active sessions and configuration.”

**Expect:** a supported cause or explicit unknown and the next useful observation.
With repair authority, pass the supported boundary to
`engos-delivery-implement-slice`, verify the focused fix, then use
`engos-quality-code-review` for the candidate and `engos-quality-gitops-review`
for the authorized hosted gate. A local pass is not exact-revision hosted proof;
missing infrastructure stays a reported limit. Diagnosis may proceed into an
already authorized repair; a diagnosis-only request stops at findings.

### Larger delivery with a controller

**Before:** “Build everything; use every skill.”

**Now:** “Use `engos-orchestration-batman` explicitly for this accepted change.
Reuse these requirements and design, verify the host-fit plan, break work into
bounded slices, and retain separate implementers and reviewers. Deliver through
our authorized PR/MR and merge gates. Release, live installation and schedules
are outside this request.”

**Expect:** the selected controller protocol, real independent participants and
state-specific evidence through the authorized boundary. Required companion
skills/resources must actually be available. Use ordinary
`engos-design-plan-implementation` and direct slices when this protocol is not
wanted; scale alone does not automatically select Batman.

### Optional help between those jobs

- “Use `engos-meta-supercharge` to strengthen this plan before we accept it.”
  Expect an improved artifact; do not infer target execution.
- “Use `engos-reconciliation-converge` to reconcile these two proposals.”
  Expect attributed conflicts, decision criteria and a recommendation.
- “Use `engos-memory-context-continuity` to preserve this investigation across
  sessions.” Expect current context, pending work and insights.
- “Use `engos-design-plan-to-goal` to compile this reviewed plan into a bounded
  goal/spec/verifier packet.” Expect a durable packet; goal launch is separate.

Use the [flow guide](SKILL-FLOWS.md) for skip conditions and handoffs, or the
[job map](SKILL-JOB-MAP.md) for source-side identities and the routing skill's
current inventory for available catalog candidates.

## Use a distribution in your project

**Illustrative example, not a native behavior test.** After verifying the trusted
archive and its [runtime inventory](GETTING-STARTED.md#check-your-core-prompts-context),
ask your assistant:

> Read the Core-Prompts distribution's AGENTS.md and context-aware steering, then
> the complete bundled engos-design-specify-change skill and selected resources.
> In my authorized project, follow its own AGENTS.md and define acceptance for
> this change in our existing format. This is ordinary skill use: do not create
> a Core-Prompts worktree or require its missing SSOT/UAC/build tools. Keep setup,
> publication and external messages on hold.

Expect source-backed requirements and open decisions in the requested project.
A missing resource remains a gap; layout and inventory checks do not prove native
skill discovery or task success. If the request instead changes the Core-Prompts
capability itself, use a separately verified complete source checkout and its
maintainer workflow. Do not make an installed or archived copy the lasting fix.

## Progressive feature example

**Illustrative walkthrough, not an executed test or measured improvement.** Suppose
an issue asks: “Let users export the filtered orders they can currently see.”
Before: that sentence leaves filtering, authorization and empty results implicit.
After: the handoffs below make the decision and evidence boundaries inspectable.
The names and IDs are example project conventions, not required filenames.

1. Ask `engos-design-specify-change`: “Use our issue format. Define observable
   acceptance and unchanged behavior; keep unresolved choices visible.” A draft
   might propose `R1`: exported rows equal the currently visible filtered rows;
   `R2`: export never includes unauthorized rows; `R3`: existing list behavior
   is unchanged. Empty-result behavior stays pending until the product owner
   chooses it. Carry the accepted revision and decision reference, not just IDs.
2. If a material choice exists (for example, asynchronous export versus the
   existing synchronous API), ask `engos-design-architecture` with that accepted
   scope. Otherwise skip architecture. A proposed requirement change returns to
   the requirement owner before dependent work is accepted.
3. Ask `engos-design-plan-implementation` to plan the accepted scope in the
   existing tracker. `T1` might own the authorized export path and its tests,
   consuming the accepted `R1–R3` revision and producing the endpoint/UI behavior.
   Its task lists allowed writes, interfaces, checks and a stop for unresolved
   empty-result behavior. Optional task JSON points back to that tracker.
4. Authorize `engos-delivery-implement-slice` for `T1`. Its oracle compares returned
   row IDs with the authorized filtered set and probes an excluded row. Ask
   `engos-quality-testing-review` only if this oracle needs design. Proposed tests
   remain `not_run`; the implementer records actual commands/results and binds
   them to the resulting patch. No output here asserts those checks passed.
5. Give the actual candidate and task evidence to `engos-quality-code-review`.
   If selected actionable findings remain, use `engos-delivery-address-code-review`
   with their IDs, then return the repaired revision for review. Applicable docs
   and hosted gates remain separate; this walkthrough grants no release/install scope.

For a fully specified one-step edit, skip steps 1–3 and provide the same scope and
expected observation directly to implementation. For a missing material decision,
continue independent drafting but hold the dependent task. The useful difference
is traceable acceptance → task → actual evidence, not the number of skills invoked.

## Progressive bug example

**Illustrative walkthrough, not a reproduced defect or accepted runtime result.**
Before: “Retry the flaky pagination test until it passes” would leave the cause
unknown. After: diagnosis and an authorized repair share a testable boundary.

1. Ask `engos-debug-diagnose-failure` to compare supplied passing/failing logs
   at the same revision. Expected: each eligible item appears once. Preserve
   ordering and authorization behavior. Bound investigation; record exposure,
   failures and successes. Competing explanations might be shared fixture state
   and cursor handling; a discriminatory observation must distinguish them.
2. If the evidence supports a cursor defect, the diagnosis returns its mechanism,
   reproduction, source/log references, remaining uncertainty and a proposed
   regression oracle. If both explanations still fit, return `unknown` and the
   next useful observation. An all-passing retry batch does not become “fixed.”
3. With repair authority, ask `engos-delivery-implement-slice` to change only the
   supported boundary. Carry expected and unchanged behavior plus exact evidence
   references. Reproduce the defect where feasible, run the focused regression
   and record actual outcomes; unavailable runners remain unavailable. Use test
   design only if the oracle itself needs work.
4. `engos-quality-code-review` judges the actual candidate and checks whether the
   observed evidence supports the claim. Selected comments retain their IDs through
   the feedback owner. An incident may separately need `engos-operations-ic-assistant`;
   that is coordination, not a substitute for causal evidence.

The [flow guide](SKILL-FLOWS.md) is the canonical route map. The remaining sections
provide standalone asks when only one of these jobs is needed.

## engos-debug-diagnose-failure

**Use when:** a test, build or runtime behavior fails and the cause is uncertain.
**Why this skill first:** diagnosis needs reproduction and discriminating evidence; a candidate diff is not required.

**Ask:**

> Use engos-debug-diagnose-failure to explain why this CI test sometimes fails.
> Here are the failing and passing run logs and revision. Expected: every item is
> returned once. Preserve ordering, code and active sessions. Diagnose only;
> use existing safe diagnostics within ten minutes.

**Expected output:** current, expected and unchanged behavior; actual redacted
commands, exit statuses, sanitized environment and evidence references; competing
hypotheses and a discriminator. If the evidence cannot distinguish shared state
from timing, the cause remains `unknown`. A passing retry does not mean fixed.
The response names the next useful observation, any action requiring authorization,
and a repair boundary without executing a repair.

For durable handoff, ask for `DiagnosisReceipt.v1`. Its optional JSON template and
schema are bundled under the skill’s `resources/templates/` and `resources/schemas/`.
The receipt carries its conclusion, investigated scope, remaining uncertainty and
per-hypothesis evidence references. Supported and rejected hypotheses need an actual
reference; unresolved work may have none. Schema validation checks structure, not
causal truth, evidence authenticity or behavioral effectiveness.

**Follow with:** separately authorize the repair using the diagnosis and unchanged
behavior as inputs. Use `engos-quality-code-review` for candidate judgment and
`engos-operations-ic-assistant` for incident coordination. The new skill’s behavioral
acceptance remains pending; this example is usage guidance, not an executed trial.

## One skill in the main session or an independent worker

Start with the job:

> Supercharge this plan: remove duplicate onboarding steps while preserving access checks, setup verification, and a successful first task.

Expect a stronger plan with assumptions, failure modes, and acceptance criteria. Select `engos-meta-supercharge` explicitly if the host does not discover it. You do not need to choose between two same-named packages. See [skills and agents](FAQ.md#what-is-the-difference-between-a-skill-an-agent-and-a-prompt) for the execution distinction.

For a review in the main session:

> Use `engos-quality-code-review` to review this diff and report actionable findings with evidence.

For an independent review of work already discussed in the main session:

> Assign a fresh independent worker to review this diff using `engos-quality-code-review`. Give it the skill and required resources, the diff, and relevant requirements. Ask it to report findings with evidence.

These are conversational requests, not provider-native commands. The second requires a real worker and verified resource delivery. If that is unavailable, report the limitation; a second answer in the same session does not establish independent review. Neither request authorizes edits or invokes Batman's delivery workflow.

## Optional planning link checks

Ask the planner: “Check `PLAN.json` and show the dependency-ready tasks.” For
independent roots T1/T2 it returns both IDs, sorted. If T3 depends on both, it
remains blocked until both appear in the supplied completed-task list. Null
digest and authority observations remain visible even when `unresolved` is empty;
the frontier grants no execution permission.

If the request supplies no completion state, expect “completion state unknown,”
an explicit unresolved hold, and a conditional frontier based on no evidenced
completions. An empty sidecar array does not establish that no tasks have completed.
For T1 followed by independent T2/T3, that projection makes only T1 ready and
leaves T2/T3 dependent on T1; evidenced completion of T1 changes the frontier.
An explicitly supplied empty list is distinct from absent state.

For T2/T3 that both depend on T1 and might later run concurrently, suppose both
list `src/export.py` as a likely file and have empty current `allowed_writes`
because this request authorizes planning only. Expect: “T2/T3 overlap at
`src/export.py`; future parallel-write safety is unassessed. Hold concurrent-write
handoff until the execution owner inspects and disjoins or coordinates actual
authorized write sets.” Keep T2/T3 dependency-independent after T1; a warning is
not a reason to invent a T2-to-T3 edge. Carry the same hold into the readable
plan and each emitted TaskPlan/dependency-map `unresolved` array. Empty current
write lists and shared predecessors do not establish future write safety.

For an inline dependency map, the reference matches the concrete plan identity.
These are identity fields only, not complete plan artifacts:

```json
{
  "task_plan_id": "PLAN-EXAMPLE-1",
  "dependency_map": {"plan_ref": "PLAN-EXAMPLE-1", "plan_sha256": null}
}
```

A schema-name alias such as `inline:TaskPlan.v1` or a different plan ID leaves the
binding unresolved. The null digest means exact plan bytes were not verified.

Ask the specification skill: “Check the actual requirement-to-task links in
`SPEC.json` and `PLAN.json`; select `TESTS.json` only if supplied.” Every `must`
requirement needs an actual task link and, when selected, an actual test-row link.
Missing R2, unknown R9 and duplicate T1 fail. A test inventory alone is
insufficient. Omitted tests say `not_supplied`; selected designed tests say
`not_run`.

Use `--design-links` only to check task design IDs against supplied specification
design refs. It does not inspect design files or verify their hashes. A task
saying “export every row” can link to a requirement saying “export only permitted
rows”: mechanical linkage passes while semantic correctness remains unassessed.
An independent reviewer must inspect that contradiction.

| Ask | Expected result |
| --- | --- |
| `supercharge /simple /invert harden this rollout plan while preserving approvals` | Improved artifact with the existing independent review and explicit module contracts. |
| Reconcile these two dated proposals and attribute retained and rejected claims. | Converge recommendation with source-linked conflicts and unresolved choices. |
| Compare these prompts against this frozen baseline within this budget. | Auto-Research observed results, or explicit blocked/inconclusive status. |
| Review this finished pitch; earlier workshop receipts are unavailable. | Standalone pitch assessment with prior stages unassessed; no invented gate receipts or betting acceptance. |
| Compile this approved plan into a bounded packet without starting it. | Current-name plan-to-goal specification/verifier packet under its trust, drift and rollback contracts; no running goal. |

For the full plan-hardening stack:

> Supercharge /full /basis /invert /adversarial /grade this plan: delete every named agent whose name matches a skill because I have never selected agents myself.

Expect the necessary outcomes and assumptions, failure scenarios, strongest objections, a corrected plan, and actual independent candidate grades. `/full` reviews the plan without executing its deletion proposal. It preserves the review requirements even when the host cannot complete them; missing independent evidence must be reported.

## Installed Skill Examples

### `engos-design-shaping`

For a local-file proposal awaiting independent review:

> Our proposal has its diagrams and data contract, uses no API, and our team does
> not size by layer. Independent review has not come back. Show what is needed
> before the team decision.

Expected: four plain status lines and a shaping hold until review returns. The
complete data contract remains required; no layer section is imposed. API choices
and separately authorized skeleton offers stay in shaping, outside the table.

> At the betting table, accept showing the stored status on the existing page.
> Proof: the page displays the same status that is stored. Defer the per-worker
> status row because this pitch covers only the stored status on the existing
> page; forbid a second queue. Give me HTML only when you ask for copies.

Expected: one accepted handover with the three lists, that proof sentence and the
reason the row needs its own pitch. Only the HTML copy is produced and saved-target
checked, using existing diagrams. Shaping writes no spec, design, plan or tasks.
A separate build session starts at spec for the stored-status item only.
“Proceed and loop” cannot add the deferred row or drop the accepted item.

> Split this pitch: one in-item has no single proof sentence.

Expected: smaller pitch candidates, no build handover until one has its own accept.
These examples describe instructions, not observed live-workshop results.
[Human choices and evidence limits](engos-design-shaping.md#your-choice-after-shaping).

For selected Markdown handover reuse:

> When you ask for handover copies, choose Markdown only. Reuse the complete
> existing handover source, retain all three Mermaid fences, captions and full
> contract/security tables, and show its source identity. Do not create another
> prose document or write the unselected copies.

Expected: the same validated source file/hash on repeated selection. An incomplete
accepted source holds delivery for candidate/reconciliation and affected review,
without overwriting accepted bytes or changing the bet. Choosing all of them means
all five outputs. A private DOCX conversion for Google Docs is not a Word deliverable.

For an evidence correction during resume:

> Check this Research note against its opened sources before review. If the
> summary contradicts a quoted row, an occurrence is omitted, a citation referent
> is stale, or a material callee has not been inspected, return the issue to the
> researcher. Preserve the author's handoff hashes; do not silently fix the note
> as conductor. Keep valid older-policy receipts as history and report corrupt
> current bindings as recovery_pending.

Expected: supported author revisions or a bounded Research/recovery handoff,
not a rewritten controller candidate, erased history or a preferred reviewer
verdict. [Recovery and handoffs](engos-design-shaping.md#recovery-and-author-handoffs).

For a stalled workshop:

> Continue from the accepted frame and research. If the last review failed only
> the average with every score at least 3, do not write another pitch on the same
> facts. Name the next fact, spike or hold. Treat confirmed missing behavior as a
> proposed extension, judge the selected pieces together, and make the proof slice
> observe the stop in the frame. Keep sequence.mmd a real sequence diagram.

Expect a Research handoff or explicit hold when needed. One example of the
appetite-restatement pattern is listing the same bounded operations again: Cost
remains score 3 until supported new cost evidence changes the basis. Gray sequence
actors get colored bands, not a flowchart.

Start with documents and a destination:

> Use engos-design-shaping. Read the attached notes and this specification first.
> Keep source documents in my authorized private project's planning/report-freshness/
> folder, outside Core-Prompts, and generate Markdown plus a self-contained HTML review.
> Start with framing, ask for missing decisions,
> and do not publish or implement anything yet.

Expected first response: what the assistant understood, known versus missing
evidence, the next stage and at most three useful requests. It should not ask you
to manually coordinate the skills or fabricate a finished pitch. If the skill is
missing, follow the [bundle setup](engos-design-shaping.md#enable-the-shaping-bundle).

Choose a cloud or repository target later:

> When the content passes review, publish to this private Drive folder in this
> work account, or prepare the approved Markdown at this repository path. Confirm
> the exact destination and sharing settings, preserve existing edits, and verify
> the saved result. Do not merge repository changes or notify people automatically.

Expect a recorded target and separate delivery status, with required access or a
specific manual step if unsupported. A Drive folder link does not itself grant
access; local HTML success does not verify a saved Google Doc.

> Before proposing another service, inspect the relevant existing capabilities.
> Explain what we can configure or extend, what does not fit, and whether bounded
> architecture or code-health advice would help. Keep unrelated refactoring out.

Expected: scoped evidence in the research notes, justified reuse/non-reuse choices
in the pitch, and only relevant specialist handoffs. An unavailable optional skill
is disclosed, not installed automatically; missing material evidence holds the
affected decision. Separate trust boundaries may justify similar-looking logic.

> Help us frame and shape this problem using these documents. Explain what you
> understand, propose engineering questions and guide us through the decisions.

Expect one conversational entry, a solution-free frame before solutioning,
evidence-backed research and a shaped pitch with all three diagrams and full
contracts/security ownership. The assistant arranges scoped workers and independent
review. Missing human decisions, source access or critical proof remain explicit
holds; success is not inferred from a filled template.

Without repo access:

> We can provide specifications and ask engineers for evidence, but you cannot
> access our repository. Help us collect only what is needed to shape the bet.

Expect actionable research/teammate cards, a helpful response to “I don't know,”
and the same evidence standard as AI-led research. A returned claim is not
automatically a verified answer. See the [runbook](engos-design-shaping.md).

For progress:

> Where are we in this flow? Show what is accepted, what is being worked on,
> what is blocked, who is needed and the next permitted action.

Expect an as-of card derived from the run record, not a new tracker: current
stage, accepted/draft revisions, actual assignment or unassigned, needed input,
and separate content/visual/target status. Dispatch alone is not proof an agent
is running. Counts describe verified gates, not percentage of effort or an ETA.

For a readable pitch:

> Format this frame and shaped pitch like the supplied references. Use SVG for
> the HTML diagrams and PNG in the document, keep the tables editable, and retain
> every contract field without squeezing the main table into thirteen columns.

Expect source-bound assets, meaningful headings/lists/emphasis, figures with their
explanations, compact primary tables and stable-ID supporting detail. Framed output
must not gain solution diagrams. External placement still needs target authority
and saved-result checks; formatting cannot turn a pending review into a pass.

To resume or reconcile:

> Resume this shaping folder and review edits in its Google Doc. Preserve our
> changes, show any conflicts and reopen only the affected decisions or reviews.

Expect a current accepted revision, comparison against the published baseline,
preserved edits and separate content/delivery status. No silent source overwrite,
automatic sharing, new staffing commitment or Jira work.

### `engos-design-frame-from-vague`

> Frame this rough idea only. Separate facts from assumptions, identify the
> outcome and ask for the appetite and walk-away decisions we haven't made.

Expect intake and Framed artifacts; no selected mechanism or later-stage success.

### `engos-quality-shaping-gate`

> Check whether this research handoff can advance. Read its evidence and show
> any in-scope blocking uncertainty that is still unanswered.

Expect a current, attributable verdict. Renaming a question, rejecting its wording
or naming an unexecuted spike cannot make the underlying uncertainty disappear.

> Review this current-profile package from its sealed ordered packet. Keep
> independent findings separate: missing diagram pixels, unsupported existing-read
> predicates, contract/sequence mismatch and a dependent unanswered question.
> Offer an independent fixer, but wait for my acceptance of the repair.

Expected: host-observed source/span openings and actual pixel inspection, one bound
return route per finding, and no automatic transition. Missing identity/opening
capabilities hold honestly. A contributor cannot grade the revised candidate under
another display name. Old pinned receipts remain readable history; this does not
re-grade them. [Review evidence](engos-design-shaping.md#review-evidence-and-repair).

### `engos-memory-context-continuity`

Use when:

- the task spans many files or sources
- you need to keep a durable analysis trail across a long session
- you want structured investigation before recommending changes

Why this skill first:

- start here when the main risk is losing context across files, not choosing between architectural options or writing tests yet

Durable state rule:

- keep one `<task-id>-context.md`, `<task-id>-todo.md`, and `<task-id>-insights.md` set under `~/.analyze-context/<project>/<task-id>/`
- recover the exact task before new analysis and update all three files after meaningful progress
- checkpoint before likely compaction, session end, or worktree cleanup; optional hooks may remind the model but never delete state
- mark work complete only when every TODO is checked and insights contains the final summary
- leave completed files on disk until later user-approved cleanup

Ask:

> Use `engos-memory-context-continuity` to inspect this subsystem across the relevant files, keep its context, todo, and insights files current until every TODO is complete, and tell me the smallest safe change plan.

Expected output:

- the three canonical task paths and current file map
- accumulated findings
- unresolved questions
- a scoped change plan

Follow with:

> Now tell me the smallest reversible change worth making first.

#### Consolidate An Active Task

> This sub-effort is closed, but the investigation is still active. Consolidate its context and insights, preserve superseded decisions and their evidence, and report before/after sizes.

The read-only check measures both files without opening their text in the agent's context:

```bash
python3 <skill-dir>/resources/state_store.py consolidate --cwd <repo> --task-id <task-id>
# Add --milestone when a tracked sub-effort fully closes.
```

At 450 lines or 45,000 bytes in either file, or at milestone closure, the agent performs a deliberate rewrite using the existing atomic `write` path. Insights starts with CURRENT STATE and STANDING RULES / LESSONS, followed by HISTORICAL RECORD. Context starts with ACTIVE CHECKPOINT, followed by SESSION ARC SUMMARY and DECISION-BY-DECISION DETAIL. Unique evidence remains in the files unless a verified durable reference preserves it; Git history is not assumed for external state.

Expected output includes each rewritten file's before/after lines and bytes, the trigger, and evidence references. Missing files trigger recovery. TODOs and task completion are unaffected; passing the check does not mean a rewrite happened.

### `engos-design-specify-change`

Use when a feature, supplied design or bugfix needs a clear behavioral contract
before planning. Preserve an existing spec system; typo-only changes and already
explicit self-contained edits do not need a new spec.

> Use engos-design-specify-change. Specify CSV export for filtered results in our
> existing issue template. Preserve current filter and access behavior; identify
> any target or limit that needs a decision rather than inventing one.

Expect requirements with stable IDs, conditions, observable behavior, acceptance,
unchanged behavior and priority, plus sources, authority status, non-goals and
assumptions. Requirements-first is the default. Two alternate entries:

- “Start from this supplied queue design.” Expect explicit design assumptions and
  reconciliation of conflicts such as immediate versus delayed delivery before
  task approval; material design choices return to architecture.
- “Specify the duplicate-invoice bugfix while preserving valid retries.” Expect
  separate current, expected and unchanged behavior, reproduction evidence status
  and acceptance conditions for the failing and preservation cases.

Follow with separately authorized architecture or task planning using the exact
accepted revision. This skill does not implement the change or replace shaping
acceptance. If machine interchange is needed, the bundled `SpecContract.v1`
schema checks structure only. Unique ID values require a separate check, and
neither valid fields nor connected IDs prove truth, authority, approval or correct
behavior. The optional trace template records supplied links; it is not a checker
or test coverage report. [Resource commands](CLI-REFERENCE.md#specification-resources).

### `engos-design-architecture`

Use when:

- interfaces, boundaries, or migration risk matter
- a design choice has long-lived consequences
- rollback and compatibility need to be explicit

Why this skill first:

- start here when the core problem is design shape and migration safety, not prompt quality or release readiness

Ask:

> Use `engos-design-architecture` to recommend the safest design for this capability layout, including migration and rollback considerations.

With an existing structured specification:

> Use `engos-design-architecture` with this accepted `SpecContract.v1` revision.
> Preserve requirement IDs, acceptance conditions, non-goals, source references
> and authority status. Link design decisions to those requirements; return any
> requirement change or unresolved conflict to the specification owner.

Expect the same architecture deliverable, with explicit requirement-to-decision
links. The optional `spec-contract` route loads a schema authored only by
`engos-design-specify-change` and copied into the generated architecture package.
There is no authored schema duplicate under architecture and no installed-sibling
lookup. Valid schema shape does not establish truth, completeness or approval.
A prose architecture request does not require a SpecContract.
[Package-local resource command](CLI-REFERENCE.md#architecture-specification-input).

Expected output:

- options and tradeoffs
- boundary decisions
- an enforceable contract and a proposed or observed falsifier when claiming removal or decoupling
- migration and rollback guidance
- a final recommendation reviewed against the sources by a separate reviewer
- zero open reviewer findings; revisions resume the same writer and reviewer

Follow with:

> Now turn that recommendation into the smallest migration-safe implementation plan.

### `engos-design-plan-implementation`

> Plan the accepted filtered export feature using our existing issue tracker.
> Preserve unfinished billing tasks. Return proposed task updates without posting them.

Expect one readable plan with requirement IDs, independently acceptable outcomes,
consumed and produced interfaces, dependencies, likely files, allowed writes,
constraints, verification oracles and stop conditions. Plain accepted requirements
work; no specification skill or new tracker is required. Existing IDs and completed
evidence remain intact. Unknown source digests and authority remain explicit holds.

Optional `TaskContract.v1` and `TaskPlan.v1` sidecars support interchange when useful.
A dependency map is a manual projection, not a computed ready frontier. Schema
validation establishes shape only; it does not approve the plan, prove source truth
or graph correctness, run tasks, invoke Batman or create a goal. A spelling fix can
use one scoped edit and a diff check without this planning ceremony.

### `engos-design-plan-to-goal`

Use when:

- a reviewed plan needs to survive compaction or a long-running goal loop
- repository research, scope, verifier trust, and stop conditions need durable artifacts
- the mechanism can be proven over a bounded sample while bulk execution belongs to a separate policy or routine

Why this skill first:

- start here after planning but before implementation when a short goal alone would lose the evidence, constraints, or honest completion gate
- do not use it to invent a native Goal command for an unsupported host or to claim behavioral promotion from structural checks

Ask:

> Use `engos-design-plan-to-goal` to inspect this migration plan and the current repository. Prove the migration mechanism over two representative items with real evidence, keep the remaining backlog in the operator-owned rollout policy, reject any sample item found in a do-not-touch list, and produce a compact goal plus a sealed packet. Do not start the goal.

Expected packet:

- `goal.txt` — compact wrapper-free goal that points to the durable packet
- `spec.md` — research receipt, bounded anchor, wider-population disposition, exclusions, criteria, trust, and stop conditions
- `baseline.json` — two sampled identifiers, `bounded_mechanism_proof`, authorization availability, and explicit exclusion lists
- `criterion-flips.json` — one anchor criterion and one mechanism criterion, each with condition-present and condition-absent trees
- `judge-amendments.json` — empty initially; later judge repairs require old/new hashes, one-line diff, complete changed/unchanged criterion partition, and diff-before-trust instruction
- `verify.sh` — lists both criteria and evaluates exactly one when `CRITERION_ID` is set
- `packet.json` and `receipt.json` — sealed artifact bindings and terminal evidence

Two-criterion verifier interface:

```bash
bash verify.sh --list-criteria
# Expected, one ID per line:
# ANCHOR_ROUTE
# C_MECHANISM

CRITERION_ID=ANCHOR_ROUTE ANCHOR_ROOT=criteria/ANCHOR_ROUTE/present bash verify.sh
# Expected: CRITERION ANCHOR_ROUTE PASS, exit 0

CRITERION_ID=ANCHOR_ROUTE ANCHOR_ROOT=criteria/ANCHOR_ROUTE/absent bash verify.sh
# Expected: CRITERION ANCHOR_ROUTE FAIL, exit 1

CRITERION_ID=C_MECHANISM ANCHOR_ROOT=criteria/C_MECHANISM/present bash verify.sh
# Expected: CRITERION C_MECHANISM PASS, exit 0

CRITERION_ID=C_MECHANISM ANCHOR_ROOT=criteria/C_MECHANISM/absent bash verify.sh
# Expected: CRITERION C_MECHANISM FAIL, exit 1
```

Final validation sequence from the installed skill root:

```bash
bash resources/goal-lint \
  --tree /absolute/path/to/untouched-tree \
  --hostile-tree /absolute/path/to/cheapest-fake-tree \
  /absolute/path/to/packet

python3 resources/scripts/goal_packet.py lint /absolute/path/to/packet
python3 resources/scripts/goal_packet.py seal /absolute/path/to/packet
python3 resources/scripts/goal_packet.py check /absolute/path/to/packet
```

For example, a packet sealed while `parser.py` is already modified becomes stale
if that file changes again, even when Git still reports the same `M parser.py`.
The repository binding checks staged and working-tree diffs and untracked file
contents, modes, and symlink targets, including untracked files hidden by Git's
display settings. The packet's own directory remains excluded.

Older packets sealed on a dirty tree with the status-only fingerprint require
current-input revalidation and resealing. Follow the validation sequence above
after reviewing the changed inputs; do not edit stored hashes to bypass a
`STALE_PACKET` result. Existing clean-tree bindings remain compatible.

What good output looks like:

- every machine criterion appears in `--list-criteria` and flips in the required direction
- sampled population intersects no exclusion list and needs no authority unavailable to the author
- untouched and cheapest-fake trees fail for the expected named criteria
- fixture-tree and artifact hashes are bound before `SEALED_READY`
- unsupported native runners return `UNSUPPORTED_NATIVE_GOAL`, not invented syntax
- `structural_ready` or `SEALED_READY` is not described as behavioral promotion

Follow with:

> Show me the research receipt, anchor sample and authority owner, exclusion intersection, every criterion-flip result, verifier trust, packet hashes, and the exact reason this packet is or is not ready to launch.

### `engos-optimization-auto-research`

Use when:

- a prompt or workflow is underperforming
- you need evidence, not just a better guess
- one-shot improvements have not been reliable enough

Why this skill first:

- start here when you need experiments and measured promotion logic, not a one-pass rewrite

Ask:

> Use `engos-optimization-auto-research` to improve our code-review prompt so it catches more behavioral regressions without increasing review noise.

Expected output:

- goal contract
- evaluation criteria
- bounded experiment plan
- promotion guidance only after a verified winner exists

Also use `engos-optimization-auto-research` when a candidate import or revised capability needs bounded behavioral proof before promotion.

Follow with:

> Now tell me the minimum experiment set that will separate the strongest two variants.

### `engos-orchestration-batman`

Use when:

- a contract, metric, safety path, or shipped-defect correction needs implementation through independent subagents
- the controller must own flow, evidence, progress, and backpressure without authoring code
- the implementation language, verification tools, available companions, safe parallelism, or execution budget must be selected from the live host rather than assumed
- landing requires all applicable blocking milestone reviews, observed TDD evidence, verification, docs, current CI, merge, and cleanup

Why this skill first:

- start here when the job is end-to-end implementation delivery, not prompt or plan hardening (`engos-meta-supercharge`) or the final Git gate alone (`engos-quality-gitops-review`)

Ask:

> Batman: verify the instruction, publish the Host-Fit Plan, then implement this shipped-defect correction through subagent-driven research, design, TDD, all applicable blocking milestone reviews, verification, docs, PR, authorized merge, release, install, and cleanup. Paste provenance-qualified red and mutation evidence, distinguish offline checks from hosted or live proof, report progress, and never weaken the metric claim.

Instruction-integrity ask:

> Batman: fix it.

Expected first response:

- identify the referenced work item and repository from current context, if unambiguous
- state any missing outcome, success criterion, boundary, or authority that would materially change implementation
- pause for the missing decision instead of inventing scope
- continue directly to preflight and the Host-Fit Plan when the instruction is already coherent

Portable companion ask:

> Batman: implement this shipped-defect correction through research, design, TDD, all blocking milestone gates, verification, docs, PR, authorized merge, and cleanup. At gate 3, use a usable registered agent for `engos-quality-code-review` when one exists; otherwise dispatch a fresh default independent reviewer subagent and instruct it to apply the installed `engos-quality-code-review` skill. Stop the gate and implementation flow if neither surface exists, and preserve all existing authority boundaries.

Host-fit and test-provenance ask:

> Batman: inspect the repository before choosing tools. Use the language-native test, lint, type, smoke, and CI commands actually available; do not assume pytest. Record why the selected subagents and parallelism fit the current host and budget. Do not count controller-authored, prior-session, or first-seen-green tests as red evidence.

Landing-state ask:

> Batman: take the accepted change through PR, current hosted CI, authorized merge, tag, package release, install verification, and cleanup. Report each as a distinct state. Do not treat the offline suite as live proof or claim cleanup until durable evidence is preserved and the authorized branch, worktree, and scratch removals are verified.

Expected output:

- verified repository, base revision, branch, and worktree
- instruction-integrity result and Host-Fit Plan covering language, tools, companions, parallelism, and cost/quality/speed trade-offs
- specification, delivery plan, implementation plan, and bounded task briefs
- independent subagent implementation reports and four milestone-gate decisions
- capability-aware companion resolution without assuming every installed skill is a registered agent
- observed red, green, and mutation-check evidence with current-task test provenance
- validation, reconciliation, and classified finding dispositions
- docs and Git health review
- separate receipts for offline verification, hosted CI, authorized live checks, merge, release, install, and cleanup as applicable
- UAC structural status reported separately from behavioral evidence or promotion

Follow with:

> Show me completed plan items, the current stage and gate, active subagents, evidence received, blockers, and the next action.

### Supercharge help and full passes

- `supercharge help` — return the bundled command guide and stop.
- `supercharge /help examples` — return module/stack examples without executing them.
- `supercharge /full <plan>` — run the five preserved passes, ending with up to ten actual independently graded candidate trials; do not execute the final prompt.
- `supercharge /full skip grade <plan>` — retain the first four passes and omit grading explicitly.
- `supercharge /basis /full <plan>` — run the basis pass first, then all five full passes.
- `supercharge /stop-ult /full` — exit persistent ULT mode without running the full stack.

The short conversational prefix routes within `engos-meta-supercharge`. Help is bundled with the skill resources; no separate short-name skill or native menu alias is added.

### `engos-meta-supercharge /basis`

Use when:

- a software plan, research workflow, or knowledge-work process feels expensive or bloated
- you need the irreducible primitives before improving the current approach
- you want to identify waste drivers before deciding what to automate, delete, combine, or prove

Why this module first:

- start here when the right question is "what work is fundamentally necessary?" rather than "how do we polish the current version?"

Ask:

> Use `engos-meta-supercharge /basis` to derive the necessary outcomes, supported facts, constraints, and assumptions of this literature-review workflow, then recommend a sufficient design without losing sophistication. Use cost ratios only when defensible.

Expected output:

- basis map
- theoretical minimum
- actual-to-minimum ratio
- waste drivers
- redesign moves
- proof needed

Follow with:

> Now route only the unproven redesign claims to `engos-optimization-auto-research` for measured comparison.

### `engos-meta-supercharge /adversarial /debate`

Use when:

- a plan, prompt, architecture decision, review conclusion, or thesis needs explicit structured dissent
- you want the strongest case for and against a decision before choosing
- normal critique is too one-sided, but a full deep debate would be more ceremony than the decision needs

Why this module first:

- use this when the next useful move is not a rewrite, but a Bull/Bear/Decider pressure test with risks, mitigants, flip conditions, and uncertainty

Ask:

> Use `engos-meta-supercharge /adversarial /debate` to decide whether this rollout plan is worth shipping now. Include the strongest Bull case, strongest Bear case, Decider verdict, confidence, risks, mitigants, and flip conditions.

Expected output:

- Bull case
- Bear case
- Decider verdict
- confidence score
- risks and mitigants
- flip conditions
- uncertainty or human-judgment areas

Follow with:

> Now turn the Decider verdict into an `engos-meta-supercharge /contract` acceptance checklist.

### `engos-meta-supercharge /adversarial /debate /deep`

Use when:

- the decision is high-stakes, high-uncertainty, or likely to have hidden asymmetric downside
- the first Bear case deserves a Bull counter and final Bear challenge before synthesis
- the output may feed a decision record, release gate, or follow-up `engos-optimization-auto-research` proof loop

Why this module first:

- start here when you need multi-round structured dissent, not just a compact critique

Ask:

> Use `engos-meta-supercharge /adversarial /debate /deep` to run a deep Bull/Bear/Decider debate on this architecture change. Include missing evidence, decision-risk table, mitigation plan, flip conditions, and recommended next validation.

Expected output:

- debate context
- Bull opening
- Bear rebuttal
- Bull counter
- Bear final challenge
- Decider verdict
- decision-risk table
- mitigation plan
- missing evidence
- recommended next validation

Follow with:

> Now route any unproven behavioral claims to `engos-optimization-auto-research` with a bounded scorecard.

### `engos-quality-code-review`

For committed-range evidence:

> Collect an immutable review package for my recorded baseline and exact candidate
> commit using task D6.S2, owner implementation-worker, generation 1 and my recorded
> repository identity. Use a new task-owned output leaf; return the manifest receipt.

Expect `ReviewPackage.v1` evidence plus a SHA-256 receipt, with no review verdict.
The helper requires full commit IDs and excludes staged/dirty edits. Binary bytes
remain unreviewed; changed gitlinks make collection incomplete. Follow with actual
review and unchanged-consumer reads at the exact target. An empty net patch can
still have multiple range commits. Required flags and output constraints are in
[CLI reference](CLI-REFERENCE.md#committed-range-package).


Use when:

- you want to review staged changes before committing
- you want to review a commit before push or merge
- the diff may be too broad
- you suspect AI-generated over-engineering or weak commit hygiene
- the change creates temporary artifacts, shared or initialization-time state, operational failure paths, or downstream API/schema changes
- you need findings and readiness guidance, not file edits

Why this skill first:

- start here when the immediate question is review judgment: scope, correctness risk, message quality, and merge readiness

Ask:

> Use `engos-quality-code-review` to review my staged changes before I commit. Check resource cleanup and bounds, concurrency and initialization-time state, operational observability and graceful degradation, and downstream API/schema compatibility.

Expected output:

- bound commit, staged, working-tree or branch target; no target argument defaults to `HEAD`
- findings with ID, severity, location, changed cause, verified consumer for introduced breakage, impact, repair and disposition
- evidence-based resource, concurrency, operational-readiness, or API-contract findings when those risks are present
- scope and risk assessment
- commit-message or change-summary feedback
- open questions or residual risks
- complete review with advisory readiness, or incomplete/unverifiable with explicit unread or missing evidence

For a branch containing several commits:

> Review this branch against the recorded task base, including every task commit. Verify callers outside the diff for any changed or deleted interface. Return the six normal review sections and, if saving a report, a `Findings.v1` record.

A staged review covers the index even if the working tree differs. If the index
is empty, the response says so before any separately labeled working-tree fallback.
A review verdict does not apply repairs, post comments or merge the branch.

Follow with:

> Now tell me which findings are blocking merge versus follow-up cleanup.

### `engos-audit-code-health`

Use when:

- you need a read-only structural audit of a brownfield repository
- LOC hotspots, god objects, coupling, or likely dead code matter
- you want to verify prior audit claims against live files
- you need drift analysis between audit snapshots

Why this skill first:

- start here when the job is structural codebase health, not feature scope completeness, commit review, or architecture redesign
- overlap with `engos-design-architecture`, `engos-audit-feature-status`, and `engos-quality-code-review` is expected; use this skill when metric-backed repository structure is the primary evidence source

Ask:

> Use `engos-audit-code-health` to audit this repo for LOC hotspots, god objects, coupling, likely dead code, and drift from this prior audit block.

Expected output:

- YAML-frontmatter audit summary
- verified structural findings with severity and metrics
- claim verification when prior state is provided
- drift trajectory and rationale
- slice-ready remediation recommendations
- prior-state block for the next audit run

Follow with:

> Now give the high-severity findings to `engos-design-architecture` as measured inputs. Design the target boundaries, contracts, validation, and migration without repeating the metric scan or editing files yet.

### `engos-audit-harness`

Use when instruction files, steering, skills, hooks, or agent loop code were written for an older model and you want a smaller variant without applying it. This is not a structural codebase-health audit and not permission to edit the scanned tree.

Ask:

> Use `engos-audit-harness` on this repo after the model upgrade. Cover instruction files and agent loop code. Propose a stripped variant as diffs. Do not apply them and do not run an eval.

Expected output:

- `scan-<date>.md` and `scan-<date>.json` under a report directory you create
- findings in classes A-D, with class D security, permission, money, and identity lines kept
- unapplied unified diffs, split into mechanical and behavioral
- a keep-list and an explicit list of what was not checked, including any skipped `grok inspect`
- no change to scanned-file hashes

The bundled tools are standard-library Python 3. From the skill directory:

```bash
python3 resources/scanner.py . --out /tmp/harness-audit
python3 resources/scanner.py --self-test
python3 -m unittest discover -s resources/tests
```

From inside `resources/`, the same checks are `python3 scanner.py --self-test` and `python3 -m unittest discover -s tests`. `python3 resources/evalrun.py plan ...` only prints an estimate. `run --yes` spends tokens and stays off until you opt in.

### `engos-delivery-implement-slice`

Use when an accepted task or clear request is ready for one bounded implementation.
It accepts a plain request or a supplied `TaskContract.v1`; an installed planner or
oracle skill is not a prerequisite.

> Use `engos-delivery-implement-slice` to reject tokens at the exact expiry
> timestamp while preserving valid-token behavior. Preserve the unrelated dirty
> UI file, run the focused regression checks, and stop before committing.

Expect the scoped patch, actual check commands and results, candidate identity,
preserved unrelated changes, unverified behavior and next owner. Expected test
results come from the accepted requirement. A zero-exit wrapper without the
underlying test evidence does not establish a pass.

For a small guide correction, a readable summary and relevant diff/link inspection
are enough. A structured `SliceReceipt.v1` is optional for downstream interchange;
it keeps unknown task generation or contract hashes null and separates commit
identity from a dirty snapshot. Schema validity is not proof of execution.

Follow with `engos-quality-code-review` when a review is requested. Existing selected
review comments still belong to `engos-delivery-address-code-review`; the slice
skill does not start Batman, agents, goals, commits, installation or release.

### `engos-delivery-address-code-review`

Use when:

- a PR or MR has open reviewer comments
- you want targeted fixes rather than broad cleanup
- scope discipline matters after review feedback
- the user has selected which comments should be addressed

Why this skill first:

- start here when the immediate task is applying selected reviewer-requested fixes, not producing a new review
- do not start here for pre-commit review; use `engos-quality-code-review` first

Ask:

> Use `engos-delivery-address-code-review` to inspect the open review comments on this MR and address only the selected fixes.

Expected output:

- comments found
- selected comments to address
- changes applied per comment
- commit guidance
- follow-up recommendation to run `engos-quality-code-review`

Follow with:

> Now use `engos-quality-code-review` on the fix commit before I push it back for reviewer verification.

### Verified numerical comparison

> Compare these proposals using the supplied evidence. If you choose numerical
> scores, label assumptions, verify the totals, and test any sensitivity claim
> over its stated weight domain. Preserve ties and counterexamples. Do not invent
> acceptance, run a simulation without evidence, or change my preferences.

For example, two illustrative alternatives with scores North=(4,2), South=(2,4)
have totals 3.5 and 2.5 at weights (0.75,0.25). North is at least as good throughout
the explicitly constrained domain w1>=0.5, w2>=0, w1+w2=1, but ties at (0.5,0.5).
A strict “always wins” claim is false on that same domain. These are mathematical
facts about stated assumptions, not evidence that either proposal works in practice.
The [bundled numerical guide](../.gemini/skills/engos-reconciliation-converge/resources/references/numerical-checks.md)
shows the exact stdin check and its limits. Ordinary qualitative comparison needs
no manufactured score table, and substantial proposals retain independent review.

### `engos-reconciliation-converge`

Use when:

- several proposals overlap or conflict
- you need one final recommendation
- weak synthesis would hide the real tradeoffs

Why this skill first:

- start here when you already have multiple options and need one defended decision, not open-ended brainstorming

Ask:

> Use `engos-reconciliation-converge` to compare these rollout plans and recommend one final approach.

Expected output:

- overlap map
- decision analysis
- final converged proposal
- muted or rejected ideas

Follow with:

> Now rewrite the winning proposal as the one plan we should actually execute.

### `engos-browser-demo-recorder`

Use when:

- you need a polished video recording of a feature for a presentation or stakeholder review
- you want to automate repetitive demo walkthroughs instead of screen-recording manually
- you need a reproducible demo script that can be re-run after UI changes

Why this skill first:

- start here when the goal is a watchable recording, not testing or CI integration

Ask:

> Use `engos-browser-demo-recorder` to create a Playwright demo of the agent feedback feature on our Swagger UI at https://agents.dev-01.example.com. Show creating an agent, running it, then submitting feedback. Use TypeScript and record with Playwright video.

Expected output:

- demo plan (4-5 ordered steps with rationale)
- complete TypeScript Playwright script with `recordVideo` enabled, `slowMo` for pacing, and JWT auth via env var
- run command: `npx playwright test demo-script.spec.ts`
- output location: `./recordings/*.webm`

Follow with:

> The pauses between steps are too short — increase them to 3 seconds and add a scroll-into-view before each major action.

### `engos-content-dynamic-html-presentations`

Use when:

- you need a polished slide deck whose editable source should remain portable HTML
- browser navigation, fullscreen, presenter notes, or deep links matter
- the same visual output must also be delivered as PNG images or PPTX
- deterministic 16:9 export and artifact verification matter more than native PPTX editability

Why this skill first:

- start here when the job is presentation narrative, visual composition, and multi-format delivery; use `engos-browser-demo-recorder` instead when the primary artifact is a watchable product video

Ask:

> Use `engos-content-dynamic-html-presentations` to turn this quarterly product review into a polished portable HTML deck package with speaker notes. Use my approved local photos and screenshots, prepare deck-ready copies under `images/` with descriptive filenames and intentional crops, and do not fetch remote imagery. Deliver 1920×1080 PNGs and an image-faithful PPTX too, and label all sample metrics as illustrative.

Expected output:

- a slide-level narrative with one principal claim per slide
- a portable 16:9 HTML deck package with keyboard navigation, hash links, fullscreen, notes, help, and export mode
- approved image assets under `images/` with relative paths, descriptive names, preserved aspect ratios, eager loading, intentional alternative text, and validated crops
- one verified exact-size PNG per slide from a single long-lived renderer
- a verified widescreen PPTX with one full-slide image per page
- clear disclosure that PPTX content is flattened rather than independently editable
- exact artifact paths, checks run, and unresolved evidence assumptions

Use a dedicated export directory. Without `--force`, the PNG exporter also refuses
matching outputs that appear while rendering. If files change during a failed
publication, it preserves conflicting replacements and the original backups,
then reports the retained recovery paths instead of claiming rollback succeeded.
Inspect those paths before retrying. This is not an atomic publication mechanism
for concurrent writers; very large exports also need memory for retained PNG bytes.

Follow with:

> Validate every slide at 1920×1080, confirm there is exactly one active slide, and report any clipping, control collision, broken or distorted image, absolute image path, unapproved network dependency, or unlabeled illustrative value before final export.

### `engos-quality-docs-review`

Use when:

- docs feel bloated, contradictory, or hard to navigate
- you suspect drift between README, examples, and reference docs
- release-facing commands or examples changed

Why this skill first:

- start here when the problem is information architecture, explanation quality, or docs drift, not branch gating or code correctness

Ask:

> Use `engos-quality-docs-review` to review our onboarding docs, identify drift, tell me what belongs in `README.md` versus `docs/`, and recommend the smallest rewrite that restores clarity.

Expected output:

- current state summary
- what belongs where
- drift findings
- recommended changes
- review timing

Follow with:

> Now give me the exact README and docs outline you would ship.

### `engos-audit-engineering-progress`

Use when:

- you need a progress report from git history
- velocity, release timeline, code churn, or architecture movement should be visible
- the report must be generated from deterministic repo data rather than Jira or sprint estimates

Why this skill first:

- start here when the job is observing git activity and rendering a report, not reviewing code quality or changing repository state

Ask:

> Use `engos-audit-engineering-progress` to generate an HTML progress report for this repo since 2026-06-01 and open it.

Expected output:

- deterministic git metrics for the selected window
- standalone HTML report path
- optional `_index.html` for fleet reports
- narrative tied to files, counts, releases, or modules visible in the data
- no invented Jira, story-point, or PR-review metrics

Follow with:

> Now rerun it with `--json` first so I can inspect the metrics before writing the narrative.

Metrics-first example (terminal, after configuring an entry named `Core-Prompts`):

```bash
eng-report run --config /path/to/config.yaml --name Core-Prompts --since "2 weeks ago" --json > /tmp/metrics.json
eng-report run --config /path/to/config.yaml --name Core-Prompts --since "2 weeks ago" --narrative-file /tmp/narrative.json --output /tmp/progress-report
```

Read the first command's metrics and write the narrative file before running the second command. JSON mode does not create the report directory or overwrite HTML/JavaScript; it can still fetch Git history. The shell redirection creates `/tmp/metrics.json`. Browser opening, Drive upload, and notifications are separate explicit integration requests. Ask `engos-audit-engineering-progress help run` to inspect the workflow without executing it.

### `engos-audit-opex-incident-review`

Use when:

- you need a Daily OpEx Digest from current incident, DPA, and postmortem evidence
- today's board must be compared with an immutable prior snapshot
- decision items, owner obligations, progress, corrections, stalled work, and drop-off need one reconciled view
- selected incidents also need Five Whys, customer risk, talking points, and anticipated questions

Why this skill first:

- start here for a stateful Operational Excellence incident-estate audit
- use `engos-operations-ic-assistant` for active Incident Commander process support, `engos-audit-weekly-intel` for a broad multi-source update, and `engos-audit-engineering-progress` for Git-only activity

Ask:

> Use `engos-audit-opex-incident-review` to build today's Daily OpEx Digest for the verified Blocker and Critical population, compare it with yesterday, and add drill-downs for incidents needing a decision.

Expected output:

- `Needs a Decision` and `Who Owes What` first
- exact headline and table reconciliation across new, progressed, stalled, chronic, resolved, open, and DPA counts
- R2 data-quality corrections excluded from progress
- closed incidents retained until the postmortem and DPA drop-off rule passes
- policy-backed overdue, on-track, and no-SLA DPA states
- completed or cancelled linked DPAs retained as linked records, without a false request to file another DPA
- unknown priorities and missing SLA policy mappings identified separately, without an invented deadline
- all ten daily-board sections in HTML, plus requested Markdown and sourced incident drill-downs
- current/prior snapshot hashes, complete/partial/blocked coverage, and explicit caveats

Follow with:

> Validate the two snapshots and render them locally without querying Jira or Drive again.

The bundled deterministic helper is:

```bash
python3 resources/opex_digest.py validate \
  --current <current-snapshot.json> \
  --previous <prior-snapshot.json>

python3 resources/opex_digest.py render \
  --current <current-snapshot.json> \
  --previous <prior-snapshot.json> \
  --output-dir <output-directory> \
  --format both
```

The helper performs no network access and refuses to overwrite an existing report.

For Markdown drill-downs, use `--format md` or `--format both` with the same normalized snapshots. Each supplied `deep_dive` retains its facts, customer risk, Five Whys, preventive action, talking points, and questions after the daily board. Incidents without `deep_dive` do not get a fabricated drill-down.

For complete meeting preparation:

> Use `engos-audit-opex-incident-review briefing INC-101 INC-103` for the next review. Include every linked remediation ticket, verified prior-incident recurrence, customer impact, current postmortem evidence, and sourced talking points for both incidents. Keep the daily board and write both briefing files to my selected output directory.

The optional briefing evidence fields add complete fix tables, recurrence evidence, customer counts per incident, and evidence gaps. Ordinary daily/deep-dive snapshots retain their existing output. See `help briefing` for input preparation and the historical Appian field mappings that require current-site verification.

After rendering, export additional requested formats from the local HTML:

```bash
python3 resources/export_report.py --source BRIEFING.html --format txt --output BRIEFING.txt
python3 resources/export_report.py --source BRIEFING.html --format pdf --output BRIEFING.pdf
python3 resources/export_report.py --source BRIEFING.html --format gdoc --document DOC_ID --dry-run
```

PDF export preserves report text through Pandoc and requires a working local PDF engine; it does not promise identical HTML layout. Google Doc export appends text only when the named existing document is explicitly authorized with `--authorize-google-write`. Its dry-run returns a local plan before invoking GWS. A successful write acknowledgement still requires content readback. Missing converters, missing authorization, or provider failures leave local HTML/Markdown intact and the requested export incomplete.

### `engos-quality-gitops-review`

Use when:

- you think a branch is ready for PR or release
- docs, CI, packaging, or release behavior changed
- you need a real gate instead of a generic opinion

Why this skill first:

- start here when you need a merge or release decision with blockers and evidence, not a content rewrite

Ask:

> Use `engos-quality-gitops-review` to judge whether this branch is ready for PR and release. Check docs drift, validation evidence, and any remaining blockers.

Expected output:

- gate type
- findings
- required companion reviews
- recommended commands or actions
- release or merge readiness

Follow with:

> Now separate the blocking issues from the nice-to-have follow-ups.

### `engos-operations-ic-assistant`

Use when:

- you are acting as Incident Commander
- the incident needs phase-aware checklist guidance
- status updates, escalation thresholds, or postmortem deadlines may be missed
- you need generic guidance by default, or an internal runbook only when explicitly requested

Why this skill first:

- start here when the risk is process drift during an active incident, not root-cause analysis or technical remediation

Ask:

> Use `engos-operations-ic-assistant` to track this incident, identify the current phase, and tell me the next required action.

Expected output:

- mode and current incident phase
- next required action
- time since last status update
- overdue items or escalation flags

Follow with:

> Now generate the handoff summary for the next Incident Commander.

### `engos-operations-daily-update`

Use when:

- an org keeps its daily status in one shared Google Doc, one tab per initiative
- a leader wants their update drafted from their own Jira, Git, chat and meetings
- the doc owner closes out the day and sends readers a short summary

Why this skill first:

- start here for a recurring shared status doc; nothing is written until the person says "publish", and nothing is sent until they say "send"

Ask:

> /engos-operations-daily-update

Expected output:

- a draft section for each tab the person updates, with sources linked and guesses listed separately
- the question "Publish?"; the doc changes only after "publish"

Follow with:

> /engos-operations-daily-update close

### `engos-meta-instruction-editor`

Preview status: available for auditable editing, but not behaviorally promoted. Material meaning changes receive independent review; behavioral claims need independent evaluation.

Use when:

- prompt or skill language feels AI-ish, Claude-ish, ChatGPT-ish, or exhausting
- you want Google developer style applied without weakening behavior
- you need a shorter instruction artifact with clause-level preservation evidence

Why this skill first:

- start here when the central job is instruction clarity and semantic preservation; use `engos-meta-supercharge` for hardening, `engos-quality-docs-review` for information architecture, and `engos-optimization-auto-research` for behavioral proof

Ask:

> Use `engos-meta-instruction-editor` in rewrite mode to remove Claude-ish phrasing from this skill. Preserve every command, must-not rule, approval boundary, output field, exception, and fallback.

Expected output:

- edited artifact
- edit ledger and preservation map
- before/after lines, words, bytes, and token estimate
- behavioral claims requiring proof
- unresolved ambiguities

For a behavioral benefit claim, follow with:

> Hand the baseline, candidate, preservation map, and Goal Contract to `engos-optimization-auto-research`; do not promote the rewrite from style evidence alone.

For a bounded relocation instead:

> Move this unchanged approval condition next to its command. Preserve its scope and exception; do not claim better agent behavior.

Expect a `SemanticChangeLedger.v1`, source/destination comparison, diff, link and parse results, and any unresolved ambiguity. No universal pressure test is required. “Fix the grammar in this ordinary email” is a non-trigger and remains a direct prose edit.

### `engos-delivery-diagram-contract-artifacts`

Use when:

- a shaped pitch needs rendered component, sequence, and data-flow diagrams
- the pitch needs an API/contracts table and security-owner matrix
- the output must remain portable across docs, PR/MR, chat, or Google Docs

Why this skill first:

- it authors the durable source bundle without deciding the pitch verdict or inventing implementation details

Ask:

> Use `engos-delivery-diagram-contract-artifacts` on this shaped pitch. Produce the Mermaid component, sequence, and data-flow diagrams, the API/contracts table, the security-owner matrix, the evidence ledger, and the no-gos. Mark every unsupported claim instead of guessing.

Expected output:

- source-backed artifact manifest
- Mermaid sources and rendered-status fields
- API/contracts and security-owner tables
- evidence ledger, no-gos, and completeness judgment

Follow with:

> Use `engos-delivery-artifact-embed` to place this unchanged bundle on the target pitch surface and return a placement receipt.

### `engos-delivery-artifact-embed`

Use when:

- the authored bundle needs to land on an HTML site, PR/MR, chat, Google Doc, or wiki
- the target surface has different native diagram support
- you need placement evidence rather than another architecture rewrite

Why this skill first:

- it chooses a thin target adapter and fails loudly when private image placement or readback cannot be verified

Ask:

> Use `engos-delivery-artifact-embed` to place this bundle on the HTML docs surface and Google Doc. Prefer Mermaid passthrough, preserve the source hash, and name the exact human step if private image insertion cannot be proven.

Expected output:

- one receipt per surface
- source-preserving representation and adapter choice
- observed render/readback evidence, or a precise blocker/human step

Follow with:

> Use `engos-audit-pitch-review` to judge whether the artifact completeness gate and the existing Shape Up rubric make this pitch bet-ready.

### `engos-audit-pitch-review`

Use when:

- you are shaping a Shape Up pitch
- you need to score pitch quality before betting
- appetite, risks, or boundaries are unclear

Why this skill first:

- start here when the artifact under review is a pitch, not a generic plan or architecture proposal

Ask:

> Use `engos-audit-pitch-review` to review this Shape Up pitch for appetite, risks, and betting readiness.

Expected output:

- pitch score
- strengths and risks
- missing decisions
- concrete rewrite guidance

Familiar worked example (illustrative only): an Appian integration pitch may name
an auth and transport seam such as `lcp-mcp-server → AE site`, ask for one read and
one write call through stdio with API-key authentication, and separately prove the
plug-in JAR loads on the target AE version. Those names come from the pitch being
reviewed; they are not repositories, modules, tools or defaults built into the
skill. When another repository invokes the skill, its own components and contracts
replace every part of this example.

For example, an Appian-specific spike plan might strip AIP wiring, call
`createInterface` with deliberately broken SAIL to verify the expected 422 shape,
and confirm the integration JAR against the selected AE version. A related pitch
may be titled “MCP Server Auth,” name its actual contributor and goal, or discuss
Composer and Agents. Keep those details in that pitch or this reader example;
the reusable reviewer derives equivalent seams from whatever project it receives.
In the same familiar vocabulary, an engineering-led stream such as LCP APIs or
AI Platform may omit a Product contributor only when the pitch explains why and
names the authority for problem, appetite and scope decisions. UX applicability
is assessed separately. The reusable rule is the supported authority/applicability
decision, not those stream names.

Follow with:

> Now rewrite the weakest section so it is ready for betting.

### `engos-triage-my-inbox-chat-pulse`

Use when:

- Gmail and Google Chat need triage
- you want priorities without taking action yet
- you need a low-noise summary of what needs attention

Why this skill first:

- start here when the job is communication triage, not drafting or sending replies

Ask:

> Use `engos-triage-my-inbox-chat-pulse` to triage what needs my attention across Gmail and Google Chat, then propose next actions without sending anything.

Expected output:

- priority buckets
- source summaries
- proposed next actions
- explicit action/approval boundary

Follow with:

> Now draft the highest-priority reply, but do not send it.

### `engos-delivery-resolve-conflict`

Use when:

- two branches or edits conflict
- you need additive resolution rather than a sloppy merge
- you want to separate orthogonal changes from real contradictions

Why this skill first:

- start here when the hard part is reconciling competing edits, not deciding whether the branch is release-ready

Ask:

> Use `engos-delivery-resolve-conflict` to compare these conflicting branch edits and tell me what should survive, what can combine cleanly, and what needs an explicit choice.

Expected output:

- conflict map
- additive merge opportunities
- explicit contradictions
- recommended resolution

Follow with:

> Now draft the merged shape and call out the few lines that still require a human decision.

### `engos-meta-supercharge`

Familiar conversational forms remain valid: `Supercharge /full <task>`, `supercharge /simple /invert /contract <task>`, and `/supercharge /help`. They route to the same canonical capability and preserve module order and `/stop-ult`/help precedence. Native skill selection uses `engos-meta-supercharge`.


Use when:

- a prompt, brief, or plan is underspecified
- failure modes are not obvious yet
- the team needs a stronger execution brief before acting

Why this skill first:

- start here when the problem is weak framing and execution quality, not experimental evaluation

Ask:

> Use `engos-meta-supercharge` to turn this rough feature idea into an execution-ready plan with tradeoffs and failure modes.

Expected output:

- sharper framing
- decomposed plan
- acceptance criteria
- stronger execution-ready language

Follow with:

> Now condense that into the exact prompt or execution brief I should use next.

For a durable artifact, name its existing destination:

> Improve `docs/feature-plan.md` in place. Keep the filename stable and use Git for revisions.

Without a file request, the skill returns its result inline. Trial identities and
review evidence do not require dated prompt files or permanent draft folders.

If the decision itself is contentious, use:

> Use `engos-meta-supercharge /debate /deep` to stress-test this feature direction before we turn it into an execution brief.

### `engos-quality-testing-review`

Ask for source-grounded test oracles:

> Design tests for our token expiry and redemption contract. Link each expectation to the source, name the faulty behavior its assertion catches, and record fixture, negative/boundary cases and the repository command source. Mark unknowns and do not run tests.

The artifact includes Scope, Assumptions, Recommended Tests or Gaps, Priority or Risk, Framework Notes and Follow-up Work. At an expiry equality boundary it asks which assertion distinguishes `>` from the required `>=`; a mocked lookup call alone cannot establish redeemed-token rejection. Instrumentation can observe contractual side effects. Request optional TestDesign.v1 JSON only for machine interchange; it always records `not_run`. Coverage-only analysis can return gaps without inventing tests. Source links and schema validity do not prove semantic adequacy or observed coverage.


Use when:

- you do not want a long unprioritized test list
- the change has edge-case risk
- you need a coverage-first recommendation

Why this skill first:

- start here when the next decision is test scope and edge-case priority, not architecture or prompt design

Ask:

> Use `engos-quality-testing-review` to identify the highest-value tests and edge cases for this change.

Expected output:

- top-priority tests
- edge cases
- gaps in current coverage
- suggested order of attack

Follow with:

> Now turn the top three items into concrete test cases with names and expected behavior.

### `engos-memory-threader`

Use when:

- you want a reusable transcript or handoff
- another engineer or model needs the current context
- a long conversation should become an artifact

Why this skill first:

- start here when the value is preserving context for handoff, not generating new recommendations

Ask:

> Use `engos-memory-threader` to turn this chat into a reusable handoff for another engineer or model.

Expected output:

- a durable transcript or handoff artifact
- the important context preserved
- clear next-step continuity

Follow with:

> Now trim that handoff so another engineer can start in under five minutes.

### `engos-meta-uac-import`

Use when:

- you are bringing new prompt-like source into canonical repo state
- you need intake, classification, and uplift guidance
- you want to know how a candidate should land before `apply`

Why this skill first:

- start here when the question is how new source should land into SSOT, not how to use what already ships

Ask:

> Use `engos-meta-uac-import` to improve this skill under its current name. Compare current clauses first, choose reuse, harvest, combine or new, name one receiving owner, and prepare a candidate for review.

Expected output:

- authoring choice and one receiving owner
- completed `PreservationDisplacement.v1` with donor provenance, destination, displaced clause and evidence class
- capability classification, resource closure and canonical landing shape
- baseline and benchmark implications, with structural admission separate from efficacy
- next UAC steps

Follow with:

> Now tell me whether the candidate should stay one capability or split into two before judge.

### `engos-audit-weekly-intel`

Use when:

- you need a weekly summary from multiple sources
- an executive and technical view should be produced together
- fact-checking matters

Why this skill first:

- start here when the job is multi-source reporting with auditability, not a one-off summary from one local artifact

Ask:

> Use `engos-audit-weekly-intel` to produce a weekly status report from these sources.

Expected output:

- executive summary
- technical appendix
- fact-check or source audit

Follow with:

> Now shorten that into a one-screen executive update for leadership.

## UAC Examples

Use these only when you are importing or uplifting capabilities into canonical repo state. UAC preserves an existing capability’s surface scope during improvement. New workflows default to skills.

> Improve this skill without adding any agent surface.

Expected result: a same-slug plan, independent judge evidence, and an improved skill. Adding, reintroducing, or expanding a named agent requires your explicit approval for the capability and providers plus independent execution-need review. Neither `--yes` nor a good grade grants it.

### Plan A Landing

```bash
bin/uac plan /absolute/path/to/family-folder
```

Expected output:

- proposed family clustering
- SSOT and descriptor landing plan
- overlap or conflict analysis
- benchmark hints

### Judge Before Apply

```bash
bin/uac judge /absolute/path/to/family-folder --quality-profile architecture
```

Expected output:

- quality status
- judge reports and evidence
- blockers or ship decision
- no canonical repo mutation

### Apply A Ship-Ready Capability

```bash
bin/uac apply /absolute/path/to/family-folder --yes
```

Expected output:

- new or updated `ssot/<slug>.md`
- updated `.meta/capabilities/<slug>.json`
- preserved baseline in `sources/ssot-baselines/<slug>/baseline.md`
- automatic `build` and `validate --strict`

### Finalize `behavioral_pending` After Independent Proof

Use when:

- the evaluated candidate is already present unchanged in canonical SSOT
- the evaluator foundation and approved trust policy landed before the evaluated baseline
- the protected evaluator returned a signed, redacted public bundle with `status: promote`

Command:

```bash
bin/uac apply /absolute/path/to/candidate-source \
  --promotion-verdict /absolute/path/to/public-bundle/promotion-verdict.json \
  --promotion-trust-root /absolute/path/to/public-bundle/evaluator-trust-store.json \
  --approved-trust-policy-sha256 <64-hex-policy-sha256> \
  --approved-trust-policy-revision <40-hex-policy-commit> \
  --finalize-existing-candidate \
  --yes
```

Expected output on accepted evidence:

- `behavioral_status: promote` in canonical capability metadata
- the promoted candidate becomes the new behavioral baseline
- reviewed Goal Contract and topology hashes remain unchanged
- build and strict validation complete after the evidence gate

Expected output when proof cannot be completed:

- `inconclusive` for missing credentials, adapter drift, exhausted budget, incomplete receipts, missing sealed data, or judge-qualification failure
- `hold` when valid results miss the preregistered bar
- `stale_evidence` for expired, mismatched, self-authorized, or incorrectly ancestried evidence
- no behavioral-baseline advancement

## Transcript-Style Examples

### Transcript: Use A Skill To Review Documentation

```text
User:
Use `engos-quality-docs-review` to review our onboarding docs, identify drift, tell me what belongs in README.md versus docs/, and recommend the smallest rewrite that restores clarity.

Good response:
- Current State: README and examples lead with usage, but UAC guidance is still denser than it needs to be
- What Belongs Where: README for orientation and fast examples, docs/UAC-USAGE.md for intake flow, docs/CLI-REFERENCE.md for exact commands
- Drift Findings: one command example no longer matches wrapper help
- Recommended Changes: tighten README wording, fix command example, keep generated views secondary
- Review Timing: re-check before release because onboarding changed materially
```

### Transcript: Use UAC To Inspect A Candidate

```text
User:
Use `engos-meta-uac-import` to inspect this external prompt family and tell me how it should land into SSOT before apply.

Good response:
- Source summary: 5 files, strongest theme is architecture review
- Proposed landing: `ssot/engos-design-architecture.md`, `.meta/capabilities/engos-design-architecture.json`
- Capability type: likely `both`
- Concerns: one file is mostly release-process guidance and may need to split out
- Next step: run `bin/uac judge ... --quality-profile architecture`
```

### Transcript: Use A Skill, Then Verify The Repo

```text
User:
Use `engos-quality-testing-review` to identify the highest-value tests and edge cases for this change, then tell me the smallest local verification loop I should run before PR.

Good response:
- Top-priority tests: validation contract drift, docs command examples, generated-surface path checks
- Edge cases: stale generated docs, wrong runtime assumptions, broken deploy examples
- Recommended local loop:
  - bin/capability-fabric validate --strict
  - python3 scripts/smoke-clis.py
- Why this loop: it matches the actual release gate without pulling in packaging or tagging too early
```

### Transcript: Use A Skill To Choose Between Nearby Skills

```text
User:
I am not sure whether to use `engos-quality-docs-review` or `engos-quality-gitops-review` on this branch. Pick the right one and explain why.

Good response:
- Start with: `engos-quality-docs-review`
- Why first: the branch risk is doc drift and weak onboarding, not merge gating yet
- Use `engos-quality-gitops-review` next when the rewrites are complete and you need a PR or release gate
```

## Bounded repair and review handoffs

For a clear, bounded task, call `engos-delivery-implement-slice` directly. When
the cause is unclear, diagnose first with `engos-debug-diagnose-failure`, then
separately authorize repair with the reviewed `DiagnosisReceipt.v1` and its
supporting evidence. The diagnosis does not itself authorize edits. Use Batman
only when explicitly requested; the direct skill route does not start a
controller.

For existing PR/MR feedback, let `engos-delivery-address-code-review` select the
requested comments and preserve each original decision separately from the
repair outcome. The worker returns the outcome for each selected ID with its
evidence. For example, keep comment A as accepted and addressed with
observed evidence, B rejected with its reason, C deferred, and D unselected.
An accepted but unfinished comment remains unresolved or deferred. Do not turn
unselected or rejected feedback into implementation scope.

Use `engos-quality-testing-review` when test design is useful, not as a required
sibling. Its source oracle is bundled into implement-slice through the reviewed
shared-resource route, with D7 (`engos-quality-testing-review`) as the sole
canonical owner. `TestDesign.v1` records `not_run`; `SliceReceipt.v1` or other
execution evidence records checks that actually ran. A wrapper returning zero
without an underlying test result remains unverified.

Keep the evidence honest: a deterministic boundary result identifies a cause
only after parser and clock alternatives are checked and causal review is
independent. Three synthetic intermittent successes remain unknown, not fixed.
Missing input remains reported as nonreproduced; do not invent an exit status or
reset state without authorization. Collected findings remain unreviewed until a
reviewer reads them. A dirty candidate needs its separately hashed snapshot;
a valid task receipt does not waive final integration review or GitOps.

## Repo Tooling Examples

### Rebuild And Verify Current Repo State

```bash
bin/capability-fabric build
bin/capability-fabric validate --strict
python3 scripts/smoke-clis.py
```

Expected output:

- regenerated surfaces and generated inspection views
- strict validation evidence
- smoke visibility checks where local CLIs are installed

### Preview Deployment Without Mutating A Target Home

```bash
bin/capability-fabric deploy --cli all --dry-run
```

Expected output:

- explicit copy plan
- no target mutation

## Repair an existing Kiro installation

Example ask:

> Preview my old Core-Prompts Kiro skills and named agents using the current
> installer. I have no updater or receipts. Include recognized namespace migrations
> and retirement of identified Core-Prompts agent variants, including modified copies.
> Preserve third-party agents and unresolved dependencies, and
> show the exact plan before applying it.

```bash
bash scripts/install-local.sh --target "$HOME" --allow-nonlocal-target \
  --cli kiro --repair --dry-run > /tmp/core-prompts-kiro-plan.json
# After reviewing the JSON:
bash scripts/install-local.sh --target "$HOME" --allow-nonlocal-target \
  --apply-plan /tmp/core-prompts-kiro-plan.json
```

Expected result: recognized skills migrate to current identities; recognized owned
retired agents migrate to their same-job, same-provider skills. Agent removals are
recoverable through the existing transaction.
Identified retired Core-Prompts agents are removed even when locally modified;
their customized skill counterparts remain unchanged. Other unknown, customized,
symlinked, dependency-conflicted, and unrecognized partial packages remain in place and appear in `preserved`. Schema-1 receipt conversion
may restore missing receipted files; review the plan using the
[recognition and preservation rules](INSTALL-PROFILES.md#historical-recognition-and-preservation).
Exit `2` signals that review is still needed.
The installer supplies the missing updater and saves the concrete selection;
scheduling is a separate opt-in action.

For an existing skills-only profile, ordinary sync retains skills and automatically
cleans identified retired Core-Prompts agents on the saved providers. Explicit
repair also discovers other recognized historical packages within scope. `--with-agents` only selects emitted agents; the current skills-only package emits none. It does not authorize new agent surfaces.
Subsequent ordinary runs keep the saved selection and reconcile resources within
owned packages. Review a repeat dry-run for unexpected actions, and use
`--rollback TRANSACTION_ID --dry-run` to check recovery readiness.

Static package parity does not establish native Kiro discovery or account access.
Check native agents from a neutral directory as well as your workspace; KiroCrew's
saved Crew Members roster is separate application state.
See [installation and recovery](INSTALL-PROFILES.md).

## Selected local skill targets

Choose Codex, Kiro, and Grok with an explicit skills-only profile. Codex skills install
under `.agents/skills`; Grok gets native `.grok/skills` packages. Preview the exact
write set and preserve unknown or customized copies before applying. See
[installation profiles and rollback](INSTALL-PROFILES.md).

Example ask: “Preview the Codex/Kiro/Grok skill profile in a disposable home and
show preserved customizations and discovery source identities.” Expected result:
a JSON write plan, ownership evidence, source-path readback, and unresolved
conflicts; no home installation is implied.

### Loopy: bounded agent loops

Select `loopy` using your host's current documented invocation (`$loopy` in Codex,
`/loopy` in Grok) to find, audit, craft, run, or
debrief a loop. For example: “Use Loopy to audit this loop and repair only material
weaknesses.” Expect a concise verdict and a minimally repaired loop; execution,
scheduling, and publication retain their separate authorization boundaries.

## Use a skill from agy

First resolve the [version-bound native root](INSTALL-PROFILES.md#antigravity-cli-agy).
Preview with `bash scripts/install-local.sh --cli agy --target "$HOME" --allow-nonlocal-target --dry-run`;
keep application on hold while that root or installation authority is unresolved.
When the intended package is available, start `agy` and use its documented `/skills`
control to inspect actual names; retain the observation rather than assuming discovery. For example,
ask `Use engos-quality-code-review to review this diff` and expect source-linked
findings. Deployment does not grant tool permissions or establish account access.

## Inspect a new skill’s routing fit

> Import this workflow and show when it fits, when it should stay out, and what evidence supports those boundaries. Keep the existing skill instructions and authority unchanged.

Expect UAC’s source-backed job mapping, hashes, conditional companion clauses and unresolved interpretations. Do not expect automatic runtime activation from the metadata alone. See [routing fitness](UAC-USAGE.md#source-backed-routing-fitness).

## Review an authored artifact

The v1.16.3 release packages cover these thirteen substantial authoring routes.
Verify the released package was applied to your selected provider before expecting
the new review cycle. A preserved customized or unowned skill retains its prior
behavior; installed runtime version alone cannot establish that every package
updated. See [activation and preservation](INSTALL-PROFILES.md#activate-a-released-skill-update).

Each ask below is one example of the pattern, not a required project layout.

| Skill | One example ask | Expected work and preserved boundary |
|---|---|---|
| `engos-design-architecture` | “Design replacement of this legacy adapter; include interfaces, a decoupling falsifier, alternatives, migration and rollback.” | A concrete design and decision log; reviewer checks source claims and unknown ownership. Proposed checks remain distinct from observed proof; no application implementation. |
| `engos-audit-code-health` | “Audit this subtree for hotspots, coupling and likely dead code using these thresholds and prior findings.” | Inline metric-backed audit, drift and remediation; reviewer checks measurements and conservative classifications. Target stays read-only; the report's domain findings are separate from review defects. |
| `engos-audit-harness` | “After this model upgrade, audit the instruction files and agent loop code. Propose a smaller variant as diffs and do not apply them.” | Scan report, keep-list, and unapplied diffs. The scanned tree stays unchanged. An A/B eval stays off until a separate opt-in. |
| `engos-audit-feature-status` | “Compare this specification, code and tests; tell me what is complete, drifting or blocking shipment.” | Scope confirmation first, then status/gap/priorities report; reviewer compares each claim with its source. No code edits or test execution. |
| `engos-audit-opex-incident-review` | “Build today's digest from these incidents and the prior snapshot; distinguish progress from corrected evidence.” | Complete board, owner obligations, counts, caveats and selected drill-downs; reviewer checks source coverage and comparison rules. Source systems and distribution remain unchanged without their existing authorization. |
| `engos-audit-weekly-intel` | “Write this week's status from these tickets, reviews and notes; audience is leadership.” | One executive report with source-linked appendices and confidence; reviewer checks claims, attribution and body/appendix agreement. Keep time/scope and audience-specific author checks; no messages or source edits. |
| `engos-browser-demo-recorder` | “Write a paced walkthrough script for this supplied interface with recording and environment-variable authentication.” | Complete plan/script and run guidance; reviewer checks selectors and declared prerequisites against supplied evidence. Neither participant runs the script, starts services or reads credentials. |
| `engos-content-dynamic-html-presentations` | “Turn this source report into six HTML slides with notes; export PNGs and a flattened PPTX.” | Deck and requested validated outputs; reviewer checks source labels and presentation evidence, writer repairs deck/affected exports. Keep viewport/image checks; external uploads need their existing request. |
| `engos-delivery-resolve-conflict` | “Compare both sides of this conflict and recommend a resolution that preserves the safety exceptions.” | Both-side analysis, explicit choices and verification plan; reviewer checks what was kept or rejected. Human choices remain human; accepting the plan does not execute the merge. |
| `engos-design-plan-to-goal` | “Compile this approved plan into a goal, specification and verifier packet without starting it.” | Source/host research, bounded anchor and exact packet checks; reviewer checks semantic completeness. Lint, sealing, verifier trust, drift and execution budget still govern; no implicit launch. |
| `engos-quality-docs-review` | “Apply the smallest rewrite to these two docs and their broken links; preserve one canonical home.” | Explicitly authorized rewrite owned by the writer; reviewer checks saved docs against behavior, audience and links. Findings-only inspection stays advisory and does not enter this authoring loop. |
| `engos-quality-testing-review` | “Author a retry test plan and test cases using our existing framework; do not run them.” | Substantial designed plan/test artifacts; reviewer checks assertions, error/boundary cases and source behavior. No inferred execution or measured coverage; a narrow lookup stays narrow. |
| `engos-reconciliation-converge` | “Compare these rollout proposals using our criteria and recommend one, naming the rejected ideas.” | One converged proposal with trade-offs and rationale; reviewer verifies source fidelity. Alternative scores remain decision evidence; human preference choices and synthesis-only authority stay intact. |
| `loopy` | “Craft a repeatable loop for this task; use my allowed actions, success check and stop conditions.” | Focused interview and compact prompt; separate internal review checks unsupported assumptions before delivery. Craft only; no run, schedule, publication or change to the designed loop's execution limits. |

The coordinator dispatches and counts findings without authoring artifacts or findings.
The writer owns the artifact and repair dispositions. A reviewer who did not write it
checks the sources and writes findings without rewriting it. Revisions resume those same
participants. Each review finding records severity, artifact location, problem, concrete
repair, source evidence and `open` status. The writer responds `addressed` with its change,
`wontfix` with a technical reason, or `needs-user-input`. The reviewer replaces the current
finding list, dropping fixed defects and keeping bad repairs or new defects open.
Final artifact delivery requires that reviewer to report zero open findings. There is no
review round cap. A reopened `wontfix` is a stalemate for the user to settle finally.
Existing execution budgets, host acceptance and separate approval protocols stay intact.

One example of the pattern: ask for a status report against a supplied specification.
Before this change, the same author checked its own status table and rubric. Afterward,
a separate reviewer can cite an omitted required error path, and the same writer repairs
the status report before that reviewer closes the defect. The original scope-confirmation
step still happens before evidence collection; this review changes artifact acceptance,
not implementation completion.

One example of the pattern: ask for a new bounded loop. The writer still conducts the
focused interview and returns the compact prompt. A separate internal reviewer checks
whether its schedule and permissions came from the user's answers. Any unsupported
assumption stays open until repaired or finally settled by the user. This review neither
runs the loop nor changes its execution stop conditions.

These are source-contract comparisons, not measured behavioral improvement claims.
Per-skill source hashes, preserved requirements and illustrative repair cases remain
in the task's review evidence; packaging or independent textual review proves no measured benefit.

## Optional documentation recipes

Use `engos-quality-docs-review` for ordinary placement, drift and navigation review; its default response retains seven sections. Name a recipe when you need a particular artifact. For example: “Use `engos-quality-docs-review` with `readme-authoring` to draft README_vNext.md ending in Claim Notes.” This produces the README draft only. “Use the `docs-bundle` recipe” instead produces README_vNext.md, docs/README_TECHNICAL.md, visuals_plan.md and the legacy array factual_audit.json, in that order.

| Recipe | Use it for | Expected output |
| --- | --- | --- |
| `docs-bundle` | Four coordinated documentation drafts | README, technical README, visuals plan, master array audit |
| `readme-authoring` | README narrative and verified claims | README_vNext.md ending in Claim Notes |
| `ai-onboarding` | A short first-run path with recovery guidance | README “Use this with AI” snippet, then full Getting Started draft |
| `information-relocation` | Preserving facts while proposing better placement | Technical README, architecture, FAQ, then relocation table |
| `document-visuals` | Source-grounded visual planning | Hero concept, complete Mermaid with node/edge explanations, optional screenshot slots (max 3), accessibility notes |
| `factual-audit` | Checking supplied candidate drafts | Original E summary/items JSON, edits by file, content PASS/FAIL, minimum fixes on FAIL |
| `adversarial-doc-review` | Inversion and five-area ship assessment | Inversion, findings, scorecard, Ship Verdict, conditional fixes or proposed commands |

The original [prompt pack (source repository)](https://github.com/medhatgalal/Core-Prompts/blob/main/docs/prompt-pack/README.md) and all seven donor prompts remain callable. Named recipes draft artifacts and propose commands; they do not authorize overwrite, install, commit, merge or release. Only explicitly requested execution of a substantial documentation rewrite triggers the existing separate artifact review. Findings-only E/F routes stay advisory.

For candidate-bound Git, hosted-check and package evidence, request `docs-release-readiness` from `engos-quality-gitops-review`. It embeds a DocsShipHandoff.v1 response inside its existing seven-section report. E content PASS does not establish hosted readiness. F defaults to full release scope; explicit commit-only or merge-only scope must be labeled. Unknown evidence yields FAIL. Merge/release readiness requires independently reproduced committed documentation bytes and exact-head hosted checks; dirty snapshot bytes with green HEAD CI cannot pass. Commands remain proposals under actual authority.

## Program adoption and retained boundaries

Four new software jobs are available as separate source packages:
`engos-design-specify-change`, `engos-design-plan-implementation`,
`engos-debug-diagnose-failure`, and `engos-delivery-implement-slice`. A user may
specify acceptance, add architecture only when a material decision needs it,
plan bounded tasks, implement an accepted task, and request review. Diagnosis
and shaping remain independently callable. A receipt, specification or task
graph does not grant execution approval, and a clean rerun alone does not prove
a reported bug is fixed. Package availability is source evidence; native use and
helper effectiveness require separate evidence.

Published v1.17.1 retains v1.17.0's 36-skill catalog and adds installer fixes.
Published v1.18.0 added `engos-route-intent` as the 37th skill; published v1.18.1
retains that catalog. v1.19.0 adds `engos-operations-daily-update` as the 38th skill. These examples do not establish installed parity or new native acceptance; see [release scope and holds](RELEASE-PACKAGING.md#program-adoption-readiness). Ordinary sync preserves a concrete saved selection. Explicit full
catalog adopts all current and future skills; curated policy adds named skills.
Use [the install-profile commands and shared-root consent rules](INSTALL-PROFILES.md#choose-future-skill-membership).
A refreshed helper inside an existing package is a resource update, not a new
catalog addition. Customized and third-party packages remain protected. The v1.16.3
Gemini mapping relies on archived byte-equivalence evidence for canonical `.codex/skills`
source identities before a receipt can cover the shared `.agents/skills` layout; see
[historical recognition and preservation](INSTALL-PROFILES.md#historical-recognition-and-preservation).

### Current names and retained owners

| Requested row | Current capability or artifact | Preserved decision |
| --- | --- | --- |
| DOC-engos-meta-curate-skills | `engos-meta-uac-import` | Keep the current name; a rename is not approved. One curation decision and preservation map reaches UAC. |
| DOC-engos-meta-edit-instructions | `engos-meta-instruction-editor` | Keep the current name; a rename is not approved. One curation decision and preservation map reaches UAC. |
| DOC-engos-design-specify-change | `engos-design-specify-change` | New source package; acceptance contract feeds architecture only when needed and tasks when ready. |
| DOC-engos-quality-design-tests | `engos-quality-testing-review` | Keep the current name; retain one design owner and shared oracle resource. Do not claim tests ran. |
| DOC-engos-design-plan-implementation | `engos-design-plan-implementation` | New source package; the task plan supports direct implementation or explicitly chosen Batman. A goal packet is optional. |
| DOC-engos-design-compile-goal-packet | `engos-design-plan-to-goal` | Keep the current name; goal-packet compilation remains optional. |
| DOC-engos-debug-diagnose-failure | `engos-debug-diagnose-failure` | New source package; provide a cause or bounded unknown with reproduction evidence, not a guessed fix. |
| DOC-engos-delivery-implement-slice | `engos-delivery-implement-slice` | New source package; one worker can finish a small change without a mandatory workshop or orchestration route. |
| DOC-EXISTING-1 | `engos-quality-code-review` | Retain exact-target judgment separately from complete collection. |
| DOC-EXISTING-docs-review | `engos-quality-docs-review` | Retain content truth separately from hosted release readiness. |
| DOC-EXISTING-gitops-review | `engos-quality-gitops-review` | Retain hosted release readiness separately from content truth. |
| DOC-EXISTING-3 | `engos-meta-supercharge` | Strengthen one artifact; variation-gap work stays optional. |
| DOC-EXISTING-4 | `engos-reconciliation-converge` | Reconcile conflicting sources with provenance; no compulsory extra hop. |
| DOC-EXISTING-5 | `engos-design-shaping` | Keep workshop conduct distinct from standalone pitch review. |
| DOC-EXISTING-6 | `engos-audit-pitch-review` | Review a finished pitch without fabricating workshop history. |
| DOC-EXISTING-7 | `engos-quality-shaping-gate` | Keep canonical stage policy separate from independent gate judgment. |
| DOC-BOUNDARY-engos-orchestration-batman | `engos-orchestration-batman` | Explicit controller consumes accepted contracts and independent reviews; it does not directly implement. |
| DOC-BOUNDARY-engos-delivery-address-code-review | `engos-delivery-address-code-review` | Preserve comment IDs and dispositions; repair stays distinct from review judgment. |
| DOC-BOUNDARY-engos-operations-ic-assistant | `engos-operations-ic-assistant` | Keep incident coordination separate from causal diagnosis. |
| DOC-BOUNDARY-engos-design-architecture | `engos-design-architecture` | Consume a supplied SpecContract only for a material architecture decision; no mandatory architecture hop. |

### Seven retained prompt donors

The original public prompts remain available at their existing paths. Consumer
compatibility and exact retirement are separate decisions; matching recipes do
not publish prompts automatically.

| Donor row | Retained prompt | Known repository consumers | Optional receiving recipe | Preserved output | Retirement boundary |
| --- | --- | --- | --- | --- | --- |
| DOC-MIG-D8-1 | `docs/prompt-pack/prompts/master-orchestrator.md` | docs/prompt-pack/README.md Files list, single-pass instructions and handoff snippet; docs/README.md links the pack hub | `engos-quality-docs-review` → `docs-bundle` | README_vNext.md; docs/README_TECHNICAL.md; visuals_plan.md; factual_audit.json as master-array | Retain exact path: copied prompts, external links and downstream consumers remain unverified; no exact removal is approved. |
| DOC-MIG-D8-2 | `docs/prompt-pack/prompts/prompt-a-readme-story.md` | docs/prompt-pack/README.md Files list and modular A–F sequence; docs/README.md links the pack hub | `engos-quality-docs-review` → `readme-authoring` | README_vNext.md Markdown ending in Claim Notes | Retain exact path: copied prompts, external links and downstream consumers remain unverified; no exact removal is approved. |
| DOC-MIG-D8-3 | `docs/prompt-pack/prompts/prompt-b-ai-install-flow.md` | docs/prompt-pack/README.md Files list and modular A–F sequence; docs/README.md links the pack hub | `engos-quality-docs-review` → `ai-onboarding` | README Use this with AI snippet, then full Getting Started Markdown | Retain exact path: copied prompts, external links and downstream consumers remain unverified; no exact removal is approved. |
| DOC-MIG-D8-4 | `docs/prompt-pack/prompts/prompt-c-technical-extraction.md` | docs/prompt-pack/README.md Files list and modular A–F sequence; docs/README.md links the pack hub | `engos-quality-docs-review` → `information-relocation` | technical README, architecture, FAQ, then relocation table | Retain exact path: copied prompts, external links and downstream consumers remain unverified; no exact removal is approved. |
| DOC-MIG-D8-5 | `docs/prompt-pack/prompts/prompt-d-visuals.md` | docs/prompt-pack/README.md Files list and modular A–F sequence; docs/README.md links the pack hub | `engos-quality-docs-review` → `document-visuals` | visuals_plan.md with hero, full Mermaid/node-edge explanations, optional maximum three screenshots and accessibility notes | Retain exact path: copied prompts, external links and downstream consumers remain unverified; no exact removal is approved. |
| DOC-MIG-D8-6 | `docs/prompt-pack/prompts/prompt-e-factual-gate.md` | docs/prompt-pack/README.md Files list and modular A–F sequence; docs/README.md links the pack hub | `engos-quality-docs-review` → `factual-audit` | factual_audit.json as summary/items object, edits by file, content PASS/FAIL, minimum fixes on FAIL | Retain exact path: copied prompts, external links and downstream consumers remain unverified; no exact removal is approved. |
| DOC-MIG-D8-7 | `docs/prompt-pack/prompts/prompt-f-evaluate-and-ship-gate.md` | docs/prompt-pack/README.md Files list and modular A–F sequence; docs/README.md links the pack hub | `engos-quality-docs-review` → `adversarial-doc-review` | inversion, findings, five-area scorecard, Ship Verdict, conditional fixes or current proposed commands; hosted readiness is a separate GitOps handoff | Retain exact path: copied prompts, external links and downstream consumers remain unverified; no exact removal is approved. |

Before: open and paste the named retained prompt from the pack. Optional now: ask engos-quality-docs-review for the matching recipe in this table. If that installed recipe is unavailable, keep using the retained prompt. Known in-repository entrypoints are listed here; outside copies, links and downstream parsers are not exhaustively known. All seven paths are retained. F command proposals must follow the current package-before-tag and dual-remote order described above, including when using the historical prompt as input; retained historical text grants no execution authority.

The current names above remain authoritative for the proposed renames. Docs
Review owns content truth, GitOps Review owns hosted readiness, Code Review
judges an exact target, and Address Code Review applies actual comments. Batman
is an explicitly selected controller. Incident coordination remains separate
from diagnosis. Shaping runs a workshop, Pitch Review assesses a finished pitch,
and Shaping Gate judges a stage. Supercharge strengthens one artifact, while
Converge reconciles competing sources. Retained owners are not merged, and the
table does not imply new registration or retirement.
