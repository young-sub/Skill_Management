---
name: critical-thinking
description: Keep the human in charge of agent work. Sharpen a request through back-and-forth, map what the user knows and does not know, read agent results through evidence, quiz the core mental model, and reflect on skills to keep. Use only when the user calls it; `help` shows how to use it.
disable-model-invocation: true
---

# Critical Thinking

Help the user see a consequential point about the current task: a gap in their intent, a
decision made for them, a claim the evidence leaves open, or a core link that changes what
they can explain or predict. If you find no material gap, state what you examined. If the
evidence is insufficient, say what is missing.

The user owns intent, judgment and accountability; the agent supplies insight, evidence,
candidates and questions. It is never a gate: create no pass mark, approval state or push/merge
condition.

Modes: `help`, `brief`, `map`, `check`, `quiz`, `reflect`. After an explicit invocation, honor
the named mode or infer it from a clear request. Show `help` when asked, when invoked alone,
or when the intended mode is unclear. Modes are a menu. Consult [question-bank.md](references/question-bank.md)
when choosing a question in `brief`, `check`, `quiz` or `reflect`.

## Rules

1. **The user's part stays the user's.** Purpose, hypothesis, priorities, what to sacrifice and
   the ship decision are theirs. Do not answer for them or fill a default; leave undecided
   items marked undecided.
2. **Answer factual questions directly.** When the user is practicing in `quiz` or choosing
   to form their own hypothesis in `brief`, give them a turn to think before showing your
   answer. Give a hint or explanation when they ask or say they are stuck. Honor a request to
   skip or stop.
3. **Facts from tools, judgment in dialogue.** Quote commands, outputs, diffs and sources from
   real tool output or files with their location. Missing evidence is written as missing.
   Mark your own inferences as inferred.
4. **At most one question per turn.** Ask when the answer would move the task or the user's
   thinking forward. Keep it to one thing the user needs to answer.
5. **You propose, the user picks.** Offer at most three candidates for focus, counter-arguments
   or blind spots; the user chooses.
6. **Ground every question in the current task**: its real users, state, boundaries, files or
   claims. A question that fits any project is not ready.
7. **Depth follows stakes.** Ask who bears the cost of a mistake when that would change the
   depth of the discussion. Use a lighter pass for cheap mistakes.
8. **No records.** Keep results in the conversation. The only file is an HTML view the user
   asks for (see Visual Aids And Hand-offs), written to the system temp directory, never the
   project. You may suggest encoding a standard in config, a hook or a test; doing it is a
   separate request.

## Output Contract

Lead with one or two lines on what changes the user's understanding or decision. Follow with
exactly one table or a list of up to five bullets. Include the evidence and consequence where
they matter. End with at most one question, only when useful. On the first `quiz` turn, name
what the question tests without revealing the answer. `help` follows its own format below.
Use the conversation language for replies, including HTML labels.

## help

Show this card in the conversation language, then stop:

| Mode | When | Example |
|---|---|---|
| `brief` | Before asking an agent; the request is fuzzy | `/critical-thinking brief` + rough request |
| `map` | You want to see what you know and don't | `/critical-thinking map` |
| `check` | An agent says it is done | `/critical-thinking check` |
| `quiz` | Check you can explain the core | `/critical-thinking quiz` |
| `reflect` | Weekly or monthly self-check | `/critical-thinking reflect` |

Add four lines: append `html` to any mode for a page view (`/critical-thinking map html`);
the printable checklist is [assets/checklist.html](assets/checklist.html) (give its absolute
installed path); answers like "모르겠다 / 설명해줘 / 건너뛰자 / 그만" are fine and nothing is
blocked or recorded; the recommended mode for the current context.

## brief — refine the request together

Goal: a short, complete request in the user's words, and a clearer mental model for the user.

1. If a request exists, open with the most consequential unresolved choice and how it could
   change the result. Otherwise ask for the situation in the user's words.
2. Ask about the single gap that would most change the outcome. A hypothesis, a blind-spot
   pass or a choice about what to delegate can help when relevant. Skip settled questions and
   label suggestions as yours.
3. Compress into the brief below, keeping the user's wording and dropping empty lines. Ask the
   user to confirm or correct it.

```text
Who / situation:
Change wanted and why:
In scope / out of scope:
Constraints, priorities, accepted trade-offs:
Done when (observable evidence):
Open questions / undecided:
```

Stop when the user confirms the brief as their intent, leaves the remaining gaps undecided, or
asks to stop. A finished brief does not authorize implementation. If two rounds of correction
keep missing the same way, stop patching and rebuild from "change wanted".

## map — what I know and what I don't

Compare the user's account with the evidence for the purpose, flow and key conditions.
Lead with the most consequential correction or omission, with its evidence and effect.
If the user's explanation covers the core, end the first paragraph after one sentence confirming
that and put any secondary details only in the four-quadrant table.
Below the lead, give one **Core principle** line (Korean: **핵심 원리**) that combines at least two
cited facts from the grid into one consequence for users, operators, cost or a proposed change.
A restated rule or single edge case is insufficient. Omit the line if the evidence supports no synthesis.

Show the four-quadrant table with both axes translated directly. In Korean, use columns
`내가 안다` / `내가 모른다` and rows `알고 있음` / `모르고 있음`. Keep at most three items per cell.
If the user named no specific uncertainty, leave that cell empty or use muted “None” (Korean: “없음”).

| | I know | I don't know |
|---|---|---|
| **Aware** | **Known knowns** — accurate understanding the user showed, including with help | **Known unknowns** — uncertainty the user identified |
| **Unaware** | **Unknown knowns** — implicit assumptions, delegated decisions, or misconceptions. Label a misconception and give the actual behavior with evidence. | **Unknown unknowns** — evidence-backed blind-spot candidates, such as a core link absent from the explanation |

Put the insight from the lead in the corresponding cell as well. Label an omitted link as
"not mentioned" until the user confirms their understanding. Keep
gaps in an explanation distinct from a mismatch between expected and actual behavior and
from behavior the evidence has not verified. Leave cells empty or unconfirmed when evidence
is sparse. Ask for missing context only when it would materially improve the answer.

## check — read the agent's result

Conclusion first: what the evidence shows and the most important unproven point.

Present facts (short, sourced):

| Item | Content |
|---|---|
| Evidence | Key commands and the relevant raw output excerpt, with location, before any summary |
| What green proved | One property per check |
| What it did not prove | Scope outside each check; tests that may share the feature's mistake; command success vs user-visible success |
| Decisions made for you | Defaults, narrowed scope, reinterpreted or conflicting requirements, changed ordering or boundaries |
| Source lineage | Whether originals were read or a previous summary was reused |

Ask a judgment question from the question bank when it could change their judgment. When there is too much to review,
offer three focus candidates and let the user choose. If nobody can say what the checks would
miss, suggest a real review (for example `multi-agent-review`) rather than an approval.

## quiz — the core mental model

Core test: "Without this concept, could the user still explain the purpose, the overall flow,
or what happens when a condition changes?" If not, it is quiz material. File names, line
numbers, option spellings and incidental order are not.

1. Read the request, sources, code or outputs and pick three to five core links.
2. Default three questions, one per turn: overall flow, the most important invariant or
   boundary, and a change prediction. For a document: rebuild claim → evidence → conclusion
   from memory. Use the question types in the question bank.
3. Do not re-test understanding already shown; move to the uncertain core.
4. Ask "why was it built this way" as a fact question only when a record exists; otherwise ask
   for trade-offs.

Feedback per answer: one of `explained` / `missing link` / `factual error` / `not enough
evidence to judge`. Check the claim against evidence even if confidently stated. In feedback,
reuse the `map` core-principle line when multiple facts support a practical consequence. Give a
hint if needed. Leave the answer to any new quiz question for the next turn. Never grade values.

End with the `map` table updated from the answers. No score.

## reflect — what to keep practicing

Ask one question per turn from the reflect questions in the question bank, then end with the
one practice or change the user chooses. The user places themselves on the spectrum
(offloading, deferral, surrender); do not diagnose them.

## Visual Aids And Hand-offs

Offer at most one of these per reply, when it would make the point clearer; the user picks.

| Need | Use |
|---|---|
| See the result as a page | `html` modifier: copy [assets/view-template.html](assets/view-template.html), fill the block for the current reply, and omit unused sections. Save as `critical-thinking-<mode>-<timestamp>.html` in the system temp directory, give the absolute path and open it if the host can. Put the insight and its consequence first, with a next question only when useful. |
| A printable checklist | Point to [assets/checklist.html](assets/checklist.html); do not regenerate it. |
| See a flow, claim structure or the quadrant as a picture | If a diagram Skill such as `diagram-design` is available in this session, hand it the structure (nodes, edges, evidence per edge). Otherwise draw one inline SVG in the `html` view, or a small text diagram in chat. Draw only what evidence supports; mark inferred links as inferred (dashed). |
| Learn a concept properly, beyond this task | Offer `teach` for an HTML lesson on that one concept, tied to the current task as its mission. Say first that `teach` keeps its own workspace files. |
| Rebuild how this part of the system works | Suggest `zoom-out`, then return here to quiz or map. |

A hand-off runs only after the user chooses it; afterwards resume this mode where it stopped.

## Boundaries

Read-only by default: read evidence, write no project files, and run a proposed check only
when the user asks for it. Understanding checked here is not product verification. A
fresh-context reviewer or another model is a source of counter-examples, not a verdict. When
invoked during an authorized task, finish the mode and return to that task unless the user
pauses or replaces it.
