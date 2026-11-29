# Agent Documentation Index

- [External Skill provenance](architecture/skill-provenance.md): confirmed origins,
  pinned upstream comparisons, local adaptations and unresolved source attribution.

- [0.3.1 critical-thinking Skill](plugins.md#version-031): explicit-only `help`/`brief`/`map`/`check`/`quiz`/`reflect` modes that keep the human in charge of agent work; conversation-only, no records, hooks or gates.
- [0.3.0 removal of hooks and the delegation flow](plugins.md#version-030): no PreToolUse/SubagentStop/Stop hooks, no acceptance-author/implementer agents, no `delegate.py`/`acceptance_gate.py`/`risk_gate.py`, no `swarm`. No version beat plugin-OFF on outcome (0.1.88/0.1.89 19 vs 18 and 21 vs 22 of 24 at 1.17–1.22x tokens per success; 0.2.x sealed flow 0/3 vs OFF 1/3, light loop 1/3 vs 1/3 at 2.3x cost), and the Stop guard counted any verifier reply as verification. The 21 explicit-only Skills and shared scripts are unchanged; `agent-workflow` is a plain current-tree loop.

- [0.2.2 delegation state machine and review fixes](plugins.md#version-022): `delegate.py` orders delegated work without model calls and plugin agents plus `PreToolUse`/`SubagentStop` hooks hold the stages; the verifier waiver needs a clean sealed pass under the integration ref's table (built-in HIGH list without one); ablation counts only failed assertions and splits added blocks; MED is never `recheck` PASS; package bytes keep Git's line endings.
- [0.2.1 lighter hooks](plugins.md#version-021): no prompt hook (its shell-scoped selector never reached the host), one Stop process that runs the sealed acceptance gate before the independent-check rule, no repeated check for a contract whose base left `HEAD` or whose work is already in `origin/HEAD`, and Windows hooks that skip the `python3` Store stub.

- [0.2.0 risk tiers and the rest of the design](plugins.md#version-020): one run-and-observe command per product, a read-only delegation boundary check, reverts as regression tasks and capacity-gated parallel tasks; `risk_gate.py` reads the risk table from the integration ref and sorts finished work into HIGH (sensitive paths, changed existing tests, references from sensitive files), LOW (registered classes with full sealed-check evidence) and MED (the rest); reverted paths move up a tier, LOW is re-checked on the integration tip, and with a sealed contract only HIGH still needs the independent verifier.

- [0.1.99 sealed acceptance](plugins.md#version-0199): `agent-workflow` is explicit-only; an author sub-agent writes acceptance tests from the verbatim request before implementation, `acceptance_gate.py` seals them in the Git directory, and a Stop hook (Codex: the Skill) checks the current tree in a disposable checkout, reports hunks no sealed test notices and uncovered scenarios, and blocks a failing tree at most three times.

- [0.1.98 assertion-only proof](plugins.md#version-0198): `probe_check.py prove` accepts only a base failure by assertion (unittest summary, JUnit XML or vitest/jest JSON); import and collection errors no longer count. It also takes tests from outside the project and has a preservation mode for refactoring.

- [0.1.97 router and guard removal](plugins.md#version-0197): the prompt hook stops routing (90/162 right against 127 with no router) and the Stop guard keeps only the independent-check rule; the final-edit and probe-registration rules that blocked 0/112 eval cells are gone.

- [Direction research](research/direction-research-20261031.md): 2026-02+ sources (187, verified and red-teamed by Codex) on removing the human bottleneck. Teams that cut human gates invested in judgment the agent cannot edit and in blast-radius limits, not in-session instructions. Design in dependency order: a per-product run-and-observe command, a sealed pre-implementation acceptance contract with deterministic strength checks, risk-tiered integration, a blast-radius profile, an event-driven failure-to-asset loop; remove the prompt router now.

- [0.1.97 on main (PR #8), merged in 0.2.1](plugins.md#version-0197-on-main-pr-8): stored-data rules are enforced at one boundary and confirmed by an empty bypass search plus a killed boundary-removal probe; probes need a passing baseline and report crashes as `ERROR`; the Stop guard needs the verifier's verdict (the violations-to-probe rule is not carried over). External formal-verification skills are not adopted by default. Fixes the Harness cohort install rollback behind the failing `Validate distribution` runs.

- [Lean audit](research/lean-audit-20261030.md): rebuilt from OFF with deterministic counts. Static always-on plugin context is about 600 tokens, but the ON−OFF gap is 377–406k tokens per cell, mostly longer sessions and process artifacts. The prompt router is right on 90/162 real prompts against 127 with no router. The Stop guard blocked 0/112 eval cells and 1/280 real runs. Lean = OFF + the independent check; the [3-arm pre-registration and OFF probes](../evals/lean-audit/README.md) are unrun.

- [0.1.95 workflow](plugins.md#version-0195): Optional TypeScript LSP, writer reference checks plus table/column write searches with text-search fallback, a lean acceptance-first body, stated assumptions and a verifier that treats missed paths under universal rules as violations. Local package validation is separate from installed LSP or model outcome evidence.

- [Failure replay](research/failure-replay-20261030.md): every valid plugin-ON failure counted by cause (missed alternate write path 6, mismatched hidden expectation 5, unrelated timeout 1; Stop guard blocked 0); on 6 rebuilt path-miss attempts the shipped independent check changed 5 by the pre-registered rule (named the missed path in 2), the write-path inventory 0 within a prompt, so the next paid step is the pre-registered [L5 ON/OFF with an L4 ablation](../evals/l5-on-off/README.md).

- [Shell-edit sizing 0.1.94](plugins.md): a real session edited 61 lines only through heredocs and a Python script and the Stop guard stayed silent; the guard now treats file-writing interpreter scripts as edits and sizes the turn's change with read-only `git diff --numstat`.

- [Lean bodies 0.1.93](research/agent-coding-system-direction.md#현재-상태): the `agent-workflow` and `diagnose` bodies read on every delegated task shrink from 13.9KB to 12.7KB; an independent verifier compared old and new twice and the six dropped or weakened directives it found were restored; environment recovery links to its existing reference row.

- [Findings to guardrails 0.1.92](research/agent-coding-system-direction.md#현재-상태): fixed independent-check violations become `origin: independent-check` probes (Stop guard asks once; the probe report counts origins) and answered user decisions go to `.harness/decisions.md`, read by the implementer and the next verifier.

- [Independent check 0.1.91](research/agent-coding-system-direction.md#독립-경로-검증-사용자-결정으로-채택-0191): delegated behavior changes end with a fresh sub-agent verifier that sees only the verbatim request and the diff; the Claude Code Stop guard asks for it once; adopted by user decision without a measured OFF gain.

- [Independent path check, offline](research/independent-path-check-offline.md): pre-registered falsification of a fresh-verifier device on v2 reference/partial items; both verifiers missed the false-alarm criterion, so the device is not built, and replayed flags show the v2 hidden checks miss real reference defects.

- [Lean delegation 0.1.88/0.1.89](research/lean-delegation-0.1.88.md): explicit-only Skills, silent prompt hook, measured routes, delegation levers, probe registry, the v1 OFF/ON evaluation (criteria not met) and the 0.1.89 suite v2 evaluation with short workspace recovery.

- [Delegated-work verification 0.1.86/0.1.87](research/delegated-work-verification-0.1.86.md): UTF-8 hooks, NOT_CONNECTED, durable scope and human business value, mandatory bypass proof, REVIEW_ONLY, request routes and the paid scenario gate with real-project results.

- [Verification guardrails 0.1.84](research/verification-guardrails-0.1.84.md): human Markdown verification report, final-edit Stop guard, executable architecture/UI guardrail criteria, legacy lookup fix and Feature Map history move.

- [Delegation verification 0.1.83](research/delegation-verification-20261022.md): outcome summaries, actual Labeler storage/permission checks, bypass prevention, guide reuse and proof-backed check consolidation.

- [Verification reliability follow-up](research/verification-reliability-0.1.82.md): task closure, scoped native evidence, execution lifecycle, accessible artifacts and atomic review batches.

- [Local 0.1.81 runtime verification](research/runtime-verification-0.1.81.md):
  project-first browser discovery, owned server/source/storage checks, controlled
  failures and scoped package consumption; actual-product adoption remains separate.

- [Local 0.1.80 follow-up](research/luna-0.1.80-followup.md): cohort installation
  alignment, accurate display omissions, preparation reuse and final-edit capture lookup.

- [Local 0.1.79 improvements](research/luna-0.1.79-local-improvements.md): request-scoped
  hook context, opt-in final-source binding and local measurements after the retained
  0.1.78 experiment; separate from installed/native model acceptance.

- [Plugin readiness](research/agent-coding-system-direction.md#현재-기준--2026-10-21--로컬-0180): local 0.1.80 baseline, retained acceptance and remaining native boundaries; [build and use](plugins.md).

- [Native plugin use](research/native-plugin-use-results.md): prepared permission-profile comparison and scoped task review closure; retained 0.1.75 reuse, repairs and Narrator evidence. Authenticated test-home native completion remains separate; Claude Code excluded by user choice.

Read applicable AGENTS and `.harness/project.yaml` first. Load ignored `.harness/environment-exceptions.json` once per task; honor `skip_until_manual_reenable` and its fallback.

- [Current design](research/agent-coding-system-direction.md): six outcomes and the 2026-10-21 V1–V6 implementation list with owners and acceptance criteria. This is the design authority; planned connections are not completed behavior.
- [Archived improvement roadmap](research/archive/agentic-coding-improvement-roadmap.md): stages 0–6 (including 4A) implemented; retained plan and bounded evidence, not current instructions; [stage 0 compatibility and baselines](research/stage0-compatibility-results.md) records scoped implementation and its limits.
  [Stage 1 task verification](research/stage1-task-verification-results.md) records task-specific routing, connected-flow observations and preserved lookup boundaries.
  [Stage 2 feedback and success reuse](research/stage2-feedback-reuse-results.md) records correction, procedure extraction and fresh-context consumption, separately from package checks.
  [Stage 3 UI and guide reuse](research/stage3-ui-guide-reuse-results.md) records shared-owner discovery, visual comparison and executed guide repair.
  [Stage 4 architecture and impact](research/stage4-architecture-results.md) records design ownership, implementation and affected regression consumption.
  [Stage 4A playbooks and recall](research/stage4a-playbooks-recall-results.md) records task procedure selection, explanation/recovery boundaries and design comparison consumption.
  [Stage 5 effect evaluation](research/stage5-effect-evaluation-results.md) records fresh-context review discovery, same-condition fault controls and bounded adoption decisions.
  [Stage 6 parallel delegation](research/stage6-parallel-delegation-results.md) records swarm ownership, sequential/parallel implementation, integration and resume evidence.
- [Current execution instructions](research/plugin-continuous-improvement-next-session.md): improve from observed gaps, without reopening completed work.
- [System](system.md), [architecture](architecture/harness.md), [domain ownership](agents/domain.md): runtime and source boundaries.
- [Feature Map](feature-map.md): user functions, owners and executable checks.
- [Testing](testing.md): impact selection, current commands, execution and evidence rules.
- [Agent workflow](agents/workflow.md): repository delivery/Git policy; explicit session authorization remains authoritative.
- [Global guidance](agents/global-guidance.md): canonical global rules and revision backups; [B4 adoption](research/global-guidance-b4-adoption.md), measured efficiency and follow-up steps.
- [Plugin packaging](plugins.md), [Skill inventory](architecture/skill-inventory.md): local package, distribution and host boundaries.
- [Tracker integration](agents/issue-tracker.md), [triage labels](agents/triage-labels.md): optional tracking.

## Results and historical evidence

- [Installed release 0.1.78 experiments](research/installed-release-0.1.78-results.md): actual remote Skill/native plugin installs, browser fault controls, task reuse, interruption and optional global guidance in isolated homes; model discovery remains unverified.

These are scoped execution records, not current task lists or fresh PASS results.

- [Global guidance behavior comparison](research/global-guidance-behavior-results.md): five-task A/B4 comparison and one-clause follow-up; evidence for the subsequent B4 adoption and operating-environment limits.
- [Initial global guidance trial](research/global-guidance-trial.md): historical B1/B2 results and links to later comparisons.
- [pstack comparison and practical verification](research/pstack-practical-comparison.md): six outcome priorities, direct-lookup repair and bounded product evidence; no comparative model benchmark.
- [0.1.70 follow-up consumption](research/workflow-followup-results.md): resumed product request, execution-derived runner repair, fresh-context reuse and host boundary disposition.
- [0.1.69 workflow improvement](research/workflow-improvement-results.md): scoped request completion, structural prevention, guide reuse, frozen package and isolated product evidence.
- [0.1.68 hardening](research/core-hardening-results.md): required checks, TaskStore/public API, capture publication, package and isolated product evidence.
- [Implementation results](research/agent-workflow-implementation-results.md): preceding versions and their limits.
- [Luna 0.1.78 comparison](research/luna-0.1.78-benchmark-results.md): 60 fresh OFF/ON attempts, official outcomes, functional observations, evaluator limits and environment interruption; [earlier Luna execution](research/luna-benchmark-execution.md), [benchmark plan](research/agentic-harness-benchmark-plan.md).
- [Labeler pilot](research/labeler-verification-pilot.md), [pstack analysis](research/pstack-analysis.md): bounded product/research evidence.
- [Archive](research/archive/index.md): superseded design/review/next-session material and prior testing notes.
- [v2 release](releases/v2.0.0.md), [v2 pilot](pilots/harness-v2-pilots.md): historical release evidence.
