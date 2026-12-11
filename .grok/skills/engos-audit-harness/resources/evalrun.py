#!/usr/bin/env python3
"""# harness-audit: ignore
harness-audit v0.2: OPTIONAL A/B eval of two harness variants on frozen tasks.

OFF BY DEFAULT. This script spends model tokens (real money) every time it calls a harness. So:
  plan      (default) prints the invocation count and a token/cost ESTIMATE and runs nothing.
  run       actually runs. Needs --yes (you saw the estimate) and an enabled adapter.
  validate  checks a task file and exits.
  adapters  lists the runner adapters and their status.

Variants are two DIRECTORIES (A = current harness files, B = proposed): each is copied to a scratch
dir per run and the headless CLI is started with that dir as its working directory. Nothing in A, B
or your repo is modified. Tasks are frozen in a JSON file (format below). 3 runs per task per variant
by default, interleaved (A,B,A,B...) so drift hits both sides.

Task file (JSON):
  {"version": 1, "name": "oo-r1-sources", "model": "<model id for the adapter>",
   "fixture": "optional/dir copied into every scratch dir before the variant files",
   "tasks": [{"id": "t1", "prompt": "...", "timeout_s": 300, "max_turns": 20,
              "check": {"type": "contains", "value": "SOURCES-0016"}, "notes": "where this came from"}]}
Check types: contains, not_contains, regex, equals (on the final answer text);
  file_exists {path}, file_contains {path,value} (relative to the scratch dir);
  all_of {checks:[...]}, any_of {checks:[...]};
  command {argv:[...]}: exit code 0 = pass, run in the scratch dir, ONLY with --allow-check-commands.

Adapter status (see DESIGN.md for sources). Only claude and grok are on by default; their command line
and JSON output are documented, but THIS SCRIPT HAS NOT BEEN EXECUTED against them on this box
(neither CLI is installed here): treat first use as a smoke test. codex, kiro, opencode are UNVERIFIED
and need --enable-unverified NAME. Cost is reported as UNKNOWN whenever the adapter did not report it.
"""
import argparse, copy, datetime, json, os, re, shlex, shutil, statistics, subprocess, sys, tempfile, time

DEFAULT_TOKENS_PER_RUN = 40_000  # UNVERIFIED assumption: one small agentic task; override with --tokens-per-run
READONLY = {"claude": "Read,Grep,Glob", "grok": "read_file,grep,list_dir"}
WRITE = {"claude": "Read,Grep,Glob,Edit,Write", "grok": "read_file,grep,list_dir,search_replace,write_file"}


# --------------------------------------------------------------------------- adapters
def _json_obj(text):
    i = text.find("{")
    if i < 0:
        return None
    try:
        return json.loads(text[i:])
    except ValueError:
        # last JSON line fallback
        for line in reversed(text.strip().splitlines()):
            try:
                return json.loads(line)
            except ValueError:
                continue
    return None


def parse_claude(out, err, rc):
    o = _json_obj(out) or {}
    return {"text": o.get("result", "") if isinstance(o.get("result", ""), str) else json.dumps(o.get("result")),
            "cost_usd": o.get("total_cost_usd"), "turns": o.get("num_turns"), "tokens": None,
            "error": bool(o.get("is_error")) or rc != 0 or not o}


def parse_grok(out, err, rc):
    o = _json_obj(out) or {}
    u = o.get("usage") or {}
    return {"text": o.get("text", ""), "cost_usd": o.get("total_cost_usd"), "turns": o.get("num_turns"),
            "tokens": u.get("total_tokens"), "error": rc != 0 or not o}


def parse_codex(out, err, rc):  # UNVERIFIED: JSONL events; cost fields not documented
    text, tokens = "", None
    for line in out.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        item = e.get("item") or {}
        if e.get("type", "").startswith("item.") and item.get("type") in ("agent_message", "assistant_message") and item.get("text"):
            text = item["text"]
        u = e.get("usage")
        if isinstance(u, dict):
            tokens = sum(v for v in u.values() if isinstance(v, (int, float)))
    return {"text": text, "cost_usd": None, "turns": None, "tokens": tokens, "error": rc != 0}


def parse_kiro(out, err, rc):  # UNVERIFIED: plain text, no documented cost
    return {"text": out, "cost_usd": None, "turns": None, "tokens": None, "error": rc != 0}


def parse_opencode(out, err, rc):  # UNVERIFIED: NDJSON events, third-party documented
    text, cost, tokens = [], None, None
    for line in out.splitlines():
        try:
            e = json.loads(line)
        except ValueError:
            continue
        p = e.get("part") or {}
        if e.get("type") == "text" and p.get("text"):
            text.append(p["text"])
        if e.get("type") == "step_finish":
            if isinstance(p.get("cost"), (int, float)):
                cost = (cost or 0) + p["cost"]
            t = p.get("tokens") or {}
            if isinstance(t.get("input"), (int, float)):
                tokens = (tokens or 0) + t.get("input", 0) + t.get("output", 0)
    return {"text": "\n".join(text), "cost_usd": cost, "turns": None, "tokens": tokens, "error": rc != 0}


def cmd_claude(prompt, model, cwd, max_turns, write):
    c = ["claude", "-p", prompt, "--output-format", "json", "--max-turns", str(max_turns), "--allowedTools", (WRITE if write else READONLY)["claude"]]
    return c + (["--model", model] if model else [])


def cmd_grok(prompt, model, cwd, max_turns, write):
    c = ["grok", "-p", prompt, "--output-format", "json", "--cwd", cwd, "--max-turns", str(max_turns), "--tools", (WRITE if write else READONLY)["grok"]]
    return c + (["-m", model] if model else [])


def cmd_codex(prompt, model, cwd, max_turns, write):
    c = ["codex", "exec", "--json", "--sandbox", "workspace-write" if write else "read-only", "--ephemeral"]
    return c + (["-m", model] if model else []) + [prompt]


def cmd_kiro(prompt, model, cwd, max_turns, write):
    tools = "read_file,grep_search" + (",write_file" if write else "")
    return ["kiro-cli", "chat", "--v3", "--no-interactive", f"--trust-tools={tools}", prompt]


def cmd_opencode(prompt, model, cwd, max_turns, write):
    c = ["opencode", "run", "--format", "json", "--dir", cwd]
    return c + (["-m", model] if model else []) + [prompt]


ADAPTERS = {
    "claude": {"status": "documented", "enabled": True, "cmd": cmd_claude, "parse": parse_claude,
               "note": "claude -p --output-format json (cost is a client-side estimate). https://code.claude.com/docs/en/headless. Not executed on this box."},
    "grok": {"status": "documented", "enabled": True, "cmd": cmd_grok, "parse": parse_grok,
             "note": "grok -p --output-format json (total_cost_usd omitted when cost is incomplete). Grok Build docs 14-headless-mode. Not executed on this box."},
    "codex": {"status": "UNVERIFIED", "enabled": False, "cmd": cmd_codex, "parse": parse_codex,
              "note": "codex exec --json (JSONL events; cost fields not documented). Needs --enable-unverified codex."},
    "kiro": {"status": "UNVERIFIED", "enabled": False, "cmd": cmd_kiro, "parse": parse_kiro,
             "note": "kiro-cli chat --v3 --no-interactive (plain text; no documented cost). Needs --enable-unverified kiro."},
    "opencode": {"status": "UNVERIFIED", "enabled": False, "cmd": cmd_opencode, "parse": parse_opencode,
                 "note": "opencode run --format json (event schema from third-party docs). Needs --enable-unverified opencode."},
    "mock": {"status": "test-only", "enabled": True, "cmd": None, "parse": None,
             "note": "Offline: answers with the contents of mock_response.txt in the variant dir. For tests; spends nothing."},
}


def mock_run(cwd):
    p = os.path.join(cwd, "mock_response.txt")
    text = open(p).read() if os.path.exists(p) else ""
    return {"text": text, "cost_usd": 0.0, "turns": 1, "tokens": 0, "error": False}


# --------------------------------------------------------------------------- task file
def load_tasks(path):
    t = json.load(open(path))
    errs = []
    if t.get("version") != 1:
        errs.append("version must be 1")
    if not isinstance(t.get("tasks"), list) or not t["tasks"]:
        errs.append("tasks must be a non-empty list")
    ids = set()
    for i, k in enumerate(t.get("tasks") or []):
        for need in ("id", "prompt", "check"):
            if need not in k:
                errs.append(f"task[{i}] missing {need}")
        if k.get("id") in ids:
            errs.append(f"duplicate task id {k.get('id')}")
        ids.add(k.get("id"))
        errs += [f"task {k.get('id', i)}: {e}" for e in check_errors(k.get("check", {}))]
    return t, errs


def check_errors(c):
    ty = c.get("type")
    if ty in ("contains", "not_contains", "regex", "equals"):
        return [] if "value" in c else [f"{ty} needs value"]
    if ty == "file_exists":
        return [] if "path" in c else ["file_exists needs path"]
    if ty == "file_contains":
        return [] if "path" in c and "value" in c else ["file_contains needs path and value"]
    if ty in ("all_of", "any_of"):
        e = []
        for s in c.get("checks", []):
            e += check_errors(s)
        return e or ([] if c.get("checks") else [f"{ty} needs checks"])
    if ty == "command":
        return [] if isinstance(c.get("argv"), list) else ["command needs argv list"]
    return [f"unknown check type {ty!r}"]


def uses_command_check(check):
    if not isinstance(check, dict):
        return False
    if check.get("type") == "command":
        return True
    if check.get("type") in ("all_of", "any_of"):
        return any(uses_command_check(item) for item in check.get("checks") or [])
    return False


def tasks_use_command_check(tasks):
    return any(uses_command_check(task.get("check") or {}) for task in tasks.get("tasks") or [])


def run_check(c, text, cwd, allow_cmd):
    ty = c["type"]
    if ty == "contains":
        return c["value"] in text
    if ty == "not_contains":
        return c["value"] not in text
    if ty == "regex":
        return re.search(c["value"], text, re.S) is not None
    if ty == "equals":
        return text.strip() == str(c["value"]).strip()
    if ty == "file_exists":
        return os.path.exists(os.path.join(cwd, c["path"]))
    if ty == "file_contains":
        p = os.path.join(cwd, c["path"])
        return os.path.exists(p) and c["value"] in open(p, errors="replace").read()
    if ty == "all_of":
        return all(run_check(s, text, cwd, allow_cmd) for s in c["checks"])
    if ty == "any_of":
        return any(run_check(s, text, cwd, allow_cmd) for s in c["checks"])
    if ty == "command":
        if not allow_cmd:
            raise SystemExit("task uses a command check; re-run with --allow-check-commands if you trust the task file")
        return subprocess.run(c["argv"], cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, timeout=120).returncode == 0
    return False


# --------------------------------------------------------------------------- plan / run
def estimate(tasks, runs, tokens_per_run, price_per_mtok, variants=2):
    n = len(tasks["tasks"]) * variants * runs
    toks = n * tokens_per_run
    est = {"invocations": n, "variants": variants, "runs_per_task": runs, "tasks": len(tasks["tasks"]),
           "assumed_tokens_per_run": tokens_per_run, "assumed_total_tokens": toks,
           "basis": "UNVERIFIED assumption (override with --tokens-per-run); real cost depends on model, caching and task"}
    if price_per_mtok is not None:
        est["assumed_usd"] = round(toks / 1e6 * price_per_mtok, 2)
        est["price_basis"] = f"you supplied ${price_per_mtok}/million tokens (blended)"
    else:
        est["assumed_usd"] = None
        est["price_basis"] = "no --price-per-mtok given, so no dollar figure is shown (UNKNOWN)"
    return est


def render_estimate(est, adapter, a_dir, b_dir):
    L = ["A/B EVAL ESTIMATE (nothing has been run)", "",
         f"  adapter        : {adapter} ({ADAPTERS[adapter]['status']})",
         f"  variant A / B  : {a_dir}  /  {b_dir}",
         f"  tasks x variants x runs = {est['tasks']} x {est['variants']} x {est['runs_per_task']} = {est['invocations']} harness invocations",
         f"  assumed tokens : {est['assumed_tokens_per_run']:,} per run -> {est['assumed_total_tokens']:,} total ({est['basis']})",
         f"  assumed dollars: {('$' + str(est['assumed_usd'])) if est['assumed_usd'] is not None else 'UNKNOWN'} ({est['price_basis']})", "",
         "  This spends tokens on your account. To run it, repeat the command as `run ... --yes`."]
    return "\n".join(L)


def _inside(root_real, path):
    return path == root_real or path.startswith(root_real + os.sep)


def _clear_dest(path):
    """Remove a scratch path without following a symlink."""
    if not os.path.lexists(path):
        return
    if os.path.islink(path) or os.path.isfile(path):
        os.unlink(path)
    else:
        shutil.rmtree(path)


def _rebased_link(src_real, dst_root, link_path):
    """Return a scratch-local target, or None when the link leaves the source tree."""
    try:
        resolved = os.path.realpath(link_path)
    except OSError:
        return None
    if not _inside(src_real, resolved):
        return None
    raw = os.readlink(link_path)
    if os.path.isabs(raw):
        return os.path.join(dst_root, os.path.relpath(resolved, src_real))
    return raw


def _copy_tree(src, dst):
    """Copy src onto dst. Never follow a link or write through one."""
    src_real = os.path.realpath(src)
    if os.path.islink(dst):
        os.unlink(dst)
    os.makedirs(dst, exist_ok=True)
    for dirpath, dirnames, filenames in os.walk(src, followlinks=False):
        rel = os.path.relpath(dirpath, src)
        dest_dir = dst if rel == "." else os.path.join(dst, rel)
        if os.path.islink(dest_dir):
            dirnames[:] = []
            continue
        os.makedirs(dest_dir, exist_ok=True)
        kept = []
        for name in dirnames:
            if name in (".git", "node_modules"):
                continue
            src_path = os.path.join(dirpath, name)
            dst_path = os.path.join(dest_dir, name)
            if os.path.islink(src_path):
                target = _rebased_link(src_real, dst, src_path)
                if target is not None:
                    _clear_dest(dst_path)
                    os.symlink(target, dst_path)
                continue
            kept.append(name)
        dirnames[:] = kept
        for name in filenames:
            if name in (".git", "node_modules"):
                continue
            src_path = os.path.join(dirpath, name)
            dst_path = os.path.join(dest_dir, name)
            if os.path.islink(dest_dir):
                continue
            if os.path.islink(src_path):
                target = _rebased_link(src_real, dst, src_path)
                if target is None:
                    continue
                _clear_dest(dst_path)
                os.symlink(target, dst_path)
            elif os.path.isfile(src_path):
                _clear_dest(dst_path)
                shutil.copy2(src_path, dst_path)


def copy_variant(src, fixture, dst):
    os.makedirs(dst, exist_ok=True)
    if fixture:
        _copy_tree(fixture, dst)
    _copy_tree(src, dst)


def invoke(adapter, task, model, cwd, write, timeout, runner=subprocess.run):
    ad = ADAPTERS[adapter]
    t0 = time.monotonic()
    if adapter == "mock":
        r = mock_run(cwd)
        r["seconds"] = time.monotonic() - t0
        return r
    argv = ad["cmd"](task["prompt"], model, cwd, task.get("max_turns", 20), write)
    if shutil.which(argv[0]) is None:
        return {"text": "", "cost_usd": None, "turns": None, "tokens": None, "error": True, "seconds": 0.0, "detail": f"{argv[0]} not on PATH"}
    try:
        p = runner(argv, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=task.get("timeout_s", 300))
        r = ad["parse"](p.stdout, p.stderr, p.returncode)
        if r["error"]:
            r["detail"] = (p.stderr or "")[:200]
    except subprocess.TimeoutExpired:
        r = {"text": "", "cost_usd": None, "turns": None, "tokens": None, "error": True, "detail": "timeout"}
    r["seconds"] = time.monotonic() - t0
    return r


def summarize(rows):
    out = {}
    for v in sorted({r["variant"] for r in rows}):
        rs = [r for r in rows if r["variant"] == v]
        costs = [r["cost_usd"] for r in rs]
        secs = [r["seconds"] for r in rs]
        out[v] = {"runs": len(rs), "passed": sum(1 for r in rs if r["pass"]), "errors": sum(1 for r in rs if r["error"]),
                  "pass_rate": round(sum(1 for r in rs if r["pass"]) / len(rs), 3) if rs else None,
                  "cost_usd_total": round(sum(costs), 4) if costs and all(c is not None for c in costs) else "UNKNOWN",
                  "seconds_median": round(statistics.median(secs), 2) if secs else None,
                  "seconds_min_max": [round(min(secs), 2), round(max(secs), 2)] if secs else None,
                  "turns_mean": round(statistics.mean([r["turns"] for r in rs if r["turns"] is not None]), 2) if any(r["turns"] is not None for r in rs) else "UNKNOWN",
                  "tokens_total": sum(r["tokens"] for r in rs if r["tokens"] is not None) if any(r["tokens"] is not None for r in rs) else "UNKNOWN"}
    per_task = {}
    for r in rows:
        per_task.setdefault(r["task"], {}).setdefault(r["variant"], []).append(r["pass"])
    out["per_task_passes"] = {t: {v: f"{sum(p)}/{len(p)}" for v, p in d.items()} for t, d in per_task.items()}
    return out


def render_result(meta, summ):
    L = [f"# A/B eval result: {meta['name']} ({meta['when']})", "",
         f"Adapter: {meta['adapter']} ({meta['adapter_status']}). Runs per task per variant: {meta['runs']}. {meta['n_rows']} invocations.", "",
         "| Variant | Pass | Errors | Cost (USD) | Median s | Min-max s | Mean turns | Tokens |", "|---|---:|---:|---:|---:|---|---:|---:|"]
    for v in ("A", "B"):
        s = summ.get(v)
        if s:
            L.append(f"| {v} | {s['passed']}/{s['runs']} | {s['errors']} | {s['cost_usd_total']} | {s['seconds_median']} | {s['seconds_min_max']} | {s['turns_mean']} | {s['tokens_total']} |")
    L += ["", "Per-task passes:", ""]
    for t, d in summ["per_task_passes"].items():
        L.append(f"- {t}: " + ", ".join(f"{v} {x}" for v, x in sorted(d.items())))
    L += ["", f"Reading it: {meta['runs']} runs per cell is a smoke signal, not a significance test. A and B passing the same tasks at lower B cost/time supports adopting B; any B pass-rate drop needs a look at that task before adopting. UNKNOWN means the adapter did not report the figure."]
    return "\n".join(L)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest="cmd")
    for name in ("plan", "run", "validate"):
        p = sp.add_parser(name, allow_abbrev=False)
        p.add_argument("--tasks", required=True)
        if name != "validate":
            p.add_argument("--a", required=True, help="variant A dir (current harness files)")
            p.add_argument("--b", required=True, help="variant B dir (proposed harness files)")
            p.add_argument("--adapter", required=True, choices=sorted(ADAPTERS))
            p.add_argument("--enable-unverified", action="append", default=[])
            p.add_argument("--runs", type=int, default=3)
            p.add_argument("--model")
            p.add_argument("--tokens-per-run", type=int, default=DEFAULT_TOKENS_PER_RUN)
            p.add_argument("--price-per-mtok", type=float)
            p.add_argument("--allow-write", action="store_true", help="give the agent edit/write tools in the scratch copy (default read-only)")
            p.add_argument("--allow-check-commands", action="store_true")
        if name == "run":
            p.add_argument("--yes", action="store_true", help="I saw the estimate and accept the spend")
            p.add_argument("--max-invocations", type=int, default=60)
            p.add_argument("--budget-usd", type=float, help="stop when reported cost passes this (only counts adapters that report cost)")
            p.add_argument("--out", default="eval-out")
    sp.add_parser("adapters")
    a = ap.parse_args(argv)
    if a.cmd in (None, "adapters"):
        for k, v in ADAPTERS.items():
            on = "on" if v["enabled"] else "OFF (needs --enable-unverified %s)" % k
            print(f"{k:9} {v['status']:11} {on:44} {v['note']}")
        return 0
    tasks, errs = load_tasks(a.tasks)
    if errs:
        print("task file problems:\n  " + "\n  ".join(errs), file=sys.stderr)
        return 2
    if a.cmd == "validate":
        print(f"OK: {len(tasks['tasks'])} tasks")
        return 0
    if tasks_use_command_check(tasks) and not a.allow_check_commands:
        print("task uses a command check; re-run with --allow-check-commands if you trust the task file", file=sys.stderr)
        return 2
    ad = ADAPTERS[a.adapter]
    if not ad["enabled"] and a.adapter not in a.enable_unverified:
        print(f"adapter {a.adapter} is {ad['status']} and off by default; add --enable-unverified {a.adapter} to use it (smoke-test it on one task first).", file=sys.stderr)
        return 2
    for d in (a.a, a.b):
        if not os.path.isdir(d):
            print(f"not a directory: {d}", file=sys.stderr)
            return 2
    est = estimate(tasks, a.runs, a.tokens_per_run, a.price_per_mtok)
    print(render_estimate(est, a.adapter, a.a, a.b))
    if a.cmd == "plan":
        return 0
    if not a.yes:
        print("\nnot running: pass --yes to accept the spend.", file=sys.stderr)
        return 3
    if est["invocations"] > a.max_invocations:
        print(f"\nrefusing: {est['invocations']} invocations > --max-invocations {a.max_invocations}", file=sys.stderr)
        return 3
    fixture = tasks.get("fixture")
    if fixture:
        fixture = os.path.join(os.path.dirname(os.path.abspath(a.tasks)), fixture) if not os.path.isabs(fixture) else fixture
    model = a.model or tasks.get("model")
    scratch = tempfile.mkdtemp(prefix="evalrun-")
    rows, spent, stop = [], 0.0, False
    try:
        for run in range(a.runs):
            for task in tasks["tasks"]:
                order = [("A", a.a), ("B", a.b)] if (run % 2 == 0) else [("B", a.b), ("A", a.a)]
                for vname, vdir in order:
                    if stop:
                        break
                    cwd = os.path.join(scratch, f"{task['id']}-{vname}-{run}")
                    copy_variant(vdir, fixture, cwd)
                    r = invoke(a.adapter, task, model, cwd, a.allow_write, task.get("timeout_s", 300))
                    ok = False if r["error"] else run_check(task["check"], r["text"], cwd, a.allow_check_commands)
                    rows.append({"task": task["id"], "variant": vname, "run": run, "pass": ok, "error": r["error"], "seconds": r["seconds"],
                                 "cost_usd": r["cost_usd"], "turns": r["turns"], "tokens": r["tokens"], "detail": r.get("detail", "")})
                    if r["cost_usd"]:
                        spent += r["cost_usd"]
                    if a.budget_usd is not None and spent > a.budget_usd:
                        print(f"stopping: reported spend ${spent:.2f} passed --budget-usd {a.budget_usd}", file=sys.stderr)
                        stop = True
    finally:
        shutil.rmtree(scratch, ignore_errors=True)
    summ = summarize(rows)
    meta = {"name": tasks.get("name", "eval"), "when": datetime.datetime.now().isoformat(timespec="seconds"), "adapter": a.adapter,
            "adapter_status": ad["status"], "runs": a.runs, "n_rows": len(rows), "estimate": est, "stopped_early": stop}
    os.makedirs(a.out, exist_ok=True)
    json.dump({"meta": meta, "rows": rows, "summary": summ}, open(os.path.join(a.out, "eval-result.json"), "w"), indent=1)
    md = render_result(meta, summ)
    open(os.path.join(a.out, "eval-result.md"), "w").write(md)
    print("\n" + md)
    return 0


if __name__ == "__main__":
    sys.exit(main())
