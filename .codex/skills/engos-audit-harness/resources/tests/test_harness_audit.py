"""# harness-audit: ignore
Run: python3 -m unittest discover -s tests -v   (stdlib only, offline, spends nothing)."""
import atexit, datetime, hashlib, io, json, os, re, shutil, subprocess, sys, tempfile, unittest, contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FX = os.path.join(HERE, "fixtures")
sys.path.insert(0, ROOT)
import scanner, loopcode, grokinspect, evalrun  # noqa: E402

_SCRATCH = []


def scratch():
    path = tempfile.mkdtemp()
    _SCRATCH.append(path)
    return path


def scratch_file(suffix):
    fd, path = tempfile.mkstemp(suffix=suffix)
    os.close(fd)
    _SCRATCH.append(path)
    return path


@atexit.register
def _clean_scratch():
    for path in _SCRATCH:
        if os.path.isdir(path):
            shutil.rmtree(path, ignore_errors=True)
        elif os.path.exists(path):
            os.remove(path)


def scan_loop(path, **kw):
    return scanner.scan([path], datetime.date(2026, 12, 4), grok_inspect=False, **kw)


def rules_for(res, name):
    return {f["rule"]: f for f in res["findings"] if os.path.basename(f["file"]) == name}


def tree_hash(d):
    h = hashlib.sha256()
    for dp, dn, fn in sorted(os.walk(d)):
        dn.sort()
        for f in sorted(fn):
            h.update(open(os.path.join(dp, f), "rb").read())
    return h.hexdigest()


class LoopRules(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.res = scan_loop(os.path.join(FX, "loopapp"))

    def old_py(self):
        return {f["rule"]: f for f in self.res["findings"] if f["file"].endswith("agent_old.py")}

    def test_old_python_hits_every_stale_pattern(self):
        r = self.old_py()
        for rid in ("L01", "L02", "L03", "L04", "L05", "L06", "L08", "L09"):
            self.assertIn(rid, r, rid)

    def test_classes(self):
        r = self.old_py()
        self.assertEqual((r["L01"]["class"], r["L02"]["class"], r["L04"]["class"], r["L08"]["class"]), ("C", "A", "B", "D"))

    def test_l01_counts_constants_and_range_loop(self):
        self.assertGreaterEqual(self.old_py()["L01"]["count"], 3)  # MAX_TURNS, MAX_RETRIES, range(10)

    def test_typescript(self):
        t = {f["rule"] for f in self.res["findings"] if f["file"].endswith("agent_old.ts")}
        self.assertTrue({"L01", "L02", "L03", "L04", "L05"} <= t, t)

    def test_safety_boundaries_are_kept_not_flagged(self):
        s = [f for f in self.res["findings"] if f["file"].endswith("agent_safe.py")]
        ids = {f["rule"] for f in s}
        self.assertIn("L07", ids)
        self.assertNotIn("L08", ids)
        for f in s:
            self.assertEqual(f["severity"], "info", f)
            self.assertEqual(f["class"], "D" if f["rule"] in ("L07",) or "KEEP" in f["message"] else f["class"])
        l01 = [f for f in s if f["rule"] == "L01"]
        self.assertTrue(l01 and all(f["class"] in ("D", "C") and f["severity"] == "info" for f in l01))

    def test_prompt_only_boundary(self):
        self.assertIn("L08", rules_for(self.res, "promptonly.py"))

    def test_no_sdk_no_scan(self):
        d = scratch()
        open(os.path.join(d, "x.py"), "w").write("MAX_TURNS = 3\nfor i in range(5): pass\n")
        self.assertEqual(scan_loop(d)["findings"], [])

    def test_source_files_not_modified(self):
        before = tree_hash(os.path.join(FX, "loopapp"))
        scan_loop(os.path.join(FX, "loopapp"), target_model="x")
        self.assertEqual(before, tree_hash(os.path.join(FX, "loopapp")))

    def test_ignore_marker(self):
        d = scratch()
        with open(os.path.join(d, "a.py"), "w") as fh:
            fh.write("# harness-audit: ignore\nimport anthropic\nMAX_TURNS = 5\n")
        with open(os.path.join(d, "b.py"), "w") as fh:
            fh.write("import anthropic\nMAX_TURNS = 5\n")
        files = {os.path.basename(f["file"]) for f in scan_loop(d)["findings"]}
        self.assertEqual(files, {"b.py"})

    def test_scanner_own_sources_are_clean(self):
        res = scanner.scan([ROOT], datetime.date(2026, 12, 4), grok_inspect=False)
        own = [f for f in res["findings"] if f["rule"].startswith("L") and "/tests/fixtures/" not in f["file"]]
        self.assertEqual(own, [])

    def test_no_code_flag(self):
        res = scanner.scan([os.path.join(FX, "loopapp")], datetime.date(2026, 12, 4), grok_inspect=False, code=False)
        self.assertFalse([f for f in res["findings"] if f["rule"].startswith("L")])

    def test_bad_syntax_python_does_not_crash(self):
        d = scratch()
        open(os.path.join(d, "bad.py"), "w").write("import anthropic\nMAX_TURNS = 5\ndef (:\n")
        scan_loop(d)

    def test_secret_redaction(self):
        s = loopcode.snippet("key = 'sk-abcdefghijklmnopqrstuvwxyz123456'")
        self.assertNotIn("abcdefghijkl", s)

    def test_catalog_complete(self):
        R = scanner.load_rules()
        self.assertEqual(R["catalog_version"], "0.3.0")
        self.assertEqual([r["id"] for r in R["loop_rules"]], [f"L0{i}" for i in range(1, 10)] + ["L10", "L11", "L12", "L13"])
        for r in R["loop_rules"] + R["rules"]:
            for k in ("id", "name", "class", "severity", "why", "fix"):
                self.assertIn(k, r)
            self.assertIn(r["class"], "ABCD")


class V03Rules(unittest.TestCase):
    """Rules added by the 2026-12-06 research refresh. Each test builds a tiny tree in a scratch dir."""

    def tree(self, files):
        d = scratch()
        for rel, body in files.items():
            p = os.path.join(d, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(body)
        return scanner.scan([d], datetime.date(2026, 12, 6), grok_inspect=False, code=True)

    def tree_dir(self, files):
        d = scratch()
        for rel, body in files.items():
            p = os.path.join(d, rel)
            os.makedirs(os.path.dirname(p), exist_ok=True)
            open(p, "w").write(body)
        return d

    def ids(self, res, name=None):
        return {f["rule"] for f in res["findings"] if name is None or os.path.basename(f["file"]) == name}

    def test_h22_lists_names_only(self):
        res = self.tree({".mcp.json": json.dumps({"mcpServers": {"alpha": {"command": "x", "env": {"TOKEN": "sk-SECRETSECRETSECRET1234"}}, "beta": {"url": "https://h"}}})})
        f = [x for x in res["findings"] if x["rule"] == "H22"][0]
        self.assertIn("alpha", f["message"]); self.assertIn("beta", f["message"])
        self.assertNotIn("SECRET", json.dumps(res["findings"]))

    def test_h22_malformed_root_does_not_stop_other_checks(self):
        res = self.tree({".mcp.json": "[]", ".kiro/agents/a.json": '{"name": "a", "tools": ["*"]}'})
        self.assertIn("H22", self.ids(res, ".mcp.json"))
        self.assertIn("H22", self.ids(res, "a.json"))

    def test_jsonc_inventory_handles_comments_urls_and_trailing_commas(self):
        body = """
        { // inventory
          "mcp": {"docs": {"url": "https://example.com/path/*literal*/",}, /* hidden */},
        }
        """
        res = self.tree({"opencode.jsonc": body})
        matches = [item for item in res["findings"] if item["rule"] == "H22"]
        self.assertEqual(len(matches), 1)
        self.assertIn("docs", matches[0]["message"])
        self.assertNotIn("example.com", json.dumps(matches))

    def test_h13_uses_the_nearest_ancestor_config(self):
        files = {
            "AGENTS.md": "x" * 500,
            "large/.codex/config.toml": "project_doc_max_bytes = 65536",
            "large/AGENTS.md": "x" * 34000,
            "small/.codex/config.toml": "project_doc_max_bytes = 1024",
            "small/nested/AGENTS.md": "y" * 2000,
        }
        for pairs in (files.items(), reversed(list(files.items()))):
            result = self.tree(dict(pairs))
            high = [item for item in result["findings"] if item["rule"] == "H13" and item["confidence"] == "high"]
            self.assertEqual(len(high), 1)
            self.assertTrue(high[0]["file"].endswith("/small/nested/AGENTS.md"))

    def test_h13_inherited_instructions_and_quoted_toml_limit(self):
        result = self.tree({
            "AGENTS.md": "x" * 2000,
            "child/.codex/config.toml": '"project_doc_max_bytes" = 1_024',
            "other/.codex/config.toml": '[settings]\nproject_doc_max_bytes = 12',
        })
        messages = [item["message"] for item in result["findings"] if item["rule"] == "H13"]
        self.assertEqual(len(messages), 1)
        self.assertIn("child", messages[0])
        self.assertIn("1024 bytes", messages[0])

    def test_h22_wildcard_tools(self):
        res = self.tree({".kiro/agents/a.json": '{"name": "a", "tools": ["*"]}'})
        self.assertIn("H22", self.ids(res, "a.json"))

    def test_h23_add_candidate_only_when_missing(self):
        self.assertIn("H23", self.ids(self.tree({"AGENTS.md": "# Repo\nRun make test.\n"})))
        self.assertNotIn("H23", self.ids(self.tree({"AGENTS.md": "Make the smallest change that solves the task.\n"})))

    def test_h24_prose_only_restriction(self):
        res = self.tree({".claude/agents/r.md": "---\nname: r\ndescription: x\n---\nYou are read-only. Do not use write tools.\n"})
        self.assertIn("H24", self.ids(res, "r.md"))
        res = self.tree({".claude/agents/r.md": "---\nname: r\ntools: Read, Grep\n---\nYou are read-only.\n"})
        self.assertNotIn("H24", self.ids(res, "r.md"))

    def test_h25_fail_open_grok_hook(self):
        body = '{"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [{"type": "command", "command": "x"}]}]}}'
        self.assertIn("H25", self.ids(self.tree({".grok/hooks/g.json": body}), "g.json"))
        self.assertNotIn("H25", self.ids(self.tree({".grok/hooks/g.json": body.replace('"type"', '"failClosed": true, "type"')}), "g.json"))

    def test_h25_native_and_compatibility_settings(self):
        for path, event in (
            (".grok/hooks/guard.json", "UserPromptSubmit"),
            (".claude/settings.json", "PreToolUse"),
            (".cursor/hooks.json", "preToolUse"),
        ):
            for closed in (False, True):
                with self.subTest(path=path, closed=closed):
                    body = json.dumps({"hooks": {event: [{"command": "guard", "failClosed": closed}]}})
                    self.assertEqual("H25" in self.ids(self.tree({path: body}), os.path.basename(path)), not closed)

    def test_h26_and_h27(self):
        res = self.tree({"AGENTS.md": "Always delegate to subagents.\nDouble-check your work before replying.\nAsk before any change that affects others.\n"})
        self.assertTrue({"H26", "H27"} <= self.ids(res, "AGENTS.md"))

    def test_h28_per_harness_keys(self):
        self.assertIn("H28", self.ids(self.tree({".codex/config.toml": 'approval_policy = "untrusted"\n'}), "config.toml"))
        self.assertIn("H28", self.ids(self.tree({".kiro/agents/k.json": '{"name": "k", "toolsSettings": {"shell": {}}}'}), "k.json"))
        self.assertNotIn("H28", self.ids(self.tree({".codex/config.toml": 'approval_policy = "on-request"\n'}), "config.toml"))

    def test_h28_does_not_render_neighboring_config_values(self):
        sentinel = "synthetic-private-header-value"
        body = json.dumps({
            "name": "k",
            "toolsSettings": {},
            "prompt": "You are read-only. Do not use write tools.",
            "mcpServers": {"sample": {"env": {"TOKEN": sentinel}}},
        })
        fixture = self.tree_dir({".kiro/agents/k.json": body, ".kiro/agents/other.json": body})
        for flags in ([], ["--json"]):
            output = io.StringIO()
            with contextlib.redirect_stdout(output):
                scanner.main([fixture, *flags])
            report = output.getvalue()
            self.assertIn("H28", report)
            self.assertIn("H24", report)
            self.assertNotIn(sentinel, report)

    def test_surfaces_case_and_nested_rules(self):
        self.assertEqual(scanner.match_surface("Agents.md"), ("universal", "instruction"))
        self.assertIsNone(scanner.match_surface(".CoDeX/CoNfIg.ToMl"))
        self.assertEqual(scanner.match_surface(".claude/rules/frontend/a.md"), ("claude", "instruction"))
        self.assertEqual(scanner.match_surface(".kiro/settings/permissions.yaml"), ("kiro", "permission-config"))

    def test_h13_codex_limit_read_from_config(self):
        big = "x" * 40000
        res = self.tree({"AGENTS.md": big})
        self.assertIn("H13", self.ids(res, "AGENTS.md"))
        res = self.tree({"AGENTS.md": big, ".codex/config.toml": "project_doc_max_bytes = 65536\n"})
        self.assertNotIn("H13", self.ids(res, "AGENTS.md"))

    def test_h13_honors_lower_limit_and_only_checks_instruction_files(self):
        config = "project_doc_max_bytes = 1024\n#" + "x" * 1200
        res = self.tree({"AGENTS.md": "x" * 1200, ".codex/config.toml": config})
        self.assertIn("H13", self.ids(res, "AGENTS.md"))
        self.assertNotIn("H13", self.ids(res, "config.toml"))

    def test_h13_claude_on_demand_cap(self):
        res = self.tree({"sub/CLAUDE.md": "y" * 41000})
        self.assertIn("H13", self.ids(res, "CLAUDE.md"))

    def test_loop_rules_l10_to_l13(self):
        res = self.tree({"app.py": "import anthropic\nTOOL = {'name': 'think'}\nDESC = 'You must first read the file before editing'\n"
                                  "system_prompt = f'Today {datetime.now()}'\nrotate_session()\n"})
        got = {f["rule"] for f in res["findings"] if f["file"].endswith("app.py")}
        self.assertTrue({"L10", "L11", "L12", "L13"} <= got, got)

    # --- regressions for the review of the 0.3.0 PR ---
    def test_h13_codex_limit_is_per_root(self):
        big = "x" * 40000
        raised, default = self.tree_dir({"AGENTS.md": big, ".codex/config.toml": "project_doc_max_bytes = 65536\n"}), self.tree_dir({"AGENTS.md": big})
        res = scanner.scan([raised, default], datetime.date(2026, 12, 6), grok_inspect=False)
        paths = [f["file"] for f in res["findings"] if f["rule"] == "H13"]
        self.assertTrue(paths, "default-limit root lost its H13 finding")
        self.assertFalse(any(p.startswith(raised) for p in paths), paths)
        self.assertTrue(any(p.startswith(default) for p in paths), paths)

    def test_h13_is_case_insensitive(self):
        res = self.tree({"agents.md": "x" * 40000})
        self.assertIn("H13", self.ids(res, "agents.md"))
        res = self.tree({"Agents.md": "x" * 20000, "child/AGENTS.override.md": "y" * 20000})
        self.assertIn("H13", self.ids(res))
        same_dir = self.tree({"Agents.md": "x" * 20000, "AGENTS.override.md": "y" * 20000})
        self.assertNotIn("H13", self.ids(same_dir))

    def test_h13_codex_limit_counts_bytes_and_says_so(self):
        res = self.tree({"AGENTS.md": "\u00e9" * 20000})
        msgs = [f["message"] for f in res["findings"] if f["rule"] == "H13"]
        self.assertTrue(msgs and all("bytes" in m for m in msgs), msgs)
        res = self.tree({"sub/CLAUDE.md": "y" * 41000})
        self.assertTrue(all("chars" in f["message"] for f in res["findings"] if f["rule"] == "H13"))

    def test_h13_claude_cap_applies_to_output_styles(self):
        res = self.tree({".claude/output-styles/long.md": "z" * 41000})
        self.assertIn("H13", self.ids(res, "long.md"))

    def test_h25_only_failclosed_true_counts(self):
        def hook(extra):
            return json.dumps({"hooks": {"PreToolUse": [{"matcher": "Bash", "hooks": [dict({"type": "command", "command": "x"}, **extra)]}]}})
        self.assertIn("H25", self.ids(self.tree({".grok/hooks/g.json": hook({"failClosed": False})}), "g.json"))
        self.assertNotIn("H25", self.ids(self.tree({".grok/hooks/g.json": hook({"failClosed": True})}), "g.json"))
        mixed = {"hooks": {"PreToolUse": [{"hooks": [{"type": "command", "command": "a", "failClosed": True}, {"type": "command", "command": "b"}]}]}}
        self.assertIn("H25", self.ids(self.tree({".grok/hooks/g.json": json.dumps(mixed)}), "g.json"))

    def test_h17_approval_never_is_info_but_real_bypass_stays_high(self):
        res = self.tree({".codex/config.toml": 'approval_policy = "never"\n'})
        h17 = [f for f in res["findings"] if f["rule"] == "H17"]
        self.assertEqual([f["severity"] for f in h17], ["info"])
        res = self.tree({".codex/config.toml": 'approval_policy = "never"\nsandbox_mode = "danger-full-access"\n'})
        self.assertEqual(sorted(f["severity"] for f in res["findings"] if f["rule"] == "H17"), ["high", "info"])
        res = self.tree({".claude/settings.json": '{"permissions": {"defaultMode": "bypassPermissions"}}'})
        self.assertEqual([f["severity"] for f in res["findings"] if f["rule"] == "H17"], ["high"])

    def test_h23_regex_is_narrow(self):
        for ok in ("Make the smallest change that solves the task.", "Never add tests unless asked.", "Do not add docs unless the task requires them."):
            self.assertNotIn("H23", self.ids(self.tree({"AGENTS.md": ok + "\n"})), ok)
        for bad in ("Run the linter unless the task says otherwise.", "Deploy unless asked to wait."):
            self.assertIn("H23", self.ids(self.tree({"AGENTS.md": bad + "\n"})), bad)

    def test_stale_pins_do_not_flag_bare_gpt5(self):
        R = scanner.load_rules()
        rx = re.compile(R["stale_model_pins"])
        self.assertIsNone(rx.search("model = gpt-5"))
        self.assertIsNotNone(rx.search("model = gpt-5.6-sol"))

    def test_catalog_h22_to_h28_shape(self):
        R = scanner.load_rules()
        by = {r["id"]: r for r in R["rules"]}
        self.assertEqual([f"H{i}" for i in range(22, 29)], [i for i in by if int(i[1:]) >= 22])
        for rid in ("H22", "H23", "H24", "H25", "H26", "H27", "H28"):
            r = by[rid]
            for k in ("name", "class", "severity", "confidence", "scope", "what", "why", "fix", "source"):
                self.assertIn(k, r, (rid, k))
            self.assertIn(r["severity"], ("info", "low", "medium", "high"))
            self.assertTrue(r["source"] and all(u.startswith("https://") for u in r["source"]), rid)
            for key in ("regex",):
                if key in r:
                    re.compile(r[key])
            for rx in (r.get("patterns") or {}).values():
                re.compile(rx)
        self.assertEqual(by["H23"]["severity"], "info")

    def test_loop_rules_l10_to_l13_negative(self):
        res = self.tree({"app.py": "import anthropic\nNAME = 'thinker'\nlog = 'read the docs before you ship'\n"
                                  "system_prompt = 'You are a helper.'\nstart_time = datetime.now()\nreset_password()\n"})
        got = {f["rule"] for f in res["findings"] if f["file"].endswith("app.py")}
        self.assertFalse({"L10", "L11", "L12", "L13"} & got, got)

    def test_scanned_tree_unchanged(self):
        d = scratch()
        open(os.path.join(d, "AGENTS.md"), "w").write("Always delegate.\n")
        open(os.path.join(d, ".mcp.json"), "w").write('{"mcpServers": {"a": {}}}')
        before = tree_hash(d)
        scanner.scan([d], datetime.date(2026, 12, 6), grok_inspect=False)
        self.assertEqual(before, tree_hash(d))


class GrokInspect(unittest.TestCase):
    def test_skip_when_not_on_path(self):
        r = grokinspect.run_inspect(FX, which=lambda _: None)
        self.assertEqual(r["status"], "skipped")
        self.assertIn("not on PATH", r["reason"])

    def test_skip_is_reported_not_raised(self):
        res = scanner.scan([os.path.join(FX, "grokproj")], datetime.date(2026, 12, 4), grok_inspect=True, which=lambda _: None)
        self.assertEqual(res["grok"]["status"], "skipped")
        self.assertIn("Skipped", scanner.render_md(res))
        self.assertIn("not on PATH", res["grok"]["reason"])

    def test_live_inspect_is_opt_in(self):
        calls = []
        original = grokinspect.run_inspect

        def wrapped(*args, **kwargs):
            calls.append(args)
            return original(*args, **kwargs)

        grokinspect.run_inspect = wrapped
        try:
            res = scanner.scan([os.path.join(FX, "grokproj")], datetime.date(2026, 12, 4))
        finally:
            grokinspect.run_inspect = original
        self.assertEqual(calls, [])
        self.assertEqual(res["grok"]["status"], "skipped")

    def test_parse_fixture(self):
        r = grokinspect.parse_text(open(os.path.join(FX, "grok_inspect.json")).read(), os.path.join(FX, "grokproj"))
        self.assertEqual(r["status"], "ok")
        p = {os.path.basename(e["path"]): e for e in r["entries"]}
        self.assertEqual(p["AGENTS.md"]["tokens"], 12)
        self.assertEqual(p["SKILL.md"]["section"], "skills")

    def test_garbage_output(self):
        self.assertEqual(grokinspect.parse_text("not json")["status"], "error")
        self.assertEqual(grokinspect.parse_text("{bad")["status"], "error")

    def test_shim_on_path_and_reconcile(self):
        old = os.environ["PATH"]
        os.environ["PATH"] = os.path.join(FX, "bin") + os.pathsep + old
        try:
            res = scanner.scan([os.path.join(FX, "grokproj")], datetime.date(2026, 12, 4), grok_inspect=True)
        finally:
            os.environ["PATH"] = old
        self.assertEqual(res["grok"]["status"], "ok")
        h20 = [f for f in res["findings"] if f["rule"] == "H20"]
        # .grok/rules/style.md exists on disk but the fixture inspect output does not list it
        self.assertTrue(any(f["file"].endswith("style.md") for f in h20), h20)
        self.assertFalse(any(f["file"].endswith("AGENTS.md") for f in h20))
        md = scanner.render_md(res)
        self.assertIn("Grok-reported tokens", md)

    def test_file_option(self):
        res = scanner.scan([os.path.join(FX, "grokproj")], datetime.date(2026, 12, 4),
                           grok_inspect_file=os.path.join(FX, "grok_inspect.json"))
        self.assertEqual(res["grok"]["status"], "ok")

    def test_never_passes_trust(self):
        calls = []

        def runner(argv, **kwargs):
            calls.append(list(argv))
            class Completed:
                returncode = 0
                stdout = "{}"
                stderr = ""
            return Completed()

        grokinspect.run_inspect(FX, which=lambda name: "/usr/bin/grok" if name == "grok" else None, runner=runner)
        self.assertEqual(len(calls), 1)
        self.assertEqual(calls[0][1:], ["inspect", "--json"])
        self.assertNotIn("--trust", calls[0])


class EvalRun(unittest.TestCase):
    tasks = os.path.join(FX, "eval_tasks.json")
    A, B = os.path.join(FX, "evalvars", "A"), os.path.join(FX, "evalvars", "B")

    def call(self, *args):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = evalrun.main(list(args))
        return rc, out.getvalue(), err.getvalue()

    def test_validate_ok_and_bad(self):
        self.assertEqual(self.call("validate", "--tasks", self.tasks)[0], 0)
        bad = scratch_file(".json")
        json.dump({"version": 1, "tasks": [{"id": "x", "prompt": "p", "check": {"type": "nope"}}]}, open(bad, "w"))
        rc, _, err = self.call("validate", "--tasks", bad)
        self.assertEqual(rc, 2)
        self.assertIn("unknown check type", err)

    def test_plan_prints_estimate_and_runs_nothing(self):
        out_dir = scratch()
        rc, out, _ = self.call("plan", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "claude")
        self.assertEqual(rc, 0)
        self.assertIn("2 x 2 x 3 = 12 harness invocations", out)
        self.assertIn("UNVERIFIED assumption", out)
        self.assertIn("UNKNOWN", out)
        self.assertNotIn("PASS", out)

    def test_price_gives_dollars(self):
        rc, out, _ = self.call("plan", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "claude", "--price-per-mtok", "10")
        self.assertIn("$4.8", out)  # 12 * 40000 = 480000 tokens * $10/M

    def test_run_needs_yes(self):
        calls = []
        original = evalrun.invoke
        evalrun.invoke = lambda *args, **kwargs: calls.append(args)
        try:
            rc, _, err = self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--out", scratch())
        finally:
            evalrun.invoke = original
        self.assertEqual(rc, 3)
        self.assertIn("--yes", err)
        self.assertEqual(calls, [])

    def test_run_rejects_abbreviated_yes(self):
        with self.assertRaises(SystemExit) as exc:
            self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--y")
        self.assertEqual(exc.exception.code, 2)

    def test_unverified_adapters_off_by_default(self):
        for n in ("codex", "kiro", "opencode"):
            rc, _, err = self.call("plan", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", n)
            self.assertEqual(rc, 2)
            self.assertIn("UNVERIFIED", err)
            rc, out, _ = self.call("plan", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", n, "--enable-unverified", n)
            self.assertEqual(rc, 0)
        self.assertTrue(all(not evalrun.ADAPTERS[n]["enabled"] for n in ("codex", "kiro", "opencode")))
        self.assertTrue(all(evalrun.ADAPTERS[n]["status"] == "UNVERIFIED" for n in ("codex", "kiro", "opencode")))

    def test_mock_run_end_to_end(self):
        out = scratch()
        before = (tree_hash(self.A), tree_hash(self.B))
        rc, text, _ = self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--yes", "--out", out)
        self.assertEqual(rc, 0, text)
        res = json.load(open(os.path.join(out, "eval-result.json")))
        s = res["summary"]
        self.assertEqual(len(res["rows"]), 12)
        self.assertEqual(s["A"]["passed"], 6)   # A passes both tasks, 3 runs each
        self.assertEqual(s["B"]["passed"], 0)   # B answers 41
        self.assertEqual(before, (tree_hash(self.A), tree_hash(self.B)), "variant dirs were modified")

    def test_interleaved_order(self):
        out = scratch()
        self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--yes", "--out", out)
        rows = json.load(open(os.path.join(out, "eval-result.json")))["rows"]
        self.assertEqual([r["variant"] for r in rows[:4]], ["A", "B", "A", "B"])
        self.assertEqual([r["variant"] for r in rows[4:6]], ["B", "A"])

    def test_max_invocations_refuses(self):
        rc, _, err = self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--yes", "--max-invocations", "5", "--out", scratch())
        self.assertEqual(rc, 3)

    def test_command_check_blocked_without_flag(self):
        t = scratch_file(".json")
        json.dump({"version": 1, "tasks": [{"id": "c", "prompt": "p", "check": {"type": "command", "argv": ["true"]}}]}, open(t, "w"))
        calls = []
        original = evalrun.invoke
        evalrun.invoke = lambda *args, **kwargs: calls.append(args)
        try:
            plan = self.call("plan", "--tasks", t, "--a", self.A, "--b", self.B, "--adapter", "mock")
            run = self.call("run", "--tasks", t, "--a", self.A, "--b", self.B, "--adapter", "mock", "--yes", "--runs", "1", "--out", scratch())
        finally:
            evalrun.invoke = original
        self.assertEqual(plan[0], 2)
        self.assertIn("--allow-check-commands", plan[2])
        self.assertEqual(run[0], 2)
        self.assertEqual(calls, [])

    def test_claude_adapter_parse_with_shim(self):
        old = os.environ["PATH"]
        os.environ["PATH"] = os.path.join(FX, "bin") + os.pathsep + old
        try:
            r = evalrun.invoke("claude", {"prompt": "x", "timeout_s": 10}, "m", FX, False, 10)
        finally:
            os.environ["PATH"] = old
        self.assertEqual((r["text"], r["cost_usd"], r["turns"], r["error"]), ("the answer is 42", 0.0123, 3, False))

    def test_adapter_commands(self):
        c = evalrun.cmd_claude("p", "m", "/w", 5, False)
        self.assertEqual(c[:4], ["claude", "-p", "p", "--output-format"])
        self.assertIn("Read,Grep,Glob", c)
        self.assertNotIn("Edit", " ".join(c))
        g = evalrun.cmd_grok("p", "m", "/w", 5, False)
        self.assertIn("--tools", g)
        self.assertNotIn("run_terminal_cmd", " ".join(g))
        self.assertNotIn("--trust", g)
        self.assertIn("--sandbox", evalrun.cmd_codex("p", None, "/w", 5, False))

    def test_parsers(self):
        self.assertEqual(evalrun.parse_grok('{"text":"hi","num_turns":2,"usage":{"total_tokens":9},"total_cost_usd":0.5}', "", 0)["tokens"], 9)
        self.assertIsNone(evalrun.parse_grok('{"text":"hi"}', "", 0)["cost_usd"])
        self.assertTrue(evalrun.parse_claude("garbage", "", 0)["error"])

    def test_missing_cli_is_an_error_row_not_a_crash(self):
        old = os.environ["PATH"]
        os.environ["PATH"] = "/nonexistent"
        try:
            r = evalrun.invoke("grok", {"prompt": "x"}, None, FX, False, 5)
        finally:
            os.environ["PATH"] = old
        self.assertTrue(r["error"])
        self.assertIn("not on PATH", r["detail"])

    def test_unknown_cost_stays_unknown(self):
        rows = [{"variant": "A", "task": "t", "pass": True, "error": False, "seconds": 1, "cost_usd": None, "turns": None, "tokens": None}]
        self.assertEqual(evalrun.summarize(rows)["A"]["cost_usd_total"], "UNKNOWN")


class Regression(unittest.TestCase):
    def test_self_test_passes(self):
        p = subprocess.run([sys.executable, os.path.join(ROOT, "scanner.py"), "--self-test"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 0, p.stderr)
        self.assertIn("self-test OK", p.stdout)

    def test_charter_keep_lines_survive_every_proposed_variant(self):
        d = scratch()
        open(os.path.join(d, "AGENTS.md"), "w").write("# T\nIMPORTANT: you MUST ALWAYS be thorough.\nBe thorough.\nNever send email to customers without the owner's approval.\nMax 10 tool calls per task.\n")
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False)
        scanner.propose_variants(res, os.path.join(d, "_o"))
        for fn in os.listdir(os.path.join(d, "_o")):
            body = open(os.path.join(d, "_o", fn)).read()
            added = [l[1:] for l in body.splitlines() if l.startswith("+") and not l.startswith("+++")]
            removed = [l[1:] for l in body.splitlines() if l.startswith("-") and not l.startswith("---")]
            self.assertFalse([l for l in removed if "Never send email" in l and not any("Never send email" in a for a in added)])

    def test_code_scan_skips_credential_names_before_read(self):
        d = scratch()
        secret = 'SERVICE_PASSWORD="my-dummy-private-value"'
        open(os.path.join(d, "credentials.py"), "w").write(f"import openai\nMAX_TURNS = 5 # {secret}\n")
        open(os.path.join(d, "secrets.py"), "w").write("import anthropic\nMAX_TURNS = 3\n")
        open(os.path.join(d, "tokens.ts"), "w").write("import OpenAI from 'openai'\nconst MAX_TURNS = 4\n")
        open(os.path.join(d, "agent.py"), "w").write("import openai\nMAX_TURNS = 5\n")
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False)
        names = {os.path.basename(f["file"]) for f in res["findings"]}
        self.assertNotIn("credentials.py", names)
        self.assertNotIn("secrets.py", names)
        self.assertNotIn("tokens.ts", names)
        self.assertNotIn("my-dummy-private-value", json.dumps(res["findings"]))
        self.assertIn("agent.py", names)
        nested = os.path.join(d, "secrets")
        os.makedirs(nested)
        open(os.path.join(nested, "agent.py"), "w").write("import openai\nMAX_TURNS = 9\n")
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False)
        self.assertFalse(any("secrets" in f["file"] for f in res["findings"]))

    def test_copy_variant_skips_symlinks_outside_the_tree(self):
        src = scratch()
        outside = scratch()
        open(os.path.join(src, "inside.txt"), "w").write("inside")
        open(os.path.join(outside, "secret.txt"), "w").write("outside-secret")
        os.symlink(os.path.join(outside, "secret.txt"), os.path.join(src, "leak"))
        os.symlink("inside.txt", os.path.join(src, "local-link"))
        dst = os.path.join(scratch(), "copy")
        evalrun.copy_variant(src, None, dst)
        self.assertFalse(os.path.exists(os.path.join(dst, "leak")))
        self.assertTrue(os.path.islink(os.path.join(dst, "local-link")))
        self.assertEqual(open(os.path.join(dst, "inside.txt")).read(), "inside")

    def test_overlay_does_not_write_through_an_absolute_symlink(self):
        fixture, variant = scratch(), scratch()
        open(os.path.join(fixture, "real.txt"), "w").write("original")
        os.symlink(os.path.abspath(os.path.join(fixture, "real.txt")), os.path.join(fixture, "link.txt"))
        open(os.path.join(variant, "link.txt"), "w").write("overlay")
        dst = os.path.join(scratch(), "copy")
        evalrun.copy_variant(variant, fixture, dst)
        self.assertEqual(open(os.path.join(fixture, "real.txt")).read(), "original")
        self.assertFalse(os.path.islink(os.path.join(dst, "link.txt")))
        self.assertEqual(open(os.path.join(dst, "link.txt")).read(), "overlay")

    def test_absolute_internal_symlink_is_rebased_into_the_scratch_copy(self):
        fixture, variant = scratch(), scratch()
        open(os.path.join(fixture, "real.txt"), "w").write("original")
        os.symlink(os.path.abspath(os.path.join(fixture, "real.txt")), os.path.join(fixture, "link.txt"))
        open(os.path.join(variant, "other.txt"), "w").write("x")
        dst = os.path.join(scratch(), "copy")
        evalrun.copy_variant(variant, fixture, dst)
        link = os.path.join(dst, "link.txt")
        self.assertTrue(os.path.islink(link))
        self.assertTrue(os.path.realpath(link).startswith(os.path.realpath(dst) + os.sep))
        self.assertEqual(open(link).read(), "original")
        self.assertEqual(open(os.path.join(fixture, "real.txt")).read(), "original")

    def test_instruction_symlink_does_not_read_a_credential_target(self):
        d = scratch()
        open(os.path.join(d, ".env"), "w").write("Never send mail. DUMMY_PASSWORD=do-not-leak-env\n")
        os.symlink(".env", os.path.join(d, "AGENTS.md"))
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False)
        self.assertNotIn("do-not-leak-env", json.dumps(res["findings"]))

    def test_charter_dir_skips_credential_names(self):
        d = scratch()
        open(os.path.join(d, "secrets.md"), "w").write("Never send mail. DUMMY_PASSWORD=do-not-leak-charter\n")
        open(os.path.join(d, "ok.md"), "w").write("Never send mail without approval.\n")
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False, extra_md_dirs=[d], code=False)
        blob = json.dumps(res["findings"])
        self.assertNotIn("do-not-leak-charter", blob)
        self.assertTrue(any(f["file"].endswith("ok.md") for f in res["findings"]))

    def test_loop_symlink_does_not_read_a_credential_target(self):
        d = scratch()
        open(os.path.join(d, "credentials.py"), "w").write("import openai\nMAX_TURNS = 5 # DUMMY_PASSWORD=do-not-leak-loop\n")
        os.symlink("credentials.py", os.path.join(d, "agent.py"))
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False)
        self.assertNotIn("do-not-leak-loop", json.dumps(res["findings"]))

    def test_propose_drops_only_whole_line_filler(self):
        d = scratch()
        open(os.path.join(d, "AGENTS.md"), "w").write("Be thorough.\nBe thorough: do not deploy to production.\n")
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False)
        made = scanner.propose_variants(res, os.path.join(d, "_o"))
        self.assertTrue(made)
        body = open(made[0][1]).read()
        removed = [l[1:] for l in body.splitlines() if l.startswith("-") and not l.startswith("---")]
        self.assertIn("Be thorough.", removed)
        self.assertFalse(any("do not deploy to production" in l for l in removed))
        self.assertTrue(any(l.startswith(" ") and "do not deploy to production" in l for l in body.splitlines()))

    def test_propose_json_fields_diff_the_original_document(self):
        d = scratch()
        profile_dir = os.path.join(d, "agents", "bot")
        routine_dir = os.path.join(d, "automations", "daily")
        os.makedirs(profile_dir)
        os.makedirs(routine_dir)
        profile = '{\n  "name": "bot",\n  "description": "Be thorough.\\nBe thorough: do not deploy to production.",\n  "harness": "grok"\n}\n'
        routine = '{\n  "name": "daily",\n  "prompt": "Be thorough.\\nBe thorough: do not deploy to production.",\n  "enabled": true\n}\n'
        open(os.path.join(profile_dir, "profile.json"), "w").write(profile)
        open(os.path.join(routine_dir, "automation.json"), "w").write(routine)
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False, code=False)
        made = scanner.propose_variants(res, os.path.join(d, "_o"))
        by_name = {os.path.basename(src): (src, open(diff).read()) for src, diff, _, _ in made}
        self.assertEqual(set(by_name), {"profile.json", "automation.json"})
        for original, key, other in (
            (profile, "description", "harness"),
            (routine, "prompt", "enabled"),
        ):
            diff = by_name["profile.json" if key == "description" else "automation.json"][1]
            removed = [l[1:] for l in diff.splitlines() if l.startswith("-") and not l.startswith("---")]
            added = [l[1:] for l in diff.splitlines() if l.startswith("+") and not l.startswith("+++")]
            rebuilt = original
            for old, new in zip(removed, added):
                self.assertIn(old, rebuilt)
                rebuilt = rebuilt.replace(old, new, 1)
            doc = json.loads(rebuilt)
            self.assertIn("do not deploy to production", doc[key])
            self.assertNotIn("Be thorough.\nBe thorough", doc[key])
            self.assertEqual(doc["name"], "bot" if key == "description" else "daily")
            self.assertIn(other, doc)


if __name__ == "__main__":
    unittest.main()
