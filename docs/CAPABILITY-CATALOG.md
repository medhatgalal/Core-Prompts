# Capability Catalog

Generated from canonical manifest and descriptor metadata. Use this page to see what Core-Prompts ships, what each capability is for, and where it lands.

- Capability count: `49`

## Start Here
- `engos-quality-testing-review` — Testing Studio — Test Design and Coverage Analysis: Design or generate tests, edge cases, and coverage-gap analysis for a defined behavior without claiming tests were run. Use when test design is the primary deliverable; use GitOps review for release readiness.
- `engos-quality-docs-review` — Docs Review Expert — Documentation IA, Drift, and Release Hygiene: Review repository documentation for information architecture, stale commands, broken links, misplaced content, drift, and release hygiene. Use when docs quality or discoverability is the primary concern; do not use for ordinary sentence editing.
- `engos-design-architecture` — Architecture Studio: Design APIs, data models, patterns, or systems with explicit boundaries, trade-offs, failure modes, migration, rollback, and validation. Use for concrete architecture decisions; do not use for prompt hardening or behavioral evaluation.
- `engos-delivery-resolve-conflict` — Merge Conflict Resolution — Structured Conflict Analysis: Analyze and plan the safe resolution of Git or document conflicts while preserving valuable content, exposing contradictions, and defining verification. Use when an actual merge or content conflict exists; do not use for ordinary proposal disagreement without conflict markers.
- `engos-debug-diagnose-failure` — Diagnose a Failure: Reproduce, localize and explain a software failure using bounded experiments that distinguish competing causes. Use for failing tests, builds or unexpected runtime behavior; return a supported cause or an explicit unknown with evidence for repair handoff.

## By CLI
- `claude`: `comms-digest`, `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`, `engos-browser-demo-recorder`, `engos-content-dynamic-html-presentations`, `engos-debug-diagnose-failure`, `engos-delivery-address-code-review`, `engos-delivery-artifact-embed`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-delivery-resolve-conflict`, `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-freshness-sweep`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-design-shaping`, `engos-design-specify-change`, `engos-memory-context-continuity`, `engos-memory-threader`, `engos-meta-instruction-editor`, `engos-meta-supercharge`, `engos-meta-uac-import`, `engos-operations-daily-update`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-operations-gtd-sources`, `engos-operations-gtd-things3`, `engos-operations-ic-assistant`, `engos-optimization-auto-research`, `engos-orchestration-batman`, `engos-orchestration-crew`, `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`, `engos-reconciliation-converge`, `engos-route-intent`, `engos-triage-my-inbox-chat-pulse`, `jira-intake-review`, `loopy`
- `codex`: `comms-digest`, `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`, `engos-browser-demo-recorder`, `engos-content-dynamic-html-presentations`, `engos-debug-diagnose-failure`, `engos-delivery-address-code-review`, `engos-delivery-artifact-embed`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-delivery-resolve-conflict`, `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-freshness-sweep`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-design-shaping`, `engos-design-specify-change`, `engos-memory-context-continuity`, `engos-memory-threader`, `engos-meta-instruction-editor`, `engos-meta-supercharge`, `engos-meta-uac-import`, `engos-operations-daily-update`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-operations-gtd-sources`, `engos-operations-gtd-things3`, `engos-operations-ic-assistant`, `engos-optimization-auto-research`, `engos-orchestration-batman`, `engos-orchestration-crew`, `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`, `engos-reconciliation-converge`, `engos-route-intent`, `engos-triage-my-inbox-chat-pulse`, `jira-intake-review`, `loopy`
- `gemini`: `comms-digest`, `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`, `engos-browser-demo-recorder`, `engos-content-dynamic-html-presentations`, `engos-debug-diagnose-failure`, `engos-delivery-address-code-review`, `engos-delivery-artifact-embed`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-delivery-resolve-conflict`, `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-freshness-sweep`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-design-shaping`, `engos-design-specify-change`, `engos-memory-context-continuity`, `engos-memory-threader`, `engos-meta-instruction-editor`, `engos-meta-supercharge`, `engos-meta-uac-import`, `engos-operations-daily-update`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-operations-gtd-sources`, `engos-operations-gtd-things3`, `engos-operations-ic-assistant`, `engos-optimization-auto-research`, `engos-orchestration-batman`, `engos-orchestration-crew`, `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`, `engos-reconciliation-converge`, `engos-route-intent`, `engos-triage-my-inbox-chat-pulse`, `jira-intake-review`, `loopy`
- `grok`: `comms-digest`, `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`, `engos-browser-demo-recorder`, `engos-content-dynamic-html-presentations`, `engos-debug-diagnose-failure`, `engos-delivery-address-code-review`, `engos-delivery-artifact-embed`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-delivery-resolve-conflict`, `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-freshness-sweep`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-design-shaping`, `engos-design-specify-change`, `engos-memory-context-continuity`, `engos-memory-threader`, `engos-meta-instruction-editor`, `engos-meta-supercharge`, `engos-meta-uac-import`, `engos-operations-daily-update`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-operations-gtd-sources`, `engos-operations-gtd-things3`, `engos-operations-ic-assistant`, `engos-optimization-auto-research`, `engos-orchestration-batman`, `engos-orchestration-crew`, `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`, `engos-reconciliation-converge`, `engos-route-intent`, `engos-triage-my-inbox-chat-pulse`, `jira-intake-review`, `loopy`
- `kiro`: `comms-digest`, `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`, `engos-browser-demo-recorder`, `engos-content-dynamic-html-presentations`, `engos-debug-diagnose-failure`, `engos-delivery-address-code-review`, `engos-delivery-artifact-embed`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-delivery-resolve-conflict`, `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-freshness-sweep`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-design-shaping`, `engos-design-specify-change`, `engos-memory-context-continuity`, `engos-memory-threader`, `engos-meta-instruction-editor`, `engos-meta-supercharge`, `engos-meta-uac-import`, `engos-operations-daily-update`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-operations-gtd-sources`, `engos-operations-gtd-things3`, `engos-operations-ic-assistant`, `engos-optimization-auto-research`, `engos-orchestration-batman`, `engos-orchestration-crew`, `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`, `engos-reconciliation-converge`, `engos-route-intent`, `engos-triage-my-inbox-chat-pulse`, `jira-intake-review`, `loopy`

## By Use Case
- `address`: `engos-delivery-address-code-review`
- `analysis`: `engos-debug-diagnose-failure`, `engos-delivery-resolve-conflict`, `loopy`
- `architecture`: `engos-audit-pitch-review`, `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-specify-change`, `engos-quality-docs-review`
- `artifact`: `engos-delivery-artifact-embed`
- `artifacts`: `engos-delivery-diagram-contract-artifacts`
- `assistant`: `engos-operations-ic-assistant`
- `audit`: `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`
- `auto`: `engos-optimization-auto-research`
- `batman`: `engos-orchestration-batman`
- `browser`: `engos-browser-demo-recorder`
- `change`: `engos-audit-change-impact`, `engos-design-specify-change`
- `chat`: `engos-triage-my-inbox-chat-pulse`
- `code`: `engos-audit-code-health`, `engos-delivery-address-code-review`, `engos-quality-code-review`
- `comms`: `comms-digest`
- `conflict`: `engos-delivery-resolve-conflict`
- `content`: `engos-content-dynamic-html-presentations`
- `context`: `engos-memory-context-continuity`, `engos-memory-threader`, `engos-operations-gtd-sources`
- `continuity`: `engos-memory-context-continuity`
- `contract`: `engos-delivery-diagram-contract-artifacts`
- `converge`: `engos-reconciliation-converge`
- `crew`: `engos-orchestration-crew`
- `daily`: `engos-operations-daily-update`
- `dashboard`: `engos-operations-delivery-dashboard`
- `debug`: `engos-debug-diagnose-failure`
- `debugging`: `engos-debug-diagnose-failure`, `engos-design-architecture`
- `delivery`: `engos-delivery-address-code-review`, `engos-delivery-artifact-embed`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-delivery-resolve-conflict`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`
- `demo`: `engos-browser-demo-recorder`
- `design`: `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-freshness-sweep`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-design-shaping`, `engos-design-specify-change`
- `diagnose`: `engos-debug-diagnose-failure`
- `diagram`: `engos-delivery-diagram-contract-artifacts`
- `digest`: `comms-digest`
- `docs`: `engos-quality-docs-review`
- `dynamic`: `engos-content-dynamic-html-presentations`
- `editor`: `engos-meta-instruction-editor`
- `embed`: `engos-delivery-artifact-embed`
- `engineering`: `engos-audit-engineering-progress`
- `engos`: `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`, `engos-browser-demo-recorder`, `engos-content-dynamic-html-presentations`, `engos-debug-diagnose-failure`, `engos-delivery-address-code-review`, `engos-delivery-artifact-embed`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-delivery-resolve-conflict`, `engos-design-architecture`, `engos-design-frame-from-vague`, `engos-design-freshness-sweep`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-design-shaping`, `engos-design-specify-change`, `engos-memory-context-continuity`, `engos-memory-threader`, `engos-meta-instruction-editor`, `engos-meta-supercharge`, `engos-meta-uac-import`, `engos-operations-daily-update`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-operations-gtd-sources`, `engos-operations-gtd-things3`, `engos-operations-ic-assistant`, `engos-optimization-auto-research`, `engos-orchestration-batman`, `engos-orchestration-crew`, `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`, `engos-reconciliation-converge`, `engos-route-intent`, `engos-triage-my-inbox-chat-pulse`
- `excellence`: `engos-operations-delivery-excellence-prep`
- `failure`: `engos-debug-diagnose-failure`
- `feature`: `engos-audit-feature-status`
- `frame`: `engos-design-frame-from-vague`
- `freshness`: `engos-design-freshness-sweep`
- `from`: `engos-design-frame-from-vague`
- `gate`: `engos-quality-shaping-gate`
- `gitops`: `engos-quality-gitops-review`
- `goal`: `engos-design-plan-to-goal`
- `harness`: `engos-audit-harness`
- `health`: `engos-audit-code-health`
- `html`: `engos-content-dynamic-html-presentations`
- `impact`: `engos-audit-change-impact`
- `implement`: `engos-delivery-implement-slice`
- `implementation`: `engos-design-plan-implementation`
- `import`: `engos-meta-uac-import`
- `inbox`: `engos-triage-my-inbox-chat-pulse`
- `incident`: `engos-audit-opex-incident-review`
- `instruction`: `engos-meta-instruction-editor`
- `intake`: `jira-intake-review`
- `intel`: `engos-audit-weekly-intel`
- `intent`: `engos-route-intent`
- `jira`: `jira-intake-review`
- `loopy`: `loopy`
- `memory`: `engos-memory-context-continuity`, `engos-memory-threader`
- `meta`: `engos-meta-instruction-editor`, `engos-meta-supercharge`, `engos-meta-uac-import`
- `operations`: `engos-operations-daily-update`, `engos-operations-delivery-dashboard`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-operations-gtd-sources`, `engos-operations-gtd-things3`, `engos-operations-ic-assistant`
- `opex`: `engos-audit-opex-incident-review`
- `optimization`: `engos-optimization-auto-research`
- `orchestration`: `engos-orchestration-batman`, `engos-orchestration-crew`
- `packaging`: `engos-delivery-diagram-contract-artifacts`, `engos-meta-uac-import`, `engos-reconciliation-converge`
- `pitch`: `engos-audit-pitch-review`
- `plan`: `engos-design-plan-implementation`, `engos-design-plan-to-goal`
- `planning`: `engos-browser-demo-recorder`, `engos-delivery-resolve-conflict`, `engos-design-plan-implementation`, `engos-design-plan-to-goal`, `engos-meta-supercharge`, `engos-meta-uac-import`, `engos-operations-gtd-planning`
- `prep`: `engos-operations-delivery-excellence-prep`
- `presentations`: `engos-content-dynamic-html-presentations`
- `progress`: `engos-audit-engineering-progress`
- `prompting`: `engos-design-architecture`, `engos-meta-supercharge`
- `pulse`: `engos-triage-my-inbox-chat-pulse`
- `quality`: `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`
- `reconciliation`: `engos-reconciliation-converge`
- `recorder`: `engos-browser-demo-recorder`
- `research`: `engos-optimization-auto-research`
- `resolve`: `engos-delivery-resolve-conflict`
- `review`: `engos-audit-change-impact`, `engos-audit-code-health`, `engos-audit-engineering-progress`, `engos-audit-feature-status`, `engos-audit-harness`, `engos-audit-opex-incident-review`, `engos-audit-pitch-review`, `engos-audit-weekly-intel`, `engos-delivery-address-code-review`, `engos-delivery-diagram-contract-artifacts`, `engos-delivery-implement-slice`, `engos-design-shaping`, `engos-meta-instruction-editor`, `engos-operations-delivery-excellence-prep`, `engos-operations-gtd-planning`, `engos-orchestration-crew`, `engos-quality-code-review`, `engos-quality-docs-review`, `engos-quality-gitops-review`, `engos-quality-shaping-gate`, `engos-quality-testing-review`, `jira-intake-review`, `loopy`
- `route`: `engos-route-intent`
- `routing`: `engos-route-intent`
- `shaping`: `engos-design-shaping`, `engos-quality-shaping-gate`
- `slice`: `engos-delivery-implement-slice`
- `sources`: `engos-operations-gtd-sources`
- `specify`: `engos-design-specify-change`
- `status`: `engos-audit-feature-status`
- `supercharge`: `engos-meta-supercharge`
- `sweep`: `engos-design-freshness-sweep`
- `testing`: `engos-quality-testing-review`
- `things3`: `engos-operations-gtd-things3`
- `threader`: `engos-memory-threader`
- `triage`: `engos-triage-my-inbox-chat-pulse`
- `update`: `engos-operations-daily-update`
- `vague`: `engos-design-frame-from-vague`
- `weekly`: `engos-audit-weekly-intel`

## All Capabilities
### Address Code Review — PR/MR Feedback Resolution
- Slug: `engos-delivery-address-code-review`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - address the review comments
  - fix the MR feedback
  - resolve PR comments
  - apply the requested changes from reviewers
  - address code review
  - address selected reviewer comments
  - implement requested changes from MR discussions
- Summary: Apply selected pull request or merge request feedback with tightly scoped edits, then prepare the fix for re-review. Use only when actionable reviewer comments already exist; use code review for pre-commit or pre-push judgment.

### Analyze Context — Durable Multi-File Investigation
- Slug: `engos-memory-context-continuity`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - analyze several files or transcripts over a long session
  - keep durable analysis notes that survive context loss
  - continue an investigation after its branch or worktree was removed
  - process a broad repo investigation one item at a time
  - recover and continue a previously interrupted analysis
  - preserve progress across a long research or audit workflow before a later recommendation step
- Summary: Maintain durable context, todo, and insight state for a multi-file or multi-source investigation that must survive compaction, session changes, branch changes, or worktree removal. Use when analysis must be resumed; do not use for a one-off report or final decision.

### Architecture Studio
- Slug: `engos-design-architecture`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - design or review an API contract
  - propose a schema, indexing plan, or data model
  - choose between design patterns or refactor directions
  - design a system topology, reliability model, or scale strategy
  - produce a migration-safe architecture recommendation with rollback guidance
- Summary: Design APIs, data models, patterns, or systems with explicit boundaries, trade-offs, failure modes, migration, rollback, and validation. Use for concrete architecture decisions; do not use for prompt hardening or behavioral evaluation.

### Auto-Research — Goal-Driven Improvement Research, Evaluation, and Promotion
- Slug: `engos-optimization-auto-research`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `v2.1`
- Invocation hints:
  - improve this prompt, workflow, tool, or system and prove it got better
  - search for a better version of this component
  - compare these prompt or capability variants behaviorally
  - prove this imported or revised capability is better than baseline
  - tell me whether this candidate is good enough to promote
  - run experiments against a goal and tell me what actually wins
  - turn our failures into future eval cases
  - optimize this system without regressing quality
  - guide me from setup to experiments to commit and merge
- Summary: Run bounded, baseline-controlled experiments to improve prompts, skills, workflows, tools, or code and decide whether a candidate is ready for promotion. Use when better behavior must be measured; do not use for unmeasured brainstorming.

### Batman — Evidence-Gated Delivery Controller
- Slug: `engos-orchestration-batman`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - Use `engos-orchestration-batman` for end-to-end implementation through subagent-driven development and blocking review gates.
  - Use Batman for a contract, metric, safety path, shipped defect, or other implementation that requires independent evidence and landing.
  - Do not invoke Batman for advice, a one-pass edit, or a review that excludes implementation.
- Summary: Run the explicitly requested, evidence-gated delivery protocol through independent subagents, TDD, blocking reviews, verification, documentation, Git health, and authorized landing. Use for implementation work that requires controller-owned sequencing and evidence.

### Change Impact Rollup
- Slug: `engos-audit-change-impact`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Roll up an org's merged and open GitLab and GitHub changes for a time window into a fact-checked, business-impact report: each bullet states its likely impact (inference) and what changed (fact) with links. The roster is the reporting tree in the Appian Home org chart. Use for what-did-my-org-ship-and-why-it-matters updates; do not use for git metrics dashboards, Jira or chat status reports, or code review.

### Codebase Health Audit — Brownfield Structural Risk Report
- Slug: `engos-audit-code-health`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - audit this codebase for structural health
  - find LOC hotspots, god objects, coupling, or likely dead code
  - verify whether prior codebase-health findings still hold
  - compare this repo against a previous audit snapshot
  - produce a read-only brownfield health report
  - identify slice-ready refactors from concrete structural metrics
  - detect structural drift since the last audit
  - inventory generated, backup, and temporary-file cruft without deleting it
- Summary: Perform a read-only structural audit of a brownfield codebase, measuring hotspots, coupling, god objects, dead-code candidates, prior findings, and drift. Use for repository health; do not use for feature completeness or diff review.

### Commit Review — Git Commit Quality Gate
- Slug: `engos-quality-code-review`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - review the latest commit
  - review my staged changes before I commit
  - review this diff before I push
  - check whether this diff is too broad
  - judge whether AI-generated changes are over-engineered
  - tell me if this commit message and change scope are strong enough to merge
- Summary: Review a staged change, diff, commit, or branch for correctness, scope, simplicity, lifecycle risk, and merge readiness before commit, push, merge, or release. Use for judgment; do not use to apply reviewer feedback.

### Comms Digest
- Slug: `comms-digest`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - Scheduled: run twice each weekday, for example 6:00 AM and 1:00 PM in the profile's `timezone`. Scheduled runs never ask and never wait.
  - On demand: "comms digest", "tidy now", "restore my sidebar from <snapshot>".
  - Do not load for replying to messages or interactive triage with sends; use `engos-triage-my-inbox-chat-pulse`.
- Summary: Scheduled Google Chat and Gmail digest that surfaces only what needs one person, proposes numbered email and Chat clean-up, and runs a weekly reversible sidebar tidy. Use for a twice-daily comms digest, a Monday sidebar tidy, or restoring a sidebar from a snapshot. Never sends, posts, replies, marks read, or permanently deletes. Do not use for interactive triage or sending replies.

### Converge — Multi-Source Synthesis, Conflict Surfacing, and Final Recommendation
- Slug: `engos-reconciliation-converge`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - compare these ideas and pick one
  - synthesize these documents into one proposal
  - converge on the best plan
  - tell me what to keep, what to reject, and why
  - surface the real conflicts before we decide
- Summary: Compare multiple sources, drafts, or proposals, surface conflicts and gaps, and produce one defensible recommendation with explicit trade-offs. Use when competing inputs must converge; do not hide incompatible ideas in a blended summary.

### Cross-Harness Scaffolding Audit
- Slug: `engos-audit-harness`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - audit the instructions, rules, or skills around this model after an upgrade
  - find old-model scaffolding in Claude Code, Codex, Grok Build, Kiro, OpenCode, or Grok Bot
  - propose a smaller instruction file or loop without applying it
  - check agent loop caps, reminders, and prompt scaffolding in Python or TypeScript
  - compare what exists with what the harness actually loads
- Summary: Use when asked to audit, slim down or re-tune the scaffolding around an AI model after a model upgrade: instruction files, steering, rules, skills, agent configs, hooks, routine prompts, bot charters, loop limits, or the loop code of an agent app (Python/TypeScript Agent SDK). Works for Claude Code, Codex, Grok Build, Kiro, OpenCode and Grok Bot. Report-only: it finds old-model scaffolding, proposes a stripped variant as a diff that is never applied, and can optionally A/B test the change (spends tokens, off unless the user opts in).

### Demo Recorder — Automated Playwright Demo Generation
- Slug: `engos-browser-demo-recorder`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - "Use `engos-browser-demo-recorder` to create a Playwright demo of the agent feedback feature on our Swagger UI."
  - "Use `engos-browser-demo-recorder` to generate a recorded walkthrough of the new dashboard."
  - "Use `engos-browser-demo-recorder` to script a demo that creates a resource, runs it, and shows the trace output."
- Summary: Plan and generate a complete Playwright browser walkthrough with authentication, realistic pacing, and video capture. Use when the goal is a shareable product demo; do not use for test coverage or CI.

### Diagnose a Failure
- Slug: `engos-debug-diagnose-failure`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Reproduce, localize and explain a software failure using bounded experiments that distinguish competing causes. Use for failing tests, builds or unexpected runtime behavior; return a supported cause or an explicit unknown with evidence for repair handoff.

### Docs Review Expert — Documentation IA, Drift, and Release Hygiene
- Slug: `engos-quality-docs-review`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - judge the repo documentation quality or organization
  - tell me what belongs in `README.md` versus `docs/`
  - check whether release docs, setup docs, or examples drifted
  - make docs cleaner, more linkable, or more readable
  - review a PR or release for documentation hygiene
- Summary: Review repository documentation for information architecture, stale commands, broken links, misplaced content, drift, and release hygiene. Use when docs quality or discoverability is the primary concern; do not use for ordinary sentence editing.

### Dynamic HTML Presentations
- Slug: `engos-content-dynamic-html-presentations`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Compatibility: HTML works in modern browsers; bundled PNG exporter requires macOS 13+; PPTX helper requires Python 3.9+.
- Summary: Create a self-contained HTML presentation and, when requested, validated PNG or image-only PPTX exports from a topic, outline, or source material. Use for visual narrative deliverables; do not use for browser demos or plain reports.

### Engineering Progress Report
- Slug: `engos-audit-engineering-progress`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - generate an engineering progress report from git history
  - summarize team velocity, code churn, release timeline, or architecture movement
  - build a local or Drive-hosted HTML report for one repo or a configured fleet
  - refresh author-scoped report configuration from an organization directory
  - sync previously generated reports from Drive to the local report folder
- Summary: Generate a Git-derived engineering progress dashboard for one repository or a configured fleet, including activity, churn, authors, and releases. Use for periodic engineering activity audits; do not use for Jira story points, feature completeness, code review, or code-quality approval.

### EngOS Audit — Operational Excellence Incident Review
- Slug: `engos-audit-opex-incident-review`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `3.0.0`
- Author: `Amol Shah; uplifted for Core-Prompts`
- Summary: Generate an evidence-backed Daily OpEx Digest and optional incident drill-downs from current Jira incidents, prior snapshots, DPAs, and postmortems. Use for decisions, owner accountability, daily progress, stalled work, estate patterns, SLA tracking, Five Whys, and executive meeting preparation.

### Engos Operations Daily Update
- Slug: `engos-operations-daily-update`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Daily update kit for an org's shared status doc in Google Docs. Creates the doc if it does not exist (areas and initiatives, each with an owner), otherwise adds today's updates: each designated leader (the tab's updater) drafts daily updates for their initiatives (or, when they ask, for someone else's) from Gmail, Calendar, Chat, Drive, Jira, GitLab and GitHub, reviews them, and publishes on their OK; the doc owner closes out the day at 3pm (marks missed tabs, rebuilds the overview) and can send a summary to readers. Use when the user types /engos-operations-daily-update (with or without a command such as help, update, close, initiative done, reader add), or says 'do my daily update', 'set up the status doc', or 'close out the day'. Prefer this over daily-status-brief in this folder.

### Engos Operations Delivery Dashboard
- Slug: `engos-operations-delivery-dashboard`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Run and maintain the engineering dashboard Sheet (Jira intent, code delivery, and how well they agree) at SBU, Group, Team, and Individual level. Use for /engos-operations-delivery-dashboard commands, refreshing the dashboard, asking questions of it, managing its roster, thresholds, and viewers. Never for ranking people.

### EngOS Operations — Delivery Excellence Prep
- Slug: `engos-operations-delivery-excellence-prep`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `1.0.0`
- Author: `EngOS`
- Summary: Weekly prep for a Delivery Checkpoint meeting. The first run walks the leader through onboarding and can create the Delivery Excellence doc; after that it: builds the dated tab in the Delivery Excellence doc, runs the read-only audit of Goals, Jira epics, doc comments and feature cards, and writes draft comments for the leader to review. Posts nothing. Use on the Tuesday before the Thursday checkpoint.

### Engos Orchestration Crew
- Slug: `engos-orchestration-crew`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `v1.1`
- Summary: Design, launch and oversee a multi-agent crew in any agent harness (Claude Code, Kiro, Codex, Gemini CLI, or any harness that can start sub-agents and read and write files) that runs a long job to a defined goal against acceptance criteria fixed up front: a lead, workers, fresh verifiers, a safety watch and an independent drift auditor, with change control. Use when the user types /engos-orchestration-crew (with or without a command such as help, design, launch, status, end) or wants a long, checkable, multi-agent job (an A/B evaluation, QA of a built system, an audit or a migration) run unattended with no drift. Do not use for short or single-agent tasks.

### Feature Status — Deep Completeness Analysis
- Slug: `engos-audit-feature-status`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - how complete is this feature
  - what is left to ship
  - compare scope vs implementation
  - find gaps in this feature
  - feature readiness check
  - what is blocking this feature from shipping
  - audit this feature against the spec
  - what's the gap between spec and code
  - pre-ship readiness check for this feature
- Summary: Audit a feature’s stated scope against code, tests, configuration, specifications, tickets, and Git history, then report completion states, drift, gaps, and shipping priorities. Use for feature readiness; do not use for repository-wide health or Git-only activity reports.

### Frame a Vague Problem
- Slug: `engos-design-frame-from-vague`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Normalize rough input and draft a solution-free frame with affected people, outcome, why-now, actual appetite, walk-away and answerable uncertainties. Supports the shaping conductor; does not choose architecture or invent human decisions.

### GitOps Review — Repo Hygiene, CI, Release, and Merge Gate
- Slug: `engos-quality-gitops-review`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - judge the repo organization or GitOps hygiene
  - make sure my commits are logically scoped and messages are strong
  - check whether my PR is ready to merge
  - confirm CI is green on GitHub and GitLab
  - merge, push, package, tag, release, or clean up branches
  - update changelog or release notes as part of a release gate
- Summary: Assess repository hygiene, commit and pull request or merge request readiness, CI, packaging, merge, tag, and release prerequisites across GitHub and GitLab. Use for release or merge gates; do not claim hosted state without current verification.

### GTD Planning (method)
- Slug: `engos-operations-gtd-planning`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - "plan my day" runs `daily-plan`. "weekly review" runs `weekly-review`. "triage my inbox" runs `triage`. "daily close" runs `daily-close`. "plan my week" runs `weekly-plan`. "capture my tasks" runs `capture`.
  - A scheduler start is unattended: `capture` only.
  - No task adapter or source reachable: paste-in mode.
- Summary: Run the GTD loop (capture, clarify, organize, reflect, engage) for one person using whatever task system and sources they have. Use when the user says "plan my day", "weekly review", "triage my inbox", "daily close", "plan my week", "capture my tasks", or asks to turn email, chat, comments, calendar or meeting notes into a clean task list. Do not use to manage a team, assign work to others, or edit another person's task system.

### GTD Sources
- Slug: `engos-operations-gtd-sources`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - Load this skill when the GTD method runs `capture`, or needs the day's meetings and free minutes from the calendar.
  - Load one adapter at a time, by route.
  - Adding a source: write one adapter file to the source contract, add its route to `resource-map.json`, and add a row to the Index.
- Summary: Read-only source adapters that feed the GTD planning method: Gmail, Chat, Drive comments, Calendar and Gemini meeting notes, plus the contract for adding more. Use when the GTD method runs capture or needs calendar and meeting context, or when someone is writing a new source adapter. Do not use to send, reply, post, mark read, accept or edit anything, and do not use without the method skill.

### GTD Things 3 adapter
- Slug: `engos-operations-gtd-things3`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - Use for `snapshot`, `get`, `logbook`, `add`, `move`, `clear-schedule` against Things 3 on macOS.
  - Use only when the profile lists `things3` under adapters.
  - Run `capabilities` first if the contract version is in doubt.
- Summary: Task-system adapter that lets the GTD planning method read and write Things 3 on macOS through a bundled script. Use when the profile lists `things3` under adapters, or when the GTD method needs snapshot, inspect, history, capture, relocate, schedule, annotate or retag against Things 3. Do not use on other platforms, for Things Cloud or iOS, or to run the planning method itself.

### Implement a Bounded Slice
- Slug: `engos-delivery-implement-slice`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - “Implement this accepted task and stop with a reviewable patch.”
  - “Fix the boundary error, show the focused regression result, and do not commit.”
  - “Use `engos-delivery-implement-slice` for the next bounded step; preserve the unrelated dirty files.”
  - For existing selected reviewer feedback, begin with `engos-delivery-address-code-review`. For an explicitly requested controller protocol, use `engos-orchestration-batman`; this capability does not start it.
- Summary: Implement one bounded software change from an accepted task or clear request, preserve unrelated work, and report verification tied to the actual patch. Use for a scoped feature or repair; use the review-feedback capability when selected reviewer comments define the work.

### Incident Commander Assistant
- Slug: `engos-operations-ic-assistant`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - track an active incident and prompt for next steps
  - validate incident artifacts and process compliance
  - guide through Incident Commander tier escalation
  - generate handoff briefings for IC transfer
  - determine if executive communication is required
  - remind about overdue status updates or postmortem deadlines
  - use the internal incident runbook for this Appian incident
  - switch to generic incident commander guidance
- Summary: Guide an Incident Commander through phase tracking, status cadence, artifact checks, escalation prompts, handoff, resolution, and postmortem work without making incident decisions. Use during an active incident or postmortem.

### Instruction Editor
- Slug: `engos-meta-instruction-editor`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - remove AI-ish, Claude-ish, ChatGPT-ish, corporate, or exhausting phrasing
  - apply Google developer documentation style to a prompt or skill
  - tighten or shorten instructions without changing behavior
  - clarify actors, conditions, commands, or outputs
  - audit an instruction artifact for readability or translation risk
  - compare an edited instruction against its original contract
- Summary: Audit, rewrite, diff, or verify prompts, skills, and agent instructions for clarity while preserving commands, authority, safety boundaries, and behavior. Use when instruction preservation is the central task; do not use for general prose editing.

### Jira Intake Review
- Slug: `jira-intake-review`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - Scheduled: weekday mornings after the profile's `cutoff_time`.
  - On demand: "jira intake review", "what came in sideways", "draft the owner messages".
  - Do not load for sprint reporting, ticket hygiene sweeps, or editing tickets.
- Summary: Daily read-only review of the new tickets in a Jira filter: what came in, what came in sideways (no epic, no initiative, no feature card, wrong home), who owns the fix, and the next action. Use for a weekday morning intake report or an owner-by-owner follow-up draft. Never edits, comments on, assigns, or closes tickets and never sends messages. Do not use for sprint reporting or ticket hygiene sweeps.

### Loopy — Bounded Agent Loops
- Slug: `loopy`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Discover, find, compare, audit, repair, adapt, craft, run, debrief, and prepare repeatable AI-agent loops for publication. Use when a user asks to analyze code or coding threads for recurring work, find a published loop, interview them to turn a goal into a bounded loop, review a loop for weak checks or unsafe authority, execute a loop with an evidence receipt, learn from completed runs, or validate and submit a loop to Loop Library.

### Merge Conflict Resolution — Structured Conflict Analysis
- Slug: `engos-delivery-resolve-conflict`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - help me resolve this merge conflict
  - compare these conflicting branch edits and tell me what survives
  - preview how to merge this branch safely
  - tell me what content is orthogonal versus contradictory
- Summary: Analyze and plan the safe resolution of Git or document conflicts while preserving valuable content, exposing contradictions, and defining verification. Use when an actual merge or content conflict exists; do not use for ordinary proposal disagreement without conflict markers.

### Pitch — Shape Up Pitch Creation, Review, Scoring, and Improvement
- Slug: `engos-audit-pitch-review`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `v1.3`
- Invocation hints:
  - create a pitch / write a pitch / scaffold a pitch
  - review this pitch / critique this pitch
  - score this pitch / rate this pitch
  - improve this pitch / make this pitch better / harden this pitch
  - compare these pitches
  - which pitches need work / pitch audit / pitch status
  - is this pitch ready to bet on
  - bootstrap a pitch from this goal
  - what does good integration proof look like / how do I prove integration / what spike do I need
- Summary: Create, review, score, improve, or export Shape Up pitches by checking problem framing, appetite, architecture, rendered diagram and contract artifacts, dependencies, integration proof, risks, and betting readiness. Use for pitch artifacts; do not use for feature status or general proposal synthesis.

### Plan Implementation
- Slug: `engos-design-plan-implementation`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Plan independently verifiable implementation tasks from accepted requirements and an optional supplied design. Use for multi-step planning or revising unfinished work with explicit dependencies, interfaces, allowed writes and stop conditions; preserve the existing tracker and leave execution, delegation and goal creation to their owners.

### Plan to Goal Design
- Slug: `engos-design-plan-to-goal`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - turn this approved plan into a goal
  - prepare a copyable Goal-mode objective and iteration setting
  - convert this implementation brief into a durable goal packet
  - make this long-running goal research the repository before it edits
  - create a goal, spec, and verifier without assuming every CLI has `/goal`
- Summary: Compile a reviewed plan or intent into a host-aware goal, durable specification, and task-specific verifier with explicit trust, drift, stop, and rollback conditions. Use when a bounded long-running goal packet is needed; do not use for ordinary one-step implementation.

### Pulse — Comms Triage
- Slug: `engos-triage-my-inbox-chat-pulse`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - check my email / inbox / messages
  - what needs my attention
  - any urgent messages
  - triage my comms / communications
  - what's new in chat
  - pulse, engos-triage-my-inbox-chat-pulse /hot, engos-triage-my-inbox-chat-pulse /email, engos-triage-my-inbox-chat-pulse /chat
- Summary: Triage Gmail and Google Chat into a deterministic attention queue with priority, links, and approved follow-up actions. Use when deciding what communications need attention; triage is read-only and actions require explicit approval.

### Route Intent
- Slug: `engos-route-intent`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Choose a starting skill when the desired outcome, next step or needed depth is unclear. Route across the current Core-Prompts catalog, ask material questions with Other/free text, and explain conditional handoffs. Skip intake for clear direct tasks or a named skill.

### Shape a Problem into a Pitch
- Slug: `engos-design-shaping`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Summary: Guide product and engineering from rough notes through solution-free framing, evidence collection, shaping, independent review and verified delivery. Use for a shaping workshop, run progress or resume; use pitch review alone for a finished pitch assessment.

### Shape Up Stage Gate
- Slug: `engos-quality-shaping-gate`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `v1.0`
- Summary: Check whether a shaping stage may advance from its actual artifacts, evidence and prior receipts. Reject solution-in-framing, invented evidence, unresolved material questions, stale reviews and incomplete publication. Use within guided shaping or independent pitch review.

### Shaping Artifact Author — Diagrams, Contracts, and Security Ownership
- Slug: `engos-delivery-diagram-contract-artifacts`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `v1.1`
- Summary: Author a surface-agnostic shaped-pitch artifact bundle with Mermaid component, sequence, and data-flow diagrams plus API/contracts and security-owner tables. Use when a shaped solution needs durable visual and contract evidence before review or betting; do not invent component internals or place artifacts on external surfaces.

### Shaping Artifact Embed — Surface Adapters and Placement Evidence
- Slug: `engos-delivery-artifact-embed`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `v1.1`
- Summary: Format Framed or Shaped documents and place authored shaping bundles through explicit HTML, PR/MR, chat, Google Doc or wiki adapters. Use native Mermaid or source-bound SVG/PNG, preserve native tables and report unverified placement explicitly.

### Specify a Change
- Slug: `engos-design-specify-change`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - “Specify this feature before we plan it” selects `requirements_first` by default.
  - “We already have this design; derive the requirements” selects `design_first`.
  - “Specify this bugfix and preserve existing behavior” selects `bugfix`.
  - A request for a material architecture choice goes to `engos-design-architecture`.
- Summary: Specify a feature, design-led change, or bugfix with source-backed requirements, acceptance conditions, explicit assumptions and unchanged behavior. Use before planning when the change needs a specification; preserve existing formats and leave architecture, task planning and implementation to their owners.

### SuperCharge — Prompt Engineering, Planning Hardening, and Graded Improvement
- Slug: `engos-meta-supercharge`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Version: `v5.1`
- Invocation hints:
  - make this prompt better
  - harden this plan
  - compare these options and converge on one recommendation
  - compare these prompt variants, then tell me whether behavioral proof is needed
  - critique this proposal from several angles
  - run adversarial debate, Bull/Bear/Decider analysis, or `/debate /deep`
  - grade this output and iterate it upward
  - design an agentic workflow or prompt stack
- Summary: Harden a prompt, plan, proposal, or workflow through the smallest useful sequence of simplification, inversion, adversarial critique, contract checks, debate, or grading. Supports `/catchup` for verified session reconstruction with exact tables, status markers, and validation. Use when the artifact needs stronger reasoning or execution guidance; use behavioral evaluation for proof.

### Sweep Design Freshness
- Slug: `engos-design-freshness-sweep`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - “Check whether this design is still needed” or “refresh this ticket before planning.”
  - “Is this still blocked?” selects current evidence and owner-confirmation checks.
  - Not for ordinary prose corrections, status-only reporting, broad engineering
- Summary: Execute a read-only freshness sweep before designing, planning or resuming ticket-backed work. Read every in-scope ticket comment and MR note and fourteen days of area-owner merges across involved repos; report changed assumptions and today's simpler path, and refuse technical blocked verdicts without the responsible owner's exact confirmation.

### Testing Studio — Test Design and Coverage Analysis
- Slug: `engos-quality-testing-review`
- Type: `skill`
- Install target: `global`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - generate unit tests
  - design end-to-end tests
  - find edge cases we are missing
  - show me coverage gaps
  - tell me what to test first for this change
- Summary: Design or generate tests, edge cases, and coverage-gap analysis for a defined behavior without claiming tests were run. Use when test design is the primary deliverable; use GitOps review for release readiness.

### Threader — Full-Thread Transcript Export and Recall Capture
- Slug: `engos-memory-threader`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - export this thread
  - give me a transcript of this conversation
  - create a durable handoff file from the current chat
  - prepare this thread for another model, reviewer, or archive system
- Summary: Export the current conversation as a faithful transcript or durable handoff, preserving turn order, AI output fidelity, artifacts, and missing-history disclosure. Use for archival or transfer; do not blend export with analysis.

### UAC Import — Capability Intake, Quality Review, and Uplift
- Slug: `engos-meta-uac-import`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - import a prompt, prompt pack, or capability into this repo
  - classify whether this source should become a skill, agent, or manual review
  - explain how this external source would land into SSOT and descriptors
  - judge whether a candidate is ready to apply
  - tell me whether this import needs stronger behavioral proof before landing
- Summary: Improve skills and agents through Core-Prompts plan, judge, and apply while preserving their surface scope. New agent surfaces require explicit user approval. Use for capability intake and improvement; do not use for ordinary prose editing or deployment.

### Weekly Intelligence — Multi-Source Progress Report with Fact-Check Audit
- Slug: `engos-audit-weekly-intel`
- Type: `skill`
- Install target: `repo_local`
- Supported CLIs: `claude, codex, gemini, grok, kiro`
- Invocation hints:
  - what happened this week / last week / since Tuesday
  - weekly status report for my team
  - summarize progress across these chat spaces and repos
  - give me something I can share with leadership
  - pull together what we accomplished and what's at risk
- Summary: Collect and fact-check project information from issue trackers, Git, code review, Chat, and documents, then produce one executive report with technical appendices and source confidence. Use for multi-source periodic intelligence; do not use for Git-only reports, inbox triage, or feature audits.
