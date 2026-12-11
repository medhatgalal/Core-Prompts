#!/usr/bin/env python3
"""harness-audit scanner (prototype v0.1) - READ-ONLY, standard library only.

Discovers agent-harness instruction/scaffold files across Claude Code, Codex,
Grok Build (and Cursor-compat), Kiro, OpenCode and Grok Bot, estimates their
size, and flags patterns of old-model scaffolding using rules.json.

It never writes to scanned paths. Output goes to --out (default: stdout) and,
with --propose, candidate diffs go to a separate directory you choose.
It never follows network references, never runs scanned code, and skips
credential-like files. Every finding is a hypothesis to measure, not a verdict.

Usage:
  scanner.py ROOT [ROOT ...] [--out DIR] [--json] [--today YYYY-MM-DD]
                   [--target-model NAME] [--propose DIR] [--grok-inspect] [--grok-inspect-file FILE]
  scanner.py --self-test
"""
import argparse, datetime, difflib, fnmatch, hashlib, json, os, re, sys
from collections import defaultdict
from pathlib import Path
import tomllib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import loopcode, grokinspect
SKIP_DIRS = {".git", "node_modules", ".venv", "venv", "__pycache__", "dist", "build", ".next",
             "target", ".cache", "agent-transcripts", "conversation-blobs", "assets",
             "attachments", "browser-cdp", "screenshots"}
SKIP_FILE_PAT = ("*.env", ".env*", "*secret*", "*credential*", "*.pem", "*.key", "*cookie*",
                 "*token*", "id_rsa*", "*.db", "*.db-*", "*.sqlite*")
MAX_BYTES = 2_000_000
THIRD_PARTY_FRAGMENTS = ("/plugins/cache/", "/plugins/marketplaces/", "/plugin-skills/")
SKIPPED = {"third_party": 0}

# (harness, role, glob-on-posix-relative-path)  -- order matters, first match wins.
SURFACES = [
    ("claude", "instruction", "**/CLAUDE.md"), ("claude", "instruction", "**/CLAUDE.local.md"),
    ("claude", "instruction", "**/.claude/rules/*.md"), ("claude", "skill", "**/.claude/skills/*/SKILL.md"),
    ("claude", "agent-config", "**/.claude/agents/*.md"), ("claude", "skill", "**/.claude/commands/*.md"),
    ("claude", "permission-config", "**/.claude/settings.json"), ("claude", "permission-config", "**/.claude/settings.local.json"),
    ("codex", "instruction", "**/AGENTS.override.md"), ("universal", "instruction", "**/AGENTS.md"),
    ("codex", "permission-config", "**/.codex/config.toml"), ("codex", "hook-config", "**/.codex/hooks.json"),
    ("codex", "permission-config", "**/.codex/rules/*.rules"), ("universal", "skill", "**/.agents/skills/*/SKILL.md"),
    ("grok-build", "instruction", "**/AGENT.md"), ("claude", "instruction", "**/.claude/rules/**/*.md"),
    ("claude", "instruction", "**/.claude/output-styles/*.md"), ("kiro", "agent-config", "**/.kiro/agents/*.md"),
    ("kiro", "permission-config", "**/.kiro/settings/permissions.yaml"),
    ("kiro", "permission-config", "**/.kiro/workspace-roots/*/permissions.yaml"),
    ("mcp", "mcp-config", "**/.mcp.json"), ("mcp", "mcp-config", "**/.cursor/mcp.json"),
    ("kiro", "mcp-config", "**/.kiro/settings/mcp.json"),
    ("grok-build", "instruction", "**/.grok/rules/*.md"), ("grok-build", "skill", "**/.grok/skills/*/SKILL.md"),
    ("grok-build", "hook-config", "**/.grok/hooks/*.json"), ("grok-build", "permission-config", "**/.grok/config.toml"),
    ("cursor", "instruction", "**/.cursor/rules/*.mdc"), ("cursor", "instruction", "**/.cursor/rules/*.md"),
    ("cursor", "instruction", "**/.cursorrules"), ("cursor", "hook-config", "**/.cursor/hooks.json"),
    ("cursor", "skill", "**/.cursor/skills/*/SKILL.md"),
    ("kiro", "instruction", "**/.kiro/steering/**/*.md"), ("kiro", "agent-config", "**/.kiro/agents/*.json"),
    ("kiro", "skill", "**/.kiro/skills/*/SKILL.md"), ("kiro", "hook-config", "**/.kiro/hooks/*.json"),
    ("opencode", "permission-config", "**/opencode.json"), ("opencode", "permission-config", "**/opencode.jsonc"),
    ("opencode", "permission-config", "**/.opencode/opencode.json*"), ("opencode", "agent-config", "**/.opencode/agents/*.md"),
    # Grok Bot (this box). Charters + routine prompts + managed skills.
    ("grok-bot", "profile", "**/agents/*/profile.json"), ("grok-bot", "routine", "**/automations/*/automation.json"),
    ("grok-bot", "skill", "**/managed-skills/skills/*/SKILL.md"), ("grok-bot", "skill", "**/workflows/*/SKILL.md"),
    ("grok-bot", "skill", "**/plugin-skills/**/SKILL.md"),
    ("grok-bot", "profile", "**/agents/*/memory/profile.md"),
    ("generic", "skill", "**/SKILL.md"),
]
ALWAYS_LOADED = {"instruction", "profile", "agent-config"}


def est_tokens(text):  # rough: 4 chars per token. Labelled "est" everywhere.
    return max(1, len(text) // 4) if text else 0


def redact(s):
    s = re.sub(r"\b(sk|ghp|gho|xox[abp]|AKIA|AIza)[-_A-Za-z0-9]{12,}\b", "[REDACTED]", s)
    s = re.sub(r"\b[A-Fa-f0-9]{32,}\b", "[REDACTED]", s)
    s = re.sub(r"(?<![/\w.])[A-Za-z0-9+=_-]{40,}(?![/\w.])", "[REDACTED]", s)
    return s


def snippet(s, n=120):
    s = redact(" ".join(s.split()))
    return s if len(s) <= n else s[: n - 1] + "…"


def match_surface(rel):
    for harness, role, pat in SURFACES:
        regex = re.escape(pat).replace(r"\*\*/", "(?:.*/)?").replace(r"\*\*", ".*").replace(r"\*", "[^/]*")
        conventional_instruction = pat in ("**/AGENTS.md", "**/AGENTS.override.md", "**/AGENT.md", "**/CLAUDE.md", "**/CLAUDE.local.md")
        if re.fullmatch(regex, rel, re.I if conventional_instruction else 0):
            return harness, role
    return None


def sensitive_name(name):
    return any(fnmatch.fnmatch(name.lower(), pat) for pat in SKIP_FILE_PAT)


def sensitive_path(path):
    """True when path, or the target of a symlink, has a credential-like component."""
    candidates = [path]
    if os.path.islink(path):
        try:
            candidates.append(os.path.realpath(path))
        except OSError:
            return True
    for candidate in candidates:
        for part in os.path.normpath(candidate).split(os.sep):
            if part and sensitive_name(part):
                return True
    return False


def discover(roots, include_third_party=False, extra_md_dirs=()):
    seen, out = set(), []
    for root in roots:
        root = os.path.abspath(root)
        for dp, dns, fns in os.walk(root, followlinks=False):
            dns[:] = [d for d in dns if d not in SKIP_DIRS and not sensitive_name(d)]
            for fn in fns:
                if sensitive_name(fn):
                    # allow SKILL.md etc. that merely contain 'token' in path? no: name only
                    continue
                full = os.path.join(dp, fn)
                if sensitive_path(full):
                    continue
                rel = os.path.relpath(full, root).replace(os.sep, "/")
                m = match_surface(rel)
                if m and not include_third_party and any(fr in full for fr in THIRD_PARTY_FRAGMENTS):
                    SKIPPED["third_party"] += 1
                    continue
                if not m:
                    continue
                real = os.path.realpath(full)
                if real in seen or not os.path.isfile(real):
                    continue
                try:
                    if os.path.getsize(real) > MAX_BYTES:
                        continue
                except OSError:
                    continue
                seen.add(real)
                out.append({"path": full, "real": real, "root": root, "rel": rel, "harness": m[0], "role": m[1]})
    for d in extra_md_dirs:  # bot charters etc.: every *.md is an always-loaded profile
        d = os.path.abspath(d)
        for fn in sorted(os.listdir(d)):
            if sensitive_name(fn) or not fn.endswith(".md"):
                continue
            full = os.path.join(d, fn)
            if sensitive_path(full) or not os.path.isfile(full):
                continue
            try:
                real = os.path.realpath(full)
                if real in seen or not os.path.isfile(real) or os.path.getsize(real) > MAX_BYTES:
                    continue
            except OSError:
                continue
            seen.add(real)
            out.append({"path": full, "real": real, "root": d, "rel": fn, "harness": "grok-bot", "role": "profile"})
    return out


def around(line, rx, width=110):
    """Window of the line centred on the first regex match (rx may be str or compiled)."""
    m = re.search(rx, line) if isinstance(rx, str) else rx.search(line)
    if not m:
        return line
    a = max(0, m.start() - width // 2)
    return ("…" if a else "") + line[a:a + width]


def split_frontmatter(text):
    if text.startswith("---"):
        m = re.match(r"---\s*\n(.*?)\n---\s*\n?(.*)", text, re.S)
        if m:
            return m.group(1), m.group(2)
    return "", text


def extract_text(f):
    """Return (searchable text, always_loaded_text) for the file, from data only."""
    raw = open(f["real"], encoding="utf-8", errors="replace").read()
    f["raw_chars"] = len(raw)
    role, p = f["role"], f["path"]
    if p.endswith("profile.json"):
        try:
            d = json.loads(raw)
            f["meta"] = {"name": d.get("name"), "harness_field": d.get("harness")}
            t = d.get("description") or ""
            return t, t
        except Exception:
            return "", ""
    if p.endswith("automation.json"):
        try:
            d = json.loads(raw)
            f["meta"] = {"name": d.get("name"), "enabled": d.get("enabled"), "schedule": d.get("schedule")}
            t = d.get("prompt") or ""
            return t, t
        except Exception:
            return "", ""
    if p.endswith(".json") and role in ("agent-config",):
        try:
            d = json.loads(raw)
            t = "\n".join(str(d.get(k, "")) for k in ("prompt", "description", "instructions") if d.get(k))
            f["meta"] = {"name": d.get("name"), "has_hooks": bool(d.get("hooks")),
                         "resources": d.get("resources")}
            return t + "\n" + raw, t
        except Exception:
            return raw, raw
    if role == "skill":
        fm, body = split_frontmatter(raw)
        desc = ""
        m = re.search(r"(?m)^description:\s*(.*(?:\n[ \t]+.*)*)", fm)
        if m:
            desc = " ".join(m.group(1).split())
        f["meta"] = {"description_chars": len(desc), "body_tokens": est_tokens(body)}
        f["desc"] = desc
        return raw, desc  # only the description is always loaded
    if role in ("permission-config", "hook-config", "mcp-config"):
        return raw, ""
    fm, body = split_frontmatter(raw) if p.endswith(".mdc") else ("", raw)
    return raw, raw


def load_rules():
    return json.load(open(os.path.join(HERE, "rules.json")))


def lines_of(text):
    return [(i + 1, l) for i, l in enumerate(text.splitlines())]


def norm_line(l):
    l = re.sub(r"[`*_>#\-\s]+", " ", l.lower()).strip()
    return re.sub(r"\s+", " ", l)


NEVER_RX = re.compile(r"(?i)approval_policy\s*=\s*\"never\"")


def structured_config(f):
    role = f.get("role")
    suffix = os.path.splitext(f["path"])[1].lower()
    return role in ("permission-config", "hook-config", "mcp-config") or (
        role in ("agent-config", "profile", "routine") and suffix in (".json", ".jsonc", ".toml", ".yaml", ".yml")
    )


def finding(rid, rules_by_id, f, msg, evidence=None, line=None, count=None, sev=None, conf=None):
    r = rules_by_id[rid]
    # H28 supplies allowlisted key matches. Other config excerpts can include values.
    if structured_config(f) and rid != "H28":
        evidence = None
    return {"rule": rid, "name": r["name"], "class": r["class"], "severity": sev or r["severity"],
            "confidence": conf or r["confidence"], "file": f["path"], "line": line, "count": count,
            "message": msg, "evidence": [snippet(e) for e in (evidence or [])][:4], "fix": r["fix"]}



def _fail_open_guard_hooks(text):
    """Count PreToolUse/UserPromptSubmit hooks that are not fail-closed. Only `failClosed: true`
    (or `onFailure: block`) counts as set; `failClosed: false` is still fail-open."""
    def closed(d):
        return d.get("failClosed") is True or d.get("onFailure") == "block"
    try:
        data = json.loads(text)
    except ValueError:
        data = None
    if isinstance(data, dict) and isinstance(data.get("hooks"), dict):
        n = 0
        for ev, groups in data["hooks"].items():
            if ev.lower() not in ("pretooluse", "userpromptsubmit") or not isinstance(groups, list):
                continue
            for g in groups:
                if not isinstance(g, dict):
                    continue
                inner = g.get("hooks") if isinstance(g.get("hooks"), list) else [g]
                for h in inner:
                    if isinstance(h, dict) and not (closed(h) or closed(g)):
                        n += 1
        return n
    if re.search(r"PreToolUse|UserPromptSubmit", text, re.IGNORECASE) and not re.search(r"failClosed\"?\s*[:=]\s*true|onFailure\"?\s*[:=]\s*\"?block", text):
        return 1
    return 0


def _jsonc_text(text):
    """Preserve quoted strings while removing comments and optional final commas."""
    string = r'"(?:[^"\\]|\\.)*"'
    comments = re.compile(string + r'|//[^\r\n]*|/\*.*?\*/', re.DOTALL)
    text = comments.sub(lambda m: m[0] if m[0].startswith('"') else ' ', text)
    trailing = re.compile(string + r'|,(?=\s*[}\]])')
    return trailing.sub(lambda m: m[0] if m[0].startswith('"') else '', text)


def _mcp_server_names(f, text):
    """Server NAMES only. JSON: keys of mcpServers / mcp. TOML: [mcp_servers.NAME] tables. Never returns values."""
    names = []
    if f["path"].endswith((".json", ".jsonc")):
        try:
            d = json.loads(_jsonc_text(text) if f["path"].endswith(".jsonc") else text)
        except ValueError:
            return None
        if not isinstance(d, dict):
            return None
        for k in ("mcpServers", "mcp"):
            if isinstance(d.get(k), dict):
                names += [str(n) for n in d[k]]
    elif f["path"].endswith(".toml"):
        names = re.findall(r'(?m)^\s*\[mcp_servers\.("?[A-Za-z0-9_-]+"?)\]', text)
    return sorted(set(names))


def _v03_rules(files, texts, rules):
    out = []
    # H22 MCP inventory + wildcard tools
    for f in files:
        text = texts[f["real"]][0] if f["real"] in texts else ""
        if "H22" in rules and f["role"] in ("mcp-config", "permission-config") and text:
            names = _mcp_server_names(f, text)
            if names is None:
                out.append(finding("H22", rules, f, "could not inventory MCP names: expected a JSON object", conf="high"))
            elif names:
                out.append(finding("H22", rules, f, f"{len(names)} MCP server(s) configured: {', '.join(names[:12])}{' ...' if len(names) > 12 else ''} (names only; last-use unknown)", None, None, len(names)))
        if "H22" in rules and f["role"] == "agent-config" and re.search(rules["H22"]["wildcard_regex"], text):
            out.append(finding("H22", rules, f, "wildcard tool grant (\"*\" or @builtin) in an agent config: every tool definition is sent", None, None, 1))
    # H23 minimal-change line (root-level AGENTS.md / CLAUDE.md only; ADD candidate)
    if "H23" in rules:
        by_root = defaultdict(list)
        for f in files:
            if f["role"] == "instruction" and os.path.basename(f["path"]).lower() in ("agents.md", "claude.md") and os.path.dirname(f["path"]) == f["root"]:
                by_root[f["root"]].append(f)
        for root, fs in by_root.items():
            if not any(re.search(rules["H23"]["regex"], texts[f["real"]][0]) for f in fs):
                out.append(finding("H23", rules, fs[0], "no minimal-change guidance in this root's AGENTS.md/CLAUDE.md: ADD candidate (measure; author-reported effect, arXiv 2612.04613)"))
    for f in files:
        text = texts[f["real"]][0] if f["real"] in texts else ""
        if not text:
            continue
        ls = lines_of(text)
        # H24 prose-only tool restriction (agent definitions only)
        if "H24" in rules and f["role"] == "agent-config":
            m = [(n, l) for n, l in ls if re.search(rules["H24"]["regex"], l)]
            structural = re.search(r'(?im)^(tools|disallowedTools|permission|permissions)\s*:|"(tools|excludedTools|permissions)"\s*:', text)
            if m and not structural:
                out.append(finding("H24", rules, f, f"{len(m)} read-only / do-not-use-tool line(s) and no tools, disallowedTools, excludedTools or permissions block in the same file",
                                   [around(l, rules["H24"]["regex"]) for _, l in m[:3]], m[0][0], len(m)))
        # H25 fail-open guard hook (Grok Build)
        native_hook = f["harness"] == "grok-build" and f["role"] == "hook-config"
        compatible_hook = (
            (f["harness"] == "cursor" and f["role"] == "hook-config")
            or f["path"].endswith("/.claude/settings.json")
        )
        if "H25" in rules and (native_hook or compatible_hook):
            open_hooks = _fail_open_guard_hooks(text)
            if open_hooks:
                scope = "" if native_hook else " if Grok Build loads this compatibility file"
                out.append(finding("H25", rules, f, f"{open_hooks} PreToolUse/UserPromptSubmit hook(s) without a fail-closed setting{scope}", count=open_hooks))
        # H26 prompt-audit parity patterns / H27 broad ask-first
        if f["role"] in ("instruction", "skill", "agent-config", "profile", "routine"):
            if "H26" in rules:
                hits = {k: [(n, l) for n, l in ls if re.search(rx, l)] for k, rx in rules["H26"]["patterns"].items()}
                tot = sum(len(v) for v in hits.values())
                if tot:
                    parts = ", ".join(f"{k}={len(v)}" for k, v in hits.items() if v)
                    first = min(v[0][0] for v in hits.values() if v)
                    ev = [l for v in hits.values() for _, l in v[:1]][:3]
                    out.append(finding("H26", rules, f, f"{tot} prompt-audit pattern line(s) ({parts})", ev, first, tot))
            if "H27" in rules and f["role"] in ("instruction", "agent-config", "profile"):
                m = [(n, l) for n, l in ls if re.search(rules["H27"]["regex"], l)]
                if m:
                    out.append(finding("H27", rules, f, f"{len(m)} category-scoped ask-first line(s): KEEP, name the actions", [around(l, rules["H27"]["regex"]) for _, l in m[:3]], m[0][0], len(m)))
        # H28 removed / deprecated keys (per harness)
        if "H28" in rules and f["role"] in ("permission-config", "agent-config"):
            rx = rules["H28"]["patterns"].get(f["harness"])
            if rx:
                matches = [(n, match.group()) for n, line in ls for match in re.finditer(rx, line)]
                if matches:
                    out.append(finding("H28", rules, f, f"{len(matches)} removed/deprecated {f['harness']} config key(s)/value(s)",
                                       [key for _, key in matches[:3]], matches[0][0], len(matches)))
    return out


def scan(roots, today, max_findings=0, target_model=None, include_third_party=False, extra_md_dirs=(),
         code=True, grok_inspect=False, grok_inspect_file=None, which=None):
    R = load_rules()
    rules = {r["id"]: r for r in R["rules"]}
    keep_re = re.compile(R["keep_patterns"]["regex"])
    pin_re = re.compile(R["stale_model_pins"])
    files = discover(roots, include_third_party, extra_md_dirs)
    findings, keep_lines = [], defaultdict(int)
    texts = {}
    for f in files:
        text, always = extract_text(f)
        f["tokens_total"] = est_tokens(text if f["role"] != "skill" else text)
        f["tokens_always"] = est_tokens(always) if f["role"] in ALWAYS_LOADED or f["role"] == "skill" else 0
        f["lines"] = text.count("\n") + 1 if text else 0
        texts[f["real"]] = (text, always)
        for _, l in lines_of(text):
            if keep_re.search(l):
                keep_lines[f["path"]] += 1
    f_by_real = {f["real"]: f for f in files}

    for f in files:
        text, always = texts[f["real"]]
        if not text:
            continue
        ls = lines_of(text)
        tok = est_tokens(text)
        role = f["role"]
        # H01 pressure language
        if role in ("instruction", "skill", "agent-config", "profile", "routine"):
            caps = [(n, l) for n, l in ls for _ in re.finditer(r"\b(MUST NOT|MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT|DO NOT|NON-NEGOTIABLE|MANDATORY|REQUIRED)\b", l)]
            th = rules["H01"]["threshold"]
            dens = len(caps) / max(tok / 1000, 0.25)
            if len(caps) >= th["min_count"] and dens >= th["per_1k_tokens"]:
                findings.append(finding("H01", rules, f, f"{len(caps)} ALL-CAPS emphasis words in ~{tok} tokens ({dens:.1f} per 1k)",
                                        [around(l, r"\b(MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT|DO NOT)\b") for _, l in caps[:3]], caps[0][0], len(caps)))
            # H02
            m = [(n, l) for n, l in ls if re.search(rules["H02"]["regex"], l, re.I)]
            if len(m) >= rules["H02"]["threshold"]["min_count"]:
                findings.append(finding("H02", rules, f, f"{len(m)} hedged phrases", [around(l, rules["H02"]["regex"]) for _, l in m[:3]], m[0][0], len(m)))
            # H03
            rx = re.compile(rules["H03"]["regex"])
            m = [(n, l) for n, l in ls if rx.search(l)]
            steps = [(n, l) for n, l in ls if re.match(r"\s*(#+\s*)?(step\s*\d+|\d+[.)]\s)", l, re.I)]
            fragile = re.search(r"(?i)\b(payment|pay|card|checkout|deposit|password|login|sign[- ]?in|auth|delete|destructive|submit|place[- ]order|irreversible|compliance)\b", text)
            th = rules["H03"]["threshold"]
            if len(m) >= th["min_count"] or len(steps) >= 12:
                conf = "low" if fragile else ("medium" if len(m) >= th["min_count"] else "low")
                note = " (touches payment/auth/destructive steps: exact scripts are usually correct here - keep-list item, review only)" if fragile else ""
                findings.append(finding("H03", rules, f, f"{len(m)} forced-order phrases, {len(steps)} numbered steps{note}",
                                        [around(l, rules["H03"]["regex"]) for _, l in (m or steps)[:3]], (m or steps)[0][0], len(m) + len(steps),
                                        conf=conf, sev="low" if fragile else None))
            # H04
            rx = re.compile(rules["H04"]["regex"])
            m = [(n, l) for n, l in ls if rx.search(l)]
            if m:
                findings.append(finding("H04", rules, f, f"{len(m)} filler/trait lines", [around(l, rules["H04"]["regex"]) for _, l in m[:3]], m[0][0], len(m)))
            # H05
            rx = re.compile(rules["H05"]["regex"])
            m = [(n, l) for n, l in ls if rx.search(l)]
            if m:
                findings.append(finding("H05", rules, f, f"{len(m)} hard-coded caps (no measurement recorded in file)", [around(l, rules["H05"]["regex"]) for _, l in m[:3]], m[0][0], len(m)))
            # H08 stale facts
            stale = []
            for n, l in ls:
                for d in re.findall(r"(?:as of|learned|prepared|since|updated)[^0-9\n]{0,20}(\d{4}-\d{2}-\d{2})", l, re.I):
                    try:
                        age = (today - datetime.date.fromisoformat(d)).days
                    except ValueError:
                        continue
                    if age > rules["H08"]["threshold"]["stale_days"]:
                        stale.append((n, l, f"dated {d} ({age} d old)"))
                if pin_re.search(l):
                    stale.append((n, l, "pinned older model name"))
            gone = []
            for n, l in ls:
                for p in re.findall(r"`(/[^`\s*]{3,})`", l):
                    p = p.rstrip(".,;:)")
                    if "<" in p:
                        continue
                    if not os.path.lexists(p):
                        gone.append((n, l, f"path does not exist: {p}"))
            if stale or gone:
                ev = [f"L{n}: {why} :: {l}" for n, l, why in (stale[:2] + gone[:2])]
                findings.append(finding("H08", rules, f, f"{len(stale)} dated/pinned claims, {len(gone)} named paths missing on this machine",
                                        ev, (stale + gone)[0][0], len(stale) + len(gone), conf="low"))
            # H11 history narratives
            rx = re.compile(rules["H11"]["regex"])
            m = [(n, l) for n, l in ls if rx.search(l)]
            if len(m) >= rules["H11"]["threshold"]["min_count"]:
                findings.append(finding("H11", rules, f, f"{len(m)} incident/PR/date-stamped rule lines", [around(l, rules["H11"]["regex"]) for _, l in m[:3]], m[0][0], len(m)))
            # H09 prose guardrails
            rx = re.compile(rules["H09"]["regex"])
            m = [(n, l) for n, l in ls if rx.search(l)]
            f["prose_guardrails"] = len(m)
            f["_guard_lines"] = m
        # H12 size
        if role in ("instruction", "profile", "agent-config"):
            th = rules["H12"]["threshold"]
            if tok >= th["warn_tokens"]:
                sev = "high" if tok >= th["high_tokens"] else "medium"
                findings.append(finding("H12", rules, f, f"~{tok} est. tokens loaded every session ({f['raw_chars']} chars)", None, None, tok, sev=sev))
        # H15 skill description
        if role == "skill" and f.get("desc"):
            th = rules["H15"]["threshold"]
            q = len(re.findall(r"[\"'“”][^\"'“”]{3,60}[\"'“”]", f["desc"]))
            if len(f["desc"]) > th["max_chars"] or q >= th["quoted_phrases"]:
                findings.append(finding("H15", rules, f, f"description {len(f['desc'])} chars, {q} quoted phrases", [f["desc"][:200]], None, len(f["desc"])))
        # H17 / H18 config
        if role in ("permission-config", "hook-config"):
            for rid in ("H17", "H18"):
                rx = re.compile(rules[rid]["regex"])
                m = [(n, l) for n, l in ls if rx.search(l)]
                if rid == "H17":
                    # approval_policy = "never" is the documented setting for non-interactive Codex runs: info, not high.
                    nv = [(n, l) for n, l in m if NEVER_RX.search(l) and not rx.search(NEVER_RX.sub("", l))]
                    m = [x for x in m if x not in nv]
                    if nv:
                        findings.append(finding(rid, rules, f, f"{len(nv)} approval_policy = \"never\" line(s): expected for non-interactive Codex runs; check it is not an interactive profile", [l for _, l in nv[:3]], nv[0][0], len(nv), sev="info"))
                if m:
                    findings.append(finding(rid, rules, f, f"{len(m)} matching config lines", [l for _, l in m[:3]], m[0][0], len(m)))

    # --- cross-file rules ---
    # H07 duplicates
    occ = defaultdict(set)
    for f in files:
        if structured_config(f):
            continue
        for n, l in lines_of(texts[f["real"]][0]):
            nl = norm_line(l)
            if len(nl) >= rules["H07"]["threshold"]["min_len"] and not nl.startswith(("http", "|", "```")):
                occ[nl].add((f["path"], n))
    dup_by_file = defaultdict(lambda: [0, set(), None])
    dup_groups = []
    for nl, where in occ.items():
        paths = {p for p, _ in where}
        if len(paths) >= rules["H07"]["threshold"]["min_files"]:
            dup_groups.append((nl, sorted(paths)))
            for p, n in where:
                rec = dup_by_file[p]
                rec[0] += 1
                rec[1].update(paths - {p})
                rec[2] = rec[2] or n
    for p, (cnt, others, first) in dup_by_file.items():
        f = next(x for x in files if x["path"] == p)
        findings.append(finding("H07", rules, f, f"{cnt} lines also appear in {len(others)} other file(s)",
                                [os.path.relpath(o, f['root']) for o in sorted(others)[:3]], first, cnt))
    dup_groups.sort(key=lambda g: -len(g[1]))

    # H06 near-duplicate agents/profiles
    def shingles(t, k=5):
        w = re.findall(r"[a-z0-9']+", t.lower())
        return {" ".join(w[i:i + k]) for i in range(max(0, len(w) - k + 1))}
    agents = [f for f in files if f["role"] in ("agent-config", "profile") and est_tokens(texts[f["real"]][0]) > 150]
    sh = {f["path"]: shingles(texts[f["real"]][0]) for f in agents}
    pairs = []
    for i in range(len(agents)):
        for j in range(i + 1, len(agents)):
            a, b = sh[agents[i]["path"]], sh[agents[j]["path"]]
            if not a or not b:
                continue
            jac = len(a & b) / len(a | b)
            if jac >= rules["H06"]["threshold"]["jaccard"]:
                pairs.append((jac, agents[i], agents[j]))
    for jac, a, b in sorted(pairs, key=lambda x: -x[0])[:25]:
        findings.append(finding("H06", rules, a, f"{jac:.0%} shingle overlap with {os.path.relpath(b['path'], b['root'])}",
                                [os.path.relpath(b["path"], b["root"]) if b["role"] != "profile" else b["path"].split("/")[-2][:8] + "/profile"], None, None))

    # H19 Grok Build surface mismatch
    for f in files:
        if f["harness"] == "cursor" and f["role"] == "instruction" and "/.cursor/rules/" in f["path"]:
            ext = os.path.splitext(f["path"])[1]
            msg = ("plain .md in .cursor/rules: ignored by the Grok Build Agents Window, loaded in full by the Terminal UI" if ext == ".md"
                   else ".mdc in .cursor/rules: used by the Agents Window; the Grok Build Terminal UI does not read .mdc (docs.grok.com, Nov 23 2026)")
            if ext == ".md" and re.match(r"\s*---[\s\S]{0,400}?(alwaysApply|globs)\s*:", texts[f["real"]][0]):
                msg += "; its globs/alwaysApply frontmatter is stripped there, so the rule loads in every session"
            findings.append(finding("H19", rules, f, msg))

    # H14 AGENTS.md vs CLAUDE.md
    bydir = defaultdict(dict)
    for f in files:
        bn = os.path.basename(f["path"]).lower()
        if bn in ("agents.md", "claude.md"):
            bydir[os.path.dirname(f["path"])][bn] = f
    for d, m in bydir.items():
        if len(m) == 2:
            a, c = m["agents.md"], m["claude.md"]
            ta, tc = texts[a["real"]][0], texts[c["real"]][0]
            if a["real"] != c["real"] and ta.strip() != tc.strip() and not re.search(r"@AGENTS\.md|AGENTS\.md", tc[:600]):
                sa, sc = set(map(norm_line, ta.splitlines())), set(map(norm_line, tc.splitlines()))
                findings.append(finding("H14", rules, c, f"differs from sibling AGENTS.md ({len(sa & sc)} shared lines of {len(sc)}); no import/link",
                                        [a["path"]], None, None))

    # H13: trace instruction ancestors only within each scanned root.
    limits = {}
    instructions = {}
    for entry in files:
        path = Path(entry["path"])
        root = Path(entry["root"])
        if entry["harness"] == "codex" and path.name == "config.toml":
            try:
                limit = tomllib.loads(texts[entry["real"]][0]).get("project_doc_max_bytes")
            except tomllib.TOMLDecodeError:
                continue
            if type(limit) is int and limit >= 0:
                limits[root, path.parent.parent] = limit
        elif path.name.lower() in ("agents.md", "agents.override.md") and texts[entry["real"]][0].strip():
            key = (root, path.parent)
            if key not in instructions or path.name.lower() == "agents.override.md":
                instructions[key] = entry

    for root, directory in sorted(instructions.keys() | limits.keys()):
        chain = [directory, *directory.parents]
        chain = chain[:chain.index(root) + 1]
        limit = next((limits[root, d] for d in chain if (root, d) in limits), 32 * 1024)
        entries = [instructions[root, d] for d in chain if (root, d) in instructions]
        if not entries:
            continue
        sizes = [len(texts[item["real"]][0].encode("utf-8")) for item in entries]
        total = sum(sizes)
        if total > limit:
            context = directory.relative_to(root)
            single = sizes[0] > limit
            findings.append(finding("H13", rules, entries[0],
                                    f"Instruction files for {context} use {total} bytes; the budget is {limit} bytes",
                                    count=total, sev="high" if single else None, conf="high" if single else "low"))
    for f in files:
        if (f["harness"] == "claude" and f["role"] == "instruction" and f["raw_chars"] > 40000
                and not (os.path.basename(f["path"]).lower() == "claude.md" and os.path.dirname(f["path"]) == f["root"])):
            findings.append(finding("H13", rules, f, f"{f['raw_chars']} chars; Claude Code sends only the start of an on-demand file over 40,000 chars on a 200K window (150,000 on a 1M window for later models)", None, None, f["raw_chars"], sev="medium", conf="low" if "/output-styles/" in f["path"] else "medium"))
        if f["harness"] == "kiro" and f["role"] == "instruction" and f["raw_chars"] > 50000:
            findings.append(finding("H13", rules, f, f"{f['raw_chars']} chars; Kiro truncates one file resource at 50,000 chars", None, None, f["raw_chars"], sev="high", conf="high"))

    # H10 heuristic contradictions
    pos, neg = defaultdict(list), defaultdict(list)
    for f in files:
        if structured_config(f):
            continue
        for n, l in lines_of(texts[f["real"]][0]):
            ll = l.lower()
            m = re.search(r"\b(always|must)\s+(?!not\b)((?:[a-z']+\s+){2,4})", ll)
            if m:
                pos[tuple(m.group(2).split()[:3])].append((f["path"], n, l))
            m = re.search(r"\b(never|must not|do not|don't)\s+((?:[a-z']+\s+){2,4})", ll)
            if m:
                neg[tuple(m.group(2).split()[:3])].append((f["path"], n, l))
    stop = {"the", "a", "an", "to", "and", "or", "of", "in", "on", "for", "with", "it", "is", "be"}
    shown = 0
    for k in pos:
        if k in neg and sum(w not in stop for w in k) >= rules["H10"]["threshold"]["min_shared_words"] - 1:
            for pa, pn, pl in pos[k][:1]:
                for na, nn, nl in neg[k][:1]:
                    if pa != na and shown < 15:
                        f = next(x for x in files if x["path"] == pa)
                        findings.append(finding("H10", rules, f, f"'always {' '.join(k)}' here vs 'never {' '.join(k)}' in {os.path.relpath(na, f['root'])}:{nn}", [pl, nl], pn, sev="low"))
                        shown += 1

    # H09 + H16: guardrail prose vs structural config, per root
    for root in {f["root"] for f in files}:
        rf = [f for f in files if f["root"] == root]
        prose = sum(f.get("prose_guardrails", 0) for f in rf)
        struct = [f for f in rf if f["role"] in ("permission-config", "hook-config")]
        for f in rf:
            if f.get("prose_guardrails") and f["role"] in ("instruction", "profile", "agent-config", "skill", "routine"):
                g = f["_guard_lines"]
                if f["harness"] == "grok-bot":
                    msg = f"{len(g)} prose guardrail lines (Grok Bot has no user-visible hook/deny surface; platform approval cards and Auto-review are the structural layer and cannot be verified by a file scan)"
                    sev = "low"
                else:
                    msg = f"{len(g)} prose guardrail lines; {len(struct)} hook/permission config files in this scan root"
                    sev = "medium" if struct else "high"
                findings.append(finding("H09", rules, f, msg, [around(l, rules["H09"]["regex"]) for _, l in g[:3]], g[0][0], len(g), sev=sev, conf="low"))
        prose_nb = sum(f.get('prose_guardrails', 0) for f in rf if f['harness'] != 'grok-bot')
        if prose_nb and not struct:
            prose = prose_nb
            f0 = next(f for f in rf if f.get('prose_guardrails') and f['harness'] != 'grok-bot')
            findings.append(finding("H16", rules, f0, f"{prose} prose guardrail lines across {len(rf)} files in this scan root, 0 hook/permission configs found in the scanned paths", None, None, prose))


    # ---- v0.3: research-refresh rules H22-H28 (names only for MCP; values are never read into findings)
    findings.extend(_v03_rules(files, texts, rules))
    # ---- v0.2: loop-code rules (L01-L09), read-only text analysis
    code_files = []
    if code:
        code_files = loopcode.discover_code(roots, SKIP_DIRS, {f["real"] for f in files}, skip_file_pats=SKIP_FILE_PAT)
        for cf in code_files:
            try:
                ctext = open(cf["real"], encoding="utf-8", errors="replace").read()
            except OSError:
                continue
            cf["tokens_total"] = est_tokens(ctext)
            cf["tokens_always"] = 0
            cf["lines"] = ctext.count("\n") + 1
            findings.extend(loopcode.scan_code_file(cf, ctext, R))
        files.extend(code_files)
    # ---- v0.2: grok inspect --json (loaded-vs-exists)
    grok = {"status": "skipped", "reason": "disabled (pass --grok-inspect to run it, or --grok-inspect-file for saved output)", "runs": []}
    if grok_inspect or grok_inspect_file:
        runs = []
        if grok_inspect_file:
            r = grokinspect.parse_text(open(grok_inspect_file, encoding="utf-8").read(), os.path.abspath(roots[0]))
            r["source"] = "file:" + grok_inspect_file
            runs.append((os.path.abspath(roots[0]), r))
        else:
            for root in dict.fromkeys(os.path.abspath(x) for x in roots):
                if os.path.isdir(root):
                    kw = {"which": which} if which else {}
                    r = grokinspect.run_inspect(root, **kw)
                    r["source"] = "live"
                    runs.append((root, r))
        grok = {"status": "skipped", "reason": "", "runs": []}
        for root, r in runs:
            grok["runs"].append({"root": root, "status": r["status"], "reason": r["reason"], "entries": len(r["entries"]), "source": r.get("source")})
            if r["status"] == "ok":
                grok["status"] = "ok"
                rec = grokinspect.reconcile(files, r, root)
                for rid, f, msg in rec[0]:
                    findings.append(finding(rid, rules, f, msg))
                for p in rec[2]:
                    findings.append(finding("H20", rules, {"path": p}, "Grok reports this file as loaded, but it is outside the scanner's surface list (add it, or check what it is)", sev="info"))
                grok.setdefault("tokens", []).extend({"path": a, "grok": b, "scanner": c} for a, b, c in rec[1])
            elif grok["status"] != "ok":
                grok["status"] = r["status"]
                grok["reason"] = r["reason"]
    for f in files:
        f.pop("_guard_lines", None)
    sev_rank = {"high": 0, "medium": 1, "low": 2, "info": 3}
    findings.sort(key=lambda x: (sev_rank.get(x["severity"], 9), x["rule"], x["file"]))
    return {"files": files, "findings": findings, "keep_lines": dict(keep_lines), "dup_groups": dup_groups[:20],
            "rules": {**rules, **{r["id"]: r for r in R["loop_rules"]}}, "texts": texts, "today": today.isoformat(), "target_model": target_model, "grok": grok, "catalog_version": R["catalog_version"]}


def _rewrite_lines(text, filler, keep_re):
    """Mechanical line edits. A filler phrase drops the line only when it is the whole line."""
    out = []
    for l in text.splitlines():
        if keep_re.search(l):
            out.append(l)
            continue
        if _pure_filler_line(l, filler):
            continue
        letters = [c for c in l if c.isalpha()]
        shouting_header = letters and sum(c.isupper() for c in letters) / len(letters) > 0.5
        if not shouting_header and len(re.findall(r"\b(MUST NOT|MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT|DO NOT)\b", l)) >= 1:
            l = re.sub(r"\b(MUST NOT|MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT|DO NOT)\b", lambda m: m.group(1).lower(), l)
        out.append(l)
    return "\n".join(out) + ("\n" if text.endswith("\n") else "")


def _pure_filler_line(line, filler):
    stripped = line.strip()
    if not stripped or len(stripped) >= 140 or not filler.search(stripped):
        return False
    rest = filler.sub(" ", stripped)
    return re.sub(r"[^\w]+", "", rest, flags=re.UNICODE) == ""


_JSON_STRING = r'"(?:\\.|[^"\\])*"'


def _propose_json_field(raw, key, transform):
    """Rewrite one top-level string field and return the full original document, or None."""
    try:
        doc = json.loads(raw)
    except json.JSONDecodeError:
        return None
    if not isinstance(doc, dict) or not isinstance(doc.get(key), str):
        return None
    updated_field = transform(doc[key])
    if updated_field == doc[key]:
        return None
    pattern = re.compile(r'("' + re.escape(key) + r'"\s*:\s*)(' + _JSON_STRING + r')')
    replaced = False

    def repl(match):
        nonlocal replaced
        if replaced:
            return match.group(0)
        try:
            current = json.loads(match.group(2))
        except json.JSONDecodeError:
            return match.group(0)
        if current != doc[key]:
            return match.group(0)
        replaced = True
        return match.group(1) + json.dumps(updated_field, ensure_ascii=False)

    new = pattern.sub(repl, raw)
    if not replaced:
        return None
    try:
        check = json.loads(new)
    except json.JSONDecodeError:
        return None
    if check.get(key) != updated_field:
        return None
    if {k: v for k, v in check.items() if k != key} != {k: v for k, v in doc.items() if k != key}:
        return None
    return new


def propose_variants(res, outdir):
    """Write CANDIDATE diffs only (never edits sources). Mechanical, high-confidence moves:
    drop a line only when a filler phrase (H04) is the entire line and it is not tagged KEEP;
    lower-case shouted emphasis words on lines that carry no KEEP tag. JSON profiles and
    routines are diffed as complete documents with only the description or prompt field changed.
    Returns list of diff paths."""
    R = load_rules()
    keep_re = re.compile(R["keep_patterns"]["regex"])
    filler = re.compile(R["rules"][3]["regex"])
    os.makedirs(outdir, exist_ok=True)
    made = []
    json_fields = {"profile.json": "description", "automation.json": "prompt"}
    for f in res["files"]:
        if f["role"] not in ("instruction", "agent-config", "profile", "routine") or (f["path"].endswith(".json") and f["role"] == "agent-config"):
            continue
        field = json_fields.get(os.path.basename(f["path"]))
        if field:
            try:
                text = open(f["real"], encoding="utf-8").read()
            except OSError:
                continue
            new = _propose_json_field(text, field, lambda value: _rewrite_lines(value, filler, keep_re))
            if not new:
                continue
        else:
            text = res["texts"][f["real"]][0]
            new = _rewrite_lines(text, filler, keep_re)
        if new != text:
            d = "".join(difflib.unified_diff(text.splitlines(True), new.splitlines(True), f["path"], f["path"] + " (proposed)"))
            name = hashlib.sha1(f["path"].encode()).hexdigest()[:8] + "-" + os.path.basename(os.path.dirname(f["path"]))[:12] + "-" + os.path.basename(f["path"]) + ".diff"
            p = os.path.join(outdir, name)
            open(p, "w").write(d)
            made.append((f["path"], p, d.count("\n-") , d.count("\n+")))
    return made


def render_md(res, top=15):
    files, fin = res["files"], res["findings"]
    L = []
    A = L.append
    A(f"# Harness audit - scan report ({res['today']})")
    A("")
    A(f"Skipped third-party plugin/marketplace cache files: {SKIPPED['third_party']} (use --include-third-party to scan them).")
    A("")
    A(f"Scanner: harness-audit v0.2 (read-only), rule catalog {res['catalog_version']}. Token figures are estimates (chars / 4). Every finding is a hypothesis to measure, not a verdict. Target model: {res['target_model'] or 'not set (findings are model-agnostic)'}.")
    A("")
    by_h = defaultdict(list)
    for f in files:
        by_h[f["harness"]].append(f)
    A("## Inventory")
    A("")
    A("| Harness | Files | Est. tokens (all) | Est. tokens loaded every session |")
    A("|---|---:|---:|---:|")
    for h, fs in sorted(by_h.items(), key=lambda kv: -sum(x["tokens_always"] for x in kv[1])):
        A(f"| {h} | {len(fs)} | {sum(x['tokens_total'] for x in fs):,} | {sum(x['tokens_always'] for x in fs):,} |")
    A("")
    A("## grok inspect (loaded vs exists)")
    A("")
    g = res.get("grok", {})
    if g.get("status") == "ok":
        for r in g["runs"]:
            A(f"- `{r['root']}`: {r['status']} ({r['entries']} entries, source {r['source']}); JSON schema is UNVERIFIED, parsed best-effort.")
        if g.get("tokens"):
            A("")
            A("| File | Grok-reported tokens | Scanner est. (chars/4) |")
            A("|---|---:|---:|")
            for t in g["tokens"][:20]:
                A(f"| `{t['path']}` | {int(t['grok']):,} | {t['scanner']:,} |")
    else:
        why = g.get("reason") or "; ".join(r["reason"] for r in g.get("runs", []) if r.get("reason")) or "not run"
        A(f"- Skipped: {why}. Loaded-vs-exists check (H20/H21) not performed.")
    A("")
    A("## Largest always-loaded files")
    A("")
    A("| Est. tokens | Harness/role | File |")
    A("|---:|---|---|")
    for f in sorted(files, key=lambda x: -x["tokens_always"])[:top]:
        A(f"| {f['tokens_always']:,} | {f['harness']}/{f['role']} | `{f['path']}` |")
    A("")
    cnt = defaultdict(int)
    for x in fin:
        cnt[(x["rule"], x["name"], x["severity"])] += 1
    A("## Findings by rule")
    A("")
    A("| Rule | Name | Severity | Findings |")
    A("|---|---|---|---:|")
    for (rid, name, sev), c in sorted(cnt.items()):
        A(f"| {rid} | {name} | {sev} | {c} |")
    A("")
    A(f"Total findings: {len(fin)} across {len(files)} files.")
    A("")
    A("## Top findings (high and medium first)")
    A("")
    for x in fin[:top * 2]:
        loc = f"{x['file']}" + (f":{x['line']}" if x["line"] else "")
        A(f"- **{x['rule']} {x['name']}** [{x['severity']}/{x['confidence']}] `{loc}`: {x['message']}")
        for e in x["evidence"][:2]:
            A(f"  - `{e}`")
    A("")
    if res["dup_groups"]:
        A("## Most-duplicated lines (H07)")
        A("")
        for nl, paths in res["dup_groups"][:8]:
            A(f"- in {len(paths)} files: `{snippet(nl, 110)}`")
        A("")
    A("## Keep-list (lines tagged KEEP, must survive any stripped variant)")
    A("")
    tot = sum(res["keep_lines"].values())
    A(f"{tot} lines across {len(res['keep_lines'])} files match the keep patterns (security, permissions, money, identity, hard facts).")
    A("")
    return "\n".join(L)


def self_test():
    import shutil
    import tempfile
    d = tempfile.mkdtemp()
    try:
        os.makedirs(os.path.join(d, ".kiro/steering"))
        open(os.path.join(d, "AGENTS.md"), "w").write("# T\nIMPORTANT: you MUST ALWAYS be thorough. NEVER skip. CRITICAL: DO NOT stop.\nBe thorough.\nMax 10 tool calls per task.\nNever push to production without approval from the owner.\n")
        open(os.path.join(d, "CLAUDE.md"), "w").write("Always push to production when tests pass and the owner is away for the day.\n")
        res = scan([d], datetime.date.today())
        ids = {x["rule"] for x in res["findings"]}
        assert {"H01", "H04", "H05", "H09", "H14"} <= ids, ids
        before = open(os.path.join(d, "AGENTS.md")).read()
        propose_variants(res, os.path.join(d, "_out"))
        assert open(os.path.join(d, "AGENTS.md")).read() == before, "scanner modified a source file"
        print("self-test OK:", sorted(ids))
    finally:
        shutil.rmtree(d, ignore_errors=True)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("roots", nargs="*")
    ap.add_argument("--out"); ap.add_argument("--json", action="store_true")
    ap.add_argument("--today"); ap.add_argument("--target-model")
    ap.add_argument("--propose"); ap.add_argument("--self-test", action="store_true")
    ap.add_argument("--include-third-party", action="store_true", help="also scan plugin/marketplace caches")
    ap.add_argument("--charter-dir", action="append", default=[], help="dir whose *.md files are bot charters (always-loaded profiles)")
    ap.add_argument("--no-code", action="store_true", help="skip loop-code rules L01-L09")
    ap.add_argument("--grok-inspect", action="store_true", help="run `grok inspect --json` when grok is on PATH; never passes --trust")
    ap.add_argument("--grok-inspect-file", help="use a saved `grok inspect --json` output instead of running grok")
    a = ap.parse_args(argv)
    if a.self_test:
        return self_test()
    if not a.roots:
        ap.error("give at least one ROOT")
    today = datetime.date.fromisoformat(a.today) if a.today else datetime.date.today()
    res = scan(a.roots, today, target_model=a.target_model, include_third_party=a.include_third_party, extra_md_dirs=a.charter_dir,
               code=not a.no_code, grok_inspect=a.grok_inspect, grok_inspect_file=a.grok_inspect_file)
    md = render_md(res)
    ser = {"today": res["today"], "target_model": res["target_model"], "catalog_version": res["catalog_version"], "grok_inspect": res["grok"],
           "files": [{k: v for k, v in f.items() if k not in ("real",)} for f in res["files"]],
           "findings": res["findings"], "dup_groups": [{"line": snippet(n, 160), "files": p} for n, p in res["dup_groups"]]}
    if a.out:
        os.makedirs(a.out, exist_ok=True)
        open(os.path.join(a.out, f"scan-{res['today']}.md"), "w").write(md)
        open(os.path.join(a.out, f"scan-{res['today']}.json"), "w").write(json.dumps(ser, indent=1))
    if a.propose:
        made = propose_variants(res, a.propose)
        print(f"proposed {len(made)} candidate diffs in {a.propose} (sources untouched)", file=sys.stderr)
    print(json.dumps(ser, indent=1) if a.json else md)


if __name__ == "__main__":
    main()
