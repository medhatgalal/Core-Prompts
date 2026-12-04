## Unreleased

- Added `engos-audit-harness`, a report-only cross-harness auditor for Claude Code, Codex, Grok Build, Kiro, OpenCode, and Grok Bot. It scans instruction and loop-code scaffolding, can read optional `grok inspect --json`, and keeps A/B evals off until the user opts in. Bundled scripts are dependency-free Python 3 under `sources/capability-resources/engos-audit-harness/`. Structural admission is `behavioral_pending`; this entry does not claim a measured improvement. The loop-code scan applies the credential-filename exclusions before opening a file, including directories named like secrets or credentials. Mechanical diffs drop a filler line only when the filler phrase is the whole line, and profile or routine proposals are diffs of the original JSON with the description or prompt field changed. Live `grok inspect --json` is opt-in via `--grok-inspect`. A task file that uses a command check is refused in `plan` and at the start of `run`, before any adapter call, unless `--allow-check-commands` is set. Variant copies rebase in-scope absolute symlinks into the scratch tree and never write through a destination symlink. Discovery checks a symlink's resolved path, and charter directories use the same credential-name exclusions. The bundled keep-list and design note do not carry account numbers, private paths, or personal identifiers.
- Maintainers can update the shared writer and reviewer instructions for twelve skills in one fragment. Build, validation, and UAC check the expanded copies.
- Added `engos-design-freshness-sweep` and required it in ticket-backed specification,
  planning, and technical shaping. Read all comments and review notes for the root,
  directly linked work and material dependencies, plus fourteen days of area-owner
  merges in involved repositories. Report changes, simpler options, exclusions and
  evidence gaps. A technical blocker needs the responsible owner's current quote.

## v1.23.2 - 2026-11-18

Tag authorized by Scott Parrish on 2026-11-18. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: fixes found on the first live send of the v1.23.1 summary email. Area health showed Better and Worse the wrong way round (red to at risk read as Worse); it now reads Better when the status rose and Worse when it fell. Each area whose status moved since the last send now carries a short Why line taken from the initiatives that moved, cut at a clause boundary. Initiatives whose newest Progress starts "Progress: Done" or "Progress: Stopped" are no longer counted as not confirmed. `du.py day send` no longer crashes when it builds the draft.
- Tested: `send_test.py` (3 new checks: Worse when status fell, Better when status rose, short reason cuts at the first clause; red before the fix, green after). Not tested: a second live send with the new Why lines.

## v1.23.1 - 2026-11-18

Tag authorized by Scott Parrish on 2026-11-18. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: the summary email for email readers is now an exec-ready HTML page in the Weekly Quality Report format: four numbers, an overall colour (RED, AMBER or GREEN) with two bold lines, Changed since last send, decision cards (WHY, DOING, NEEDED), area health with a status pill, a better or worse mark and a bar of each area's initiatives, Coming up, No dated plan, and an honest footer. Chip colour follows the new status, never direction. The subject leads with the colour and the number of asks. Chat readers still get plain text.
- `send.py` builds the page from the overview and the initiative tabs, and writes an author-only checklist next to it; it never sends. `send.py snapshot` prints the `last_sent` record (new key in `config.json`, saved only after a successful send). New offline test `send_test.py` (14 checks).
- Tested: send_test (14 of 14), rules_test and cli_test (all pass), the page rendered from the live doc and sent as a draft to the author only and checked in Gmail. Not tested: decision cards on a live doc with a decisions table, and sending the HTML through `gws` to readers. `validate --strict` fails on the schema cache as on main.

## v1.23.0 - 2026-11-17

Tag authorized by Scott Parrish on 2026-11-16. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- New skill `engos-operations-delivery-dashboard`: runs and maintains an engineering delivery dashboard in Google Sheets (Jira intent, code delivery from GitLab and GitHub, and how well they agree) at organization, Group, Team and Individual level. One command surface (`status`, `doctor`, `refresh`, `roster`, `team`, `threshold`, `viewer`, `metric`, `alert`, `chart`, `ask`, `insights rebuild`). Ships the command skill and the kit scripts under `resources/scripts/` (roster and identity handling, Jira, GitLab and GitHub pulls through a GET-only wrapper, the Sheet build, fictional fixtures) and a placeholder `config.example.json`. No code in it makes a model call except `ask` and `insights rebuild`. It never ranks people.
- Not shipped: the build's gate checks, the optional canvas helpers, and every data file (roster, ledger, extracts, hashes, views, real config). The kit expects you to supply your own config; the sample holds placeholders only.
- Tested: build, `validate --strict --skip-schema`, and a scrub scan of the whole package for names, work emails, Sheet, Jira and view ids, hosts and Group or Team names (zero hits). Fixture runs with no network: the four fictional fixtures derive cleanly, and `build.py --dry-run` passes on the clean and seeded fixtures once `data/config.json` is copied from `config.example.json`. Not tested: behavioural evals (UAC status stays `behavioral_pending`), a build against a live Sheet from this package, and a fresh install into a project other than the one the kit was built in. The full `validate --strict` schema-cache check could not be used as a gate (it fails the same way on the unchanged base).

## v1.22.4 - 2026-11-12

Tag authorized by Scott Parrish on 2026-11-12. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-delivery-excellence-prep`: the feature card stale check no longer flags an In Progress feature card whose linked Jira item is In Progress and was updated in the last 14 days. A leader reviewing the first run pointed out that those feature cards were flagged only because the feature card itself had not been edited. Feature cards whose linked Jira item has also gone quiet are still flagged.
- Tested: the feature card step against live Appian Home and Jira data (stale flags fell from 19 to 15 on the 2026-11-12 data, with no new flags), validate --strict (the same 7 schema-cache errors as main, none new), eval compile --check, and the release-sensitive tests.

## v1.22.3 - 2026-11-12

Tag authorized by Scott Parrish on 2026-11-12. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-delivery-excellence-prep`: new skill. Weekly prep for a Delivery Checkpoint meeting: builds the dated tab in the Delivery Excellence doc (and creates the doc on first run), runs a read-only audit of goals, Jira epics, doc comments and feature cards, and writes draft comments for the leader to review. It posts nothing. Everything personal or org-specific lives in one local settings file, backed up to the person's own Drive; the repo ships only a placeholder example. Standing epics are recognized from the Jira Work Category field, flagged epics are re-checked before drafts are written, and feature cards are checked by a script, not by hand.
- Refreshed the standalone intent-router catalog from canonical descriptors and added a drift check. It now includes Crew, Change Impact, Daily Update, the three GTD skills and Delivery Excellence Prep.
- Clarified Crew’s attended and unattended preflight, elapsed qualification time, and how a read-only monitor returns evidence for the designer to record.
- Tested: validate --strict (the same 7 schema-cache errors as main, none new), eval compile --check, and the CI test sequence; 11 installation cache tests fail in a local sandbox and also fail on untouched main. A full unattended scheduled run has not yet been observed.

## v1.22.2 - 2026-11-11

Tag authorized by Scott Parrish on 2026-11-11. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-gtd-planning`: adds a signal test to Capture (an item is captured only when the user must decide, deliver or reply and it has a date, a project home, or a named person waiting) and a `report_only` profile field. Candidates in a report-only class are listed under "seen, not captured" with title and class, never added to the Inbox. The first-run interview gains two menu questions: which sources to read (only those picked are enabled) and which classes are report only (none pre-selected). The Report rubric row checks both.
- `engos-operations-gtd-sources`: the Gmail adapter's task rule points at `report_only`. The Gmail query now reads 4 days back with a 300-message cap and says the window may be cut off when the cap is hit; the old 50-message cap stopped at Tuesday on a Monday run.
- Tested: validate --strict, eval compile --check, uac judge (structural_ready), 1,300+ repo tests across the CI sequence, and a read-only `capture --dry-run` on a live account (6 would-add, 16 report-only candidates kept out). Not tested: a scheduled `capture` run on an installed v1.22.2. Known: 11 `tests/test_installation.py` cache-retirement tests fail locally on Python 3.15, and fail identically on unmodified main 3a173691.

## v1.22.1 - 2026-11-11

Tag authorized by Scott Parrish on 2026-11-11. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: adds a Feedback tab (nested under the Update guide tab) for feedback on the daily update itself, and a new `feedback` command (`add`, `list`, `lint`). On `update`, the review shows feedback lines (the person's own, plus up to three from an independent reviewer sub-agent that must cite a run note for each); they post with the person's name and date, newest first, only after "publish". A feedback failure never blocks a publish. `doc create` now builds the Feedback tab. `verify.py` checks for the tab. Docs without a Feedback tab skip the write with one line.
- Tested: rules_test, cli_test, feedback_test, run_full.sh (1315 of 1315 checks), validate --strict, eval compile --check. Not tested: the reviewer sub-agent over a real publish, or a leader other than the doc owner running `feedback add`.

## v1.22.0 - 2026-11-11

Tag authorized by Scott Parrish on 2026-11-11. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- New skill `comms-digest`: a scheduled Google Chat and Gmail digest that lists only what needs one person, proposes numbered email clean-up, and runs a weekly reversible sidebar tidy (snapshot first, moves only). It never sends, posts, replies, marks read, or permanently deletes; writes happen only on numbers the person types, plus the live Monday tidy. Personal values (VIPs, direct reports, sidebar sections, Chat user id, state folder, live or dry-run mode) live in `~/.engos/comms-digest/profile.json`, with `profile.example.json` bundled. Includes `restore_sidebar.py`, which puts chats back where a snapshot says they were (dry run by default). `engos-triage-my-inbox-chat-pulse` is unchanged and still ships.
- New skill `jira-intake-review`: a read-only daily review of the new tickets in one Jira filter, with category, link state, owner and next action per ticket. Includes rules for unverifiable feature cards (counted as needing action) and team Inbox epics (waiting for triage). Team values (filter ids, owners, excluded projects) live in `~/.engos/jira-intake-review/profile.json`, with `profile.example.json` bundled.
- Tested: full suite under Python 3.14, `validate --strict --skip-schema`, build, intent guide check. The live restore script was exercised once on a real sidebar (move one chat, restore it, zero differences). Not tested: the schema cache check (the local cache is 176 days old); unattended scheduled runs of either skill from this release.

## v1.21.2 - 2026-11-09

Tag authorized by Scott Parrish on 2026-11-09. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: `onboard` is accepted as another name for `doc join` (the command was renamed in v1.20.0, but the leader invite and the getting-started doc still said `onboard`). The invite text now says `doc join` and tells leaders to type it in the chat box. The script's "no doc" message names `doc join`.
- Tested: rules_test, cli_test, validate --strict, eval compile --check. Not tested: a leader running `onboard` in a fresh session.

## v1.21.1 - 2026-11-09

Tag authorized by Scott Parrish on 2026-11-09. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: a stopped initiative now shows "⚪ Stopped" (tab, area row, `initiative list`, overview key, Update guide) instead of "⚪ Paused". Update lines link a shareable source when there is one and carry no label otherwise: no more "(email)", "(chat)", "(meeting notes)" or "(from <updater>)". The one label left is "(per <name>)" for a fact someone other than the updater gave. An unlinked line needs `sources` in SECTION.json (saved to the ledger, never the doc), or `section lint` and `section write` refuse it. Lifecycle verbs, change notes and the sweep's red line no longer add "(from <me>)". Older labelled sections stay valid (MR !181).
- Tested: rules_test and cli_test, validate --strict, eval compile --check, MR !181 CI. Not tested: a live `initiative stop` on a real doc, and `migrate.py` on a doc with a stopped tab.

## v1.21.0 - 2026-11-08

Tag authorized by Scott Parrish on 2026-11-08. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- New skills: `engos-operations-gtd-planning`, `engos-operations-gtd-things3` and `engos-operations-gtd-sources` (43 skills in all). The planning skill is a GTD method with six modes (capture, triage, daily-plan, daily-close, weekly-review, weekly-plan). Things 3 is an adapter: a bundled bridge that reads and writes Things on macOS, with a default-deny guard on moves and schedule edits, a per-run cap and source-key dedupe. Sources are read-only adapters for Gmail, Chat, Drive comments, Calendar and Gemini notes. The profile lives in `~/.engos/gtd-planning/` with a private Drive backup. `weekly-plan` opens with a landscape (immovable calendar items, hard deadlines, categories with counts), enabled sources are swept without asking, and modes that write end with a read-back of the task system.
- Tested: validate --strict, smoke-clis --strict, 36 of 37 bridge tests (1 todo), profile tool tests, six blank-session runs and live runs against real Things. Not tested: restoring the profile from Drive on a clean machine, an unattended scheduled capture, Gemini notes beyond a first pass, and the real-doc Monday close and day send of `engos-operations-daily-update`. CI has no `node`, so the bridge tests skip there.

## v1.20.5 - 2026-11-08

Tag authorized by Scott Parrish on 2026-11-08. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: fixes. `--dry-run` now writes nothing on any command (one guard in the write layer; `section write`, `day sweep --publish`, `day overview --publish`, `day decisions` and `doc create` used to write). `initiative add-backup` and `remove-backup` no longer create a dated update section, which hid tabs from the sweep and flagged every area headline as out of date. New `section remove <initiative> <date>` (and `--all <date>`) removes a section that holds only an automatic backup note; it refuses a tab's only section and any real update. `day sweep --tag` now works on its own after a publish and skips a comment already posted.

## v1.20.4 - 2026-11-08

Tag authorized by Scott Parrish on 2026-11-08. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: fix. `day sweep --publish --decide "<initiative>=red"` now opens Progress with the reason (the milestone, its date and that it was marked Red), only when the colour changes, and an overdue milestone stays in the overview's Next 2 weeks as "<date> (overdue)" instead of dropping out. A `done` decision is unchanged by design (`initiative done` is a separate step); the review now prints that command as the next step.

## v1.20.3 - 2026-11-08

Tag authorized by Scott Parrish on 2026-11-08. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: fix. `day sweep --publish` no longer writes when a passed milestone has no decision. It refuses, names each undecided initiative and the `--decide` forms to use, and the preview lists them as needing a decision. A `--decide` value other than `done` or `red` counts as undecided.

## v1.20.2 - 2026-11-08

Tag authorized by Scott Parrish on 2026-11-08. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: each initiative can have backup updaters. New `initiative add-backup` and `initiative remove-backup` (and `initiative add-backup --all <person>` to cover every open or paused initiative); backups show in `initiative list` and `show`. A saved source is now valid on a tab if you are its updater, a backup, or the doc owner, using one shared check in `source add` and `doctor`. `doctor` warns when an open initiative has no backup. Fix: `section write` refreshes that initiative's row in its area table again (lost in v1.20.0).

## v1.20.1 - 2026-11-07

Tag authorized by Scott Parrish on 2026-11-07. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: new read-only `doctor` command replaces `doc check`. One report with two sections: this machine (Google sign-in, config, saved sources, Drive backup) and the doc (the enforced rules, stale updates, empty areas, and the layout and readability checks as warnings). Each finding is fail, warn or ok and names the command that fixes it; it exits non-zero on any fail and never writes. `--local` and `--only-doc` limit it to one section.

## v1.20.0 - 2026-11-07

Tag authorized by Scott Parrish on 2026-11-07. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: breaking. Commands are now `<noun> <verb>` (`doc`, `area`, `initiative`, `person`, `reader`, `source`, `section`, `day`, `discover`) with the same verbs everywhere (`list`, `show`, `add`, `set-*`, `remove`). New: `list` and `show` for areas, initiatives, people, readers and sources; the initiative lifecycle (`pause`, `resume`, `done`, `stop`, `reopen`, `archive`) with a refused-move check; `initiative rename`, `move`, `set-owner`, `set-updater`; `area add`, `rename`, `set-owner`, `merge`, `remove`; `reader add`, `remove`, `set-channel`; `person set-email`; local `source add` and `remove`. Writes check the rules, print a PLAN, and write nothing under `--dry-run`; reads take `--json`. The old command names (`setup`, `onboard`, `add`, `owner`, `done`, `stop`, `updater`, `readers`, `sources`, `area`, `settings`, `dedupe`, `today`, `lint`, `headline`, `row`) are removed with no aliases: use `doc create`, `doc join`, `initiative add`, `initiative set-owner`, `initiative done`, `initiative stop`, `initiative set-updater`, `reader`, `source`, `area`, `person`, `discover check`, `section show`, `section lint` and `area set-headline`. `area remove` and `area merge` now list the moved area on the Archive tab.

## v1.19.12 - 2026-11-07

Tag authorized by Scott Parrish on 2026-11-07. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: a stopped initiative's milestone ("None, stopped Sat Nov 7") now splits into Next milestone "None" and Date "stopped Sat Nov 7" in the area table, the same way a done milestone does. Before, "stopped" landed in the Next milestone column. Issue 6. Tests: two new `rules_test.py` checks (both fail on v1.19.11).

## v1.19.11 - 2026-11-07

Tag authorized by Scott Parrish on 2026-11-07. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: the overview's Next 2 weeks shows each milestone exactly as its section words it (without its date) and never shortens it. v1.19.10 cut long milestones at their first "on", "for" or "in", which could leave a half sentence ("Composer's shared session store runs"). A milestone over 60 characters is now a pre-publish warning asking for a shorter wording that keeps the meaning. Tests: `rules_test.py` adds three checks (two fail on v1.19.10).

## v1.19.10 - 2026-11-07

Tag authorized by Scott Parrish on 2026-11-07. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: calmer, single-meaning status colours. 🟡 now means the updater does not expect the next milestone to land on its date, or it waits on another team; a missing date or an open question no longer turns a tab yellow. The Confidence line (and its dropdown chip) is gone: the colour carries that call. A new overview table, **Missing a plan**, lists every open initiative with no next milestone or no date (Initiative, Owner, What's missing, Since; over two weeks is marked), and the reader summary counts them. A pre-publish check (`du.py lint`, also run by `du.py section`) shows warnings in the review (no date, no milestone, a milestone date carried unchanged while Progress says something moved or names a later date) and blocks the write on rule breaks (raw URLs, missing source labels, people-sensitive words, vague dates, a Confidence line). Area headlines carry no colour (the area's colour comes from its initiatives). Area Initiatives tables get separate Next milestone and Date columns, so a missing date shows on its own. Fixes: covering for someone now adds the "Updated by" line; links can go on the Blocked on line; Next 2 weeks shows a short label for long milestones. `migrate.py` moves an existing doc to these rules (recolours every section, removes Confidence lines, rewrites the Update guide) after a review. Tests: `tests/rules_test.py` (27 offline checks, failing on v1.19.9) and the end-to-end suite. Tracked in issue 2. Behavioral status remains pending.

## v1.19.9 - 2026-11-06

Tag authorized by Scott Parrish on 2026-11-06. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update`: back up each person's kit files to their own Google Drive. A new `du.py sync` keeps the local files (`~/.daily-update`) primary and copies `config.json`, `protected.json` and the ledger to a private `My Drive/.engos/automation-daily-updates/` folder, with `.engos/README.md` asking people not to delete, move or share it. Every `du.py` command runs it first on its own (at most once every 10 minutes, output on stderr), and the skill also runs it after each save, so a new or rebuilt laptop gets its sources and ledger back on the first run. When Drive cannot be reached, it reports the backup as skipped and the run continues. Two guards against data loss: a restore copies the laptop file it replaces to `~/.daily-update/.before-restore/` first, and a local file that is not valid JSON is never uploaded over the Drive copy (it is reported instead). Drive also keeps earlier versions of each backed-up file. New docs are titled "<Org> Daily Updates" (was "<Org> daily update"), and the reader summary subject follows the doc title. `tests/backup_test.py` covers the first backup, no re-upload of unchanged files, restore on a clean machine, the newer side winning, the 10-minute auto-sync limit, both data-loss guards, and a Drive outage (20 checks), in a throwaway Drive folder. Tracked in issue 1. Behavioral status remains pending.

## v1.19.8 - 2026-11-06

Tag authorized by Scott Parrish on 2026-11-06. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-orchestration-crew` v1.1: hand-offs to the user now go in `user-entry.md` instead of `scott-entry.md`, and a Kiro Crew adapter joins the harness adapters (members as `session_create` sessions, `monitor_start` wakes at 600 seconds, deny-by-default agent JSON for read-only roles). The adapter comes from the KiroCrew app's bundled docs and code and has not run a crew. No other method text changed.
- Add the `engos-orchestration-crew` skill (`help`, `design`, `launch`, `status`, `end`): design, launch and oversee a multi-agent crew (lead, workers, fresh verifiers, a safety watch and a drift auditor) that runs a long job against acceptance criteria fixed up front, with change control. Imported through UAC from Scott Parrish's Claude Code `crew-orchestrate` skill with the method, roles, rules, gates and end steps unchanged; the Claude Code Desktop platform facts move verbatim into a Harness adapters section beside short adapters for Kiro, Codex, Gemini CLI and a generic fallback. The non-Claude adapters come from each tool's help and documentation and are marked where unconfirmed; none has run a crew. Skill surface only; no agent. Behavioral status remains pending.
- Add the `engos-audit-change-impact` skill: rolls up an org's merged and open GitLab and GitHub changes for a configurable window (default one week) into a fact-checked, business-impact Google Doc. The roster comes from the Appian Home org chart; each bullet separates likely impact (inference) from what changed (fact) and links its sources. Subcommands: `help`, `run`, `roster` and `verify`. Bundled scripts compute every count and check every link (state, window, roster author).

## v1.19.7 - 2026-11-06

Tag authorized by Scott Parrish on 2026-11-06. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-audit-engineering-progress` / `eng-report`: the default config moves to `~/.config/core-prompts/eng-report/config.yaml`, outside any skill folder, so the old Kiro `eng-report` skill can retire without taking the configuration with it. An existing `~/.kiro/skills/eng-report/config.yaml` is still read when the new path does not exist.
- `bin/uac apply`: when its own build fails, the result now says to run `bin/capability-eval compile --all --write` and `--check` after fixing the build; apply only compiles evals when its build succeeds. The local release gate in `docs/RELEASE-PACKAGING.md` adds `bin/capability-eval compile --all --check`, matching CI.
- Tests: the installer capsule isolation test no longer depends on `PYTHONDONTWRITEBYTECODE`.

## v1.19.6 - 2026-11-06

Tag authorized by Scott Parrish on 2026-11-06. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- Installer: a kept ("preserved") record for a customized or legacy-dependency conflict is dropped once every file it protects is gone. Before, such records were carried forward forever when the files were removed outside the installer, and kept the release watch on "attention-required". Records that flag a missing installed package are unchanged.
- `engos-quality-code-review` adds three scope checks taken from a field-customized copy: a removal test for each change ("If I removed this change, would the commit message still be accurate?"; if yes, the change is out of scope), escalation thresholds (over 200 changed lines with a message under two sentences; more than 5 files for one named feature; new classes or abstractions in a bug-fix commit), and a per-severity count at the start of Findings. Severity names and the findings schema are unchanged. The `engos-delivery-implement-slice` neighbor binding is refreshed for the new source digest; its cited lines are unchanged.

## v1.19.5 - 2026-11-06

Tag authorized by Scott Parrish on 2026-11-06. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update` overview layout Scott approved on the live doc (2026-11-05): no "In 30 seconds" or "Not updated today" section (the Area health Updated column shows which areas are behind). Sections run Area health, "Exec leadership: decisions or help needed", Next 2 weeks (Date, Commitment, Status emoji; the commitment links to its initiative tab), How to update, Status key. The header line reads "Owner: <doc owner> · Readers: <reader> and all leaders · As of <date>, <time>". Every overview table cell is left-aligned; new shares are Area health 18/9/11/50/12, decisions 30/18/24/16/12, Next 2 weeks 20/66/14.
- `du.py overview --publish` (run by close) rebuilds everything below the "As of" line and moves older overviews to this layout. It keeps decisions rows with their phrase links, keeps Area health headline links whose phrase is still there and links initiative names in headlines, and keeps a Next 2 weeks row's wording and link while its date and initiative are unchanged. `du.py thirty` is removed.
- `du.py check` no longer crashes on this layout: `verify.py` reads the 3-column Next 2 weeks table (initiative from the commitment link) and checks left alignment, area links and the Updated column; `usability.py` drops the In 30 seconds checks. `send` builds its summary from the Area health rows.
- "Updated by" and "Added by" line prefixes on initiative tabs are written bold, like the other prefixes.

## v1.19.4 - 2026-11-06

Tag authorized by Scott Parrish on 2026-11-05. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- Installer: repair no longer saves agent entries the source does not ship. In v1.19.3, an old Claude or Gemini `analyze-context`, `resolve-conflict` or `threader` agent was mapped to a never-built `engos-*` agent. That name was saved in the install selection, and every later repair or sync then stopped with `SOURCE_SCOPE_REMOVED`, including scheduled updates. Repair now selects only agents the source ships, and drops already-saved agent entries that were never installed. A selected package that is actually installed still blocks until it is explicitly retired.

## v1.19.3 - 2026-11-05

Tag authorized by Scott Parrish on 2026-11-05. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- Installer: an unrelated JSON or TOML agent with `file://` text in its prompt no longer blocks every renamed-skill migration. The dependency check read raw file text, so a JSON escape such as `\n` or `\"` after a URI looked like an unresolvable path and kept all predecessors. Seen with Kiro's stock `agent-builder.json`: old skills stayed and their `engos-*` successors were never installed on any provider. JSON and TOML agents are now checked by their decoded strings; real, glob, `$`-variable and backslash references still preserve, and unparsable files keep the raw-text check.

## v1.19.2 - 2026-11-05

Tag authorized by Scott Parrish on 2026-11-05. Publication is recorded by the GitLab
release notes; this entry does not claim installed parity or native acceptance.

- `engos-operations-daily-update` overview layout, approved by Scott on the live doc: sections run In 30 seconds, Area health, Not updated today, "Exec leadership: decisions or help needed" (renamed from "Needs <reader>'s decision", first column "Decision or help needed"), a new "Next 2 weeks" table of dated commitments built from the tabs, How to update, Status key.
- Area health's Status cell stacks per-colour counts ("🟡 1" over "🟢 4"); its Headline cell drops the repeated date, since Updated carries it. Column shares are now 22/10/11/43/14. Area headlines are one sentence on what the area's state means, not a list of initiatives.
- `du.py overview DOC DATE TIME --publish` rebuilds everything below In 30 seconds, keeping the decisions rows, so an older overview moves to this layout. `verify.py` and `usability.py` check the new order, counts, widths and Next 2 weeks rows.
- Same-day re-runs re-summarize the whole day. When today's section already exists, the draft starts from it (hand edits kept), adds new facts, replaces changed ones, drops obsolete ones, re-checks status, milestone, Confidence, Blocked on and Green when against all of today's evidence, and stays at 3 sentences; the review lists Added, Replaced and Removed. A merge into another person's section follows the same steps, and area headlines are re-summarized, never appended to. New read-only `du.py today DOC TAB DATE` prints today's section with its links as the starting draft.
- New `discover` command (alias `scan`): scans the last 7 days (14 on a first run) of a leader's sources for recurring work no tab covers, dedupes against tab names, saved sources, doc links and Archive with the new read-only `du.py dedupe`, and shows a review of candidates (seen vs inferred, dated milestone only when a source states one). Nothing is written until the person picks; picks run the Add steps through the new `du.py add`, which refuses a similar name or a missing area. Close offers "Run discover?" on Fridays or after 7 days without one.

## v1.19.1 - 2026-11-05

Tag authorized by Scott Parrish (doc owner of the daily update) on 2026-11-05.
Publication is recorded by the GitLab release notes; this entry does not claim
installed parity or native acceptance.

- `engos-operations-daily-update` never links private sources. The status doc links only what anyone in the company can open: Drive files shared to the domain or anyone with the link, and Jira, GitLab and GitHub items. Gmail, Chat, Gemini meeting notes and restricted Drive files are still read for drafting, but a line drawn only from them ends with an unlinked "(email)", "(chat)" or "(meeting notes)", and the private link stays in the local ledger. `verify.py` passes those labels and fails any Gmail or Chat link and any Drive link without domain or anyone-with-the-link sharing (read only).
- The overview's "How to update" is now one short bullet per role (Leaders, Tab owners, Doc owner, Changes, Meetings, Template) with bold labels and commands in a monospace font. New docs get this layout; existing docs keep their text until rebuilt.
- Setup no longer asks for a separate `brew install gh`; dotfiles installs the GitHub CLI.

## v1.19.0 - 2026-11-05

Owner-authorized tag (Medhat Galal, 2026-11-05) from the release-preparation merge.
Publication on each provider is recorded by its own release notes; this entry
does not claim installed parity or native acceptance.

- Add the `engos-operations-daily-update` skill: one shared Google Doc for an org's daily status, where each leader's agent drafts their update from their own sources and publishes only on their "publish", and the doc owner closes out the day and sends a reader summary only on "send". Imported through UAC with the source operating instructions preserved in order; bundled scripts and live-doc tests are byte-identical to the source repository (`scott.parrish/daily-update`). Skill surface only; no agent. Behavioral status remains pending in Core-Prompts terms; the source repository's live-doc test run is external evidence.

- Share source-validation environment preparation across local pytest runs and both CI providers, with actionable prerequisite failures and temporary-root checks before test collection; preserve existing dependency specifications, stage order and release-test coverage.

## v1.18.1 - 2026-10-24

Historical preparation record: tagging/publication was conditional on the
original vague and supplied-proposal comparison AGY cases (`agy-2-vague` and
`agy-3-competing-ideas`) passing their unchanged acceptance criteria,
plus the normal exact-head/main CI, package and parity gates. Preparation alone
created no tag and established neither publication nor native acceptance.

Subsequently published on both providers on 2026-10-24 from
`b7e6ec809e4833e520cdce74bab59e0bb0e0e83e` with an explicit owner-approved qualified
source/package basis and verified assets. See the [primary release notes](https://gitlab.appian-stratus.com/medhat.galal/core-prompts/-/releases/v1.18.1)
and [mirror release notes](https://github.com/medhatgalal/Core-Prompts/releases/tag/v1.18.1).
That dated decision superseded the preparation-only native publication requirement;
the vague case remains incomplete, Converge remains unrun, and original criteria
and grades are unchanged. The preparation change descriptions below remain historical.

- Bound Antigravity intake cleanup after signal/probe permission denial. Retry only the owned process group within the existing budget, preserve primary nonzero outcomes, report unverified cleanup explicitly, and restore signal handlers even when cleanup inspection fails. An otherwise successful result becomes local failure 2 when cleanup cannot be verified. The native denial's OS cause remains unknown; no permission override or native retry is added.

- Require reproducible numerical evidence for Converge totals, sensitivity thresholds and probability claims, including self-selected MCDA. Bundle an exact linear score/bounded-simplex checker with rational witnesses and scoped certificates; retain qualitative fallback, human preferences, source attribution and independent review. This is an existing-skill source update, not a new skill, agent, release or native acceptance claim.

- Bundle an optional Antigravity headless intake launcher and question-budget schema inside the existing `engos-route-intent` skill. Preserve exact request/native output, inherited provider defaults, permissions, and bounded process cleanup; add no skill, agent, global wrapper or settings change. Document installed invocation, ordinary-chat limits and transactional upgrade/rollback. Source integration, installed parity and native acceptance remain separate evidence; no release or schedule change is implied.

## v1.18.0 - 2026-10-22

Preparation date; tagging, publication and live installation require verified
release gates and exact-target evidence. This entry does not claim publication
or installed parity. See the [release gates](docs/RELEASE-PACKAGING.md#publication-and-live-rollout-hold).

- Add `engos-route-intent` as the 37th skill: catalog-wide adaptive intake and outcome-based recommendations, with conditional sequence, iteration, return and parallel handoffs. Routing stays contained in Core-Prompts; no Dotfiles integration or global activation is introduced.
- Load intake, question-tool and relationship references on demand. Use the current host's actual question-tool contract with Other/free-text support, falling back inline when needed; installation does not supply a question tool or prove native invocation.
- Inspect current catalog metadata and relationship bindings without automatic dispatch. Stale relationships remain unverified while valid new or updated skills stay selectable. Preserve accepted work and explicit consumer opt-in.
- Rename the unreleased `engos-orchestration-route-intent` identity to `engos-route-intent` without an alias. Preview receipt-owned migration, preserve customized or unrecognized copies, and require shared-reader consent and guarded rollback.
- Bundle the offline interactive guide, static overview, routing catalog and AI integration instructions, with guide consistency checks in both CI providers. Packaging does not activate hosting or change scheduled update timing.

## v1.17.1 - 2026-10-17

Preparation date; tagging, publication and runner restoration require their own
authorization and verification. Live installation requires authorization and
verified results for each exact target; see the [release gates](docs/RELEASE-PACKAGING.md#publication-and-live-rollout-hold).

- Reorient returning users around the first missing job: four focused software skills, conditional handoffs, everyday before/now examples, optional helpers, and separate installation/discovery/release evidence. Shorten onboarding and link to canonical setup and reference guides.

- Require concrete planner warnings for overlapping likely paths and retain concurrent-write handoff holds in the readable plan and optional plan/map unresolved items, including planning-only empty write sets. Preserve actual dependency edges and keep future write safety unassessed until authorized sets are inspected.

- Clarify planner completion provenance: absent state stays unknown, an empty projection has a conditional frontier, and inline dependency maps bind the exact plan ID. Preserve mechanical checker behavior and separate structural evidence from native acceptance.

- Add an explicit manifest-bound replacement preview for unowned current Claude skill packages, with full file before-images, transactional ownership, source/preimage drift refusal and whole-package rollback guards. Retain a compatible installer for schema3 journals. Refuse encountered preserved-agent and plugin directory symlinks before discovery filters, so hidden dependencies cannot be deleted by adoption.
- Retire only byte-for-byte reproducible Python caches of unchanged receipt-owned source through explicit planned, backed-up file actions, allowing ordinary imports followed by sync while preserving unknown caches and all other local state.
- Anchor explicit recovery mutations to verified POSIX directory descriptors, reject FIFO substitutions through nonblocking no-follow file acquisition, retain original publication inode ownership, and sync namespace changes before journal ownership facts. Preserve exclusive metadata creation, expected-preimage replacement, persistent lock interoperability and conservative interruption handling; document filesystem and hostile-leaf concurrency limits.
- Apply shared-reader consent checks when creating a catalog skill entrypoint inside an existing empty directory. Namespace occupancy no longer bypasses curated or joint full-catalog policy; ordinary owned entrypoint updates remain unchanged.
- Observe shared Codex/Gemini skill-directory entries without following unrelated third-party links. Preserve strict selected-package checks, report unknown inventory failures accurately, and bind membership/link drift to approved plans.
- Add explicit, preview-first recovery of exact current, selected, receipt-owned Grok skills whose complete package directories are absent. Keep routine sync/repair protection and future membership unchanged; preserve newly appeared paths through exclusive claims and no-clobber publication.
- Journal recovery-created files/directories and conservatively restore prior absence on rollback; preserve custom content, links, changed modes and ambiguous creation evidence. No new cleanup or agent/provider expansion is included.

## v1.17.0 - 2026-10-16

Prepared on 2026-10-16 and published on both providers on 2026-10-17 from
`d76f1ff2761348b7fc7ed8a11f438765a6065c39`. Publication supersedes the preparation-time
tag/asset hold for v1.17.0 only; live installation and runner restoration remain
separate held actions. See the [current release gates](docs/RELEASE-PACKAGING.md#publication-and-live-rollout-hold).

### Four new software jobs

- `engos-design-specify-change`: turn an unclear change into observable requirements, preserved behavior and explicit open decisions. Supports requirements-first, design-first and bugfix entry routes without forcing a new document format.
- `engos-design-plan-implementation`: break accepted work into independently verifiable tasks, dependencies, interface obligations and bounded writes. Optional TaskPlan/TaskContract resources and a mechanical graph checker support planning without executing it.
- `engos-debug-diagnose-failure`: collect a reproduction and discriminating causal evidence, or return a bounded unknown. Diagnosis does not silently authorize repair.
- `engos-delivery-implement-slice`: complete one authorized change with scoped edits, meaningful checks and an honest handoff. Optional SliceReceipt resources preserve actual source/verification identity.

### Existing skill improvements and convergence

- Keep all existing public skill names, including `engos-meta-uac-import`, `engos-meta-supercharge`, `engos-meta-instruction-editor` and `loopy`. No skill alias, skill removal or Core named-agent package is introduced.
- Add proportionate reuse/harvest/combine/new authoring choices, one receiving owner, provenance and preservation/displacement evidence. Keep instruction editing separately callable and record semantic changes.
- Bind review findings to actual commit, index, working tree, branch or supplied-diff targets. Add optional committed-range evidence collection and an independently pinned package-binding verifier without changing ordinary review defaults. Binary data and changed gitlinks retain explicit limitations.
- Strengthen test-design oracles and source-linked expected outcomes. Optional TestDesign interchange remains `not_run`; a test plan never claims execution.
- Share canonical schemas and test-oracle references through finite, hash-bound imports. Generated architecture/specification/implementation consumer bundles carry their own required bytes and receipts; they need no sibling installed skill.
- Add optional graph and trace helpers. They check declared structure, references and consistency, not semantic completeness, authority or task success.
- Clarify diagnosis/repair, planning/goal, hardening/reconciliation/experiment, and shaping/pitch-review seams. Keep Batman explicit and optional. Preserve the seven prompt donors while adding optional Docs Review/GitOps recipes.
- Bind shaping reviews to sealed source packets and current evidence; support selected Markdown handover reuse while preserving requested outputs, diagrams, tables and separately authorized downstream work.

### Installation and recovery

- Ordinary sync retains saved concrete membership. Explicit `full-catalog` adopts the current 36 and future additions; `curated` retains scope and supports named additions. Protect intentionally empty curated readers and shared Codex/Gemini consent.
- Fix repeated explicit agy sync so an existing legacy/curated reader does not silently expand saved 32 to 36. Fresh/new-reader and explicitly requested expansion remain supported.
- Fix stale committed installer inventory and verify its bytes/modes before generation in CI and before packaging writes any output. Ship the source-bound portable runtime capsule with its complete inventory.
- Preserve ownership-aware retired Core-agent cleanup and transaction recovery. Customized skills, third-party packages, identity/symlink/configuration/dependency conflicts and later edits retain their protections. An old engine may require the current-installer bridge; no universal self-upgrade is promised.

### Documentation and release scope

- Make the packaged canonical AGENTS and always-loaded steering context-aware: ordinary distribution use follows project rules and bundled resources, while Core-Prompts authoring retains the complete-source workflow. Reject ambiguous layouts, preserve safety/approval and inventory requirements, align onboarding, and test actual TAR/ZIP instruction contracts without claiming model behavior.

- Restore stale test fixtures with explicit curation inputs, a complete pilot resource closure and a confirmed injected fault, and separate fresh versus retained stale advisory routing checks. Add the five release-preparation regression checks to both CI pipelines before generation; retain existing gates and runtime contracts.

- Add job-first Skill Flows, progressive feature/bug examples, copyable AI onboarding and current-main/current-installer upgrade guidance. Source refresh, selected-package update, native use and recovery are distinct steps.
- Include Skill Flows and repository instructions in both TAR/ZIP archives. Check primary onboarding member bytes, local destinations and heading anchors; link source-only authoring and prompt donors explicitly to the repository. Reconcile release guidance with the qualified source/controlled-adoption scope while preserving all native and live-rollout holds.
- The prepared source offers 36 skills versus 32 in v1.16.5, with zero Core named-agent packages. Four new jobs and 19 changed existing packages are source/package facts; they are not measured effectiveness gains. Thirteen existing packages are byte/mode unchanged on the compared Codex distribution.
- Controlled proof covers all six authentic owned 32 → ordinary 32 → explicit 36 → unchanged repeat workflows. Reused retirement/recovery proof remains qualified synthetic evidence. Historical native acceptance remains 18/25; global Antigravity discovery/apply remains held, with explicitly qualified manual package loading documented. No universal native-provider, model-superiority or numeric score-improvement claim is made.
- Tagging/publication may expose the release to existing tag-based auto-accept schedules. A release must resolve that rollout boundary before matching tags are pushed; live installation remains a separate reviewed operation.

## v1.16.5 - 2026-10-04

- Separate engineering frame agreement, team package acceptance and the betting
  table into three ordered questions with plain phase, needed-input and next-step
  status. Keep API choices and separately authorized skeleton offers in shaping.
- On accept, write one scope handover with every build item and proof, deferred
  items and reasons, forbidden lines and a spec-first build boundary. Prevent
  silent cuts or additions under “proceed and loop.” Shaping writes no downstream
  spec, requirements, design, architecture, plan or tasks.
- Ask for handover output choices after writing: HTML, Google Doc, Word, JSON or
  all four. Preserve existing diagram/export paths and saved-target checks; use
  the host Word skill for a handover-only Word copy. Instruction coverage is not
  live behavior proof.
- Add the verified v1.16.4 release identity to the historical install catalog,
  so pristine packages with older ownership records can upgrade normally while
  customized packages remain preserved.

## v1.16.4 - 2026-10-03

- Bring the reviewed installed shaping guidance into canonical SSOT and bundled
  resources. Keep spoken status and questions plain while retaining decision and
  gate bookkeeping in agent records.
- Ask the eligible-package question when independent review passes, fails or is
  pending, independently of upload success and G4 delivery verification. Record
  the person's yes and stop shaping; later design still needs accepted G3 and
  that yes under its own authority.
- Keep the data contract required with an optional API, preserve unknown interfaces
  as research gaps, and use layer sizing only for teams that already use it.
  Offer a separately authorized walking skeleton unless the person says there is
  no code to try; shaping records the request and stops.
- Document the evidence boundary: no live workshop has been run for this guidance.
  Existing runs keep pinned gate bytes. Adopting changed prose requires an explicit
  G0 rebind that invalidates current acceptances; the profile remains
  shaping-gates.v3+rubric.v4 with the existing twelve scores.

## v1.16.3 - 2026-10-01

- Extend persistent coordinator/writer/separate-reviewer acceptance to the twelve
  scoped authored-artifact routes identified by the prior inventory. Preserve
  domain checks, narrow modes, execution budgets and external approval boundaries;
  docs applies to requested execution, testing to authored plans/artifacts, and
  Loopy to Craft only. Keep the immutable Loopy source snapshot and native identity.
- Document source-grounded before/after acceptance contracts and pattern examples;
  independent contract review and structural checks do not claim measured benefit.
- Replace Architecture Studio's writer-filled scorecard with a coordinator,
  persistent writer and separate source-checking reviewer. Revisions continue
  until the reviewer reports zero open findings; a reopened technical refusal
  goes to the user for a final ruling. Preserve architecture domain checks and
  separate this artifact gate from structural packaging checks.
- Inventory other skills for the same review structure without applying blanket
  changes or replacing existing host-owned review protocols.
- Add practical examples for all thirteen reviewed skill routes and clarify
  released-version installation, protected-package preservation and activation.
  Keep source-contract comparisons separate from measured behavioral proof.
- Bind release comparisons to the verified preceding published tag; the
  v1.16.3 comparison uses v1.16.2. Publication and installed-state verification
  retain separate evidence.

- Scope floor-only review classification to current policy bindings while
  preserving valid older history without retroactive coverage requirements.
  Validate common history bindings; report unverifiable state as recovery,
  not an ordinary gate hold. Keep the twelve-score thresholds unchanged.
- Add bounded Research author preflight for source contradictions, scoped
  occurrences, citation referents and material callee claims. Keep candidate
  repair with workers and compare actual author handoffs before seal.
- Clarify explicit policy migration and recovery in user-facing guidance.
  Mechanical regressions and small authoring diagnostics are not full pilot
  acceptance or formal behavioral promotion.

## v1.16.2 - 2026-09-29

Source version prepared for the shaping-loop correction. Merge, selected-package
installation and versioned release publication have separate verification receipts.

- Correct the guided shaping loop in the conductor, shape-stage resources and
  existing twelve-score gate. Block empty selections and missing Research facts
  before scoring; stop sole-average-failure rewrites on unchanged opened evidence.
  Keep per-dimension/overall thresholds at 3/4 and preserve Research source checks.
- Treat confirmed missing behavior as proposed extensions, judge pieces as one
  set, and require proof slices to observe the framed stop. Retain true sequence
  diagrams under renderer limits using colored bands, short labels and white
  backgrounds. Include the diagram skill in the Grok shaping installation.

## v1.16.1 - 2026-09-25

- Strengthen Architecture Studio design guidance for enforceable boundaries,
  proposed versus observed falsifiers, explicit context, ratchet decisions, and
  optional design lenses. Preserve its four modes and keep code-health
  measurement in the separate read-only audit skill.
- Add a falsifiability criterion to the architecture self-check, retaining the
  prior effective pass threshold when that criterion does not apply.
  UAC structural validation passed; behavioral improvement remains unmeasured.

## v1.16.0 - 2026-09-19

Guided shaping source release. Package publication, installation and complete
pilot acceptance are separate; this entry does not claim deployment or complete
pilot acceptance.

- Add a front-page guided-shaping starter, private-project examples and a reviewed
  nine-skill setup walkthrough. Verify all six core dependencies before skipping
  setup; keep optional advisors, mainline merge, release and installation distinct.

- Add bounded repository-fit investigation and explicit reuse/non-reuse decisions
  to guided shaping, with conditional architecture/code-health/testing advice and
  versioned Research/Shaped predicates. Existing runs keep their pinned history;
  no specialist installation, forced reuse or automatic refactoring is implied.

- Resolve repository context when shaping runs: use the current workspace or
  user-supplied roots, ask for relevant modules only when ambiguous, and prefer
  available project knowledge/LSP/indexed search before bounded text search.
  Product repositories and familiar Appian examples are not skill defaults; the
  latter remain labeled reader examples in the examples guide.

- Add a guided Shape Up entry and framing/gate capabilities with bounded role
  contexts, product/engineering question assistance, human-led research and
  explicit handoff/recovery contracts. Native agent registrations are unchanged.
- Add source-bound local pitch exports and stage-state validation. Mechanical
  checks, independent semantic review, real-user pilot and saved-target evidence
  remain separate. See the guided Shape Up runbook for current validation limits.
- Extend existing artifact and pitch-review helpers for full shaping without
  removing standalone artifact placement or existing-pitch review.
- Add reference-oriented presentation profiles with source-bound SVG/PNG and
  field-preserving table detail, plus controller-owned progress observations and
  JSON/Markdown/HTML status views. Visual acceptance, real-user usability and
  saved external-target verification remain separate from local source checks.

## v1.15.3 - 2026-09-19

- Assign home-global model, effort, and context policy to Dotfiles while Core-Prompts retains only narrower repository and capability constraints.

- Derive advisory UAC routing fitness from source clauses, preserve curated descriptor jobs, and regenerate a versioned source-bound job map. Add preview/apply/idempotence and false-authority regression checks.
- Keep automatic routing disabled: no consumer, skill body, description, installer, global instruction or named-agent surface is added or changed. Metadata remains advisory and cannot grant authority.
- Make the historical routing corpus self-contained and report current adapter declarations without enabling execution. Preserve the original draft oracle and recorded HOLD results; the project-local experiment does not qualify global activation.

- Allow explicitly approved, task-owned Swift module-cache reuse in native exporter tests; retain fresh executable compilation, behavioral assertions, and the 120-second compile limit. Reject cache drift and concurrent use, and retain per-run cleanup/readback receipts.

- Fix Gemini native discovery to use its skill-list subcommand with process-only workspace trust, preserving saved authentication and trust settings.

## v1.15.2 - 2026-09-19

- SuperCharge v5.1 makes `/catchup` discoverable in the skill description, preserves its exact table/emoji/validation contract, and fails closed when route resources are missing or stale instead of falling back to generic catch-up output. Added route-loader and cross-surface resource parity regression checks for all resource-backed skills.
- Include the shaping artifact embed and diagram/contract artifact capabilities, plus the associated Shape Up pitch-review contract updates, in the v1.15.2 release delta.

## v1.15.1 - 2026-09-15

- Support `--cli agy` as a skills-only installation reader using `.gemini/config/skills`, with existing profile preservation, native-package customization protection, and rollback. Reuse generated portable resources without creating an unreviewed agent surface.

## v1.15.0 - 2026-09-15

- Automatically clean identified retired Core-Prompts agent packages and their definition backups during routine updates, including modified copies. Preserve custom skills, third-party agents, and dependency boundaries.

Source version prepared for skills-only distribution; publication and installed-state verification are separate.

- Ship all 27 capabilities as skills and retire the eleven first-party named-agent packages across Codex, Claude, Gemini, and Kiro. Generic independent workers and the skill contracts remain available.
- Improve existing skills and agents without silently adding another surface. New, reintroduced, or provider-expanded agent surfaces require explicit scoped user approval as well as an independent execution-need review. General implementation approval, grades, reviewer recommendations, and `--yes` do not authorize agent creation.
- Reuse the installation catalog and transaction journal to migrate recognized agent-only installations to their same-job skills. Preserve customized, unowned, symlinked, unavailable, or dependency-conflicted packages; reconcile ownership and registrations and support rollback.
- Record metadata-only, user-directed agent retirement without claiming a new template pass or measured behavioral equivalence.
- Make reusable skills the ordinary entry point and explain optional named agents once, with direct and independent-review examples. Preserve existing selections and capability boundaries.
- Stop inferring agent emission from ordinary headings or delegation language. Preserve explicit declarations and require provider-specific independent execution-need review for new or expanded UAC agent emission. Regenerated advisory metadata does not establish runtime superiority.
- Add a bounded five-provider pilot with explicit admission, stopping, and retention rules. Agent retirement and home installation remain separate evidence gates.
- Install Codex and Gemini skills once under `.agents/skills`, with shared ownership tracking, verified generated-package equivalence, receipt/catalog-bound migration, customization preservation, and rollback. Gemini settings and agents remain under `.gemini`.


## v1.14.3 - 2026-09-10

- Correct the OpEx digest renderer so completed or cancelled linked DPAs are not described as missing, while preserving outstanding postmortem obligations. Distinguish unset or unknown priorities from missing SLA policy mappings instead of inventing a priority problem or deadline.
- Bind Plan to Goal packets to staged and working-tree diffs plus untracked contents, modes, and symlink targets, including untracked files hidden by Git display configuration. Detect changes behind unchanged status labels; preserve the packet-directory exclusion and clean legacy bindings, and explain when older dirty-tree packets require revalidation and resealing.
- Recheck presentation PNG destinations before publication and preserve conflicting user replacements, original backups, and recovery paths when rollback cannot finish safely. Dedicated output directories remain recommended: publication is not atomic against concurrent writers, and rollback ownership checks retain PNG bytes in memory.
- Add behavioral regression tests and concrete usage examples for these three independently compared helper changes. These are scoped deterministic improvements in shipped skill resources; the broader prompt experiments remain separate and no unproven prompt candidate or formal behavioral baseline is promoted.
- Clarify that the generated release-delta counts compare selected capability metadata and do not count helper changes or establish experimental benefit; link to this changelog for release changes.

## v1.14.2 - 2026-09-10

- Preserve intentional empty adapter arguments such as `--tools ""` in the source evaluator while retaining rejection of empty executables, empty substitutions, unresolved placeholders, and invalid fixed-environment values. The evaluator fix is included in the source checkout/tag; it is outside the installable runtime archives. Runtime authentication, conformance, model identity and usage accounting remain separate gates, and the 27 emitted skill packages are unchanged from v1.14.1.
- Correct installation guidance to use reviewed ownership-aware plans and describe schema-1 restoration of missing receipted files. Retain the previous published release baseline across release builds, and keep home installation separate from package publication.

## v1.14.1 - 2026-09-09

- Unified fresh installation, historical repair, routine updates, and recovery through one ownership-aware engine. Current installers can repair recognized historical skills and independently present agents without an old updater or receipt, including Kiro agents and retired `mentor`.
- Added a trusted catalog of complete historical package identities and saved provider/surface/slug selection. Existing skills-only profiles retain their skill selection on ordinary sync; explicit repair can adopt independently recognized existing agents on selected providers.
- Reconcile resource additions and removals within owned selected packages. Preserve custom, partial, symlinked, unowned, and dependency-conflicted packages and report partial completion with exit `2`.
- Generate the portable installation capsule from modular source while preserving the compatible older runtime allowlist. Older engines that reject the bridge require the current installer once; the next invocation after a supported bridge uses the new engine.
- Supply a missing updater without creating or changing schedules. Expose exact-file journal recovery through installer and updater commands; retain journals with advisory cleanup candidates and block rollback over later edits.
- Reworked installation, onboarding, examples, and release guidance around explicit preview/apply, preservation reports, bounded compatibility, and separate package, native-runtime, and application-roster evidence.

## v1.14.0 - 2026-09-08

- Added explicit reviewed, addition-only profile migration for new skill resources and receipt-owned runtime updates. Routine updates still reject changed scope or local customizations.
- Included the modernization guide in both release archives and rejected packaging while Unreleased changes remain.

- Removed timestamped output defaults from Supercharge, Auto-Research, and synthesized UAC wrappers. Requested durable artifacts use stable paths and Git history; experimental working files remain separate from skill resources.
- Auto-Research bootstrap now requires an explicit destination, preserves existing trial records on rerun, and creates promotion scaffolding only for `promotion-prep`. Source-less UAC previews no longer impose blanket delegation/workflow bans; missing-source application remains blocked.
- Modernized Supercharge with required independent subagents, resource-backed modules, real graded candidate trials, first-principles/decomplecting/inversion distinctions, and scoped ULT execution. Retired global `/stop`; retained `/stop-ult` and catchup outputs.
- Strengthened UAC resource completeness, output/boundary diagnostics, targeted repairs, convergence, and hash-bound independent requirement review without treating structural checks as behavioral promotion.
- Clarified Auto-Research's executed keep/discard loop, incumbent state, protected evaluator, coordinated mutations, and optimization stopping conditions.
- Added a portable resource assembler, resource-aware evaluator bindings, and updated discovery examples and evidence guidance.

The legacy global `/stop` command is retired; use `/stop-ult` to exit persistent ULT. Supercharge v5.0 and Auto-Research v2.1 preserve their remaining command/output contracts. Bounded native checks do not establish general model superiority or formal behavioral promotion.

## v1.13.2 - 2026-09-07

- Corrected the quickstart to use an explicit home target, reviewed installation profiles and ownership/parity checks instead of inferring success from directory counts.
- Distinguished legacy checkout-based updates from saved-profile release acceptance, which updates the managed installation from a verified mirror without advancing the development checkout.
- Documented and regenerated the release comparison against the previous published release.
- Explained native skill/agent discovery versus KiroCrew's persistent member roster. Legacy application rows can survive a namespace migration; Core updates do not rewrite application preferences or history.

No capability behavior or KiroCrew configuration was changed by this documentation release.

## v1.13.1 - 2026-09-07

- Fixed `eng-report run --json` creating report directories and overwriting HTML/JavaScript. Metrics collection now skips rendering; ordinary HTML reports remain supported.
- Included the engineering-report helper in release/runtime packages and bound new launchers to the installed copy so checkout cleanup cannot break the CLI.
- Corrected Engineering Progress help and examples to distinguish supported executable flags from explicit integration workflows. The current namespaced skill keeps its three-pass metrics/narrative/rendering contract.
- Reviewed the two preserved pre-namespace commits. Retained the missing JSON fix and reporting guidance; the old global help gate conflicts with current capability contracts, and UAC already preserves complete authored source. Supercharge, OpEx, and pinned Loopy behavior remain unchanged.

Structural readiness and deterministic regression checks do not claim formal behavioral promotion.

## v1.13.0 - 2026-09-07

- Established one canonical `engos-<category>-<name>` identity for Core-authored skills, retired superseded generated routes and evaluation filenames, and updated onboarding, examples, catalogs, and repository delivery guidance. The release contains 27 canonical capabilities including Loopy.
- Added native Grok skill output and selected Codex/Kiro/Grok installation profiles. Codex profiles use `.agents/skills`; ownership checks preserve unknown/customized packages, and saved profiles support verified updates, release acceptance, and rollback. Agent registrations remain a separately verified deployment surface.
- Added the pinned upstream Loopy capability with its workflow, companion resources, and MIT license preserved. Its familiar `loopy` name is the explicit upstream namespace exception.
- Added consolidation checks and current-state-first updates to `engos-memory-context-continuity`, including standing-rule recovery and measured before/after counts. The three-file store and existing `~/.analyze-context` state paths remain unchanged.
- Moved Supercharge terminal help into bundled references while preserving its module body, familiar conversational prefixes, stacking, precedence, and ten-round full workflow.
- Restored supplied OpEx Markdown drill-down evidence and preserved legacy meeting preparation in the canonical incident-review capability. Optional briefing covers complete selected incidents, linked remediation, recurrence, customer impact, sourced coaching, and export boundaries; ordinary digest output and required snapshot fields remain compatible.
- Retired the separate `skills/opex-briefing` entry after preservation review, retaining exact original source and metadata under `sources/retired/opex-briefing` outside active discovery and runtime packaging.
- Hardened UAC YAML/source-fidelity handling and preserved curated validation matrices during same-slug updates. Corrected Instruction Editor's bundled reference path and Engineering Progress's script reference without changing their workflows.
- Excluded local Codex registration configuration from release archives and standalone runtime inventories/copies. ZIP packaging now replaces a freshly built archive, preventing stale excluded members from surviving a rerun.
- Made optional native validation honor policy-declared error diagnostics, including Kiro's zero-exit `Error:` output. Refreshed Kiro documentation references without performing a CLI-version or hook migration.

Structural checks, deterministic tests, hosted CI, installation, and authenticated runtime acceptance remain separate evidence. This release does not claim formal behavioral promotion or live PDF/Google Docs export acceptance.

## v1.12.5 - 2026-09-05

- Added `engos-audit-opex-incident-review`, derived from Amol Shah's Operational Excellence contribution, with the full Daily OpEx Digest: decisions, owner obligations, reconciled metrics, new/progressed/stalled/resolved cohorts, estate patterns, DPA tracking, all-open retention, evidence caveats, and optional Five Whys and meeting drill-downs.
- Added a network-free snapshot validator and deterministic HTML/Markdown renderer with explicit R1–R8 comparison rules, complete/partial/blocked coverage, policy-backed SLA states, combined-postmortem handling, HTML escaping, responsive/print layout, and overwrite refusal.
- Replayed the supplied September report through 41 deterministic checks and killed 5 focused regressions. UAC landed the exact reviewed SSOT and four generated skill surfaces as `structural_ready`; formal behavioral status remains `behavioral_pending` because no independent signed promotion evaluation ran.


## v1.12.4 - 2026-09-01

- Corrected onboarding inventory from 24 to 25 shipped skills and added `plan-to-goal-design` to the README and Getting Started capability indexes.
- Added a concrete two-criterion goal-packet example covering bounded mechanism proof, population exclusions, per-criterion present/absent flips, fixture hashes, judge-amendment disclosure, and the final lint/seal/check sequence.
- Added exact Plan to Goal commands and artifact expectations to the CLI reference while preserving the evidence boundary: deterministic structural checks are documented proof, and behavioral promotion remains pending independent qualified evaluation.

## v1.12.3 - 2026-08-31

- Reworked `analyze-context` around one external three-file task set under `~/.analyze-context`: stable collision-resistant project IDs across linked worktrees, validated task IDs, path-containment checks, private permissions, one-writer locking, atomic replacement writes, legacy read-only migration, portable checkpoint rules, optional hook reminders, TODO-based completion, and deferred user-approved cleanup.
- Added behavioral Analyze Context coverage for differently named linked worktrees, unrelated same-name repositories, valid and hostile task IDs, external-path containment, private file modes, atomic writes, concurrent-writer rejection, generated resource parity, and separation of historical baseline requirements from the current quality matrix.
- Shipped `plan-to-goal-design` with host-aware goal/spec/verifier packets, sealed manifests and receipts, per-criterion flip testing, bounded evidence anchors, explicit operator checks, and fail-closed native-runner detection. Structural gates pass; behavioral promotion remains pending independent qualified evidence.
- Extended `codebase-health-audit` with an explicit read-only cruft inventory and a separately authorized, digest-bound Trash workflow while preserving its non-mutating audit boundary.
- Updated onboarding, examples, CLI reference, generated capability views, descriptors, contracts, and topologies for the shipped behavior.

## v1.12.2 - 2026-08-29

- Scoped `analyze-context` writes to `.analyze-context-memory/` in the active non-main linked worktree while retaining read-only fallback to legacy canonical state in the main checkout.
- Required analysis-memory directories to be gitignored and untracked before use so concurrent agents cannot overwrite shared scratch or accidentally commit it.
- Updated recovery guidance to prefer the active worktree, fall back to main only for continuity, and preserve the one-set-per-initiative, no-forking, anti-sprawl, and completion-only archive rules.
- Updated onboarding and examples so users can discover the worktree-scoped memory contract without reading SSOT or generated skill files.

## v1.12.1 - 2026-08-29

- Made every Host-Fit Plan declare one topology from a closed enum—`sequential`, `fan-out/fan-in`, or `dependency-pipeline`—over an acyclic child-dependency graph, with atomic `plan_generation` refresh when reviewed nodes or dependencies change.
- Closed the child-controller loophole around one sole controller: controller checkpoints own dispatch, reconciliation, gates, status, and the ledger but never implementation or review; children cannot dispatch children, advance the workflow, reconcile peers, or emit consolidated completion.
- Made gate aggregation fail closed: every and only required reviewer must return one current-generation, identity- and revision-matched `PASS`; missing, unexpected, duplicate, stale, blocker-bearing, or non-`PASS` results cannot pass. Batman remains `behavioral_pending`; this release does not claim behavioral promotion.

## v1.12.0 - 2026-08-29

- Made Batman start fail-closed with instruction-integrity review and a live Host-Fit Plan that selects repository-native languages, verification tools, independent companions, safe parallelism, and explicit cost/quality/speed trade-offs without changing authority or waiving gates.
- Tightened delivery evidence: controller-authored, prior-session, or first-seen-green tests cannot establish red; offline checks cannot establish hosted CI or live ship proof; and merge, tag, package release, deployment, installation, and cleanup remain distinct receipt-backed states.
- Added portable adapter, evidence-class, and cleanup-integrity rules while preserving controller/implementer/reviewer separation, four blocking milestones, progress against the written plan, claim refusal, and UAC's structural-versus-behavioral boundary.
- Removed the retired Batman invocation alias from active capability discovery and examples. Mentions in earlier changelog entries remain immutable, non-routable release history and do not describe current invocation behavior.
- Made Batman-selected Kiro deploy cleanup bounded and recoverable: dry-run reports only `PROTOCOL.md`, `PROMPT-AMENDMENT.md`, and `CODEX-UAC-INTAKE.md`; live deploy moves those residues under `.core-prompts-state/stale-pruned/` with source-to-archive receipts while preserving `SKILL.md`, resources, and unrelated files.

## v1.11.1 - 2026-08-28

- Made Batman companion dispatch portable across hosts: companion names identify capabilities, usable registered agents take precedence, skill-only companions run through fresh default independent subagents, and missing required surfaces stop fail-closed.
- Clarified that context, challenger, implementer, reviewer, attacker, adversarial reviewer, and fixer are role briefs rather than guaranteed agent registrations; dispatch resolution grants no additional write, review, merge, deployment, or cleanup authority.
- Archived the released `e602e19` evaluation corpus byte-for-byte outside active discovery, removed its five stale active promotion inputs, and added zero-model maintenance mutations for agent/skill fallback, freshness, independence, and authority boundaries.
- Refreshed current UAC structural metadata and user/maintainer documentation while keeping the active evaluation contract, topology, and review draft and non-promoting.
- Made the signed-evidence integration fixture use a deterministic validation clock without weakening signature or expiry enforcement.

## v1.11.0 - 2026-08-27

- Shipped Batman as the self-contained, implementation-owning delivery controller across Codex, Gemini, Claude, and Kiro, with evidence-gated subagent development, milestone review backpressure, TDD, verification, documentation, Git/MR delivery, merge, and cleanup.
- Folded `superman` into Batman as an invocation alias only. No Superman SSOT, module, skill, descriptor, or generated artifact is shipped, and the obsolete Mentor capability is no longer deployed.
- Added the protected behavioral-evaluation foundation: preregistered run plans, public cases and mutations, signed purpose-separated evidence, cumulative token accounting, independent reproduction, phase-minimal protected CI, transactional promotion apply, and the closed `PromotionVerdict.v2` contract.
- Kept behavioral status fail-closed. Batman's proof package is preregistered but not run; direct reusable Codex and Kiro API keys are rejected from candidate-influenced processes, so the release makes no fabricated `promote` claim while an approved secret-isolating gateway remains unavailable.
- Updated onboarding, examples, UAC usage, CLI reference, capability-evaluation guidance, generated surfaces, and release tooling documentation for the `behavioral_pending` to `promote` path.

## v1.10.2 - 2026-08-25

- Expanded `code-review` with explicit resource-lifecycle, concurrency and initialization-time, operational-readiness, and downstream API/schema compatibility checks while preserving its read-only review boundary and invocation contract.
- Added ten repository-owned public Code Review cases: four seeded lifecycle defects, four matched safe controls, the existing correctness defect, and a clean-change precision control. Static calibration now validates 57 cases without depending on users returning production review traces.
- Hardened same-slug UAC updates so generic `SKILL.md` inputs resolve identity from frontmatter, preserve canonical SSOT metadata and curated descriptors, remove generated-only resource footers, and classify safety-oriented body changes at the promotion profile with affected candidate clauses.
- Added fail-closed `--surface-only` deployment for exact slug-scoped repairs and releases. It requires an explicit slug, skips standalone updater/launcher/local-binary refresh, and fixes external-target dry runs so they perform no writes.
- Made Gemini discovery smoke noninteractive in untrusted worktrees, honored explicit timeout overrides, and stopped one command failure from being double-reported as every skill missing.
- Kept behavioral status honest: the new static cases and structural checks do not claim model-mediated superiority while semantic judges and sealed promotion evidence remain unavailable.

## v1.10.1 - 2026-08-20

- Fixed daily scheduled updates under cron's restricted environment by adding deterministic user, Volta, Homebrew, and system executable paths.
- Made deployment preserve and refresh already-installed Codex, Gemini, Claude, and Kiro surfaces even when a scheduled process cannot discover the corresponding CLI binary.
- Made standalone updater refresh idempotent so a bundled updater no longer raises `SameFileError` when its source and destination are the same installed bundle.
- Added an installed-bundle regression test that corrupts one active skill, runs the bundled updater under a cron-like PATH, and proves the skill is restored without self-copy failure.

## v1.10.0 - 2026-08-20

- Added the selective capability-evaluation foundation: draft Goal Contracts and topologies for all 24 skills, fail-closed promotion evidence, impact-based token profiles, static evaluator controls, runtime availability probes, and zero-token CI checks.
- Renamed UAC's legacy `ship` result to `structural_ready` so structural quality cannot be mistaken for behavioral proof; UAC apply now preserves metadata, binds promotion evidence to the current baseline and candidate, and creates draft evaluation inventory for new skills.
- Added the plain-English Skill Job Map to distinguish each skill's purpose, neighbors, and boundaries without forcing unsupported mergers or deletions.
- Added experimental `instruction-editor` surfaces and a reviewed, source-linked `instruction_clarity.v1` policy for Google-style clarity lint and auditable edit candidates. Automatic rewriting remains off, and the skill cannot promote its own output.
- Reconciled SuperCharge, Pulse, and Auto-Research mode, stacking, state, authority, and output-contract contradictions found during topology review.
- Documented the preview boundary explicitly: live model comparison, Inspect AI/Inspect SWE integration, sealed promotion cases, and qualified semantic judges remain gated and are not claimed by this release.

## v1.9.6 - 2026-07-19

- Shipped `dynamic-html-presentations` as a direct skill for polished standalone HTML decks, deterministic PNG export, and image-faithful flattened PPTX delivery across Codex, Gemini, Claude, and Kiro.
- Added bundled presentation resources: a sanitized quarterly-review example, a macOS single-process WKWebView PNG exporter, and a natural-sort image-to-PPTX helper.
- Standardized image asset handling with relative `images/` package rules, alt/crop/provenance expectations, broken-image export failure, and docs/examples for visual deck delivery.
- Persisted UAC baseline and quality evidence for `dynamic-html-presentations`, including a `ship` judge result with source fidelity 10/10, operational richness 10/10, metadata integrity 10/10, and benchmark readiness 9/10.

## v1.9.5 - 2026-07-09

- Shipped `demo-recorder` as a direct skill for generating Playwright demo plans, complete runnable scripts, run commands, and recording output paths across Codex, Gemini, Claude, and Kiro.
- Fixed UAC expected-output extraction so numbered `Required Output` sections materialize specific descriptor metadata instead of generic fallback outputs.
- Persisted `demo-recorder` UAC quality evidence and baseline metadata, then rebuilt generated surfaces and release inspection docs.

## v1.9.4 - 2026-06-30

- Shipped the SuperCharge `v4.2` adversarial debate uplift:
  - added `/adversarial /debate` and `/adversarial /debate /deep` as nested Bull/Bear/Decider debate modules
  - added `/debate` and `/debate /deep` shortcuts that route through the adversarial module
  - expanded `supercharge /help` and `supercharge /help examples` so every module, debate depth, and common stack is discoverable
- Preserved existing SuperCharge modules exactly outside the intended dispatch, help, and adversarial-debate uplift areas.
- Added focused regression coverage for module preservation, generated surfaces, UAC descriptor boundaries, and the new debate/help contract.
- Bumped the release package version to `v1.9.4`.

## v1.9.3 - 2026-06-21

- Shipped `codebase-health-audit` as a read-only brownfield structural audit skill:
  - added LOC hotspot, god-object, import fan-out, circular import, and conservative dead-code audit phases
  - preserved prior-claim verification, drift trajectory computation, machine-readable audit frontmatter, and slice-ready remediation recommendations
  - kept feature completeness, commit review, and architecture design as explicit companion scopes rather than treating overlap as a blocker
- Updated README, Getting Started, and Examples so the new structural-audit skill is discoverable before generated catalog pages.
- Bumped the release package version to `v1.9.3`.

## v1.9.2 - 2026-06-07

- Shipped the SuperCharge `/basis` module for first-principles cost and complexity accounting across prompts, software plans, research workflows, operations, and general knowledge work.
- Renamed `autosearch` to `auto-research` as a breaking capability rename aligned with the research-loop intent:
  - moved canonical SSOT, generated skill and agent surfaces, resources, baselines, and metadata to the `auto-research` slug
  - updated SuperCharge, UAC, README, Getting Started, examples, CLI reference, and generated catalogs to route measured proof work to `auto-research`
  - added README scenario starters for `/basis`, `/full`, `auto-research`, `converge`, `gitops-review`, and `docs-review-expert`
  - updated deploy behavior so installing `auto-research` prunes stale installed `autosearch` skill, agent, and resource paths for selected CLIs
- Refreshed validation and focused tests for the rename, generated-surface rebuild, Codex agent registration cleanup, and stale install pruning.

## v1.9.1 - 2026-06-07

- Repaired the `eng-report` release after hosted validation exposed generated-state drift:
  - completed the SSOT benchmark contract sections required by strict surface validation
  - rebuilt generated surfaces and metadata so stale `radar` entries are removed
  - updated README, Getting Started, and Examples so `eng-report` is discoverable outside generated catalog pages
  - fixed release-watch version comparison so `VERSION` values with or without a leading `v` match release tags consistently
  - refreshed updater tests and validation evidence for the release-watch prefix normalization path

## v1.9.0 - 2026-06-07

- Shipped `eng-report` — engineering progress report skill for any git repo:
  - Deterministic data layer: `scripts/eng-report.py` gathers all metrics via git, zero hallucination surface
  - Fleet mode: 35-entry config covering Automation SBU repos, groups, teams across ae and ai-platform
  - Two-pass workflow: `--json` for metrics, `--narrative-file` for AI-synthesized narrative
  - Org-scoped author filtering using Home MCP (sync-authors command)
  - Clickable architecture cards, velocity bar modals, contributor Home profile links
  - Index page grouped by Repos → SBU → Groups → Teams → Individuals
  - `configure` wizard with remote auto-clone, org scope setup, ~/.local/bin install
  - UAC quality: source_fidelity 10/10, operational_richness 10/10, metadata_integrity 10/10
  - boundary_clarity 6/10 (manual_review): new capability type vs. established benchmarks; accepted on human review

# Changelog

## v1.8.7 - 2026-06-03

- Shipped two UAC-uplifted capabilities from pending GitLab MRs:
  - added `address-code-review` as the scoped action counterpart to `code-review` for applying selected PR/MR review feedback
  - added `ic-assistant` as a phase-aware Incident Commander process assistant across skill and advisory-agent surfaces
  - refactored `ic-assistant` to be generic by default while preserving the submitted Appian-specific incident runbook as an explicit internal resource
- Preserved the SSOT-first architecture while reviewing stale MRs:
  - rejected stale-base collateral from `!16` and `!23` instead of carrying generated-surface deletions into the branch
  - landed new capability state through UAC apply, preserving canonical SSOT, descriptors, baselines, generated surfaces, and quality-review evidence
  - taught UAC source-fidelity judging to accept exact baseline preservation through a declared bundled resource instead of treating resource splits as prompt dilution
- Updated onboarding and generated inspection views so all 19 skills and 11 advisory agents, including the new capabilities, are discoverable before packaging.

## v1.8.6 - 2026-05-21

- Extended release-watch installs to keep the source checkout current:
  - home installs now write `LOCAL_REPO.env` with the durable source checkout path, branch, and origin remote
  - release acceptance fast-forwards the recorded checkout to the accepted tag when it is clean and safe, then runs the installer from that checkout
  - dirty, detached, unavailable, or non-fast-forwardable checkouts fall back to the clean release mirror without blocking installed updates

## v1.8.5 - 2026-05-21

- Changed scheduled release-watch behavior to auto-update valid releases by default:
  - scheduled runs now check releases, auto-accept agreed immutable release tags, snapshot installed state first, and then run normal sync
  - added `--notify-only`, `--list-snapshots`, and `--rollback previous` for check-only scheduling and revertable installs, with rollback retention pruned to the latest 2 snapshots by default

## v1.8.4 - 2026-05-21

- Shipped the `pitch` capability across generated Codex, Gemini, Claude, and Kiro skill/agent surfaces:
  - added the Shape Up pitch creation, review, scoring, improvement, comparison, audit, bootstrap, and export workflow
  - materialized a repo-resident pitch baseline so future UAC judging has a fidelity oracle for the full SSOT body
- Hardened UAC so strong canonical SSOT bodies are preserved instead of flattened into generic template rewrites:
  - judge/apply now evaluates rich authored markdown directly and treats missing generic headings as review evidence, not an automatic rewrite trigger
  - quality scoring recognizes domain-specific operational sections such as commands, scoring rules, tool boundaries, and export/output contracts
  - added a pitch regression scenario with a base-vs-UAC comparison score to prove UAC is additive without changing the skill purpose
- Fixed install/release-watch edge cases found during reinstall:
  - standalone updater bundles no longer copy stray `.DS_Store` files
  - release-watch mirrors fetch branch refs without all historical tags and then fetch only the agreed latest release tag, avoiding failures from old divergent remote tags

## v1.8.3 - 2026-04-21

- Added daily release-watch support for installed Core-Prompts bundles:
  - introduced canonical `VERSION` and `RELEASE_SOURCE.env` metadata for standalone installs
  - added `bin/capability-fabric update`, `~/update_core_prompts.sh`, release checking, explicit release acceptance, and cron scheduling
  - release checks compare installed state against the latest agreed immutable tag across `origin` and `gitlab` without mutating the active checkout
- Hardened install and packaging contracts:
  - non-repo installs now write `.core-prompts-updater/` plus release-watch metadata for path-agnostic later checks
  - release packages now require `--version` to match `VERSION` and include the updater/release-watch boundary
- Updated docs and tests so the release-watch flow is discoverable from README, CLI help, install help, and maintainer release docs.

## 1.7.2 - 2026-04-17

- Hardened UAC against operational prompt dilution:
  - derived operational baseline scenarios and invariants from rich SSOT bodies so source fidelity fails when a generic template replaces commands, workflow steps, or behavioral guardrails
  - capped downstream metadata and benchmark judges when source fidelity already failed, so template-shaped regressions cannot look release-ready
  - made `uac-import apply` fail closed when the final candidate text regresses the historical canonical baseline
- Added regression coverage and maintainer workflow guidance:
  - added historical `pulse` regression tests that prove the diluted `14045e7` release now fails and the restored body remains acceptable
  - documented dedicated branch and worktree usage for concurrent UAC engine and docs or prompt work

## 1.7.0 - 2026-04-17

- Shipped the `feature-status` capability and closed the UAC baseline-fidelity gap:
  - added the canonical `ssot/feature-status.md`, generated direct skill surfaces, and the release-facing catalog/status updates needed for the new shipped capability
  - hardened UAC baseline materialization and provenance so degraded or synthesized candidate bodies cannot overwrite canonical baseline sources
  - original `feature-status` capability proposal and incoming MR attribution: Ben Kaiser
- Repaired the release regression that dropped `pulse` during the `feature-status` merge sequence:
  - restored `ssot/pulse.md`, the `pulse` baseline, descriptor, generated surfaces, and the 16-skill manifest/catalog contract
  - original `pulse` capability author attribution: Scott Parrish
- Tightened release hygiene after the recovery merge:
  - updated `scripts/smoke-clis.py` so Gemini override-only discovery output is recognized as successful skill discovery instead of a false missing-slug warning
  - added regression coverage for the Gemini override-discovery path and published the corrected `v1.7.0` release artifacts

## 1.4.21 - 2026-04-05

- Promoted the other two essential release lessons into repo-wide rules:
  - updated workflow and maintainer policy so canonical source must be edited before regenerating emitted surfaces, instead of hand-patching generated outputs
  - updated workflow and maintainer policy so build-dependent validation should run serially unless the tooling is known to be race-safe
  - updated maintainer and agent policy so local-install releases should use a dry-run and installed-state comparison before overwriting home surfaces
- Kept the earlier docs-uplift rule intact, so the repo now encodes the essential three together:
  - same-slice docs uplift for shipped behavior and discoverability changes
  - canonical-source-first edits for generated-surface repos
  - serialized release verification plus pre-install dry-run comparison

## 1.4.20 - 2026-04-05

- Promoted docs uplift into an explicit repo-wide release rule:
  - updated `.kiro/steering/docs-governance.md` so shipped behavior or discoverability changes must land with meaningful README, getting-started, and examples updates in the same slice
  - updated `AGENTS.md` and `docs/MAINTAINER-HYGIENE.md` so docs uplift is treated as required release hygiene rather than optional cleanup
  - blocked release-ready claims when onboarding and examples are not uplifted alongside a shipped behavior change
- Corrected the user-facing Mentor tmux guidance that exposed the rule gap:
  - updated `README.md`, `docs/GETTING-STARTED.md`, and `docs/EXAMPLES.md` so users can discover tmux-aware Mentor usage from onboarding and examples instead of only from capability source

## 1.4.19 - 2026-04-05

- Realigned the canonical Mentor Observer Protocol with the already-installed home surfaces:
  - updated `ssot/mentor.md` to use the tmux porcelain commands `tmux-read-main` and `tmux-pane-read --last --stdout` instead of raw `tmux capture-pane`
  - made the observer auto-read triggers explicit for left-pane and terminal-output requests
  - codified that Mentor should read terminal context directly instead of asking the user to copy-paste output
- Refreshed the generated Mentor skill surfaces across Codex, Gemini, Claude, and Kiro so rebuilds, packaging, and installs preserve the same observer behavior already present in home installs

## 1.4.18 - 2026-04-05

- Fixed copy-mode install and deploy completion under the default Homebrew Bash runtime:
  - moved Codex agent registration into `scripts/register-codex-agents.py` so deployment no longer hangs on Bash stdin/heredoc edge cases after copying surfaces
  - updated `scripts/deploy-surfaces.sh` to pass Codex agent slugs as a real argument array before registration
  - included the new helper in packaged release artifacts
- Added regression coverage for populated home-style Codex configs:
  - `tests/test_deploy_surfaces.py` now enforces completion, summary emission, and idempotent managed-agent registration for all-CLI deploys under the default script interpreter

## 1.4.17 - 2026-04-05

- Tightened skill discovery and overlap analysis without widening surface area:
  - shortened and clarified the descriptions for `analyze-context`, `architecture`, `autosearch`, `supercharge`, and `uac-import` so they state both what the capability does and when to use it
  - added clearer boundary and handoff guidance so `autosearch` owns bounded behavioral proof, `uac-import` routes import-time proof needs, and `supercharge` routes proof requests after critique
  - refreshed the generated skill and agent surfaces plus the generated catalog, release delta, and status views
- Hardened manifest fit analysis and smoke reliability:
  - changed manifest role and tag inference to use focused signal text instead of the full SSOT body, reducing false overlap from companion matrices and examples
  - stopped generic shared roles from triggering overlap warnings on their own when tag overlap is effectively zero
  - improved Gemini smoke discovery capture so large discovery output does not truncate into false warnings
- Updated docs and release-facing guidance:
  - documented that `uac-import judge` may escalate to `autosearch` for bounded behavioral proof when structural quality is near the bar but confidence is still weak
  - kept the installed-capabilities-first, UAC-second, repo-tooling-third product order intact across README and reference docs

## 1.4.15 - 2026-04-04

- Fixed Gemini CLI smoke discovery to avoid false missing-skill warnings:
  - `scripts/smoke-clis.py` now captures Gemini discovery output through a regular file instead of a pipe, which avoids partial `gemini skills list` output while preserving the existing probe contract for other CLIs
  - Gemini smoke reports now correctly mark discovery as healthy when the generated skill surfaces are present and discoverable
- Added regression coverage for the discovery capture path:
  - verified `run_probe(..., capture_mode="file")` preserves full output
  - verified the smoke main path uses file capture specifically for Gemini discovery
## 1.4.14 - 2026-04-04

- Reworked the docs and policy split so rules stay machine-readable and user docs stay user-facing:
  - moved durable docs workflow, repo workflow, and agent-behavior policy into `.kiro/steering/`
  - updated `AGENTS.md` to route agents to steering instead of treating maintainer docs as the canonical rule source
  - clarified that maintainer docs are guides and checklists, not the governing policy layer
- Deepened the user-facing onboarding path around current installed capabilities:
  - expanded `README.md` to lead with installed skills and advisory agents, richer expected-output guidance, and transcript-style examples
  - expanded `docs/EXAMPLES.md` to cover every currently shipped skill with concrete asks, expected outputs, follow-up asks, and "why this skill first" guidance
  - refreshed `docs/GETTING-STARTED.md`, `docs/UAC-USAGE.md`, and `docs/CLI-REFERENCE.md` so installed capabilities remain first, UAC stays the intake/uplift layer, and repo tooling stays third
- Tightened docs-governance and release-facing clarity:
  - documented Kiro steering inclusion and rule-writing expectations for this repo
  - clarified the role of generated inspection views such as `docs/CAPABILITY-CATALOG.md`, `docs/RELEASE-DELTA.md`, and `docs/STATUS.md`
  - refreshed docs routing and maintainer hygiene guidance to reduce drift and overlap
## 1.4.13 - 2026-04-04

- Added the `autosearch` capability as a first-class canonical asset:
  - landed `ssot/autosearch.md` with a measurable self-improvement contract, setup guidance, experiment loops, evaluation gates, and promotion criteria
  - generated skill and agent surfaces for Codex, Gemini, Claude, and Kiro
  - bundled capability-owned bootstrap and template resources for goal contracts, scorecards, ledgers, and promotion packets
- Hardened capability intake and emitted metadata fidelity:
  - `uac-import.py` now preserves authored SSOT bodies, frontmatter metadata, and `## Constraints` instead of falling back to flattened summaries
  - repeated judge/apply runs for an existing canonical slug now normalize to safe update behavior instead of self-conflicting
  - generated capability descriptors and bundled `capability.json` resources now carry richer authored constraints and metadata
- Improved deploy and user-facing product surfaces:
  - `scripts/deploy-surfaces.sh` now supports slug-scoped deploys and copies full bundled resource trees instead of only `capability.json`
  - refreshed `README.md` and examples to lead with installed skills and concrete example asks, while keeping `bin/uac` framed as the intake and uplift path
  - added a maintainer hygiene rule to keep README and examples user-facing rather than acronym-first and maintainer-heavy

## 1.4.12 - 2026-04-02

- Added a thin consumer shell generated from canonical metadata:
  - `scripts/build-surfaces.py` now emits `dist/consumer-shell/capability-catalog.json`, `dist/consumer-shell/release-delta.json`, and `dist/consumer-shell/status.json`
  - generated user-facing docs now include `docs/CAPABILITY-CATALOG.md`, `docs/RELEASE-DELTA.md`, and `docs/STATUS.md`
  - release packaging now includes the generated consumer-shell bundle and docs
- Improved contributor visibility in UAC without weakening the canonical landing path:
  - `uac-import.py` now emits rendered SSOT preview, descriptor preview and delta, overlap preview, user-visible impact, and contributor guidance for `plan` and `judge`
  - imported capability metadata now carries additive `version`, `author`, `compatibility`, `supported_agents`, and invocation hints through manifest and generated surfaces
- Hardened validation and operational reporting:
  - added prompt and metadata linting for advisory-only policy boundaries and secret-like literals
  - `smoke-clis.py` now persists report artifacts under `reports/smoke-clis/`
  - strict validation now warns instead of hard-failing when a remote schema refresh is unhealthy but a cached artifact is already available
- Refreshed docs and tests for the new consumer-facing model:
  - updated `README.md`, docs hub, getting-started, CLI reference, and release packaging docs to explain the upstream-plus-consumer-shell split
  - added regression coverage for consumer shell generation, richer UAC previews, validation linting, and smoke-report persistence

## 1.4.11 - 2026-03-22

- Made the canonical manifest content-stable:
  - removed volatile build timestamps from `.meta/manifest.json`
  - removed validation provenance from the tracked manifest so repeated no-op `build` and `validate` runs no longer dirty git
  - kept `.meta/manifest.json` focused on canonical SSOT inventory and generated artifact mapping
- Moved volatile run evidence into ignored reports:
  - `scripts/build-surfaces.py` now writes build provenance under `reports/build-surfaces/`
  - `scripts/validate-surfaces.py` now writes validation provenance under `reports/validation/`
  - no-op manifest writes are skipped when canonical content has not changed
- Added regression coverage and updated docs:
  - added a manifest stability test proving repeated build/validate runs keep the tracked manifest byte-stable
  - updated architecture and CLI reference docs to explain the manifest/report split

## 1.4.10 - 2026-03-22

- Hardened Codex agent registration during install and deploy:
  - taught `scripts/deploy-surfaces.sh` to remove stale duplicate managed `[agents.<slug>]` stanzas anywhere in `config.toml` before writing the canonical Core-Prompts managed block
  - made repeat installs idempotent so managed agent registration stays singular instead of accumulating duplicate entries over time
  - preserved unrelated custom agent registrations while cleaning only the managed Core-Prompts agent set
- Added regression coverage for installer hygiene:
  - verified repeated Codex deploy/install runs do not duplicate managed agent stanzas
  - verified legacy duplicate managed stanzas are cleaned up while unmanaged custom config remains intact

## 1.4.9 - 2026-03-21

- Clarified the default usage model for Core-Prompts:
  - updated `README.md` to state that the primary way to use Core-Prompts is through the skills already deployed into the CLI
  - repositioned repo, UAC, and Capability Fabric flows as the advanced maintainer and authoring layer rather than the default entrypoint
  - updated `docs/README.md` and `docs/GETTING-STARTED.md` so the first path is using deployed Core-Prompts, with repo build and release workflows clearly presented as secondary

## 1.4.8 - 2026-03-21

- Reworked the top-layer documentation to explain the user value more clearly:
  - rewrote `README.md` around prompt drift, prompt weakening, trust loss, and reusable capability value instead of leading with internal architecture terms
  - updated `docs/README.md` to route readers by intent and audience instead of only by doc category
  - upgraded `docs/GETTING-STARTED.md` to explain what success looks like, why the workflow is worth doing, and where to go next for exact technical depth
- Preserved technical and maintainer depth while improving onboarding:
  - kept the deeper developer and maintainer docs in-repo and linked them more clearly
  - kept the skills-only direct-surface model and baseline-source model consistent across the edited docs

## 1.4.7 - 2026-03-21

- Shipped the historical-baseline and skills-only standardization slice:
  - moved the fidelity baseline oracle from commit-only references into repo-resident baseline sources under `sources/ssot-baselines/`
  - taught UAC quality and descriptor generation to persist historical baseline metadata and validation matrices across canonical descriptors and bundled capability resources
  - removed the remaining generator compatibility logic for direct `commands/` and `prompts/` targets so direct exposure stays standardized on `skills/<slug>/SKILL.md`
- Tightened deploy and validation guarantees:
  - added regression coverage proving deploy/install do not create `.gemini/commands`, `.claude/commands`, `.codex/prompts`, `.kiro/prompts`, or `.agents/*` direct-surface paths
  - kept deploy/install copy-only and verified the generated surface set remains skill-first for all supported CLIs
- Reworked operator and maintainer docs to match the current repo state:
  - promoted the `bin/uac` and `bin/capability-fabric` wrappers as the preferred entrypoints
  - clarified the direct-surface standard, baseline-source model, and release order across `README.md`, `docs/README.md`, `docs/CLI-REFERENCE.md`, `docs/UAC-USAGE.md`, `docs/CAPABILITY-FABRIC.md`, and `docs/RELEASE-PACKAGING.md`
  - aligned contributing guidance with the current build, validate, deploy, and packaging workflow

## 1.4.6 - 2026-03-20

- Raised the SSOT contract bar across the full catalog:
  - enforced a repo-wide contract requiring purpose, primary objective, workflow contract, boundaries, invocation hints, required inputs, required output, examples, and an evaluation rubric or scorecard-equivalent for every canonical SSOT entry
  - strengthened `architecture`, `mentor`, `threader`, and `resolve-conflict` to meet that contract without stripping their specialized operating instructions
  - added clearer companion-capability routing so direct skills and advisory agents hand off cleanly instead of overreaching
- Hardened prompt and orchestration quality after the `v1.4.5` release:
  - restored and strengthened the rich operational sections in `code-review` and `resolve-conflict`
  - added stronger contract and routing layers for `analyze-context`, `uac-import`, `threader`, and `mentor`
  - rebuilt generated skill and agent surfaces across Codex, Gemini, Claude, and Kiro to match the stronger SSOT bodies
- Improved validation reliability and future quality gates:
  - extended canonical-source validation from a benchmark subset to all SSOT entries
  - taught the validator to recognize workflow and example equivalents such as `Workflow Contract`, `Resolution Process`, `Example Invocation Patterns`, and `Usage Examples`
  - fixed the metadata walk in `validate-surfaces.py` so transient filesystem races no longer cause flaky strict-validation failures
  - added regression coverage for the validator fallback path

## 1.4.4 - 2026-03-18

- Shipped the capability uplift recovery slice:
  - reworked `docs-review-expert` into a true `both` capability with skill and advisory agent surfaces
  - added `gitops-review` as a new `both` capability for repo hygiene, CI, merge, packaging, tag, and release gates
  - rewrote the weak SSOT bodies for `supercharge`, `analyze-context`, and `converge` to match the benchmark-grade contract used by `architecture`, `code-review`, `testing`, and `uac-import`
- Hardened UAC landing quality:
  - added machine-readable capability templates for `skill`, `agent`, and `both`
  - added benchmark-readiness scoring, scorecards, and apply-block behavior for weak candidates
  - added validator coverage for malformed multi-frontmatter SSOT files
- Hardened schema-cache refresh behavior:
  - strict validation now tolerates transient upstream doc timeouts when a previously healthy cache snapshot is available
  - refreshed the schema cache and verified strict validation, smoke checks, and full pytest coverage before release

## 1.4.2 - 2026-03-18

- Fixed portable capability metadata for repo-local SSOT sources:
  - canonical descriptors and `.meta/manifest.json` now persist repo-relative source refs like `ssot/architecture.md`
  - bundled `capability.json` resources no longer embed build-machine absolute SSOT paths
- Added guardrails so the regression fails fast:
  - strict validation now rejects absolute local source refs in persisted capability metadata
  - source-reference portability is now documented in repo policy and technical docs
- Rebuilt generated surfaces and reran home install so installed CLI resources match the portable metadata policy

## 1.4.0 - 2026-03-17

- Shipped the Capability Fabric broad release slice:
  - added UAC quality-loop documentation and clarified `judge`, `apply`, `deploy`, and `package` boundaries
  - promoted `architecture` to a dual-surface capability with advisory artifact-writer agent surfaces
  - normalized descriptor display names, summaries, and high-priority consumption hints
  - added orchestrator-facing contract and release-packaging docs
  - tightened smoke-test semantics around surface-aware discovery

## 1.3.1 - 2026-03-13

- Hardened install/deploy behavior for partial CLI environments:
  - removed the Bash 4+ `mapfile` dependency from `scripts/deploy-surfaces.sh`
  - verified copy-only deployment works under macOS system Bash
  - kept non-strict mode as a safe no-op when selected CLIs are unavailable
- Added deployment/install integration coverage for:
  - no-CLI, partial-CLI, and strict missing-CLI scenarios
  - Codex agent registration boundaries
  - wrapper parity between `scripts/install-local.sh` and `scripts/deploy-surfaces.sh`
- Updated docs to ship and explain the new SSOT skills:
  - `code-review`
  - `resolve-conflict`
  - clarified that both remain skill-only surfaces and are not Codex sub-agents

## 1.3 - 2026-03-11

- Shipped controlled extension re-entry for the Local Intent Sanitizer milestone:
  - shared fail-closed extension contracts and boundary gates
  - deterministic URL ingestion with canonical normalization, explicit URL policy, immutable snapshots, and provenance propagation
  - simulate-first controlled execution with exact approval contracts, closed executor registry mapping, deterministic journal evidence, idempotency replay, and hermetic adapter behavior
- Added real public source validation coverage:
  - accepted prompt/spec-style raw URL path through Phase 6
  - rejected non-intent-bearing raw URL path before execution surfaces
- Added `scripts/run-url-e2e.py` so one URL can be run through ingest, summary, uplift, routing, Phase 4, Phase 5, and Phase 6.

## 0.2.6 - 2026-03-03

- Anonymized local/private absolute paths in docs and prompts:
  - replaced user-specific paths with `<repo_path>/Core-Prompts` placeholders
  - replaced `/tmp/llm-home` examples with `$HOME/tmp/llm-home`
  - normalized AGENTS source path to `ssot/`
- Reworked root `README.md` structure:
  - value-first opening statement
  - full examples with expected outputs for each core skill
  - installation section after examples
  - additional links section at the end
- Reduced repository-structure detail in `README.md` to keep the page user-facing and outcome-focused.

## 0.2.5 - 2026-03-03

- Rewrote root `README.md` to be prompt-first and more approachable:
  - stronger product-style intro and value framing
  - quick install path and AI handoff block
  - expanded prompt-centric examples
- Added documentation navigation hub: `docs/README.md`.
- Added full run examples page for each core prompt: `docs/EXAMPLES.md`.
- Updated technical docs routing:
  - `docs/GETTING-STARTED.md` now links to examples
  - `docs/README_TECHNICAL.md` now includes examples in start-here paths

## 0.2.4 - 2026-03-03

- Added Codex true sub-agent generation and registration flow:
  - build now emits `.codex/agents/<slug>.toml` for SSOT entries marked `kind: agent` or `role: agent`
  - deploy now registers managed `[agents.<slug>]` entries in `<target>/.codex/config.toml`
  - validation now enforces `codex_agent` artifacts only for SSOT agent entries
- Marked `mentor`, `converge`, and `supercharge` SSOT entries as `kind: agent`.
- Added docs evolution prompt system under `docs/prompt-pack/`:
  - one master orchestrator prompt
  - modular prompts A-E plus adversarial ship gate prompt F
  - operator guide for together vs modular usage
- Added technical docs structure for progressive disclosure:
  - `docs/README_TECHNICAL.md`
  - `docs/GETTING-STARTED.md`
  - `docs/ARCHITECTURE.md`
  - `docs/FAQ.md`
  - `docs/ASSETS/README.md`
- Updated root and CLI reference docs to surface the new docs architecture and prompt-pack entry points.

## 0.2.3 - 2026-03-03

- Updated `analyze-context` memory location to `.analyze-context-memory/` (project root) in SSOT and all generated surfaces.
- Updated docs to call out the `analyze-context` memory folder convention.

## 0.2.2 - 2026-03-03

- Enforced no-symlink deployment policy in `scripts/deploy-surfaces.sh`:
  - deployment never creates symlinks
  - if destination file is a symlink, the symlink path is unlinked and replaced with a regular file copy
- Converted `scripts/install-local.sh` into a copy-only wrapper around `scripts/deploy-surfaces.sh`.
  - link mode is removed and now errors if requested
- Added explicit deployment policy to `.meta/surface-rules.json` (`deployment_policy`).
- Updated docs (`README.md`, `docs/CLI-REFERENCE.md`) to document symlink replacement behavior.

## 0.2.1 - 2026-03-02

- Normalized generated Kiro agent resource URIs to root-style skill references:
  - `file://.kiro/prompts/<slug>.md`
  - `skill://.kiro/skills/<slug>/SKILL.md`
- Extended deploy script with custom destination root support:
  - `scripts/deploy-surfaces.sh --target /path`
- Added `docs/CLI-REFERENCE.md` with:
  - per-CLI discovery checks
  - required settings and behavior notes
  - Kiro agent field explanations and resource conventions
  - release/deploy validation flow
- Added `scripts/package-surfaces.sh` for deterministic release packaging (`tar.gz` + `zip`).
- Updated `README.md` and `CONTRIBUTING.md` to link CLI reference and packaging workflow.

## 0.2.0 - 2026-03-02

- Added `scripts/deploy-surfaces.sh` for copy-only global deployment to:
  - `gemini`, `claude`, `kiro`, `codex`, or `all`
- Added deployment flags:
  - `--cli gemini|claude|kiro|codex|all`
  - `--target PATH` (custom destination root; default `~`)
  - `--dry-run`
  - `--strict-cli`
- Deployment behavior is now documented as:
  - no deletes
  - no symlink creation
  - overwrite existing files in place (`cp -f`)
- Updated README and CONTRIBUTING to use `deploy-surfaces.sh` as the primary deployment path.

## 0.1.0 - 2026-03-02

- Initial bootstrap from SSOT sources.
- Added root repository docs and Apache-2.0 license.
- Added generated surfaces for:
  - `.codex/skills`
  - `.gemini/commands`
  - `.claude/commands`
  - `.kiro/prompts`
  - `.kiro/agents`
- Added build/validation tooling and CI workflow.
