# Cross-harness harness auditor - research and design (2026-12-04, ET)

Requested by Medhat (t89u). Report-only. Nothing installed on his Mac; machine 9e928323 not touched.

## 1. What Claude Code actually ships (corrects my 12-04 explanation)

Claude Code has TWO audits, and they cover different things:

| Audit | Reads | Source |
|---|---|---|
| `/doctor prompt-audit [path]` (v2.1.283+), also `/claude-api prompt-audit` (v2.1.221+) | Your instructions: CLAUDE.md files, skills, tool descriptions, other config; flags text written for older models or that conflicts; proposes a diff | Claude Code docs: skills page, commands page |
| `/claude-api harness-audit` (v2.1.335+, Dec 3 2026) | Agent harness CODE you wrote (loop limits, sub-agents, context management, injected reminders, session-start code); proposes a diff | Changelog 2.1.335; skills page table |

Details from a third-party read of the bundled procedure (not Anthropic docs; treat as secondary): it inventories seven areas
(loop limits, tools and results, context management, sub-agents/review stages, injected text, request settings,
session-start/resume/compaction code); each finding carries file:line, pattern, assumption, the model it was tuned for and a
confidence; only high/medium findings with a code action reach the diff; an empty diff is valid; it runs no project code;
it does NOT read `.claude/settings.json` (so registered hooks are outside its inventory), skips `.env`/credentials, and
audits only Claude routes. Its "prime directive": a harness setting is a per-model artifact; every removal is a hypothesis to
measure. Four classes: guards the model now supplies itself (removal candidates), per-model settings (re-set or "measure"),
measured values (keep only with a recorded measurement), facts the model cannot supply (keep, incl. permission boundaries).
For a guardrail that relies on the model behaving, the fix is to ADD a structural boundary and keep the behavioral layer.
The public `prompt-audit` guide also carries a "what not to flag" keep list (context is never cruft; length alone is not
cruft; fragile operations keep exact scripts; tool contracts stay; prohibitions on demonstrated failures stay).
UNVERIFIED: the bundled `harness-audit.md` itself (not in the public anthropics/skills repo that I could fetch; the third-party
article says it unpacks from the binary into a temp `bundled-skills` folder).

Consequence for Medhat's bots: for CLAUDE.md/AGENTS.md/steering-style files, `harness-audit` is the wrong tool; `prompt-audit`
is. `harness-audit` fits only code loops (Agent SDK apps, wrapper repos, batch jobs with tools). Both are Claude-only.

## 2. Per-harness surface (what to scan, how to see what loaded, native audit, where hard guardrails live)

| Harness | Instruction / scaffold surface | See what loaded | Native audit | Hard guardrails |
|---|---|---|---|---|
| Claude Code | `CLAUDE.md`, `CLAUDE.local.md`, `.claude/rules`, `.claude/skills`, `.claude/agents`, commands, `.claude/settings.json`, `.mcp.json` | `/context`, `/memory`, `/hooks`, `/permissions` | `/doctor prompt-audit`, `/claude-api harness-audit` | permission allow/ask/deny rules, hooks (new `Interrupt` event in 2.1.335) |
| Codex CLI/app | `AGENTS.md` chain (`~/.codex/AGENTS.override.md` or `AGENTS.md`, then root to cwd, one file per dir, 32 KiB default cap `project_doc_max_bytes`), `~/.codex/config.toml`, skills (`skills.config`) | `/hooks`; `/status` has an Agents.md row but a community guide says it can be stale; `codex debug prompt-input` prints the model-visible prompt (community guides, UNVERIFIED in official docs) | none found | `rules/*.rules` `prefix_rule(decision = allow/prompt/forbidden)` (forbidden wins); `hooks.json` at `/etc/codex`, `~/.codex`, trusted `.codex/` (non-managed hooks need trust) |
| Grok Build TUI | `AGENTS.md`/`Agents.md`/`AGENT.md`/`CLAUDE.md`/`CLAUDE.local.md` (all load), `.grok/rules/*.md`, compat `.claude/rules` + `.cursor/rules` (plain `.md` only), skills in `.grok/skills`, `.claude/skills`, `.cursor/skills`, `.agents/skills`, `~/.grok/config.toml`; no size cap on rules | `grok inspect [--json]` (rules with approx token counts, skills, plugins, hooks, MCP), `/context`, `/hooks` | none found | deny rules (deny wins even over always-approve), `PreToolUse` hooks in `.grok/hooks/*.json` (needs folder trust; fail-open unless `failClosed: true`), `requirements.toml` enforced policy, sandbox |
| Grok Build desktop (Agents Window, formerly Cursor) | `.cursor/rules/*.mdc` with `alwaysApply`/`globs`/`description`, user rules, team rules, AGENTS.md, skills, subagents | rules list in app; alpha `/context` lists AGENTS.md + rule files (from my 12-03 brief, X Stack tracker, UNVERIFIED) | none found | `.cursor/hooks.json` (version 1, camelCase events, every permission hook can block, fail-closed), permissions reference, sandbox |
| Kiro CLI / IDE | `.kiro/steering/**/*.md` (front matter `inclusion: always / fileMatch / manual / auto`), `.kiro/agents/*.json` (`resources`, hooks, permissions), `.kiro/skills`, `.kiro/hooks/*.json`; agents inherit steering, skills, AGENTS.md by default | `/context show` (matched files, % of window), `/hooks` | none found | CLI V3 `permissions.rules` (capability + match + effect; deny beats allow; `toolsSettings`/`allowedTools` ignored in V3), hooks `PreToolUse` |
| Kiro crew | agent JSON under `~/.kiro/agents/` or Customize > Agents; a Shared Crew shares one environment, config and credentials, no per-person permissions in this release | same as CLI (UNVERIFIED for crew sessions) | none found | same agent permissions; note shared credentials widen blast radius |
| OpenCode | `AGENTS.md` chain (global + every dir up to project root; conflicts NOT resolved), `instructions` array (globs, URLs) in `opencode.jsonc`, `.opencode/agents/*.md`, `plugins`, `.opencode/plugins` | no documented loaded-list command found (UNVERIFIED) | none found | `permissions` array `{action, resource, effect}`, last match wins, deny blocks; plugin hooks |
| Grok Bot (this box) | bot charter = `agents/<id>/profile.json` `description` (always loaded), routine prompts `automations/*/automation.json`, skills (`managed-skills`, `workflows`, plugin skills), `agents/<id>/memory/profile.md`, shared user memory | no `/context`; size is measurable from the files; charters under `/workspace/company/cos/charters` are separate files | `routine-healthcheck` and `transcript-healthcheck` workflows exist (routine token waste, fleet friction); nothing for charter scaffolding | no user-visible hook/deny surface; platform approval cards + Auto-review (from the bot's own runtime rules, not a doc) |

Cross-harness facts that matter for the auditor:
- Grok Build TUI loads BOTH AGENTS.md and CLAUDE.md in one folder; Codex reads AGENTS.md; Claude Code reads CLAUDE.md. A repo with both can contradict itself (a third-party post counts roughly one in five public multi-tool repos; UNVERIFIED).
- The two Grok Build surfaces disagree: `.cursor/rules/*.md` loads in the TUI but is ignored in the Agents Window; `.mdc` is the reverse (docs.grok.com). Hook formats differ too.
- `SKILL.md` is the shared packaging unit: Claude Code, Grok Build (`.grok/skills`), Kiro (`skill://`), Codex (`skills.config`), OpenCode (`skill` permission action) all load it. That is why a skill can be the delivery vehicle.

## 3. Design

### (a) Static scanner (built: `scanner.py` + `rules.json` catalog 0.2.0)
Discovers files by harness path patterns, estimates always-loaded vs on-demand tokens (chars/4), and applies 21 config rules:
H01 pressure language, H02 hedges, H03 forced step order (softened when payment/auth/destructive steps are present),
H04 filler/trait lines, H05 iteration/budget caps, H06 near-duplicate agents, H07 duplicated lines across files,
H08 stale facts (old dates, pinned model names, missing paths), H09 prose guardrails, H10 possible contradictions,
H11 history narratives, H12 always-loaded size, H13 native limits (Codex 32 KiB, Kiro 50,000 chars per file), H14 AGENTS.md vs CLAUDE.md,
H15 skill description enumeration, H16 no structural guardrails in scope, H17 permissive permissions, H18 session-start injection,
H19 Grok Build surface mismatch, H20 exists-but-not-loaded (from `grok inspect`), H21 reported-vs-estimated token mismatch.
Every rule has class A-D, severity, confidence, why, fix. A keep-list regex tags security/permission/money/identity
lines so no stripped variant touches them. Still not built: parsing of TOML/JSONC permission configs.

### (a2) Loop-code rules (v0.2: `loopcode.py`, L01-L09)
The part Anthropic's `harness-audit` does for SDK code, for any SDK. Discovery: `.py/.ts/.tsx/.js/.mjs` files that import an LLM or agent
SDK (Anthropic, Claude Agent SDK, OpenAI, Google GenAI, LiteLLM, LangChain/LangGraph, Vercel AI SDK, Ollama, Mistral, xAI) and do not carry
`harness-audit: ignore` in their first 8 lines. Python is parsed with `ast` (keyword caps, `MAX_*` constants, `for range(N)` / counter `while`
loops around a model call, string literals for prompt scaffolding); TS/JS use regex. Nothing is imported or run.

| Rule | Looks for | Class | What the scanner does with a hit |
|---|---|---|---|
| L01 | hard-coded turn/iteration/retry caps | C | caps near cost/budget/safety/rate-limit words become "boundary, KEEP" (D, info); caps with a measurement note near them are C info; the rest are C medium: measure or justify |
| L02 | forced plan-then-act | A | removal candidate; plan approval before a risky action is a boundary, not a finding |
| L03 | manual truncation/summarisation/token thresholds | C | try vendor compaction; keep with a recorded measurement |
| L04 | model-name branches, pinned dated/old model ids | B | move into one per-model table with measurement date |
| L05 | shouting, forced order, filler, scratchpad tags, assistant prefill inside prompt strings | A | state real constraints plainly; prefill is unsupported on newer models |
| L06 | per-turn reminders, remaining-turn/token countdowns | A | keep environment facts, drop self-supplied reminders |
| L07 | permission callbacks, allow/deny lists, sandbox, budget caps, hooks | D | inventory only; this is the keep-list for every variant |
| L08 | "never delete/send/spend..." in a prompt string, no structural boundary in the same file | D | ADD enforcement, keep the prose (Anthropic's rule for model-reliant guardrails) |
| L09 | short hard-coded timeouts, sleep-and-poll loops | C | wait on a real completion signal; keep timeouts that bound cost/safety |
Limits: per-file heuristics (a boundary defined in another file looks missing to L08), TS/JS by regex, no cross-file call graph.

### (a3) `grok inspect --json` integration (v0.2: `grokinspect.py`)
When `grok` is on PATH the scanner runs `grok inspect --json` (cwd = scan root, 25 s timeout, stdin closed, never `--trust`), parses the
file list and token counts, and reports H20/H21 plus a Grok-reported-vs-estimated token table. When `grok` is missing it records "skipped" and why. Per the Grok Build CLI
reference `grok inspect` shows rules (path + approximate token count), skills, plugins, hooks and MCP servers; skill entries carry `name`, `description`, `source`, `userInvocable`,
and discovery entries `compatibilityStatus` (https://docs.grok.com/build/cli/reference ; /workspace/gbdocs). UNVERIFIED: the exact JSON key names for rules and
tokens. The parser therefore walks the JSON generically (any object with a path-like string and a token-like number = a loaded file, filed under its top-level section) and is tested only
against a fixture and a shim; the first run on a real install should be compared by eye. `grok` is not installed on this box.

### (a4) Optional A/B eval (v0.2: `evalrun.py`)
Off unless the user opts in; `plan` (default) prints invocations = tasks x 2 variants x runs plus a token estimate (default 40,000 tokens per run, an UNVERIFIED assumption; a
dollar figure only if `--price-per-mtok` is given) and runs nothing; `run` needs `--yes`, enforces `--max-invocations` (default 60) and an optional `--budget-usd`
(counted only from adapters that report cost). Variants are directories copied to a scratch dir per run; runs are interleaved A,B,B,A so drift hits both. Measures pass (task checks),
cost (UNKNOWN unless reported), wall time (median, min-max), turns, tokens. Command-type checks are refused without `--allow-check-commands`.

| Adapter | Command (headless) | Output used | Status |
|---|---|---|---|
| claude | `claude -p P --output-format json --max-turns N --allowedTools Read,Grep,Glob [--model M]` | `result`, `total_cost_usd` (client-side estimate), `num_turns`, `is_error` | documented (https://code.claude.com/docs/en/headless); on by default; not executed here |
| grok | `grok -p P --output-format json --cwd D --max-turns N --tools read_file,grep,list_dir [-m M]` | `text`, `num_turns`, `usage.total_tokens`, `total_cost_usd` (omitted when cost is incomplete) | documented (/workspace/gbdocs/14-headless-mode.md); on by default; not executed here |
| codex | `codex exec --json --sandbox read-only --ephemeral [-m M] P` | JSONL events; text from `item.*`, tokens from `usage`; no documented cost | UNVERIFIED, off (https://learn.chatgpt.com/docs/non-interactive-mode) |
| kiro | `kiro-cli chat --v3 --no-interactive --trust-tools=read_file,grep_search P` | plain text; no documented cost | UNVERIFIED, off (https://kiro.dev/docs/cli/headless/) |
| opencode | `opencode run --format json --dir D [-m provider/model] P` | NDJSON `text`, `step_finish` (cost/tokens from third-party docs) | UNVERIFIED, off (https://github.com/anomalyco/opencode/blob/v1.18.21/packages/web/src/content/docs/cli.mdx) |
| mock | reads `mock_response.txt` in the variant dir | n/a | test-only, spends nothing |
Read-only tools by default (`--allow-write` to change that). Three runs per cell is a smoke signal, not a significance test.

### (b) Skill (`SKILL.md`, v0.2, portable `engos-audit-harness` format)
Inventory (scanner incl. loop code + grok inspect + ask the harness what loaded) -> classify A-D with evidence -> stripped variant as diff, not applied (shared base + per-agent delta for
charters, with a keep-phrase proof and ADDED rules listed for approval) -> optional A/B (frozen tasks, x3 runs, pass/cost/time, estimate first) -> keep what earns its place -> report.
Re-audit at each model release.

### (c) Safety
Report-only; writes only to a report/scratch dir; never applies a diff without Medhat's OK; skips secret-like files; redacts token-like strings; never runs scanned
code; keep-list for security/permission/money/identity; findings on guardrails say "enforce structurally", never "delete"; eval is opt-in with an estimate, a `--yes`, an invocation cap and read-only tools.

### Recommendation: skill + one script. No MCP for v1.
- Skill-only is not enough: counting tokens, finding duplicates and checking paths are deterministic and the model does them badly and expensively.
- Skill + script works in every harness above because each can run a shell command and load a `SKILL.md`. Grok Bot has a shell on the box too.
- MCP adds install, auth and a server for no v1 benefit; revisit only if you want a central fleet dashboard or to run it from Grok Bot against a Mac folder.
- Do not start with a model-judged auditor alone: use the harness's native audit where it exists (Claude Code) and the scanner everywhere.

### Fit with `/engos-audit-harness`
"engos" exists in your workspace: it is Medhat's own EngOS repo (`medhatgalal/EngOS`, an engineering harness with its own constitution, gates, `.engos/skills`)
and the Core-Prompts repo distributes portable `engos-*` skills from `ssot/` to five host copies (including `.grok/skills`) via `build-surfaces.py`
(from `/workspace/harness-evolution/harnesses/core-prompts.md`, `prompts/core-prompts.md`, `harnesses/engos.md`). The natural home is a new Core-Prompts capability named `engos-audit-harness` (name kept exactly), with the scripts and `rules.json` as bundled files, regenerated into each host. UNVERIFIED: the repo's notes show single-file `ssot/<slug>.md` capabilities plus `.meta/capabilities/` descriptors and UAC import; whether a capability may carry a directory of bundled scripts, and what the descriptor requires, must be read from `.meta/capability-descriptor-contract.json` in the repo before the PR. Those repos are
private and Medhat-owned; I did not touch them. Putting it in "core prompt" proper is not recommended: it is a procedure to invoke, not text to carry on every turn.

## 4. First run on this box
See `reports/scan-2026-12-04.md` (and `.json`). Scanned: `/home/box/agent-data` (28 bot profiles, 5 routine prompts, platform skills), `/workspace/company/cos/charters`,
`/workspace/tools-src/tradeblocks`, `/workspace/handoff/futures-investment-2026-10-18`, `/workspace/handoff/futures-desk-repo`. Source files were hashed before and after: unchanged. v0.2 run on the four OO charters: `reports/oo-charters-2026-12-04.md`.

## Sources
- Claude Code changelog / release 2.1.335: https://github.com/anthropics/claude-code/releases/tag/v2.1.335 ; https://code.claude.com/docs/en/changelog
- Claude Code skills page (subcommand table, `/doctor prompt-audit`): https://code.claude.com/docs/en/skills
- Claude Code commands (`/context`, `/memory`, `/hooks`, `/permissions`, `/doctor`, `/claude-api`): https://code.claude.com/docs/en/commands
- Anthropic `prompt-audit` guide (public): https://github.com/anthropics/skills/blob/main/skills/claude-api/shared/prompt-audit.md ; claude-api skill PR #2335: https://github.com/anthropics/skills/pull/2335
- Third-party read of harness-audit (secondary): https://max.nardit.com/articles/claude-code-harness-audit-older-model-assumptions
- Codex AGENTS.md: https://learn.chatgpt.com/docs/agent-configuration/agents-md ; hooks: https://learn.chatgpt.com/docs/hooks ; rules: https://learn.chatgpt.com/docs/agent-configuration/rules.md ; config: https://learn.chatgpt.com/docs/config-file/config-reference
- Codex loaded-instructions how-to (community): https://noteheld.com/guides/codex-agents-md-not-loading
- Grok Build TUI rules: https://docs.grok.com/build/features/project-rules ; CLI reference: https://docs.grok.com/build/cli/reference ; hooks: https://github.com/xai-org/grok-build/blob/main/crates/codegen/xai-grok-pager/docs/user-guide/10-hooks.md ; local copy of the user guide: /workspace/gbdocs (retrieved 2026-11-24)
- Grok Build Agents Window rules: https://docs.grok.com/build/agents-window/rules.md ; hooks: https://docs.grok.com/build/agents-window/hooks.md
- Kiro steering: https://kiro.dev/docs/steering/ ; custom agents config: https://kiro.dev/docs/custom-agents/configuration-reference/ ; context: https://kiro.dev/docs/cli/chat/context/ ; slash commands: https://kiro.dev/docs/reference/slash-commands/ ; permissions: https://kiro.dev/docs/permissions/ ; V3 permissions: https://kiro.dev/docs/cli/v3/permissions/ ; shared crew: https://kiro.dev/docs/crew/shared-crews/
- OpenCode instructions: https://opencode.ai/docs/instructions/ ; agents: https://opencode.ai/docs/agents/ ; permissions: https://opencode.ai/docs/permissions/ ; plugins: https://opencode.ai/docs/plugins/
- Earlier brief sourcing: /workspace/briefs/daily-ai-frontier-2026-12-03.md (harness-audit, ext, Grok Build alpha `/context`)
