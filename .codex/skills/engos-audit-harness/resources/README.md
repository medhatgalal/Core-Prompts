# harness-audit (v0.3)

Packaged with Core-Prompts as resources for `engos-audit-harness`. Run the commands below from this directory, where `scanner.py` sits beside `rules.json` and `tests/`. In a generated skill that directory is `resources/` next to `SKILL.md`. `oo_build.py` and `reports/` are named in the staged file list below and were not part of the landed bundle.

Read-only, stdlib-only tooling that inventories agent-harness scaffolding across Claude Code, Codex, Grok Build (TUI + Agents Window compat),
Kiro, OpenCode and Grok Bot, estimates size, and flags old-model scaffolding from `rules.json` (catalog 0.3.0: 28 config rules H01-H28,
13 loop-code rules L01-L13). `SKILL.md` is the portable `engos-audit-harness` skill that wraps it. Optional A/B eval is off by default.

## Run
    python3 scanner.py ROOT [ROOT ...] [--charter-dir DIR] [--out DIR] [--json] [--today YYYY-MM-DD]
                            [--target-model NAME] [--propose DIR] [--include-third-party]
                            [--no-code] [--grok-inspect] [--grok-inspect-file FILE]
    python3 scanner.py --self-test
    python3 -m unittest discover -s tests          # 35+ offline tests, spend nothing

    python3 evalrun.py adapters                    # list runner adapters and their status
    python3 evalrun.py validate --tasks T.json
    python3 evalrun.py plan --tasks T.json --a DIR_A --b DIR_B --adapter claude   # estimate only, runs nothing
    python3 evalrun.py run  --tasks T.json --a DIR_A --b DIR_B --adapter claude --yes --out DIR   # spends tokens

- Never writes to scanned paths. `--out`, `--propose` and the eval `--out` write only where you point them.
- Skips `.env`, key, token, cookie, secret, credential and db files; redacts token-like strings in snippets.
- Skips third-party plugin/marketplace caches unless `--include-third-party`.
- `--propose` writes candidate unified diffs for mechanical edits only. Keep-list lines (security, permissions, money, identity) are never touched.
- Token counts are chars/4 estimates unless `grok inspect` reported them. Every finding is a hypothesis to measure.
- Loop code: files importing an LLM/agent SDK get L01-L13; put `harness-audit: ignore` in the first 8 lines to exclude a file.
- `grok inspect --json` is opt-in (`--grok-inspect`) and never passes `--trust`. A saved file is `--grok-inspect-file`. Neither runs just because `grok` is on PATH.
- A/B eval: `claude` and `grok` adapters on by default; `codex`, `kiro`, `opencode` are UNVERIFIED and need `--enable-unverified NAME`.
  Neither default adapter was executed where this package was written (no CLI installed): smoke-test one task first.

## Files
- `scanner.py` discovery, size, config rules, report, CLI
- `loopcode.py` loop-code rules L01-L13 (`ast` for Python, regex for TS/JS)
- `grokinspect.py` `grok inspect --json` runner, tolerant parser, loaded-vs-exists reconcile
- `evalrun.py` optional A/B eval (task file format in its header)
- `rules.json` rule catalog (class A-D, severity, confidence, why, fix, keep-list regex)
- `tests/` unittest suite + fixtures (loop-code samples, a `grok` shim, a `claude` shim, a mock eval)
- `oo_build.py` builds the proposed OO charter base + deltas (reads copies, writes under `reports/oo-proposed/`)
- `SKILL.md` portable `engos-audit-harness` skill; `DESIGN.md` research, per-harness matrix, design, sources
- `reports/` first run (2026-12-04) and the OO charter audit

## Known limits (v0.3)
- Regex heuristics; H10 (contradictions) and H09 (prose guardrails) are noisy by design, low confidence. Loop-code rules are per file: a boundary defined in another file looks missing to L08.
- `grok inspect --json` key names are not fully documented: the parser is best-effort (UNVERIFIED) and has only met a fixture.
- Eval adapters: only the command lines and output shapes in the docs; cost is UNKNOWN where the CLI does not report it.
- The MCP inventory accepts OpenCode JSONC comments and trailing commas. Instruction budgets use the nearest applicable Codex project configuration and count one instruction file per directory. Kiro MCP and Codex permission checks remain heuristic.
