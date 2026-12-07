"""# harness-audit: ignore
harness-audit v0.2: `grok inspect --json` integration (read-only).

Per the Grok Build CLI reference, `grok inspect [--json]` shows the configuration Grok discovers for a
directory: rules, skills, plugins, hooks and MCP servers; for rules files it gives path + approximate
token count (docs.grok.com/build/features/project-rules). The JSON key names are NOT fully documented
in the material I could read, so the parser is schema-tolerant and marked UNVERIFIED: it walks the
JSON, treats any object that carries a path-like string and a token-like number as a loaded file, and
files it under its top-level section name. Documented keys used when present: skills[].name/description/
source(path to SKILL.md)/userInvocable, and discovery entries' compatibilityStatus.

Behaviour: if `grok` is not on PATH, return status "skipped" with a reason (never an error). The tool runs
`grok inspect --json` with cwd = the scanned root, a timeout, no stdin. It never passes --trust.
"""
import json, os, re, shutil, subprocess

PATH_KEYS = ("path", "file", "filePath", "file_path", "filepath", "location")
TOKEN_KEYS = re.compile(r"(?i)^(approx_?tokens?|approximate_?tokens?|token_?count|tokens?|est_?tokens?)$")


def run_inspect(cwd, timeout=25, which=shutil.which, runner=subprocess.run):
    exe = which("grok")
    if not exe:
        return {"status": "skipped", "reason": "grok is not on PATH; skipped (no loaded-vs-exists check)", "cwd": cwd, "entries": []}
    argv = [exe, "inspect", "--json"]
    try:
        p = runner(argv, cwd=cwd, stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"status": "error", "reason": f"grok inspect timed out after {timeout}s", "cwd": cwd, "entries": []}
    except OSError as e:
        return {"status": "error", "reason": f"could not run grok: {e}", "cwd": cwd, "entries": []}
    if p.returncode != 0:
        return {"status": "error", "reason": f"grok inspect exited {p.returncode}: {p.stderr.strip()[:200]}", "cwd": cwd, "entries": []}
    return parse_text(p.stdout, cwd)


def parse_text(text, cwd=None):
    i = min([x for x in (text.find("{"), text.find("[")) if x >= 0], default=-1)
    if i < 0:
        return {"status": "error", "reason": "no JSON found in grok inspect output", "cwd": cwd, "entries": []}
    try:
        obj = json.loads(text[i:])
    except ValueError as e:
        return {"status": "error", "reason": f"unparseable JSON: {e}", "cwd": cwd, "entries": []}
    return {"status": "ok", "reason": "", "cwd": cwd, "entries": parse_inspect(obj, cwd), "schema": "UNVERIFIED best-effort parse"}


def _path_of(d):
    for k in PATH_KEYS:
        v = d.get(k)
        if isinstance(v, str) and ("/" in v or "\\" in v or v.endswith(".md")):
            return v
    src = d.get("source")
    if isinstance(src, dict):
        return _path_of(src)
    return None


def parse_inspect(obj, cwd=None):
    entries = []

    def walk(node, section):
        if isinstance(node, dict):
            path = _path_of(node)
            tok = next((v for k, v in node.items() if TOKEN_KEYS.match(k) and isinstance(v, (int, float))), None)
            if path:
                entries.append({"section": section, "path": path, "tokens": tok, "name": node.get("name"),
                                "status": node.get("compatibilityStatus") or node.get("status")})
            for k, v in node.items():
                if isinstance(v, (dict, list)):
                    walk(v, section if section else k)
        elif isinstance(node, list):
            for v in node:
                walk(v, section)

    if isinstance(obj, dict):
        for k, v in obj.items():
            walk(v, k)
    else:
        walk(obj, "")
    # absolute-ise relative paths against cwd, drop duplicates
    seen, out = set(), []
    for e in entries:
        p = e["path"]
        if cwd and not os.path.isabs(p) and not p.startswith("~"):
            p = os.path.join(cwd, p)
        p = os.path.expanduser(p)
        key = (e["section"], os.path.realpath(p))
        if key in seen:
            continue
        seen.add(key)
        out.append(dict(e, path=p))
    return out


def reconcile(files, result, root):
    """Compare scanner's files under `root` with Grok's reported ones. Returns (findings-spec list, table rows)."""
    if result.get("status") != "ok":
        return [], [], []
    loaded = {os.path.realpath(e["path"]): e for e in result["entries"]}
    root_real = os.path.realpath(root)
    specs, rows = [], []
    expect = [f for f in files if f["root"] == root and f["role"] in ("instruction", "skill")
              and f["harness"] in ("universal", "claude", "grok-build", "cursor") and not f["path"].endswith(".mdc")]
    for f in expect:
        e = loaded.get(f["real"])
        if e is None:
            specs.append(("H20", f, "scanner expects Grok Build to load this file but `grok inspect` does not list it (trust, .gitignore, compat cell, or extension?)"))
        elif e.get("tokens"):
            rows.append((f["path"], e["tokens"], f["tokens_total"]))
            if f["tokens_total"] and (e["tokens"] > 2 * f["tokens_total"] or e["tokens"] * 2 < f["tokens_total"]):
                specs.append(("H21", f, f"Grok reports ~{int(e['tokens'])} tokens; scanner estimated ~{f['tokens_total']}"))
    scanned = {f["real"] for f in files}
    extra = [p for p, e in loaded.items() if p.startswith(root_real + os.sep) and p not in scanned and e["section"].lower().startswith(("rule", "instruction", "skill"))]
    return specs, rows, extra
