## 3.1.0 – 2026-12-26

- New skills: `mantra-story` for films and talks, `mantra-post` for social media, and `mantra-research` for questions that need outside sources. `mantra-writing` has a guide for a README.
- Renamed: `migrations` is `mantra-migrations`, and `slop-check` is `mantra-antislop`. Run `./install.py` again. It removes the links with the old names.

## 3.0.0 – 2026-12-26

Breaking. galdr is now text only: `mantra.md`, skills, two agents and `install.py`. It is no longer a Claude Code plugin.

- Removed: the plugins `galdr` and `galdr-extras`, all their skills (`galdr`, `shape`, `prove`, `debug`, `review`, `handoff`, `go-engineering`, `senpai`), the browser review page and `SCOPE.md`.
- [senpai](https://github.com/nyelonong/senpai) does the browser review now, and has its own skill.

If you have the plugin, it gets no more updates. Remove it in Claude Code, then follow the README:

```
/plugin uninstall galdr@nyelonong
/plugin uninstall galdr-extras@nyelonong
/plugin marketplace remove nyelonong
```

Leave out the second line if you did not install `galdr-extras`. If you used `npx skills add`, remove the old skills with `npx skills remove`.
To stay on the old version, use commit `4a6bd19`.

## 2.5.0 – 2026-11-25

- The review gate runs the installed `senpai` binary when `command -v senpai` finds it, and the bundled Python client only when it does not. One unit or document uses one client for every gate command. Both write the same ledger format.
- `galdr-extras` 1.1.0 adds the `senpai` skill, copied from the senpai repository. New `testing/senpai-skill-sync-test.sh` fails when the copy drifts.

## 2.4.0 – 2026-11-23

- New opt-in plugin `galdr-extras` 1.0.0 in the same marketplace, with `go-engineering`: Go design, errors, context, concurrency and testing rules, plus references for concurrency, network resilience, circuit breakers, observability and diagnostics. Install it with `/plugin install galdr-extras@nyelonong`. galdr loads it on its own when it is installed.
- `skills/galdr/references/migrations.md`: foreign keys default to `RESTRICT` or `NO ACTION` on delete; where a foreign key cannot exist, name the application check that replaces it; search for copies of the same SQL.
- pack-lint checks the skills under `plugins/*/skills/` for frontmatter, references, trailing newlines and project tokens. Its one-hop check now also catches a reference that names a sibling reference by file name. 8 new fixtures, 30 in total. `publish.sh` ships `plugins/`.

## 2.3.0 – 2026-11-23

- galdr chooses one of three commit routes at each closeout: Commit (the default, no question), Ask (a decision outside the plan changes a contract, a visible behavior or stored data, or a risk needs your acceptance) or Gate (browser approval, when a defect can lose data, change stored data through a migration, weaken security or auth, or touch an authority boundary, or when you asked). The stricter route wins.
- The browser approval gate now also runs when galdr picks the Gate route, not only when you ask.
- The per-skill line limits and the 7,400-word pack limit are gone. The 120-line cap per reference file and the 400-token cap on descriptions stay. pack-lint drops its budgets family and its 3 fixtures; 22 fixtures remain.

## 2.2.0 – 2026-11-18

- galdr never rewrites pushed history and never forces a push.
- Silence, a tool permission, auto mode or "continue" is not approval of scope. New scope still needs a new approval.
- After a context compaction, galdr reads the state (status line, `git status`, recovery folders) before it continues, the same as when it resumes earlier work.
- galdr asks before it deletes or overwrites data, or writes to a shared environment such as a shared development database. A throwaway local database needs no question.
- Safeguards: galdr never weakens validation, data-loss protection, security, privacy, authentication, authorization, accessibility, a stated requirement or a repository check to make a change pass.
- The line budget for `skills/galdr/SKILL.md` is now 155. A sentence that repeated `prove` §5 (where a repository's checks come from) is gone from `galdr`.

## 2.1.0 – 2026-11-15

- Corrections become checks: when you correct galdr, or a finding can happen again, it proposes the check that stops it (an API or structure change, a lint rule, a type, a test) before a line in `CLAUDE.md` or `AGENTS.md`. It counts the existing occurrences and adds the check only when you approve.
- New code does not copy, share or call a workaround, a deprecated API or a suppressed rule that galdr finds in the code. galdr reports it.
- `prove`: a change that a user can see is proven on the real application, with a screenshot, a recording or the output linked in the report. A rule that must hold for all inputs uses a property-based test when the repository has the library.
- `review`: a comment that tells why a workaround is acceptable is a finding against the workaround.
- The word budget for all skills and references is now 7,400.

## 2.0.2 – 2026-11-15

- Bug playbook: a one-task fix that needs independent review (for example a security, data or concurrency fix) now gets a plan file. Only other one-task fixes record the cause and evidence in the report alone.
- `prove`: to confirm a flaky test, galdr reruns only the smallest set of tests that shows it, and stops when the result is clear.

## 2.0.1 – 2026-11-14

- `galdr` loads the installed skill for the main language of the work before any design or edit.
- Plan approval, "approved" or "continue" is no longer a go to merge, push, open a PR or deploy. galdr asks for that action by name.
- `prove`: a test that passes and fails without a code change is a finding. galdr runs it a few more times, reports it, and fixes it in the same change only when it blocks that change's proof.
- `review`: findings are resolved once, then one focused follow-up review. A new serious problem after that needs a new decision or the user.
- New `agents/reviewer.md`: the independent reviewer that `review` and closeout use. It has no tool that writes files. Its rule against writes through the shell is an instruction, because tests showed that `permissionMode: plan` does not block a subagent's shell writes.

## 2.0.0 – 2026-11-14

Breaking. One proof skill, closeout of each logical unit, and an ASD-STE100 voice.

- `prove` replaces `tdd` and `verify`. It holds test-first for bugs, a named proof for new behavior, the four test kinds (unit, integration, contract, smoke), checks found from CI then scripts then `CLAUDE.md`/`AGENTS.md`, per-language default checks, and fresh evidence before "done".
- `galdr` closes out each logical unit itself: it decides how deep to review and whether the change needs an independent reviewer, from the defect the change can cause, and states the decision in one line. It commits each unit after its closeout, without internal IDs, AI attribution or `Co-Authored-By` lines.
- `review` blocks when it judges independent review necessary and no reviewer is available, ranks findings P0/P1 (block) and P2 (optional), checks beyond the diff, and loads the installed skill for the code's language.
- Plans: a clear routine change needs no plan file; other plans stay local and uncommitted unless the repository commits them. The plan format names its diagram kinds and adds a Risks line.
- Repository sync on entry, safe resume (no repeated write with an unknown result), schema design rules, and an optional read-only architect in `shape`.
- Voice: ASD-STE100 Simplified Technical English. All skill text passes an ASD-STE100 linter with zero hard findings.
- Word cap 7,200 for the six skills and their references.

Migration:

| 1.x | 2.0 |
|---|---|
| `/galdr:tdd`, `/galdr:verify` | `/galdr:prove` |
| Review only through `/galdr:review` at the end | `/galdr` closes out each unit; `/galdr:review` for an explicit review or the browser gate |
| Commit after each test loop | Commit each logical unit after its closeout |
| Plan file for every change | No file for a clear routine change; other plans local and uncommitted by default |

## 1.1.0 – 2026-11-14

Plan first, a named proof for every change, test-first for bugs.

- `tdd`: the Iron Law (no production code without a failing test first) now covers bug fixes, regressions, and changes the user asks to be test-first. New behavior names its proof before coding, gets tests written from the requirement at a public boundary (before or alongside the code), and must show each new test can fail once.
- README, banner, site and manifests lead with plan-first and proof-first instead of test-first.

## 1.0.1 – 2026-11-14

- One document per piece of work: `shape` writes the goal, constraints and decisions into the plan file instead of a separate spec, `/galdr` adds the tasks to the same file, and the user approves it once. `docs/specs/` is no longer written.
- New plan format (`skills/galdr/references/plan-format.md`), taken from real plans: one status line with where the work is and `next:`, a header naming repo and parent plan, Design with a pieces table, Decisions with why and trade-off, Before-building checks with their effect, Releases for staged work, Tasks with a proof each, a Review section, and a dated Progress log holding the `EV` lines.
- Plugin icon (`.claude-plugin/icon.png`, the galdr G mark from the site); `claude plugin validate --strict --profile directory` now passes.
- README banner redrawn in the site's style with the 1.0 flow (shape, plan, build, verify, review, handoff), as a PNG so it renders the same everywhere.

## 1.0.0 – 2026-11-14

Breaking: galdr is now 7 skills (from 22), with no always-on hook.

- New `galdr` entry skill (`/galdr`) with five playbooks: investigate, feature, bug, refactor, prototype. Investigate is the default for questions and critiques.
- New question budget: facts are settled by reading or running, at most 3 questions before a plan or spec, and the simplest design by default.
- New finish-the-action rule: an action the user approved is carried out, never handed back; approval covers that action only.
- `review` gains the browser approval gate (in `skills/review/`), the comments-are-guilty keep list with KEEP/KILL/RESHAPE/OPEN, and simplest-structure and async-ownership checks.
- `verify` gains the evidence ladder (said, cited, reasoned, ran, reproduced), evidence reuse, look-beyond-the-diff, and the document audit from `verify-doc`.
- `tdd` gains test isolation: unit tests use no network, real clock, Docker, credentials or databases.
- `handoff` replaces `continue`: a brief a fresh session can act on, a report back, and a Review fixes loop.
- State lives in one plan file per piece of work; `memory.md`, `memory-progress.md` and `docs/agents/galdr.md` are no longer read. Repo commands come from the repo's `CLAUDE.md` or `AGENTS.md`.
- New `SCOPE.md` and `.out-of-scope/`: changes need an observed failure and must fit the word budget.

Migration:

| 0.x | 1.0 |
|---|---|
| `/galdr:route`, `/galdr:using-galdr` | `/galdr` |
| `/galdr:plan`, `/galdr:waves`, `/galdr:branches` | `/galdr` feature playbook (thorough mode for subagents) |
| `/galdr:prototype` | `/galdr` prototype playbook |
| `/galdr:rearchitect` | `/galdr` refactor playbook |
| `/galdr:verify-doc` | `verify` (document audit) |
| `/galdr:council` | `/galdr:review` independent reviewer |
| `/galdr:continue` | `/galdr:handoff` |
| `/galdr:core`, `~/.claude/galdr/enabled` | removed; no hook to enable |
| `/galdr:backlog`, `/galdr:retro`, `/galdr:doctor`, `/galdr:setup`, `/galdr:usage-bridge`, `/galdr:authoring` | removed |
| `/galdr:shape`, `/galdr:tdd`, `/galdr:verify`, `/galdr:debug`, `/galdr:review` | unchanged names, shorter bodies |

## 0.21.1 – 2026-08-14

- `publish.sh`: the shippable subset now carries `carriers/` and `galdr-core.md`. Both were omitted, and `scripts/core-install.sh` ships and reads them, so `/galdr:core install codex` and `install antigravity` were silent no-ops in every published release up to and including 0.21.0. Covered by a new `publish-site-test.sh` case, 4 cases to 5.

## 0.21.0 – 2026-08-14

- `authoring`: the body/reference decision is now a written rule. §Two-loads accounting gains the criterion (a section that fires on every run stays in the body), an exhaustive carve-out (Iron Law, hard prohibition, rationalization table, or a halting step stays however conditional it reads), a three-verdict screen on whether branches are mutually exclusive, co-firing, or independent per-run booleans, and a 20-line floor derived from what a new reference file costs. §One-level-deep references gains the pointer-trigger rule and what a moved section does with its inbound and outbound references.
- `pack-lint`: new eleventh family `reference-size` caps every `skills/*/references/*.md` at the row in `docs/agents/galdr.md` §Reference budget, currently 120 lines. A missing or unparseable section is itself a violation, so the check fails closed. The cap cannot live in §Line budgets, where family 1 lints every row against a real file and a glob scope reports a stale row.
- `testing/protocol.md`: a spot-check now loads the SKILL.md plus any reference whose trigger the probe fires, and the evidence format carries a `refs=` field naming the paste set or `refs=none`.
- `review`: the Standards smell list grows to 12 with **Comments**. Silence is the default, and a comment earns its place only where a reader would otherwise misread the intent or revert the code. New `skills/review/references/comment-placement.md` carries the per-level placement table (file, declaration, member, function body) and is pasted into the Standards subagent whenever a diff touches comments. Budget 160 → 170.
- Scope note: six review rounds tested applying the body/reference rule across the pack. Every relocation set collapsed, the last on the carve-out this release adds, so the rule cycle relocated no skill body and created no reference file; it governs future edits. The one reference file this release ships, `comment-placement.md`, belongs to the `review` change above, which predates that rule.

## 0.20.0 – 2026-08-13

- **bootstrap** §5 Voice gains **Handoff**: a reply that changed a repo ends with what
  changed, one line per file, and a numbered **Next** of what the user does. Neither block
  is dropped because it was said earlier in the reply.
- **bootstrap** §5 trimmed from 51 lines to 46. Out: the table column and cell-width caps,
  the bold-placement rule, the diagram-type enumeration, and the per-phase progress line.
  The **Mode** block folds into **Scope** as one clause. Standing context drops ~96 tokens.
- **bootstrap** §5 no longer bans emoji outright. The old rule contradicted `waves`, which
  mandates a ⚠️ escalation marker on every `blocked` and `needs-decision` status. An emoji a
  skill's output contract requires is no longer treated as decoration.
- **bootstrap** §5 **Questions** no longer fires on every task past one step. The prompt
  format still applies when a question is asked; it is no longer a trigger to ask one.

## 0.19.0 – 2026-08-12

- **bootstrap** §5 Voice grows from a four-sentence paragraph into a full output spec:
  scope, mode, shape, instrument voice, diagrams, length, evidence, questions, pushback,
  error handling, and how the spec itself is changed. It now states what an answer looks
  like, not only the tone to write it in: verdict first then diagram then detail, a
  ten-line budget counting prose and bullets with fences, tables and citations free, and a
  drawing wherever three or more parts have a relationship.
- **bootstrap** §6 Precedence names `AGENTS.md` alongside `CLAUDE.md` at equal rank, with
  an explicit instruction to stop and ask where the two disagree with each other. Neither
  outranks the other, and `AGENTS.md` appeared nowhere in the pack before this.
- Line budget for `hooks/bootstrap.md` and `galdr-core.md` raised 60 to 95 to hold the
  expanded section. The standing-context estimate moves from roughly 2,000 to 2,400 tokens.
- `carriers/codex.md` and `carriers/antigravity.md` re-synced to the new §0 to §6 block.

## 0.18.0 – 2026-08-12

- **`branches`** opens the finish procedure with `git fetch origin`. Every claim the
  procedure produces about merge state, divergence, or whether a commit exists is judged
  against `origin/*`; a local ref is stale by default. `fetch` and `origin/` appeared
  nowhere in the pack before this.

## 0.17.0 – 2026-08-07

- `review`: new "Reviewers are read-only" section, both review subagents report
  findings only and never edit or fix code; a fix belongs in the implementation
  lane; any change made after a review invalidates that verdict, and a fresh review
  is required before acting on it; the parent owns the fix and the re-review. Line
  budget 150 → 155 (the added section, at 147/150, would otherwise overshoot).
  Scenario `reviewers-are-read-only` added to `testing/scenarios/review.md`.
- `review`: new "Primary model assumption" section, architecture, review, and
  acceptance assume the session runs at the top model; before a final verdict, if the
  session model cannot be confirmed at top, ask the user rather than assuming it, and
  surface a downgraded session as lower-confidence instead of hiding it. Line budget
  155 → 160. Scenario `primary-model-assumption` added to
  `testing/scenarios/review.md`.

## 0.16.0 – 2026-08-02

- **`council`**, the 21st skill: user-only (`disable-model-invocation: true`), a consult
  that puts one written question to four members (The Architect, The Skeptic, The
  Pragmatist, The Researcher) who answer in parallel and blind, then run again holding
  all four round-1 answers to critique each other and either revise or explicitly hold.
  The main session synthesizes: one recommendation, every disagreement that survived
  round 2, and what all four assumed without checking. Two fixed rounds, eight
  dispatches. Members are read-only (search only, no write/edit/commit); only the
  Researcher gets web search. With no parallel dispatch mechanism available, council
  reports that and stops rather than simulating the four members itself. Output is one
  synthesis in conversation plus a single `COUNCIL [<topic>] <question> → <recommendation>
  (dissent: <member> | none)` ledger line; no spec, no plan, no file.
- per-repo config: `docs/agents/galdr.md` gains a `skills/council/SKILL.md` line-budget
  row and a `council: top` §Models activity row.
- `using-galdr`: skill count corrected 15 → 21 (stale for several releases), council
  added to the user-only list, and two disambiguation bullets added (council vs shape,
  council vs review). Line budget moved 60 → 70: the file sat at exactly 60 of 60 and the
  new bullets forced an unrelated line over budget.
- README: skills badge and four prose counts moved 20 → 21, and the skills tables gained
  rows for `council`, `doctor`, and `retro`. `doctor` and `retro` shipped in 0.13.0 and
  had never been listed, so the tables had been showing 18 of 20.

## 0.15.1 – 2026-07-25

- README accessibility for new visitors: tagline rewritten in plain English,
  new "Who is this for" section (5 pain-point bullets), "Why I built this"
  rewritten problem-first, real wave-gate output block added to the
  "idea to merged branch" example, "Under the hood" links to skills/ and
  testing/, skill count 18 -> 20 in three places, "pack" -> "methodology"
  for consistency.
- LICENSE: MIT, added to the repo and to publish.sh's FILES array so it
  syncs to the public mirror.

## 0.15.0 – 2026-07-25

- **Unified Spec Recap**: Added a unified Spec Recap to the `branches` finish procedure, replacing standalone walkthroughs with a consolidated recap of all wave tasks, spec compliance, and quality verification.
- **Wave Recap Trigger**: Updated `waves` skill to trigger the final wave Spec Recap at plan completion.

## 0.14.0 – 2026-07-24

- `release.sh`: dev-only, repo root, the whole release sequence behind five
  preflight checks (clean working tree; version consistency read from the
  branch's own files across plugin.json, the README badge, and the CHANGELOG
  heading; tag-collision, local and origin; main-not-diverged; the full gate
  suite) then, unless stopped, ff-merge, a post-merge re-gate, an annotated
  tag, a push, `./publish.sh`, and a bookkeeping reminder. `--preflight` runs
  every check and stops before any mutation, exit 0. Proven by an 11-fixture
  TDD harness (`testing/release-test.sh`), each fixture a disposable mktemp
  dev repo plus bare origin, never touching the real repo or its remotes.
- `usage-bridge status` subcommand: `scripts/usage-bridge.sh status` reports
  three fixed lines (installed, cache, original statusline) and exits, never
  reading stdin. `/galdr:doctor` check 5 now reports the real install state
  through this subcommand; the doctor script itself is unchanged.
- the 5 retrieval spot-checks owed since the auto-effort revert cycle are
  cleared: all 5 run clean-room per `testing/protocol.md` §2 (fresh subagents,
  no path-based rule injection), 3 passing first-pass and 2 on a fresh re-probe
  after a narrower first reading.

## 0.13.0 – 2026-07-24

- `/galdr:doctor` + `scripts/galdr-doctor.sh`: a wiring diagnostic, 6 checks
  (enabled-flag, hook-registered, emission, version, usage-bridge, repo-config),
  exit 1 only when wiring is genuinely broken (a FAIL), exit 0 on OK-only or
  ADVISE/N/A-only runs; the script never remediates, every non-OK detail line
  names the exact fix command for the user to run. Proven by an 8-fixture TDD
  harness (`testing/galdr-doctor-test.sh`), each fixture a fresh `mktemp -d` tree,
  never touching the real `$HOME` or plugin root.
- backlog `list` action gains an OVERDUE aging flag: an Open item ages when its
  target provably lies in the past, a version target against the repo's version
  source (`plugin.json`, else the newest semver git tag) at target ≤ current
  version, or a date target before today; free-text targets ("later", "only if
  ever needed") and version targets in a repo with no version source are
  exempted, never flagged. The flag marks the listing line
  `OVERDUE (target <t>, now <v>)` and never edits or auto-resolves the item.
- `/galdr:retro`: reads `memory-progress.md` and `memory-progress-archive.md` back
  in aggregate across closed cycles and reports five metric families (tier
  escalations, review verdicts, trust gap, interruptions, spend), proposes at
  most 3 recommendation-first tunings each naming its exact target line, and
  applies nothing to the repo or its config on its own.
- `branches` finish now proposes running `/galdr:retro` on the fresh ledger at a
  `RELEASED` closeout, a proposal in the report only, never auto-run.
- roster: 18 → 20 skills (`doctor`, `retro`).
- auto (model, effort) tiering removed, one release after it shipped in 0.9.0. Three reasons, in the order they hurt: dispatches were rejected over their effort value, the tier defaults picked worse effort levels than the session dial would have, and the surface it added (a config suffix, three ledger fields, a fourth ladder rung, a rejection-fallback rule, and a per-mechanism support table) cost more to carry than it returned. The session's own `/effort` dial governs every dispatch again.
- `docs/agents/galdr.md` §Models rows go back to `tier → model`. A row that still carries an `@ <effort>` suffix from an older config is read by ignoring the suffix: no error, no warning, no migration pass. `setup` drops it the next time it rewrites the section.
- the escalation ladder is `mechanical → standard → top` with a uniform three-attempt budget at every tier: retry, then escalate one tier and retry once, or retry at the same tier when already at `top`. Every runtime reads it the same way; the `top@max` rung and its no-effort-runtime carve-out are both gone.
- the dispatch WIP line carries `tier=` and `model=` only, and `attempt=` EV lines carry the tier with no effort suffix. The effort-rejection EV line is removed with the rule it recorded.
- `plan`'s per-task override is `**Model tier:** <tier>`, only when it overrides the default.
- kept, with only the effort half dropped: `shape`'s independent spec-review dispatch, and activity rows in §Models. The row reads `spec-review: top` and resolves through the top tier's model.
- `setup`'s confirm step no longer flags suspect (model, effort) pairings; the check existed only for effort.

## 0.11.0 – 2026-07-24

- `testing/pack-lint.sh`: a self-lint gate for the pack, 10 families (budgets, carrier-identity, markers, canon-strings, project-tokens, frontmatter, refs, trailing-newline, em-dash, badges), exit-coded (0 clean, 1 on any violation), report-all (every violation printed in one run, not just the first).
- `testing/pack-lint-test.sh`: a 22-fixture harness proving the linter itself, TDD red-first per family (a fixture seeds the violation, the family's check must catch it; a clean fixture must pass).
- canonical `## Line budgets` table added to `docs/agents/galdr.md`: single source for every SKILL.md budget plus `hooks/bootstrap.md` and `galdr-core.md`, 20 rows; gates rewired to run the one `pack-lint.sh` command instead of the prior scattered checks.
- decision 13: `disable-model-invocation: true` sanctioned as an optional third SKILL.md frontmatter key (alongside `name` and `description`), caught live by the linter's own first real run against the pack.
- em-dash sweep across the 13 pre-0.10 smoke sheets, and a core trailing-newline fix, both closing violations the new linter surfaced.

## 0.10.0 – 2026-07-24

- two-level park: soft (waves' pre-dispatch budget guard: stop before the next dispatch, in-flight work finishes) and hard (continue §6: flush in under two minutes, never wait), resolving the standing contradiction between waves' "in-flight dispatches always finish" rule and continue's under-two-minutes target.
- ledger-scan crash detection: continue §3 gains a file-order scan before acting on any `next:` line: a WIP line with no closure later in the file means the previous session died unplanned and crash recovery runs first; a clean park still leaves zero open WIP, so normal resume is unaffected.
- crash recovery: continue §9: recovers from the ledger and git alone (no transcript salvage), classifies each open dispatch from its own recorded base sha and scope paths, commits a dirty tree as `wip: crash-salvage — <desc>` (labeled UNVERIFIED in the snapshot, never discarded or stashed), and closes each handled WIP line with an `EV [recovery]` line before appending a `CRASH` marker and the handoff snapshot.
- waves gains a per-return closure line, appended after every two-verdict review and before the next dispatch: `EV [waves] <task-id> return reviewed status=<status> @<sha>`.
- continue §2's step-completion summary is now greppable: `DONE <step> — <summary> @<sha>`.
- bootstrap §1 gains a one-clause crash-detection pointer into continue's recovery procedure, applied byte-identically across all four carriers (`galdr-core.md`, `hooks/bootstrap.md`, `carriers/codex.md`, `carriers/antigravity.md`).
- `testing/scenarios/continue.md` gains a crash-resume pressure scenario and a hard-park scenario; the `guard-trigger` spot-check is updated to the soft/hard trigger split; waves' retrieval spot-check probe is updated to cite the closure-line rule and soft-park naming.

## 0.9.0 – 2026-07-23

- auto (model, effort) tiering: `docs/agents/galdr.md` §Models gains a `(model, effort)` row schema with an inherit rule; `setup` writes model+effort defaults and adds a suspect-combo confirm check; `waves` assigns each task a (tier, effort) binding, escalates on 2 consecutive fails through a ladder ending at `top@max`, and records the effective binding in the ledger (`tier=`/`model=`/`effort=`, `attempt=` EV lines, effort-rejection fallback); `plan` supports a per-task `**Model tier:** <tier> [@ <effort>]` override; `shape` dispatches spec-review as an independent step (Workflow-mode only).

## 0.8.3 – 2026-07-20

- `galdr:plan` now emits a Mermaid DAG diagram of the plan's waves (one `subgraph` per wave, one node per task, edges only for blocking dependencies that cross a wave boundary), placed right after the Progress table. Generated once from the same task list as the rest of the plan file; not regenerated by `waves` at wave gates.
- `galdr:waves`'s usage-and-token report now shows a percentage-point delta on the 5h/7d usage-limit lines, against the run's own previous printed reading. Omitted on a run's first reading; a gate where the rate-limit cache was unavailable contributes no reading and is skipped rather than counted as a 0pp move.

## 0.8.2 – 2026-07-20

- `memory.md`'s Current State section now rotates: restructured from one continuous, unbounded paragraph into one paragraph per release; the last 3 stay inline, older ones move to a new `memory-archive.md` (new `continue` §8). Applied immediately to this repo's own memory.
- `scripts/roles-touched-check.sh` gained a `--range <rev-range>` mode: scans only the `docs/specs/` files changed within a git revision range instead of the whole directory.
- removed the stale `reserve-key` scenario from `testing/scenarios/setup.md` (tested a Budget key dropped from the skill entirely in 0.6.1, with no replacement. Budget already has real coverage elsewhere).
- `continue` added to the discipline-skill list in `CLAUDE.md`, `testing/protocol.md`, `docs/agents/galdr.md`, and `skills/authoring/SKILL.md`. It was pressure-tested from the pack's original build, but 4 documentation lists never named it.

## 0.8.1 – 2026-07-20

- `setup` respects deliberately-removed Budget keys: a user-deleted key (e.g. `rate-limits-max-age`) no longer gets silently re-added on the next `/galdr:setup` re-run, mirroring the existing Gates/Invariants Human-edits protection (without needing the extra diff-and-confirm step, since nothing is being overwritten when a key is simply absent).
- fixed a stale `testing/scenarios/setup.md` assertion (`usage-config`'s expected `seven-day-park-pct` default was `90`; the real default has been `95` since 0.6.1) and added a new scenario covering the Budget-key-removal behavior.

## 0.8.0 – 2026-07-20

- roles-and-journeys: `setup` gains a 5th step: an interview that reads a target repo's own docs/specs/code first, drafts what it finds, interviews only for gaps, and writes a cited-only `docs/agents/roles-and-journeys.md` (never inventing an unsourced claim). `shape` gains a matching "Roles touched" field and a 5th self-review point that catches a spec drifting from that doc, stopping synthesis on conflict rather than silently proceeding. A shipped script, `scripts/roles-touched-check.sh`, adds a non-semantic CI backstop (presence, not meaning). galdr itself has no product roles and is not a target for the doc this feature generates.
- `/galdr:core install` auto-detect: the invoking agent now determines its own runtime from its own operating context and passes it as `[agent]`, instead of defaulting to `codex` and requiring the user to always name it explicitly.
- two stale `testing/scenarios/waves.md` spot-checks fixed to match `waves`' post-0.7.0 shape (a renamed heading, per-runtime cadence detail that moved to a reference file); `testing/scenarios/core.md` added, closing the gap where `core` had a shipped-bash test but no retrieval spot-check coverage.
- `waves`' usage/token report is now required to be printed in the response to the user at every wave gate, not just logged as an `EV` line to the ledger. Closes an ambiguity that let the two get conflated.
- README/CLAUDE.md stale-doc fixes carried over from 0.7.0 (version badge, skill count, `core` missing from the skill table).

## 0.7.0 – 2026-07-19

- multi-agent installability: galdr is now runtime-neutral across Claude, Codex, and Antigravity.
- canonical `galdr-core.md` plus three carriers (`hooks/bootstrap.md` for Claude, `carriers/codex.md` → `~/.codex/AGENTS.md`, `carriers/antigravity.md` → `~/.gemini/AGENTS.md`); each reproduces the §0–§6 block byte-identical, enforced by a content-anchored canon grep in the gate.
- `/galdr:core` installer (`install|uninstall|status` per agent: `claude`, `codex`, `antigravity`): consent-before-write, idempotent marked-block replacement, atomic writes, reversible; unifies all three enables under one command.
- runtime-gap and Antigravity artifact notes across six skills (`waves`, `usage-bridge`, `setup`, `plan`, `verify`, `branches`): per-runtime dispatch (Claude Workflow/Agent tool, Codex subagents, Antigravity `start_subagent`), Claude-only markers, and Antigravity native Artifacts (Task List + Implementation Plan, reviewable code diffs, browser verification, Walkthrough) as the human-facing surface, additive to the durable text ledger, never replacing it.
- multi-agent install via `npx skills add nyelonong/galdr` (skills on all three runtimes) plus `/galdr:core install <agent>` (always-on core per agent).
- live smoke: Claude Code verified this cycle (`/galdr:core install claude` enables the hook; the injected core is byte-identical to `galdr-core.md`; a live four-wave parallel `waves` run dispatched, reviewed, and gated). Codex and Antigravity are not yet smoked this cycle. Runbook sheets at `docs/agents/smoke/2026-07-19-0.7-codex.md` and `…-antigravity.md` are recorded as untested, not passed.

## 0.6.1 – 2026-07-19

- setup Budget config simplified: dropped the `reserve-per-task` key (a Workflow-mode-only token-budget guard); `setup` now writes four Budget keys. `seven-day-park-pct` now defaults to `95` (the 7-day budget recovers more slowly than the 5-hour). waves drops the dependent "budget below reserve" park trigger; three park triggers remain (usage-limit warning, "park it", 5h/7d quota threshold).

## 0.6.0 – 2026-07-19

- progress-log rotation: at branch finish, closed cycles (through the last `CLOSEOUT`/`RELEASED` marker) move to an append-only `memory-progress-archive.md`; the live `memory-progress.md` keeps the newest `next:`, open WIP, and a one-line archive pointer, so the resume read stays fast and `EV` history is preserved across both files.

## 0.5.1 – 2026-07-19

- enable flag moved to a stable path (`~/.claude/galdr/enabled`) so the always-on core stays enabled across plugin updates. No more re-enabling after every version bump. The legacy in-plugin `hooks/enabled` is still honored for back-compat.

## 0.5.0 – 2026-07-19

- backlog capture: a `/galdr:backlog` skill owns docs/backlog.md (list open items, defined entry format, resolve); shape/plan/waves/review/branches append deferrals to it automatically; branches finish proposes the open items at cycle end.

## 0.4.0 – 2026-07-19

- usage-bridge installer (`/galdr:usage-bridge install|uninstall|status`): an opt-in, reversible statusline wrapper that writes the rate-limits cache so any machine gets the real 5h/7d usage % and the quota-threshold park.

## 0.3.0 – 2026-07-19

- live progress tree: waves maintains a native TodoWrite task list mirroring the plan's tasks, so progress shows in the main view across execution modes.
- usage & token reporting: at each wave gate and run end, waves reports tokens spent plus the real 5h/7d limit % (read from the statusline rate-limits cache; falls back to tokens + /usage when absent).
- rate-limit-aware budget guard: the pre-dispatch guard parks when the 5h or 7d used % crosses a configured threshold.

## 0.2.0 – 2026-07-19

- waves pre-dispatch budget guard: parks gracefully before a dispatch it cannot finish (Workflow-mode budget signal / limit warning / "park it"), resumable via /galdr:continue
- live per-task progress table at the top of the plan doc, regenerated by waves at each wave gate from memory-progress.md; spec carries a one-line lifecycle status

## 0.1.0 – unreleased

- Wave 0: Scaffold and test harness

### Build record (waves 0-4 audits, 2026-07-18/19)
- Wave 0: scaffold, continuation files, testing protocol.
- Wave 1: bootstrap (46 lines) + enforced core (using-galdr, route, tdd, verify, continue), pressure-tested; route accuracy 15/15 after key correction.
- Wave 2: orchestrators (shape, plan, waves, review, debug, branches), debug pressure-tested, five spot-checks, four review fixes re-reviewed.
- Wave 3: user-only skills (prototype, rearchitect, authoring, setup), four reviews clean, spot-checks 4/4.
- Wave 4 audits: pack total 1,934 lines; standing context ≈1,240 tokens (< 2,000 ceiling); full-pack router accuracy 16/16 after spec-first key amendment (zero fast-path violations across all runs).

## 0.1.0 – 2026-07-19

Released after the trial-run gate: a real production task executed end-to-end
through galdr on a private backend repo: route → shape-synthesis → plan → Workflow-mode waves
(RED-first TDD, atomic commits) → wave gate (0 new failures vs base) → two-axis review
(Standards PASS / Spec PASS WITH NOTES, plan-is-the-bug flow exercised) → finish
(keep+report + smoke sheet, walked and confirmed). Cutover: hook enabled, superpowers
uninstalled, mattpocock skills disabled. Post-trial fixes: decision 19 (finish report
inline), spec-location and ledger-commit lessons in the issues log for 0.1.1.
