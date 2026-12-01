---
id: PRM-030
title: Story Discovery and Structure Options
department: Editorial
type: prompt
version: 1.0
status: approved
owner: Head Writer
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, STY-002, STY-005, CHK-010]
related: [AGT-009]
tags: [ai, prompt, l3, storytelling]
layer: L3
agents: [AGT-009]
stages: [S08, S09]
---

# PRM-030 — Story Discovery and Structure Options

> **Purpose.** Show the writers what story material the locked research holds and offer two or three structural options with timings, so they choose with a full view. The choice and every line of narration stay human.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Head Writer | L3 | [AGT-009 Story Editor Agent](../../agents/AGT-009-story-editor-agent.md) | S08, S09 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Show the writers what story material the locked research holds and offer two or three structural options with timings, so they choose with a full view. The choice and every line of narration stay human.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Locked research package (G1) | required | `01-research/` |
| Greenlight brief | required | `00-planning/` |
| STY-002 structures and hook frameworks | required | context pack |
| Target runtime | required | brief |

## 3. Outputs

Story options memo (S08) and beat-sheet options (S09) in `02-script/`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every story element traces to claim IDs.
- Options are genuinely different (spine, opening, turn), each with honest trade-offs.
- No narration text; beats described in plain notes.

## 5. Prompt

```text
TASK: Find the story material in the locked research of {{film_id}} and propose structural options.

PART 1 — STORY MATERIAL (S08)
List, each with claim IDs:
- Candidate central questions the film could ask (max 5).
- Turns: moments where what we believed changes.
- Contradictions and unresolved questions in the evidence.
- Characters with a want, an obstacle and a change (STY-005).
- Images and scenes the evidence can actually show.

PART 2 — STRUCTURE OPTIONS (S09)
Offer 2–3 options using STY-002 structures. For each: one-line spine, cold-open idea (which verified moment), act breakdown with timings for {{runtime}}, where each turn lands, what it gains and what it risks.

RULES
- Beats are notes ("reveal that the transfer fee was never paid — C-014"), never narration sentences.
- Do not recommend one option as "the" answer; give your reasoning and let the Head Writer choose.
- If the strongest story needs a claim the evidence does not support, say so (E2).

SELF-CHECK
- Every beat has a claim ID? - Any line that reads like narration? Rewrite it as a note.
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [STY-002 Storytelling Bible](../../../storytelling/STY-002-storytelling-bible.md) | Standard the prompt applies |
| [STY-005 Characters & Narrative Devices](../../../storytelling/STY-005-characters-and-narrative-devices.md) | Standard the prompt applies |
| [CHK-010 Story Quality Review](../../../templates/checklists/CHK-010-story-quality-review.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
