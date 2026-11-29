# External Skill provenance

Audit date: 2026-11-29. Local base: `main` at
`fd06941d015d04713e97e754d12e5cd7959b8226`. The audit used
`git log --follow -- skills/<name>/SKILL.md` for all 22 entrypoints,
their first/current contents, and the upstream default-branch histories.
An import message or matching name alone is not proof of derivation.
`confirmed` below means an original blob/content match or a matching licensed
upstream distribution; `inferred` explicitly leaves provenance uncertain.
The concurrently edited `critical-thinking` files are excluded from content
comparison and edits.

## Compared default-branch refs

| Key | Source | Branch and commit | Commit date (UTC) |
| --- | --- | --- | --- |
| M | [mattpocock/skills](https://github.com/mattpocock/skills) | `main` / `bbadaa631c37af594e5a05c9cefacd9956136b18` | 2026-11-27 |
| I | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | `main` / `89dd7ea1627fa5a68fc528212293fa9e46ee8972` | 2026-11-28 |
| V | [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills) | `main` / `5a37a6329fbad3666c3207392a6a7c0110e92efb` | 2026-11-20 |
| A | [ibelick/ui-skills](https://github.com/ibelick/ui-skills) | `main` / `49289efa4ce27c3c174f9c90731c6ce4013830eb` | 2026-11-27 |

These refs record what was compared, not a promise to track a moving branch.
All local Skills retain `disable-model-invocation: true` and
`policy.allow_implicit_invocation: false` in `agents/openai.yaml`.
Upstream-only unsupported frontmatter such as `argument-hint` is not imported.

## Confirmed external derivations

Paths in the final column are relative to the named Skill unless qualified.

| Skill / upstream path | Evidence and import baseline | Upstream changes since that baseline | Local adaptations retained | Disposition and changed files |
| --- | --- | --- | --- | --- |
| `teach` / [M: skills/productivity/teach](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/productivity/teach) | Local `6eda4f4` entrypoint is an exact upstream blob introduced at `e3d8b735ef92ec9554b07f11f408089d81289eed`. | Workspace paths anchored to invocation directory; fluency versus retention, retrieval/spacing/interleaving, reusable lesson assets, primary-resource recommendations, equal-length quiz options and varied correct-answer positions; companion-format wording refresh. | Supported frontmatter only; explicit-only policies; format links resolve inside the Skill, learning artifacts in the user's workspace. | **updated** to M; `SKILL.md`, four `*-FORMAT.md`, generated `LICENSE`. |
| `prototype` / [M: skills/engineering/prototype](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/prototype) | Local `6eda4f4` entrypoint is an exact upstream blob from `f304057d61d3df3c9fd992ac2b6e3833cb9325fb`. | July/August updates moved from throwaway defaults toward retained primary-source experiments and careful comparison (latest body `3216582`). The local rewrite already covers those improvements. | Rewrites at `48f55a0`, `4c6891c`, `298743d`: requested artifact/count, existing stack, meaningful failure checks, authorization for real effects/cleanup, fair comparison and production follow-through. | **kept local** instruction bodies and companions; generated `LICENSE` added. |
| `zoom-out` / [M: historical skills/engineering/zoom-out](https://github.com/mattpocock/skills/tree/7afa86d3a5dd96edde06ffa014e16c64e733681e/skills/engineering/zoom-out) | Local `6eda4f4` entrypoint is the exact upstream blob present at `7afa86d3a5dd96edde06ffa014e16c64e733681e`. | Deleted by `e112a6b03cd7893a36760fea1d387dffa6cba80a` on 2026-06-17; absent at M. | Local how/why split, evidence versus inference, bounded history, read-only explanation and continuation of authorized work. | **kept local**, not deleted or replaced; generated `LICENSE` added. |
| `diagnose` / [M: skills/engineering/diagnosing-bugs](https://github.com/mattpocock/skills/tree/bbadaa631c37af594e5a05c9cefacd9956136b18/skills/engineering/diagnosing-bugs) | Local `6eda4f4` entrypoint is the exact upstream `skills/engineering/diagnose/SKILL.md` blob present at `7afa86d3a5dd96edde06ffa014e16c64e733681e`. Upstream renamed it at `221ffca96736afefdc08ca7cf0b3965e9ea83f41` (`R097`). | New name, revised debugging workflow and an interactive-loop shell template; latest relevant edit `f3fc5632f401156837ee3872f14fe33ccf1024ea` checks that an injected mutation actually landed, already covered by local probe validation. | Extensive Harness rewrite: current task/feedback ownership, proportional diagnosis, environment recovery, independently checked observations and reusable prevention evidence. No upstream name/script replacement. | **kept local** behavior; full original MIT notice appended to canonical `authoring/skills/diagnose/SKILL.md`, then generated `SKILL.md`. |
| `impeccable` / [I: .agents/skills/impeccable](https://github.com/pbakaus/impeccable/tree/89dd7ea1627fa5a68fc528212293fa9e46ee8972/.agents/skills/impeccable) | Local import `c77b4d0` (2026-09-06); entrypoint, both launchers and OpenAI metadata match `831cabee8b4bc1a2b66e5ae22003e9a19b57d464` (Skill 4.2.1, engine 0.1.2). Existing Apache-2.0 license matches upstream. | Skill 4.12.0 / engine 0.1.32; split critique/new-work references, mode guidance, motion review, generate/foundations commands, browser selection/session fixes, context fallback, bundled engine digests, cache verification, stale-sibling detection, download diagnostics and staging fixes. | Project UI discovery and requested reuse paragraphs; mapped `reference/project-reuse.md`; explicit-only policy; local `13a3453` Windows PowerShell fallback, visible errors, bounded transfer and normal TLS validation. Self-containment wording corrected in hooks/live; Windows GitHub asset-host suffix length corrected for outage diagnostics. | **updated** to I with local merge; `SKILL.md`, 6 `agents/` files, 42 `reference/` files and 9 `scripts/` files (58 total). Existing `LICENSE` retained; modified-file notices identify local adaptations. |
| `fixing-accessibility` / [A: skills/fixing-accessibility](https://github.com/ibelick/ui-skills/tree/49289efa4ce27c3c174f9c90731c6ce4013830eb/skills/fixing-accessibility) | Local import `c77b4d0`; body matches current upstream except final newline, MIT license exactly matches Julien Thibeaut's notice. Latest upstream skill edit is `df4eb34c5dee830e8e36490d6fde3451c187339b` (2026-02-19). | No semantic changes since import. | `be6f92a` project UI guide/shared-owner discovery and actual keyboard/focus/state observations; explicit-only policy. | **unchanged**; no files changed. |
| `vercel-react-best-practices` / [V: skills/react-best-practices](https://github.com/vercel-labs/agent-skills/tree/5a37a6329fbad3666c3207392a6a7c0110e92efb/skills/react-best-practices) | Local import `c77b4d0`; the 75 imported vendor files match pre-import upstream `063bee94c3f4df8453406c830b0a7df0f2860278` after trailing-whitespace normalization. Metadata/README state MIT; compiled guide credits Vercel Engineering. | The entire 76-file upstream subtree, including 70 rules and compiled AGENTS, is unchanged between that baseline and V. | Import-time trailing-space normalization; `be6f92a` project UI/state/accessibility preservation paragraph; explicit-only metadata. | **unchanged**; no files changed. |

The Impeccable launcher merge adopts the stronger upstream trust anchor: the
expected engine digest comes from bundled `scripts/engine-checksums.txt`, not a
checksum downloaded beside the executable. The local PowerShell fallback still
uses ordinary certificate validation. A missing/mismatched digest refuses
execution. Native regression fixtures exercise both cmd and Git Bash with
temporary caches and loopback HTTP; this is separate from live design quality.

One inherited Windows limitation remains: a PATH `.cmd`/`.bat` engine shim is
invoked through `CALL`, which can expand percent expressions in arguments again.
The ordinary pinned executable path does not use that shim branch. This audit
retains upstream shim handling rather than claiming arbitrary-argument fidelity.

## Investigated candidates without an established upstream

No guessed upstream is used to overwrite these Skills. A dependency, common
name, or unsuccessful search does not establish authorship.

| Skill | Evidence / first local commit | Classification | Source/ref and action |
| --- | --- | --- | --- |
| `multi-agent-review` | `6eda4f4` repo initialization; original researcher/challenger counts and model-routing prose, later local rewrites. Exact-phrase searches did not establish a public original; similarly named review repositories describe different workflows. | **inferred local / unresolved provenance** | No established upstream/ref; unchanged. Original import URL/ref would permit a real comparison. |
| `explore-idea` | `9f033b0` (2026-07-19), "add harness v2 design contracts"; explicit integration with this repository's `design-goal` and direct-development policy. | **inferred repository-local** | No established upstream/ref; unchanged. |
| `recall` | `298743d` (2026-10-18), "add task playbooks and scoped recall"; repository-specific task/handoff/evidence reconciliation and later removal of retired workflow names. | **inferred repository-local** | No established upstream/ref; unchanged. |
| `finance-research` | `6eda4f4`; original metadata names "Hermes Agent", but no source URL. Korean/Telegram preferences and user-specific reference set already existed in the first snapshot. | **inferred user-authored/generated / unresolved provenance** | No established upstream/ref; unchanged. A model/host author label is not an external repository. |
| `hwp-form-fill` | `e191343` (2026-09-22), "Add HWP form fill skill to distribution"; narrow Korean form-preservation workflow and local validation scripts. | **inferred integration, direct derivation unresolved** | [python-hwpx](https://github.com/airmang/python-hwpx) is a dependency; [hwpx-plugins](https://github.com/airmang/hwpx-plugins) is a related integration, not a verified source. No source ref assigned; unchanged. |

## Remaining inventory

The following first-entrypoint commits and mapped sources support local
authorship, without proving the absence of conceptual external influences.
They are **inferred repository-local**, with no verified external upstream and
no upstream refresh in this audit.

| Skill | First commit | Current source ownership |
| --- | --- | --- |
| `agent-workflow` | `c7c064a` | `authoring/skills/agent-workflow/SKILL.md` |
| `architect` | `66c3cee` | `authoring/skills/architect/SKILL.md` |
| `close-goal` | `9d73977` | `authoring/skills/close-goal/SKILL.md` |
| `design-goal` | `9f033b0` | `authoring/skills/design-goal/SKILL.md` |
| `execute-codex-goal` | `94f5fa7` | `authoring/skills/execute-codex-goal/SKILL.md` |
| `maintain-agent-harness` | `9d73977` | `authoring/skills/maintain-agent-harness/SKILL.md` |
| `maintain-project-verification` | `c7c064a` | `authoring/skills/maintain-project-verification/SKILL.md` |
| `setup-agent-harness` | `be87141` | `authoring/skills/setup-agent-harness/SKILL.md` |
| `setup-project-verification` | `c7c064a` | `authoring/skills/setup-project-verification/SKILL.md` |
| `critical-thinking` | `fd06941` | Excluded from content audit and edits by user instruction; no provenance conclusion. |

## Ownership, licensing and future updates

- `authoring/licenses/mattpocock-MIT.txt` is the unmodified upstream MIT notice.
  The resource map generates copies inside `teach`, `prototype` and `zoom-out`.
  `diagnose` retains the notice inline in its canonical entrypoint so the strict
  Harness cohort resource set remains unchanged. Regenerate these resources;
  never edit their generated copies.
- Impeccable's Apache-2.0 license and bundled third-party notices are retained.
  Its entrypoint and references are independent sources, except the mapped
  `reference/project-reuse.md`, which remains owned by
  `authoring/references/repair-and-reuse.md`.
- The two unchanged frontend Skills retain their existing MIT metadata/notices.
  Vercel's compared tree supplies no separate LICENSE file; its MIT statement
  and engineering attribution are retained as supplied.
- Compare an import/last-reviewed snapshot to upstream separately from local
  adaptations. Keep deliberate local rewrites when semantics conflict. Report
  upstream deletion/rename without deleting/renaming the local Skill.
- The only unresolved provenance decisions are the unknown original sources
  above. No migration or removal decision is required to keep the current local
  rewrites; supplying original URLs/refs would improve their future maintenance.

Related verification Features: `ui-standards`, `design-engine-launch`,
`exploration-learning`, `workflow-distribution`, and documentation. License-only
changes do not alter diagnosis/prototype/explanation behavior. The resource map,
two public manifests, affected inventory/Feature documentation and native
launcher tests accompany the Skill changes. No plugin package, installed Skill,
global configuration or release metadata is updated by this audit.
