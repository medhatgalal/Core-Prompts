"""# harness-audit: ignore
harness-audit v0.2: loop-code rules (L01-L09) for agent loop code.

Scans Python / TypeScript / JavaScript files that import an LLM or agent SDK
(Anthropic, OpenAI, Google, LiteLLM, LangChain, Vercel AI SDK, ...) for scaffolding
written for older models. READ-ONLY: it parses text, never imports or runs it.
Four classes (same as the prompt-audit / harness-audit material):
  A guard the model now supplies itself (removal candidate, test alone)
  B per-model setting (re-set for the target model or mark "measure")
  C measured value (cap, threshold: keep only with a recorded measurement)
  D fact or boundary the model cannot supply (KEEP; safety boundaries always stay)
"""
import ast, fnmatch, os, re

CODE_EXT = {".py": "py", ".ts": "ts", ".tsx": "ts", ".js": "ts", ".mjs": "ts", ".mts": "ts", ".cjs": "ts"}
SDK_SNIFF = re.compile(
    r"(\banthropic\b|claude_agent_sdk|claude-agent-sdk|@anthropic-ai/|\bopenai\b|@openai/agents|"
    r"google\.generativeai|google\.genai|@google/genai|\blitellm\b|\blangchain|\blanggraph|"
    r"from ai import|@ai-sdk/|\bollama\b|\bmistralai\b|\bxai_sdk\b|messages\.create|chat\.completions)")
MAX_CODE_BYTES = 400_000
IGNORE_MARK = re.compile(r"harness-audit:\s*ignore")  # put in the first 8 lines of a file to exclude it (e.g. this scanner's own source)

CAP_KW = {"max_turns", "max_iterations", "max_steps", "max_tool_calls", "max_retries", "max_attempts",
          "max_rounds", "max_loops", "recursion_limit", "max_agent_steps", "maxturns", "maxsteps", "maxiterations"}
CAP_NAME = re.compile(r"^(MAX_?(TURNS|ITER\w*|STEPS|TOOL_?CALLS|RETRIES|ATTEMPTS|ROUNDS|LOOPS)\w*|\w*_(MAX_TURNS|MAX_STEPS|MAX_ITER\w*|MAX_RETRIES|RETRIES|MAX_ATTEMPTS))$", re.I)
MODEL_CALL_ATTR = {"create", "stream", "invoke", "ainvoke", "run", "query", "generate", "generate_content",
                   "chat", "complete", "completions", "responses", "send_message", "acreate"}

TS_CAP = re.compile(r"(?i)\b(max(Turns|Iterations|Steps|ToolCalls|Retries|Attempts|Rounds|Loops)|stepCountIs)\s*[:=(]\s*\d+|\bMAX_[A-Z_]*(TURNS|ITER\w*|STEPS|RETRIES|ATTEMPTS|ROUNDS)\w*\s*=\s*\d+|for\s*\(\s*(let|var)\s+\w+\s*=\s*0\s*;\s*\w+\s*<\s*\d+")
PY_CAP_RX = re.compile(r"(?i)\b(max_(turns|iterations|steps|tool_calls|retries|attempts|rounds|loops)|recursion_limit)\s*[:=]\s*\d+")

PLAN_RX = re.compile(r"(?i)((first|always|must|before (acting|anything|calling any tool))[^.\n]{0,40}\b(create|write|make|produce|output|draft)\b[^.\n]{0,25}\b(plan|todo list|checklist)\b|"
                     r"you must (call|use) the (plan|todo|think|scratchpad|planning) tool|plan[- ]then[- ]execute|plan_prompt|planner_prompt|PLANNING_PROMPT|planning_phase|two_stage|execute_plan\()")
TRUNC_RX = re.compile(r"(?i)(\b(messages|history|chat_history|conversation|msgs)\s*=\s*\w+\[\s*-\d+\s*:\s*\]|\b(messages|history|chat_history|msgs)\s*=\s*\w+\[\s*:\s*\d+\s*\]|"
                      r"\b(messages|history|msgs)\.pop\(\s*0\s*\)|\.slice\(\s*-\d+\s*\)|\b(trim|truncate|prune)_(messages|history|context|conversation)\b|"
                      r"\b(summari[sz]e|compact)_(history|conversation|messages|context)\b|"
                      r"\b(context_(limit|window|budget)|max_context(_tokens)?|MAX_CONTEXT\w*)\s*[:=]\s*\d{3,}|"
                      r"if\s+[^\n]*(num_tokens|token_count|count_tokens|total_tokens|len\(\s*(messages|history)\s*\))[^\n]*[<>]=?\s*\d{2,})")
MODEL_BRANCH_RX = re.compile(r"""(?ix)(
    \bif\b[^\n]*\bmodel\w*\b[^\n]*(==|!=|\bin\b|startswith|endswith|includes|match)[^\n]*["'](claude|gpt|gemini|grok|opus|sonnet|haiku|o[134]\b|llama|mistral)|
    \bswitch\s*\(\s*\w*model|
    \bmodel\w*\s*(==|===)\s*["'][\w.:-]+["']|
    \bmodel\w*\.(startswith|endswith)\(\s*["'][\w.:-]+["']|
    ["'](claude|gpt|gemini|grok)-[\w.-]*["']\s*:\s*\{|
    \bin\s+model\w*\b
)""")
DATED_MODEL_RX = re.compile(r"""["']claude-[a-z0-9.-]*-20\d{6}["']|["']gpt-[34][\w.-]*["']|["']claude-(2|3)[\w.-]*["']|["']gemini-(1|2)[\w.-]*["']""", re.I)
OLD_PROMPT_RX = {
    "emphasis": re.compile(r"\b(MUST NOT|MUST|NEVER|ALWAYS|CRITICAL|IMPORTANT|DO NOT)\b"),
    "forced-order": re.compile(r"(?i)\b(always start (by|with)|before (doing )?anything( else)?|do not (skip|reorder) (any )?steps?|in this exact order|strictly in order|step \d+:)"),
    "filler": re.compile(r"(?i)\b(be thorough|do not be lazy|don't be lazy|do not stop early|think step by step|take a deep breath|you are an expert|world[- ]class)\b"),
    "scratchpad-tags": re.compile(r"(?i)<(scratchpad|thinking|reasoning|inner_monologue)>"),
}
PREFILL_RX = re.compile(r"""(?i)\{\s*["']role["']\s*:\s*["']assistant["']\s*,\s*["']content["']\s*:\s*["'](\{|\[|<|```|Here|Sure)""")
REMINDER_RX = re.compile(r"(?i)(system-reminder|<reminder>|\breminder\s*[:=]|\bremind(er)?[_ ](msg|message|text)\b|remaining[_ ](tokens|turns|steps|budget|tool_calls)|you have \{?\w*\}? ?(turns|steps|tool calls|tokens) (left|remaining)|\{\s*(turns|steps|tokens)_(left|remaining)\s*\})")
BOUNDARY_RX = re.compile(r"(?i)(can_?use_?tool|permission_?(mode|callback|handler)|allowed_?tools|disallowed_?tools|tool_?allowlist|deny_?list|blocklist|allowlist|\bsandbox\w*|max_?budget(_usd)?|budget_?usd|rate_?limit\w*|PreToolUse|\bhooks\s*[:=]|requires_?approval|human_?approval|confirm_?before|dry_?run)")
GUARD_PROSE_RX = re.compile(r"(?i)\b(never|must not|do not|don't|forbidden|prohibited)\b[^.\n]{0,80}\b(push|force[- ]push|delete|rm -rf|drop table|send|post|publish|deploy|merge|spend|purchase|trade|order|production|credential|secret|api key|password)\b")
TIMEOUT_RX = re.compile(r"(?i)(\btimeout(_s|_seconds|_ms)?\s*[:=]\s*(\d{1,2}|[1-5]\d{3}|60000)\b|time\.sleep\(\s*\d+(\.\d+)?\s*\)|await\s+sleep\(\s*\d+|setTimeout\([^,]+,\s*\d{3,5}\))")


def snippet(s, n=110):
    s = " ".join(s.split())
    s = re.sub(r"\b(sk|ghp|gho|xox[abp]|AKIA|AIza)[-_A-Za-z0-9]{12,}\b", "[REDACTED]", s)
    return s if len(s) <= n else s[: n - 1] + "…"


def discover_code(roots, skip_dirs, seen_real, max_files=2000, skip_file_pats=()):
    out = []
    for root in roots:
        root = os.path.abspath(root)
        for dp, dns, fns in os.walk(root, followlinks=False):
            dns[:] = [d for d in dns if d not in skip_dirs and not d.startswith(".") and not any(fnmatch.fnmatch(d.lower(), pat) for pat in skip_file_pats)]
            for fn in fns:
                ext = os.path.splitext(fn)[1]
                if ext not in CODE_EXT or fn.endswith((".d.ts", ".min.js")):
                    continue
                # Same credential-name exclusions as the instruction scanner, before any read.
                if any(fnmatch.fnmatch(fn.lower(), pat) for pat in skip_file_pats):
                    continue
                full = os.path.join(dp, fn)
                try:
                    real = os.path.realpath(full)
                except OSError:
                    continue
                if any(part and any(fnmatch.fnmatch(part.lower(), pat) for pat in skip_file_pats)
                       for part in os.path.normpath(real).split(os.sep)):
                    continue
                if real in seen_real or not os.path.isfile(real):
                    continue
                try:
                    if os.path.getsize(real) > MAX_CODE_BYTES:
                        continue
                    head = open(real, encoding="utf-8", errors="replace").read()
                except OSError:
                    continue
                if not SDK_SNIFF.search(head) or IGNORE_MARK.search("\n".join(head.splitlines()[:8])):
                    continue
                seen_real.add(real)
                out.append({"path": full, "real": real, "root": root, "rel": os.path.relpath(full, root).replace(os.sep, "/"),
                            "harness": "agent-loop", "role": "loop-code", "lang": CODE_EXT[ext]})
                if len(out) >= max_files:
                    return out
    return out


def _near(lines, idx, rx, span=3):
    lo, hi = max(0, idx - span), min(len(lines), idx + span + 1)
    return any(rx.search(lines[i]) for i in range(lo, hi))


def _py_cap_hits(text):
    """Return [(lineno, description)] from the Python AST: cap kwargs, cap constants, bounded loops around model calls."""
    hits = []
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return hits
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for kw in node.keywords:
                if kw.arg and kw.arg.lower() in CAP_KW and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, int) and not isinstance(kw.value.value, bool):
                    hits.append((node.lineno, f"{kw.arg}={kw.value.value} passed to a call"))
        elif isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant) and isinstance(node.value.value, int) and not isinstance(node.value.value, bool):
            for t in node.targets:
                if isinstance(t, ast.Name) and CAP_NAME.match(t.id):
                    hits.append((node.lineno, f"constant {t.id} = {node.value.value}"))
        elif isinstance(node, ast.For):
            it = node.iter
            if isinstance(it, ast.Call) and isinstance(it.func, ast.Name) and it.func.id == "range" and it.args and isinstance(it.args[-1], ast.Constant) and isinstance(it.args[-1].value, int):
                calls = [n for n in ast.walk(node) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in MODEL_CALL_ATTR]
                if calls:
                    hits.append((node.lineno, f"for-range({it.args[-1].value}) loop around a model call"))
        elif isinstance(node, ast.While):
            t = node.test
            if isinstance(t, ast.Compare) and any(isinstance(c, ast.Constant) and isinstance(c.value, int) and not isinstance(c.value, bool) for c in t.comparators):
                names = [n.id for n in ast.walk(t) if isinstance(n, ast.Name)]
                if any(re.search(r"(?i)turn|iter|step|attempt|round", n) for n in names):
                    calls = [n for n in ast.walk(node) if isinstance(n, ast.Call) and isinstance(n.func, ast.Attribute) and n.func.attr in MODEL_CALL_ATTR]
                    if calls:
                        hits.append((node.lineno, "while-counter loop around a model call"))
    return hits


def _py_strings(text):
    out = []
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return out
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, str) and len(node.value) >= 60:
            out.append((node.lineno, node.value))
        elif isinstance(node, ast.JoinedStr):
            s = "".join(v.value for v in node.values if isinstance(v, ast.Constant) and isinstance(v.value, str))
            if len(s) >= 60:
                out.append((node.lineno, s))
    return out


def _ts_strings(text):
    out = []
    for m in re.finditer(r"`((?:[^`\\]|\\.){60,})`|\"((?:[^\"\\\n]|\\.){60,})\"|'((?:[^'\\\n]|\\.){60,})'", text, re.S):
        s = m.group(1) or m.group(2) or m.group(3)
        out.append((text.count("\n", 0, m.start()) + 1, s))
    return out


def scan_code_file(f, text, R):
    """Return findings (dicts without file; caller fills) for one code file. R = loaded rules.json."""
    rules = {r["id"]: r for r in R["loop_rules"]}
    lang = f["lang"]
    lines = text.splitlines()
    F = []

    def add(rid, msg, evidence, line, count=None, sev=None, conf=None, cls=None):
        r = rules[rid]
        F.append({"rule": rid, "name": r["name"], "class": cls or r["class"], "severity": sev or r["severity"],
                  "confidence": conf or r["confidence"], "file": f["path"], "line": line, "count": count,
                  "message": msg, "evidence": [snippet(e) for e in evidence][:4], "fix": r["fix"]})

    # --- boundary inventory (L07) first: everything else must not touch these lines
    keep_near = re.compile(rules["L01"]["keep_near"])
    measured_near = re.compile(rules["L01"]["measured_near"])
    bound = [(i + 1, l) for i, l in enumerate(lines) if BOUNDARY_RX.search(l)]
    if bound:
        add("L07", f"{len(bound)} structural boundary construct(s): KEEP (permissions, allow/deny lists, sandbox, budget, hooks)",
            [l for _, l in bound[:3]], bound[0][0], len(bound))
    # --- L01 caps
    hits = []
    if lang == "py":
        hits = _py_cap_hits(text)
        for i, l in enumerate(lines):
            if PY_CAP_RX.search(l) and not any(h[0] == i + 1 for h in hits):
                hits.append((i + 1, "cap-like assignment"))
    else:
        for i, l in enumerate(lines):
            if TS_CAP.search(l):
                hits.append((i + 1, "cap-like literal"))
    kept, plain, measured = [], [], []
    for ln, why in sorted(set(hits)):
        if _near(lines, ln - 1, keep_near):
            kept.append((ln, why))
        elif _near(lines, ln - 1, measured_near, 4):
            measured.append((ln, why))
        else:
            plain.append((ln, why))
    if plain:
        add("L01", f"{len(plain)} hard-coded cap(s) with no cost/safety reason or recorded measurement nearby (class C: measure or justify)",
            [f"L{ln}: {why} :: {lines[ln-1]}" for ln, why in plain[:3]], plain[0][0], len(plain))
    if kept:
        add("L01", f"{len(kept)} cap(s) tied to cost/safety/rate limits: boundary, KEEP",
            [f"L{ln}: {why}" for ln, why in kept[:3]], kept[0][0], len(kept), sev="info", cls="D")
    if measured:
        add("L01", f"{len(measured)} cap(s) with a measurement comment nearby: keep unless the model changed",
            [f"L{ln}: {why}" for ln, why in measured[:3]], measured[0][0], len(measured), sev="info", cls="C")
    # --- L02 plan then act (strings + code)
    m = [(i + 1, l) for i, l in enumerate(lines) if PLAN_RX.search(l)]
    if m:
        add("L02", f"{len(m)} forced plan-then-act cue(s)", [l for _, l in m[:3]], m[0][0], len(m))
    # --- L03 truncation
    m = [(i + 1, l) for i, l in enumerate(lines) if TRUNC_RX.search(l)]
    if m:
        add("L03", f"{len(m)} manual truncation/summarisation/threshold cue(s)", [l for _, l in m[:3]], m[0][0], len(m))
    # --- L04 model branching
    m = [(i + 1, l) for i, l in enumerate(lines) if MODEL_BRANCH_RX.search(l)]
    pins = [(i + 1, l) for i, l in enumerate(lines) if DATED_MODEL_RX.search(l)]
    if m or pins:
        add("L04", f"{len(m)} model-name branch(es), {len(pins)} pinned dated/old model id(s)",
            [l for _, l in (m + pins)[:3]], (m + pins)[0][0], len(m) + len(pins))
    # --- L05 old-model prompt scaffolding in string literals (+ prefill)
    strings = _py_strings(text) if lang == "py" else _ts_strings(text)
    counts, ev, first = {k: 0 for k in OLD_PROMPT_RX}, [], None
    for ln, s in strings:
        for k, rx in OLD_PROMPT_RX.items():
            n = len(rx.findall(s))
            if n:
                counts[k] += n
                if first is None:
                    first = ln
                if len(ev) < 3:
                    mm = rx.search(s)
                    ev.append(f"{k}: …{s[max(0, mm.start()-40):mm.start()+70]}")
    prefill = [(i + 1, l) for i, l in enumerate(lines) if PREFILL_RX.search(l)]
    emph_hot = counts["emphasis"] >= 4
    if emph_hot or counts["forced-order"] or counts["filler"] or counts["scratchpad-tags"] or prefill:
        parts = ", ".join(f"{k}={v}" for k, v in counts.items() if v) or ""
        if prefill:
            parts += (", " if parts else "") + f"assistant-prefill={len(prefill)}"
            ev.append(prefill[0][1])
            first = first or prefill[0][0]
        add("L05", f"old-model scaffolding inside prompt strings ({parts})", ev, first, sum(counts.values()) + len(prefill))
    # --- L06 reminders
    m = [(i + 1, l) for i, l in enumerate(lines) if REMINDER_RX.search(l)]
    if m:
        add("L06", f"{len(m)} per-turn reminder / budget-countdown cue(s)", [l for _, l in m[:3]], m[0][0], len(m))
    # --- v0.3 L10-L13 (catalog regexes; per-line, low confidence)
    for rid in ("L10", "L11", "L12", "L13"):
        if rid in rules:
            rx = re.compile(rules[rid]["regex"])
            mm = [(i + 1, l) for i, l in enumerate(lines) if rx.search(l)]
            if mm:
                add(rid, f"{len(mm)} match(es) for {rules[rid]['name']}", [l for _, l in mm[:3]], mm[0][0], len(mm))
    # --- L08 prompt-only boundary
    prose = [(ln, s) for ln, s in strings if GUARD_PROSE_RX.search(s)]
    if prose and not bound:
        add("L08", f"{len(prose)} prompt string(s) state a never/must-not rule but this file has no structural boundary (add one, keep the prose)",
            [GUARD_PROSE_RX.search(s).group(0) for _, s in prose[:2]], prose[0][0], len(prose))
    # --- L09 timeouts/polls
    m = [(i + 1, l) for i, l in enumerate(lines) if TIMEOUT_RX.search(l) and not _near(lines, i, keep_near, 2)]
    if len(m) >= 2:
        add("L09", f"{len(m)} short hard-coded timeout/poll cue(s)", [l for _, l in m[:3]], m[0][0], len(m))
    return F
