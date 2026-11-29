# Agentic Coding plugin

The local plugin packages the public catalog from the existing canonical/generated
Skill distribution, plus native capture and guarded-update scripts. It does not copy a project's
Feature Map, business criteria, UI tokens, credentials, or repository state.
The package identity and version are owned by `distribution/plugin.json`.

Start with the bundled `README.md`: it connects the six user outcomes to the
packaged entrypoint and references without requiring this repository. Its bytes
are covered by `package-files.json`. Source: [portable guide](../distribution/README.md).
Current readiness: [six-outcome assessment](research/agent-coding-system-direction.md#현재-완성도--2026-10-18).
The versioned notes below describe retained behavior, not pending installation steps.

Version 0.1.73 reduces read-only lookup output by omitting semantic review bodies,
feedback bindings and repeated bundle descriptors after validation. Large-project
summaries retain verdicts, criterion/cell IDs, counts, reasons and exact detail
pointers while omitting additional previews. This changes presentation, not
execution selection, freshness checks or task acceptance. There is no fixed byte
ceiling: capture a detailed lookup and select relevant fields instead of printing
an entire report into the model context.

## Version 0.3.1

Adds the explicit-only `critical-thinking` Skill (Claude `disable-model-invocation: true`, Codex
`allow_implicit_invocation: false`): it keeps the human in charge of agent work through six modes,
`help`, `brief` (refine a request back and forth), `map` (surface consequential gaps in a
four-quadrant table), `check` (evidence, limits and decisions made for the user), `quiz` (core
mental model) and `reflect` (choose a practice to keep). `help` shows a usage card. Other replies
lead with the insight, give one structured block, and ask at most one follow-up.
`map` distinguishes omissions in the user's explanation from implementation and verification
gaps. If the user covers the core, the first paragraph is one sentence confirming it, with
secondary details confined to the table. When the evidence supports it, `map` and `quiz`
feedback combine multiple sourced facts into one practical consequence.
The user owns the decisions. The Skill writes no project records and is never a push/merge
gate. It links to the printable `assets/checklist.html`. An `html` suffix on any mode creates a view
from `assets/view-template.html` in the system temp directory. The user can choose `teach` for
an HTML lesson, `diagram-design` for a flow or claim structure when available (inline SVG or text
otherwise), or `zoom-out` to rebuild a slice of the system. No hooks, scripts or always-on
context.

Externally sourced Skills were compared with their upstreams (pins and retained local rewrites in
[Skill provenance](architecture/skill-provenance.md)): `teach` takes the upstream learning-path,
retrieval and spacing changes and `impeccable` moves to 4.12.0 with a bundled engine checksum
manifest; `prototype`, `zoom-out` and `diagnose` keep their local rewrites and gain the upstream
MIT license. The other Skills are unchanged.

## Version 0.3.0

**The plugin ships no hooks and no delegation flow.** Removed: the `PreToolUse`, `SubagentStop`
and `Stop` hooks (`delegation_hook.py`, `completion_guard.py`, `run-hook.sh`), the
`acceptance-author` and `implementer` agents, `delegate.py`, `acceptance_gate.py`, `risk_gate.py`,
the acceptance-author reference, the agent-workflow risk template copy and the `swarm` Skill, which
only drove the same queue. The Codex compatibility manifest no longer names a hooks file.

Why, from the measured record: no plugin version beat plugin-OFF on outcome. 0.1.88/0.1.89
(agent-workflow model-invocable and called in every ON cell) scored 19 vs 18 and 21 vs 22 of 24 at
1.17x/1.22x tokens per success ([lean delegation](research/lean-delegation-0.1.88.md)); the
0.2.x sealed flow scored 0/3 against OFF 1/3 with two timeouts and one stop for a person, and the
light loop 1/3 vs 1/3 at $21.4 vs $9.3 (`evals/onoff-v3/README.md` on `young-sub/automation-0.2.3`).
The Stop guard counted an `incomplete` verdict as verification and never reset it after later
edits, so it checked that a verifier answered, not that a defect was fixed; the earlier final-edit
Stop rule blocked 0/112 eval cells and 1/280 real runs ([lean audit](research/lean-audit-20261030.md)).
The 0.2.2 acceptance check could pass with skipped or missing required tests.

Kept unchanged: the 21 remaining Skills (all explicit-only, zero always-on context), the shared
scripts (`probe_check.py`, `run_check.py`, `unittest_evidence.py`, `project_workflow.py`,
`verification_results.py`, `task_store.py`, `update_plugin.py`) and the independent-check
template. `agent-workflow` now runs a plain loop in the current tree: assumptions as examples,
playbook, `probe_check.py prove`, the project's checks after the final edit, the independent
verifier on request, and a shorter result card. Nothing blocks a tool call or a stop.

Limits: the explicit-only Skills were never reachable by the model, so their individual value is
unmeasured rather than absent. This version is a removal; it claims no outcome gain over OFF.

## Version 0.2.2

A review of 0.1.97–0.2.1 against the [design](research/direction-research-20261031.md) (Claude
reproductions and an independent Codex review) found ways to over-report and parts that were
still only instructions. This version fixes the first and builds the second.

**Delegation is ordered by code, not by the model.** `skills/agent-workflow/scripts/delegate.py`
is a state machine with no model calls: `queue add` → `next` (starts a task only while the person's
queue has room, with no running task on the same Feature or overlapping paths, in its own worktree
on `agent/<id>`) → the acceptance author → `author-done` (correctness questions wait for the
person, or the tests are sealed) → `implement` → the implementer → `finish` (sealed check, tier
under the integration ref's table, commit with trailers) → `integrate` (LOW only: recheck, then a
local merge into a checked-out branch; nothing is pushed). `status` and `digest` give the person's
batch: MED and HIGH cards, open correctness questions and the preference defaults taken. `event`
turns reverts, integration-check failures, user corrections and a third repeated review finding
into queued tasks; `resume` is the person's command for a stopped task. State lives in the Git
common directory (`agentic-delegation/`).

The models run inside the host session: Claude Code launches the plugin agents
`agentic-coding:acceptance-author` and `agentic-coding:implementer`; Codex launches sub-agents with
the same prompts, whose `DELEGATED TASK <id> ROLE <role>` line tells the hooks the role. Two new
hooks hold the stages (`hooks/delegation_hook.py`):

- `PreToolUse` (Edit/Write/Read/Grep/Glob/Bash/PowerShell and Codex shell and patch tools) refuses
  edits to a task worktree before its tests are sealed and the implementer starts, by edit tools
  and by shell commands that name the worktree or run in it (read-only commands, test runners and
  the lifecycle scripts pass; a redirect to a file, `--output`, `find -delete` and writing commands do
  not); reads and searches of the author's output, the sealed tests and the delegation
  state by anyone but the author (a search scoped to the Git directory included); `git push`
  however optioned (`git -C repo push`), deploy commands listed in `agentic-delegation/config.json`
  (`deny_commands`), and the person's own `clear`/`resume`/`close`. Paths are compared after
  resolving `..`, symlinks, case and `\\?\` prefixes. A refusal is charged to the task it concerns
  (by path, by the worktree a command names, or by the sub-agent's assignment, made on its first call
  when its plugin agent type names the one task in that stage); a refusal no task can be attributed
  to, such as the orchestrator's own push with two tasks running, is refused without counting. Three
  in a row or twenty in all stop that task. Without an active task it reads the file
  system, finds no marker and returns: about 0.07 s per matched tool call on Windows, of which
  0.04 s is the Python start.
- `SubagentStop` seals the author's result (a test that does not fail on the base by assertion
  goes back to the author with the reason; three refusals stop the task) and runs the sealed check
  when the implementer stops (a failure goes back to it; three failures stop the contract).
- The one `Stop` process also blocks once while a task waits on the orchestrator (sealed but not
  implemented, LOW but not integrated); tasks waiting on the person ride along as a note.

Refusal is detection with a reason, not isolation. The hooks inspect tool inputs: a shell command
that reaches a protected file without naming it (a script that computes the path, an interpreter
started elsewhere) is not seen, and neither is a process outside the host. Transitions hold a lock
that names its owner (only the owner releases it; a lock older than five minutes is taken over only
when its process no longer runs) and check the task's revision, so a stale writer fails instead of
overwriting; refusal counters live in their own files. `implement` reopens ready or reviewed work
that changed, and `finish` checks it again. MED and HIGH work leaves the queue when a person merges it and runs
`delegate.py close` (`--drop` abandons a task). The Codex hook documentation lists `PreToolUse`, `SubagentStop` and `Stop` with this
format, but installed Codex 0.165.0 was not observed running them, and Codex asks the person to
trust plugin hooks before they run.

**Fixes found by the review** (each has a regression test that fails on 0.2.1):

- Without `.harness/risk.yaml` on the policy ref, the built-in HIGH list (the template's) applies
  and nothing is LOW. Before, an auth change with a sealed pass skipped the verifier.
- The risk table, sensitive callers and reverts are read from the contract's integration ref
  (`seal --integration`, default `origin/HEAD`, `origin/main`, `origin/master`), whose current tip
  the feature branch cannot edit, instead of the branch's own upstream. `classify --policy`
  separates the policy ref from the comparison base.
- The Stop guard waives the independent verifier only when the current tree's full sealed check
  passed with nothing untested, not judged or uncovered, and the change is below HIGH.
- Ablation counts a reversal as detected only on a failed assertion; an import or setup error
  makes the hunk "not judged". A detected hunk with several added blocks has up to six blocks
  deleted alone, so an untested function written next to a tested line is reported; a block whose
  deletion errors, and blocks beyond the six or the deadline, are reported as not judged. Mode-only changes and
  empty-file additions or deletions are reported as not judged.
- `recheck` classifies the candidate from its merge base under the tip's table; a MED candidate
  whose checks pass is `NOT_LOW` (exit 1, `tests_pass: true`), not `PASS`.
- JUnit errors declared on parent suites and suite-level `<error>` elements count, and a thrown
  error line anywhere after an assertion message is not an assertion, so neither becomes a proof.
- Paths match the risk table case-insensitively on every platform (`src/Auth/` evaded `*auth*` on
  POSIX); indented `const`/`let`/`var` no longer count as changed symbols; revert promotion and
  `events` share one reading (`This reverts commit` in the message).
- The check's deadline now bounds Git and worktree commands too, including the Stop hook's
  preflight, with a grace period for cleanup; `seal` writes its state in a staging directory and
  renames it into place.
- `blast_radius_check.py` resolves `blockWritesOutsideWorkingDirectories` with local settings over
  shared ones instead of OR-ing them.
- A shell write to a path with an unexpanded variable (`$VAR`, `%VAR%`) is not a project edit for
  the Stop guard; Git still sizes real changes.
- The builder packages Git's line endings: a file that differs from its staged blob only by line
  endings ships the staged bytes, and a dirty edit keeps its content with the staged line ending. Since the 0.1.97 freeze, 199 package files had carried
  CRLF from an autocrlf checkout, and the POSIX `impeccable` launcher failed with
  `/bin/sh^M: not found`.

**Step 1.** A live drive script's result `{"checks": [{name, status: passed|failed|error|skipped}]}`
is now an acceptance report (`failed` is an assertion about the running product, `error` the app
breaking first), so UI and API acceptance tests seal like unit tests. The project template keeps
`commands.live` disabled until the command exists, so an unconnected project never looks connected.

Still outside the package: applying the Claude settings and Codex profile templates (a security
change for the person), OS-level isolation (none on Windows), scheduling `event scan` (routines or a
local scheduler), and paid model runs of the whole loop, which only the release scenarios exercise.

## Version 0.2.1

Less hook work per turn; the behavior of the checks is unchanged.

- No prompt hook. The `UserPromptSubmit` hook injected context only when `AGENT_WORKFLOW_CONTEXT`
  was set, but the documented way to set it is inside the agent's own shell, which never reaches the
  host process that runs hooks. It therefore printed `{}` on every prompt while costing a Python start
  (about 0.4 s measured on Windows). `hooks/workflow_context.py` is no longer packaged; the projection
  stays in `authoring/scripts/workflow_context.py` for the CLI and its tests, and `lookup`/`resume`
  give the same read-only view on request.
- One Stop process. `completion_guard.py` now runs the sealed acceptance gate first and then the
  independent-check rule, so the guard reads the verdict the gate just recorded instead of racing a
  parallel hook. A blocking gate verdict wins; otherwise the guard decides and the gate's note rides
  along as `systemMessage`. The hook loads `acceptance_gate.py` and `risk_gate.py` from the
  `agent-workflow` Skill, so the package carries one copy of each instead of three. Two Stop
  processes took about 1.3 s on Windows with no contract; the one process takes about 0.44 s.
- A contract that no longer applies is not checked. When its base is not in `HEAD`, or committed work
  is already in `origin/HEAD` (else `origin/main`, `origin/master`), by ancestry or, after a squash or
  rebase, by identical bytes for every committed file, the gate prints a note naming `acceptance_gate.py clear` instead of
  rerunning the full check (up to 1000 s) on every later stop in that worktree, and the guard falls
  back to the size rule. Uncommitted or unmerged work on the sealed base is still judged.
- On Windows (`OS=Windows_NT`) `run-hook.sh` probes `python` before `python3`, skipping the Microsoft
  Store `python3` stub (about 0.17 s per hook measured).
- The parallel 0.1.97 from `main` (PR #8) is merged; see [below](#version-0197-on-main-pr-8).
- Not changed: each public Skill still carries its own runtime copies (about 3 MB of the package),
  because `validate_self_containment.py` requires every Skill to work when installed alone; they
  add no context or hook time.

## Version 0.2.0

The rest of the [design](research/direction-research-20261031.md#3-실행-순서와-설계) ships with the risk tiers, steps 4–6
largely as instructions and read-only checks until [0.2.2](#version-022) built the state machine:

- Step 1: `setup-project-verification` is now about one committed run-and-observe command per
  product (launch, doctor, drive, evidence, cleanup) registered as `commands.live`; the earlier
  mapping procedure moved unchanged to `references/full-verification-mapping.md`. The labeler
  example is `node tests/live.mjs --report {report_dir}/live.json`.
- Step 4: `setup-agent-harness` runs the read-only `blast_radius_check.py`: a linked worktree,
  `Bash(...)` deny rules that actually match sample force pushes, remote deletions (`--delete`,
  `:branch`) and the given deploys, writes blocked outside the working directories, and
  credential-like environment variables by name. The Claude template denies `git push` entirely; the
  Codex profile is `workspace-write` with the automatic approval reviewer. Applying either needs the
  person's approval; deny rules back up branch protection and absent credentials.
- Step 5: `risk_gate.py events` turns reverts (found by `This reverts commit`, merge reverts keep
  their `Agent-Task`) into regression tasks through the sealed loop; integration-check failures,
  repeated findings and user corrections are not detected automatically. A LOW class can be
  `additive_only` and require `sealed-additions`, so the template's `additive-regression` class is
  LOW only for new test files byte-identical to sealed tests; editing existing tests, probes, lint
  configuration or rules is HIGH.
- Step 6: `swarm` runs tasks in parallel in their own worktrees and starts one only when
  `risk_gate.py capacity` finds open correctness questions (top-level unchecked items under
  `## Open questions`) and branches with a `Risk: HIGH`/`MED` trailer on any unmerged commit below
  their limits; an unknown ref is an error. Its earlier handoff procedure moved unchanged to
  `references/parallel-handoff.md`.
- An independent Codex review of these steps reproduced twelve defects (deny rules counted by
  string, prefix-only templates, missed `TOKEN` suffixes, a non-additive additive class, lint configs
  at MED, tip-only trailers, list-format question counts, invalid refs failing open, subject-based
  revert detection, lost merge-revert tasks, unimplemented event sources claimed, no auto reviewer);
  each is fixed or, for the event sources, stated as a limit, with regression tests.


Risk tiers: finished delegated work is sorted by risk, so a person reviews by tier instead of reading every
result ([design step 3](research/direction-research-20261031.md#단계-3-위험-등급-통합과-질문-정책)).
`risk_gate.py classify --base <integration ref>` reads `.harness/risk.yaml` from that ref, so a
branch cannot loosen its own table, and prints LOW, MED or HIGH (exit 0/10/20):

- HIGH: a sensitive path from the table, a modified, deleted or renamed existing test, fixture or
  expectation, a changed function referenced from a sensitive file (text search, over-inclusion
  accepted), or a rename out of a sensitive path.
- LOW, only positively: every changed file belongs to a registered LOW class and that class's
  evidence holds (`acceptance-pass`, `no-untested`, `no-uncovered` from a full sealed check of the
  current tree).
- MED: everything else, including unknown paths and a missing table.

Changed symbols are declarations at any indent and module-level assignments; sensitive files are
searched in the base and in the work tree with symlinks followed. A class may require no evidence
(the template's documentation class); the project's table decides that. An independent Codex
review reproduced ten false LOW/PASS paths in the first version (cached evidence after tampering,
missed constants and arrow functions, symlinked sensitive files, retyped tests, root-only template
patterns, an exemption without a passing check, one-line HIGH edits, recheck of a commit while the
work tree differed, a frozen base, and no reclassification or regression run on the merged tree);
each has a regression test that fails on that version.
- A path a `Revert …` commit touched in the last 30 days moves up one tier.

`risk_gate.py recheck --onto <integration ref> [--regression <command>]` refuses a work tree
that differs from the candidate commit, merges it onto the integration tip in a disposable
worktree, classifies the merged change again (a sensitive caller added on the tip makes it HIGH)
and reruns the sealed tests and the given regression commands there; LOW integrates only when it
passes and only while the tip still equals the `onto` it reports. `risk_gate.py trailers` prints `Agent-Task`, `Risk` and `Acceptance` lines for traceability;
they do not measure human time or silent failures. The template table is
`templates/project/risk.yaml` (setup-agent-harness and agent-workflow copies); the person commits
the project's table once. With a sealed contract and a passing full check of the current tree,
the Stop guard's independent-check rule applies only to HIGH changes (against the contract base and
the branch's upstream; since 0.2.2 the integration ref, and only after a clean sealed pass), and to them even for a one-line edit, the Skill gives a result card for MED, HIGH or on request, and
preference questions wait in the `## Pending` section of `.harness/decisions.md`.

## Version 0.1.99

Delegated work is judged by acceptance tests sealed before the implementation, outside the
worker's reach ([design step 2](research/direction-research-20261031.md#단계-2-구현-전-수락-계약과-강도-검사)).
`agent-workflow` is now explicit-only (`/agentic-coding:agent-workflow`; Codex
`allow_implicit_invocation: false`), so no Skill description is loaded into ordinary sessions.
Its loop is: a fresh sub-agent writes acceptance tests, scenarios, questions and the write
paths a rule applies to from the verbatim request alone (author template `authoring/references/acceptance-author.md`, removed in 0.3.0);
correctness questions are answered before sealing and preference questions take their
default into the `## Pending` section of `.harness/decisions.md`; `acceptance_gate.py seal`
refuses tests that do not fail on the base by assertion (`--preserve`: that do not pass)
and stores them with their hashes in the worktree's Git directory; the worker implements
from the scenarios; `acceptance_gate.py check` runs the sealed tests in a disposable
checkout of the current state, then reverts each changed code hunk alone and reports a hunk
no sealed test notices as an untested change, and scenarios without a test as uncovered
requirements. The verdict is bound to the tree it judged.

In Claude Code a second `Stop` hook runs the check when the worktree has a sealed contract
and the current tree has no verdict yet. It is silent without a contract or on a clean pass,
shows untested or uncovered items without blocking, and blocks a failing, tampered or erroring
gate at most three times per contract; after three failed checks the contract is `STOPPED` until a
person clears and re-seals it. `AGENT_ACCEPTANCE_GATE=off` disables it. Each reversal starts from
a clean copy (generated caches removed), binary changes are listed as not judged, a check without
ablation never satisfies the hook, and one deadline (1000 s by default, under the hook's 1200 s)
bounds the test runs (since 0.2.2 Git and worktree commands too). The implementer gets the scenario text only; the author's tests and
write-path list stay with the gate. Codex has no plugin Stop hook, so the Skill runs `check`
before finishing. Without OS-level isolation the seal detects changed sealed files (TAMPERED)
but cannot prevent a worker from reading them or replacing the whole contract; every verdict
says `tamper-detection-only`, and the card records the contract hash `seal` printed. An
independent Codex review reproduced eleven defects in the first version (stale tree binding,
unbounded blocks, cache-masked reversals, space-containing paths and others); each has a
regression test that fails on that version. The independent-check rule
of the first Stop hook stays until risk tiers exist (design step 3).

## Version 0.1.98

`probe_check.py prove` counts a new test as proven only when it fails on the base by a failed
assertion. Before, any nonzero exit counted, so a test that could not import a function the
base lacks was PROVEN without exercising any behavior. The verdict reads Python unittest's
summary or a `--report` file (JUnit XML, or Jest-format JSON such as vitest `--reporter=json`).
A failure counts as an assertion when the first exception type it names is `AssertionError`, or,
without a type, when it is a pytest `assert`, node `ERR_ASSERTION` or an `expect(`/`expected … to`
message. Every failure must be one: an import, setup, collection or hook error beside an assertion
failure, a timeout, a missing or unreadable report, or a run with no executed test is NOT_PROVEN, and
a pass also needs an executed test and the requested report. `--tests SOURCE=NAME` copies a test kept
outside the project into the base and current checkouts without touching the user tree, and
`--preserve` requires a behavior-preserving change's tests to pass on both (it refuses
`--skip-current`). An independent Codex review reproduced seven misclassifications with real
unittest, pytest, vitest and node:test runs; all now classify as stated. These are the inputs the planned sealed
acceptance check needs ([design step 2](research/direction-research-20261031.md#단계-2-구현-전-수락-계약과-강도-검사)).

## Version 0.1.97

The prompt hook no longer routes. On replayed real prompts the regex router chose the right
Skill 90/162 times against 127/162 with no router, and it attached a route to 130/145
background-task notifications ([direction research](research/direction-research-20261031.md#4-걷어낼-것)).
Without a task selected through `AGENT_WORKFLOW_CONTEXT` the hook now prints `{}` and runs
neither Git nor the runtime; the selected-task handoff is unchanged. The Stop guard keeps only
the independent-check rule. It no longer blocks on a code edit after the last executed command
(0/112 eval cells and 1/280 real runs blocked, no file changed after a block) or asks for a
probe after verifier violations. Nothing replaces them yet: a sealed acceptance check run outside
the session is the planned replacement (design step 2), and `hooks.json` still runs this guard.
The route regression fixtures are removed, and the scenario gate no longer expects a route.

## Version 0.1.97 on main (PR #8)


Deductive rules over stored data move from enumeration to structure: the workflow and feature
playbook enforce the rule at one boundary every writer crosses and confirm it with an empty
bypass-write search plus a killed boundary-removal probe, replacing "cover each writer with a
check" (the recorded path misses happened with that instruction loaded). Two sensors stop trusting
traces: `probe_check.py probes` runs each command without the fault first (`INVALID` when it
fails) and reports syntax/import/collection crashes as `ERROR` (optional `expect` regex); the Stop
guard counts a verifier only when its verdict line arrives, treats task notifications as part of
the turn, and clears violations only after a probe run kills as many independent-check probes.
External formal-verification skills (proof-skills, agent-formal-verify) were reviewed and not
adopted by default: their own ON/OFF found the same bugs at about twice the cost, and no recorded
failure was an interleaving defect. The Harness cohort installer rolled back every install since
`diagnose` gained `agents/openai.yaml` and `references/independent-check.md`, because its required
resource list lacked them (22 CI failures on main); the list now includes both.

Merged in 0.2.1: the boundary rule, probe baselines with `ERROR`/`expect`, verdict arrival and
task notifications that stay in the turn carry over. The violations-to-probe Stop rule does not (the
0.1.97 above removed it by measurement), and `prove --expect` only narrows assertion failures, since
0.1.98 never counts an import error as proof.

## Version 0.1.96

Only `agent-workflow` stays model-invocable. `diagnose`, `recall`,
`setup-project-verification` and `fixing-accessibility` become explicit-only (Claude
`disable-model-invocation: true`, Codex `allow_implicit_invocation: false`), which removes
about 460 tokens of descriptions from every session; the Skill listing keeps one entry of
about 150. The prompt hook still distinguishes symptoms, resume and verification requests,
but each route now invokes `agent-workflow` and names the sibling `SKILL.md` to read, since
an explicit-only Skill cannot be invoked by the model. The [lean audit](research/lean-audit-20261030.md)
found no measured gain for these four (no paired ON/OFF of their own; diagnose route
precision 1/12 on real prompts). Router patterns, the Stop guard and Skill bodies are
unchanged. The pre-registered [3-arm](../evals/lean-audit/README.md) and
[L5](../evals/l5-on-off/README.md) runs keep measuring 0.1.95 from commit `4bc7595`.

## Version 0.1.95

LSP is optional; the manifest declares no plugin dependency. To enable TypeScript
references, optionally run `npm install -g typescript-language-server typescript@6`
and `/plugin install typescript-lsp@claude-plugins-official`. TypeScript 7.x ships
no `tsserver.js`, so typescript-language-server cannot start with it; the
[upstream setup](https://github.com/typescript-language-server/typescript-language-server#installing)
pins TypeScript 6. Without an `LSP` tool, the Skills fall back to text search.
Claude Code 2.1.311 validation passed with warnings: missing author, plus
submission-only license/icon diagnostics and README install advice. Validation
neither installs the optional tools nor exercises an LSP server.

The agent-workflow body is 3,500 characters (previously 6,564; LF-normalized Unicode,
excluding frontmatter). Acceptance lists ambiguous readings: ask interactively;
in delegated/headless work choose and lead the card with `가정/Assumptions`.
The workflow and feature playbook find every stored-data writer; diagnose finds
every path to the same failure. All three combine optional `LSP findReferences`
with mandatory table/column write searches (SQL INSERT/UPDATE, ORM calls and
import/restore jobs), and check every writer/path.
`probe_check.py prove` is optional when a new test's detection ability is in doubt;
diagnose retains original-fault probe registration. The verifier treats a missed
path under an explicit universal rule as a violation, with invoice and username
examples; its `INDEPENDENT VERIFIER` marker and final JSON contract are unchanged.
The L4 ablation removes the three writer/path-search instructions; it retains the
L5 template, so it measures instruction removal, not optional LSP availability.
No installed-plugin update, paid evaluation or improved-outcome claim accompanies this build.

## Git marketplace release

Version 0.1.78 was [installed and exercised in isolated homes/projects](research/installed-release-0.1.78-results.md)
through the actual remote installers for both hosts. The record separates browser
execution, negative controls and replay checks from untested model discovery.

The root Codex and Claude Code catalogs both select `plugins/agentic-coding`.
See [installation commands](../README.md#marketplace-설치). This committed tree is
generated by the existing builder, never authored independently. `.gitattributes`
preserves the package inventory bytes across Windows and Unix clones.
Installs register the install-only `plugin` branch (Codex `young-sub/Skill_Management@plugin`,
Claude Code `#plugin`), so evals, docs and backups are never fetched into the checkout.
`scripts/publish_plugin_branch.py --push` rebuilds it from a source commit: both catalogs,
`plugins/`, the `plugins/` lines of `.gitattributes` and a short README, committed on top of
the current tip only when the tree changed (`test_plugin_branch`). Installed paths stay
within 106 characters, because a Codex staging directory under an Orca account home is
153 characters and Windows Git without `core.longpaths` fails past 259.

For a release, bump `distribution/plugin.json`, commit the source changes, and build
into a new ignored staging directory with `scripts/build_plugin.py --output PATH`.
After the release reaches `main`, run `python scripts/publish_plugin_branch.py --source origin/main --push`;
hosts read only the `plugin` branch.
Preserve the prior release before replacing only `plugins/agentic-coding` with that
complete generated tree. Review removed files as well as additions. Run the
`plugin-package` selector (including `test_plugin_marketplace`), resource drift and
distribution checks, and install from both catalogs in isolated homes before
publishing. The marketplace regression verifies the frozen inventory byte-for-byte
and compares fresh-build content with checkout CRLF/LF differences normalized;
build provenance remains tied to the source commit.
No credentials, project state, or installed host configuration belongs in this tree.
Model scenario/benchmark acceptance is separate from distribution acceptance.

### Upstream plugins

Both catalogs list only `agentic-coding`. `diagram-design` and `humanize-korean` were
listed as opt-in upstream entries, with a Codex launcher for im-not-ai, and were
removed after 0.3.0 because installs through this catalog were reported to fail; the README
links the upstream repositories instead. `tests/distribution/test_plugin_marketplace.py`
keeps the catalogs and `plugins/` to `agentic-coding`.

## Build

```powershell
$pluginVersion = (Get-Content -Raw distribution/plugin.json | ConvertFrom-Json).version
python scripts/build_plugin.py --output ".work/packages/agentic-coding-$pluginVersion"
```

The builder first runs the existing generated-resource check. It selects tracked
files from the public Skill catalog, rejects aliased/private sources, and refuses
to overwrite any existing destination. Use a new build directory for each update.
`plugin.json` and its older Codex compatibility overlay share one identity.
`package-files.json` records content hashes; it is not a signature or task verdict.
`build-origin.json` carries source commit/tree, source dirty state and package
version. Its own bytes are included in that content inventory. Read this build
observation when the portable package has no Git checkout; an enclosing repository's
HEAD is not package provenance. A dirty build's copied bytes are defined by the
content inventory, so its HEAD alone does not describe all copied content. The
builder verifies its source checkout root and does not include dirty path names,
project data or credentials in the origin record.
The installed capture CLI is `<plugin-root>/scripts/run_check.py`, with its shared
native unittest evidence reader beside it; workflow and
result tools remain in the installed `skills/agent-workflow/scripts/` directory.
The installed result CLI's `--execute` selects the package's capture script
automatically. Standalone Skills also bundle the same capture tool beside their
viewer. Use `--run-check` only for an explicit override.
The repository-specific unittest adapter remains in this repository, not in the
common plugin. Project native runners and business assertions retain ownership
of product judgments.

Task delegation uses the existing workflow/result CLIs: register
`extensions.workflow.assertions`, prepare with `--pending-state` or `--work-id`,
execute into fresh paths, then inspect the bundle and read-only task audit.
Execution retains result links independently of unfinished semantic review.
The [task input contract](../authoring/references/result-viewer.md#task-scope-and-required-execution)
defines the scope matrix, selection/reuse and architecture evidence. Building
0.1.42 does not update an existing installation or establish host task acceptance.

Version 0.1.42 adds explicit request context on the same workflow entrypoint:
`start` creates small-task state, `connect` selects existing state/work ID,
`prepare` retains its selected plan pointer, and `execute` uses the existing
capture/viewer. `lookup` and task `resume` restore decisions/evidence without
execution; `execute --resume` is the distinct opt-in continuation. Retain the
returned `task_context` in process-scoped `AGENT_WORKFLOW_CONTEXT` or pass
`--context` explicitly. The hook reads that selector and never guesses among
tasks. Context validates project and immutable task identity; it neither assumes
a host session ID nor changes global settings. See the
[connection contract](../authoring/references/workflow-obligations.md#connect-the-current-request-once).

The project-owned [connected product example](../tests/distribution/fixtures/connected_product/docs/index.md)
drives two real browser screens through API/Domain/SQLite and restarts the service
before fresh read. It reuses the packaged entrypoint and existing capture/viewer,
with screenshots/trace retained after cleanup. Its explicit installed runtime
file references are measured during prepare, execute and lookup; native SKIP,
NOT_RUN, UNKNOWN and observation BLOCKED remain distinct from assertion ISSUES.
See [current actual-use results](research/agent-workflow-implementation-results.md#connected-actual-product-use-2026-10-07)
for task connection, feedback/UI repair, detector preservation and the bounded
host evidence. A project selects the installed dependency files that constrain
reuse; unlisted transitive runtime changes remain outside that declaration.

## Capabilities and current boundary

Version 0.1.50 shares a task-start source inventory only within one `begin` call,
including ordinary and Harness baseline capture. The final CLI audit and later
requests remeasure source; evidence/state rules and whole-Git stale checks remain
unchanged. This reduces repeated source reads without omitting declared inputs.

Version 0.1.49 confines nested inventory Git probes to the requested root and
bounds hook candidate-record reads to eight. Counts and omitted/unknown records
remain explicit, exact task selection is independent of the preview, and CLI
detail discovery remains complete. Candidate path enumeration and current
source/evidence audits still run; this is a bound on record reads, not total
constant-time discovery or native host acceptance.

Version 0.1.48 makes undeclared task applicability visible in `next_actions`
without changing review readiness, dropping reusable checks or requiring six
executions. Explicit declared scope gaps keep their existing obligations;
source-only work and reasoned exclusions remain valid. The hook shares a source
inventory and identical selected/active task audits within one invocation,
retains current check reuse and exact lookup pointers in bounded context, and
remeasures on the next prompt. Different task states still assess evidence
independently; whole-Git/bundle stale protection is unchanged. Local package use
does not update the installed plugin or prove native hook delivery.

Version 0.1.47 preserves exception decision hashes across feedback classification
roundtrips and binds the applicable Feature/criterion/UI-guide connection set.
New/remapped requirements and legacy missing bindings remain OPEN until a new
explicit linked decision. Other feedback kinds own separate confirmation hashes.
The hook distinguishes task/project cell gaps and retains the selected task when
trimming context. Workflow `lookup --summary --state <exact path>` supports small,
explicit task comparisons with criteria, historical/current reuse, raw descriptors
and next obligations; viewer summaries identify omitted observations. Lookup remains
read-only. Whole-Git stale protection, project assertions and native-host boundaries
are unchanged. See [current results](research/agent-workflow-implementation-results.md#d1d3-consumption-2026-10-09).

Version 0.1.46 binds exception decisions to explicit candidate/disposition/scope
and selected requirement/UI revisions, preserves withdrawn approval through metadata
updates, allows justified rule retirement with retained API/callers, and exposes
source/runtime observation scope and unknowns in the existing investigation/hook.
Legacy incomplete decisions remain OPEN for review; read-only inspection does not
upgrade them. Whole-Git evidence invalidation remains conservative and unchanged.
Package execution is distinct from installed-host discovery and protected acceptance.

Version 0.1.45 adds investigation records on the existing task/context without
workflow setup, reason-specific feedback dispositions and partial-requirement
retirement proof. Lookup/resume stay read-only; evidence and permission boundaries
remain explicit. See the [investigation contract](../authoring/references/workflow-obligations.md#investigation-without-workflow-setup),
[feedback kinds](../authoring/references/repair-and-reuse.md#classify-the-feedback-before-choosing-a-repair)
and [retirement proof](../authoring/references/project-verification.md#detection-value-and-measured-maintenance).
Native installation and protected acceptance remain separate from local package use.

Version 0.1.44 fixes JSON terminal output on legacy console encodings. Unicode
values survive JSON parsing, while stdout/stderr use ASCII escapes so a successful
execution cannot fail merely when printing its result. Saved UTF-8 evidence and
state hashes are unchanged. The original 0.1.43 product trial remains separate
from the corrected package and its subsequent checks.

Version 0.1.43 adds ordinary/Harness follow-up review and unresolved-finding
continuity, request summaries and outcome references, bounded prompt previews,
and explicit rejection of invalid dot-segment inventory roots. Experimental
package trials, the clean frozen artifact and their support limits are recorded in the
[implementation results](research/agent-workflow-implementation-results.md).
This source version does not update any installed Skill or Plugin.

`agent-workflow` routes natural-language tasks to implementation, verification and
lookup, feedback repair, UI standards, or maintenance. `setup-project-verification`
and `maintain-project-verification` connect and improve the project's own guides
and commands. Existing diagnosis, execution, review and UI Skills are reused.
See the [system direction](research/agent-coding-system-direction.md) and
[current design](research/agent-coding-system-direction.md) for the complete
required behavior; packaging alone does not satisfy those requirements.

Version 0.1.40 connects project-declared full-stack scope to prepare/execute/lookup,
feedback repair evidence to subsequent work, shared UI ownership to consumer
obligations, and read-only check maintenance to measured native records and
detection-preserving consolidation. The CLI performs structural joins, state and
evidence checks; Agents retain diagnosis, architecture/design sufficiency and
semantic consolidation judgment. Read the [usage contract](../authoring/references/project-verification.md)
and [current implementation evidence](research/agent-workflow-implementation-results.md).
No automatic feedback collector, visual detector, universal parser or host-enforced
request registration is claimed. The local package does not update an installed copy.

The builder never installs, publishes, changes global settings, or trusts hooks.
For repeated authorized development trials, reuse the same authenticated isolated
home and trusted workspace. Set that home's top-level `approval_policy = "never"`
and `sandbox_mode = "workspace-write"`. For ordinary development that must avoid
administrator setup prompts, use the authorized `[windows] sandbox = "unelevated"`
mode. The elevated native host can request setup even with approval policy never
if its account artifacts disappear; that policy does not suppress Windows UAC.
The native task launcher also passes `--ask-for-approval never --sandbox workspace-write`
explicitly. These settings suppress per-command approval prompts, not sandbox
restrictions. Do not recreate the home, repeat account setup, or change the ordinary
installation for each task. Checks outside the authorized environment remain
BLOCKED; a new trust boundary is a separate operation, not a reason to repeat
setup for routine tests.

Local marketplace installation, fresh-host discovery, installed Agent task
behavior are separate checks. Ordinary installation and remote
publication remain separate authorized actions.

## Read-only request handoff

Version 0.1.90 launches the hooks through `hooks/run-hook.sh` on POSIX shells:
it probes `python3`, then `python` (`python` first on Windows since 0.2.1), for Python 3 before executing the hook once.
No interpreter yields exit 127 with a diagnostic; a hook failure keeps its exit
code without retrying. Plugin roots containing spaces and either host root
variable are supported. Windows Codex uses the existing `python` command via
the documented [`commandWindows` override](https://learn.chatgpt.com/docs/hooks).
Windows hosts that do not honor that override need a POSIX shell (such as Git
Bash) and a working Python 3 on PATH. Package-command tests exercise these paths;
actual macOS message submission and response completion remain native-host checks.

Since 0.2.1 the package installs only the Stop hook (`hooks/completion_guard.py`, which runs the
acceptance gate and then the independent-check rule) with an explicit compatibility-manifest hook
path. Since 0.2.2 it adds `PreToolUse` and `SubagentStop` for delegated tasks
(`hooks/delegation_hook.py`, [0.2.2](#version-022)); both return at once without an active task. The selected-task projection (`authoring/scripts/workflow_context.py`) is no longer a
`UserPromptSubmit` hook: its `AGENT_WORKFLOW_CONTEXT` selector is set in the agent's shell and never
reaches the host process that runs hooks. The same read-only view comes from explicit
`lookup`/`resume`/`audit`; the projection never starts tasks, reads transcripts, runs project checks
or writes state, and prompt text is never a task selector or authorization.

## Final-edit completion guard

Since 0.1.97 only the independent-check rule (0.1.91, sized as in 0.1.94) remains; the
final-edit rule and the probe-registration rule described below were removed.

`hooks/completion_guard.py` is a `Stop` hook. It reads only the host transcript
supplied in the payload and considers the turn since the latest human prompt.
When files inside the payload `cwd` with non-documentation suffixes were edited
by `Edit`/`Write`/`MultiEdit`/`NotebookEdit` after the last `Bash`/`PowerShell`
command that is not pure inspection (`git status/diff/add/commit`, `cat`, `ls`,
`grep`, `sed -n` and similar), it blocks that stop once with the changed paths.
The Agent then runs the affected check against the final edit or states why no
execution applies. `stop_hook_active`, a missing/unparseable transcript or
`AGENT_COMPLETION_GUARD=off` allow the stop. It runs no project command and
writes nothing; a passing guard is not verification, and any executed command
(not necessarily the right one) clears it. Hosts whose transcript format differs
are allowed rather than trapped.

Since 0.1.91 the same stop also blocks once when the turn changed at least five code
lines (edit tool line counts; a shell write counts as one) and no `Agent`/`Task` call
whose prompt carries the `INDEPENDENT VERIFIER` template ran after the first code edit.
The Agent then launches the [independent check](../authoring/references/independent-check.md)
or states on the card why the change is trivial. Both conditions share one block. Codex
has no plugin Stop hook; there the Skill instruction alone asks for the sub-agent.

Since 0.1.92 the guard also reads the verifier's final JSON line from its `Agent`/`Task`
result. When it reported violations (`"verdict": "incomplete"`) and `.harness/probes.json`
was not edited afterwards, the same single block asks the Agent to register each fixed
violation as an `origin: "independent-check …"` probe and run `probe_check.py probes`, or
to state why none was a requested-behavior defect. The probe report's *Origins* line
counts killed/total per origin, and answered user decisions go to `.harness/decisions.md`,
which the next verifier reads ([recorded decisions](../authoring/references/independent-check.md#recorded-decisions)).

Since 0.1.94 the size of a turn's change no longer depends on how it was written. A
real Claude Code session edited only through `cat > file <<'EOF'` and a
`python - <<'EOF'` script that called `open(p, 'w')`; 61 code lines changed and the
guard stayed silent, because a shell write counted as one line and the script was not
seen as writing. Now a heredoc written to a file counts its body lines (like the Write
tool's content); PowerShell writes take `-Path` anywhere or the first positional
argument; `cd` within a command is followed; an empty heredoc no longer swallows the
next one. An interpreter script (heredoc, `-c`, `-e`) is still an execution, and one
with a file-write call, or whose output is redirected into a file, also marks the turn
as having written. When the turn wrote anything, the count is the larger of the
transcript's and read-only `git diff --numstat -z` (plus untracked text files) for the
files that belong to the turn: those it named, and, using the prompt's transcript
timestamp, those modified since the turn started. Earlier turns' uncommitted changes
and build output therefore do not count, and a commit within the turn is measured from
the commit before it. Without a timestamp the guard falls back to the paths a script's
write calls name. `.log`/`.out` files are output, not code; a report a verification
script writes counts only when it is not gitignored. Without Git the transcript count
stays. The block names the installed template path, so an Agent that never loaded the
Skill can still launch the verifier. Independent verifiers found missed and regressed
paths in three rounds of this change and none in a fourth; their tests are kept as
`tests/distribution/test_completion_guard_{edit_paths,rework_regressions,script_targets,turn_mtime}.py`.
Known limits: deleted files have no modification time and are not counted; `git stash`
and `pop` within a turn refresh earlier changes' times, and the timestamp-less fallback
lets a script with run-time paths claim every changed file. Both over-count by at most
one block.

OpenAI documents plugin hooks and a separate trust review before command hooks
run ([plugin packaging](https://developers.openai.com/plugins/build/plugins),
[hook lifecycle](https://learn.chatgpt.com/docs/hooks)). The local Codex 0.160.0
probe isolated a compatibility defect: adding the portable `$schema` marker made
bundled hooks disappear, including with an explicit extension path. The package
omits that optional marker and retains its compatibility manifest. Actual 0.1.17
installed discovery reported the prompt hook from its cache as enabled and
untrusted. Subsequent authorized login and hook review enabled the 0.1.25 native
repair/lookup/resume trial: automatic context delivery and installed diagnosis
were observed. A subsequent feedback turn repaired its default command and bound
actual execution to the local workflow; protected acceptance remains unsupported.
See the current implementation results. Installation itself does not
grant hook trust. No ordinary home or project trust setting was changed.

Unselected context reads at most eight candidate records, including standard
non-Harness states. Invalid candidates remain BLOCKED and omitted counts remain
explicit; no candidate is implicitly attached. Selected context does not discover
other tasks. There is no trusted host session-to-work discovery. The selected
audit's Feature bases are passed to connected evidence lookup within the same
invocation, avoiding a second audit while remeasuring the next invocation.

For an isolated Codex host, place the built package at
`<marketplace>/plugins/agentic-coding` and create
`<marketplace>/.agents/plugins/marketplace.json`:

```json
{"name":"agentic-coding-local","plugins":[{"name":"agentic-coding","source":{"source":"local","path":"./plugins/agentic-coding"}}]}
```

Set `CODEX_HOME` only for the test process to a new task-owned directory, then run:

```powershell
codex plugin marketplace add <marketplace> --json
codex plugin add agentic-coding@agentic-coding-local --json
```

Do not point this isolated procedure at the ordinary account home. Fresh-host
`skills/list` exposes names such as `agentic-coding:agent-workflow` with the
installed cache path and plugin ID. The isolated home establishes installation
and discovery without credentials; it does not inherit an authenticated model
session. Current measured outcomes are in the [implementation results](research/agent-workflow-implementation-results.md).

## Native use in Codex and Claude Code

These tools are product hosts, not optional deployment targets. Verify native
discovery, Skill invocation, prompt-hook delivery and actual model task use
separately. The optional protected verifier is not a prerequisite for ordinary
plugin use. Current observations and limits: [native use results](research/native-plugin-use-results.md).

The builder derives `.claude-plugin/plugin.json` from the same identity as the
Codex manifests. Claude discovers the default `skills/` and `hooks/hooks.json`;
do not declare the default hook file a second time. The shared hook accepts
Claude's `CLAUDE_PLUGIN_ROOT` or Codex's `PLUGIN_ROOT`.
See the [Claude manifest reference](https://code.claude.com/docs/en/plugins-reference).

For session-only Claude consumption, with the package path resolved absolutely:

```text
claude plugin validate <package>
claude --plugin-dir <package> plugin details agentic-coding
claude --plugin-dir <package>
```

Invoke `/agentic-coding:agent-workflow` with the actual request. For isolated
checks, set `CLAUDE_CONFIG_DIR` only in that process. Authentication and model
execution are separate from manifest validation and component discovery; a
local transport receiver proves prompt assembly, not model task completion.
Do not copy credentials or change ordinary installations to turn an unavailable
boundary into a pass. Codex's `hooks/list` reports hook trust separately from
plugin enablement; an untrusted hook has not been delivered.

## Guarded local update and file recovery

The isolated 0.1.0 to 0.1.1 update showed that the native host deletes its old plugin
cache, including local changes. Use the distributed `scripts/update_plugin.py`
for subsequent local updates. Run it from the new package or repository, outside
the cache being replaced, and stop other plugin installers first:

```powershell
python scripts/update_plugin.py update --home <explicit-task-home> --marketplace <local-marketplace> --backup <new-backup-directory>
python scripts/update_plugin.py recover --backup <backup-directory> --output <new-recovery-directory>
python scripts/update_plugin.py update --home <explicit-task-home> --marketplace <same-candidate-marketplace> --backup <new-backup-directory> --resume-from <interrupted-backup-directory>
```

The marketplace must contain one local `plugins/agentic-coding` entry. The guard
can explicitly resume an interrupted update whose snapshot binds the same home,
marketplace identity and exact candidate bytes. Remaining cache files must match
either the original snapshot or the candidate; unknown/user-modified bytes are
refused. Missing files are allowed only on this explicit path. The attempt saves
the remaining files in a new backup before the native installer runs, and retains
the original backup. Completed or older snapshots without candidate hashes cannot
authorize this recovery. This is a serialized local recovery check, not protection
against a concurrent external installer or tampering with the backup itself.

For ordinary updates, the guard
checks both packages, refuses changed/missing/extra installed files before native
installation, and binds the native command to that inspected local marketplace.
Interpreter bytecode beside a packaged Python source is permitted and preserved.
It retains and verifies every previous plugin file before invoking `codex plugin
add`, then checks its returned identity/path and installed bytes against the candidate. An identical installed
version with the same persistent source returns UNCHANGED without another native call; different bytes under the
same version require a new version. Backups contain no whole-home, config or auth
copy. Aliased and private paths are refused. Concurrent guard calls use an OS lock;
direct native installers and concurrent editors do not participate in that lock.
Concurrent external cache changes remain unsupported; this guard cannot prevent
the host from deleting files written by another process during its native update.

If the native operation fails or the wrapper is interrupted after snapshot
creation, the backup remains. `recover` verifies it and exports the previous
version directories into a new destination without overwriting active or user
files. Destinations inside or overlapping the snapshot's installation home are
refused before copying, including a missing active cache after failed installation.
It does not automatically roll back the installed version or replay an
interrupted native command. If copying a backup/export itself is interrupted,
retain it and retry using a new destination; no completed snapshot is claimed.
An intact active package can be rolled back using the same guarded native update:
place a verified historical package in a separate local marketplace with the
same marketplace name, then pass that marketplace and a new backup directory to
`update`. For an exported snapshot, select one version and copy only its inventoried
files plus `package-files.json`; interpreter caches remain preserved in the export
but are not candidate package members. Validate the candidate before installing.
The native host, rather than a direct cache copy, owns the active version change.
The guard persistently binds the marketplace to the inspected local source using
native marketplace remove/add, preserving unrelated home settings. Existing non-local
marketplace registrations are refused before any mutation. Temporary
command overrides were insufficient: a fresh native session restored the old
registered version. A same-version install with a stale binding returns REBOUND
after snapshot and registration repair, without reinstalling package files.
If removal succeeds but registration fails, the snapshot retains the former source;
retry the guard with the same candidate and a new backup directory. No completion
is claimed until the persistent binding and installed bytes are verified. Keep
the registered local marketplace available for later host starts.
Ordinary updates still refuse missing/corrupt active caches. In an isolated host with a
wholly absent version directory, native `codex plugin add` against the verified
local marketplace can recreate it; this was tested with all old bytes retained
outside the cache. Do not apply that operation over partial or user-modified
contents, because native installation can delete them. Preserve and inspect such
contents first. `--resume-from` supports missing files and surviving bytes tied
to its original update snapshot; truncated or unattributed bytes remain refused.
Inventory hashes detect ordinary drift, not maliciously rewritten inventories.

## Verification

```powershell
python -m unittest tests.distribution.test_plugin_package tests.distribution.test_plugin_update
```

This builds outside the checkout, runs the packaged capture CLI against a real
foreground command, starts the packaged workflow/result CLI entrypoints, checks
catalog parity, and proves that a second build preserves existing user files by
refusing overwrite. It does not prove model selection, task completion, hook
enforcement, or live provider behavior. Guard tests also cover changed/extra files,
destructive native failure, backup corruption, concurrency and byte-for-byte
recovery. The destructive command stand-in is fault injection, not native-host
crash evidence. Separate isolated native 0.1.2 to 0.1.3 and final 0.1.3 to 0.1.4
trials confirmed guarded update, user-note refusal before invocation, native
identity/path matching, duplicate no-op and recovery export. Path-overlap and
real Windows junction rejection are also exercised by the unit suite.
An isolated native 0.1.21 to exported 0.1.16 to 0.1.21 round trip additionally
confirmed active version discovery, real child-command verification through the
restored viewer, byte-exact snapshots and a duplicate UNCHANGED result. It does
not establish restoration of hook trust, credentials or an interrupted model task.
A separate native 0.1.31 to 0.1.32 trial terminated the guard process immediately
after the native marketplace registration completed, before plugin installation.
The OS lock was released on process exit; rerunning with the same candidate and a
new backup installed successfully, then returned UNCHANGED on repeat. Both the
old 246-file snapshot and unrelated home settings/files survived; export recovery
matched that snapshot and the resumed installed viewer read real retained evidence.
This establishes restart between native commands, not interruption inside a native
file-copy operation or repair of a partially corrupted cache.
The 0.1.35 trial then constructed a partial-copy state after registration (one
candidate file retained, original cache moved intact to trial storage). Explicit
resume used the actual native installer to restore all 246 package files, kept
the original backup and partial file bytes, and returned UNCHANGED on repeat.
This is controlled interruption-state recovery, not an actual mid-copy crash.
Full CI runs these tests with the existing
distribution suite and builds the package after resource checks.
