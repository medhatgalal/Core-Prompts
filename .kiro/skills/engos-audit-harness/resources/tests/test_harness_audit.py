"""# harness-audit: ignore
Run: python3 -m unittest discover -s tests -v   (stdlib only, offline, spends nothing)."""
import datetime, hashlib, io, json, os, subprocess, sys, tempfile, unittest, contextlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FX = os.path.join(HERE, "fixtures")
sys.path.insert(0, ROOT)
import scanner, loopcode, grokinspect, evalrun  # noqa: E402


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
        d = tempfile.mkdtemp()
        open(os.path.join(d, "x.py"), "w").write("MAX_TURNS = 3\nfor i in range(5): pass\n")
        self.assertEqual(scan_loop(d)["findings"], [])

    def test_source_files_not_modified(self):
        before = tree_hash(os.path.join(FX, "loopapp"))
        scan_loop(os.path.join(FX, "loopapp"), target_model="x")
        self.assertEqual(before, tree_hash(os.path.join(FX, "loopapp")))

    def test_ignore_marker(self):
        d = tempfile.mkdtemp()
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
        d = tempfile.mkdtemp()
        open(os.path.join(d, "bad.py"), "w").write("import anthropic\nMAX_TURNS = 5\ndef (:\n")
        scan_loop(d)

    def test_secret_redaction(self):
        s = loopcode.snippet("key = 'sk-abcdefghijklmnopqrstuvwxyz123456'")
        self.assertNotIn("abcdefghijkl", s)

    def test_catalog_complete(self):
        R = scanner.load_rules()
        self.assertEqual(R["catalog_version"], "0.2.0")
        self.assertEqual([r["id"] for r in R["loop_rules"]], [f"L0{i}" for i in range(1, 10)])
        for r in R["loop_rules"] + R["rules"]:
            for k in ("id", "name", "class", "severity", "why", "fix"):
                self.assertIn(k, r)
            self.assertIn(r["class"], "ABCD")


class GrokInspect(unittest.TestCase):
    def test_skip_when_not_on_path(self):
        r = grokinspect.run_inspect(FX, which=lambda _: None)
        self.assertEqual(r["status"], "skipped")
        self.assertIn("not on PATH", r["reason"])

    def test_skip_is_reported_not_raised(self):
        res = scanner.scan([os.path.join(FX, "grokproj")], datetime.date(2026, 12, 4), which=lambda _: None)
        self.assertEqual(res["grok"]["status"], "skipped")
        self.assertIn("Skipped", scanner.render_md(res))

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
            res = scanner.scan([os.path.join(FX, "grokproj")], datetime.date(2026, 12, 4))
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
        self.assertNotIn("--trust", open(os.path.join(ROOT, "grokinspect.py")).read().split("subprocess.run(")[1].split(")")[0])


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
        bad = tempfile.mktemp(suffix=".json")
        json.dump({"version": 1, "tasks": [{"id": "x", "prompt": "p", "check": {"type": "nope"}}]}, open(bad, "w"))
        rc, _, err = self.call("validate", "--tasks", bad)
        self.assertEqual(rc, 2)
        self.assertIn("unknown check type", err)

    def test_plan_prints_estimate_and_runs_nothing(self):
        out_dir = tempfile.mkdtemp()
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
        rc, _, err = self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--out", tempfile.mkdtemp())
        self.assertEqual(rc, 3)
        self.assertIn("--yes", err)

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
        out = tempfile.mkdtemp()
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
        out = tempfile.mkdtemp()
        self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--yes", "--out", out)
        rows = json.load(open(os.path.join(out, "eval-result.json")))["rows"]
        self.assertEqual([r["variant"] for r in rows[:4]], ["A", "B", "A", "B"])
        self.assertEqual([r["variant"] for r in rows[4:6]], ["B", "A"])

    def test_max_invocations_refuses(self):
        rc, _, err = self.call("run", "--tasks", self.tasks, "--a", self.A, "--b", self.B, "--adapter", "mock", "--yes", "--max-invocations", "5", "--out", tempfile.mkdtemp())
        self.assertEqual(rc, 3)

    def test_command_check_blocked_without_flag(self):
        t = tempfile.mktemp(suffix=".json")
        json.dump({"version": 1, "tasks": [{"id": "c", "prompt": "p", "check": {"type": "command", "argv": ["true"]}}]}, open(t, "w"))
        with self.assertRaises(SystemExit):
            self.call("run", "--tasks", t, "--a", self.A, "--b", self.B, "--adapter", "mock", "--yes", "--runs", "1", "--out", tempfile.mkdtemp())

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
        d = tempfile.mkdtemp()
        open(os.path.join(d, "AGENTS.md"), "w").write("# T\nIMPORTANT: you MUST ALWAYS be thorough.\nBe thorough.\nNever send email to customers without the owner's approval.\nMax 10 tool calls per task.\n")
        res = scanner.scan([d], datetime.date(2026, 12, 4), grok_inspect=False)
        scanner.propose_variants(res, os.path.join(d, "_o"))
        for fn in os.listdir(os.path.join(d, "_o")):
            body = open(os.path.join(d, "_o", fn)).read()
            added = [l[1:] for l in body.splitlines() if l.startswith("+") and not l.startswith("+++")]
            removed = [l[1:] for l in body.splitlines() if l.startswith("-") and not l.startswith("---")]
            self.assertFalse([l for l in removed if "Never send email" in l and not any("Never send email" in a for a in added)])

    def test_code_scan_skips_credential_names_before_read(self):
        d = tempfile.mkdtemp()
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

    def test_propose_drops_only_whole_line_filler(self):
        d = tempfile.mkdtemp()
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
        d = tempfile.mkdtemp()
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
