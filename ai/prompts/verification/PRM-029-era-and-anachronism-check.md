---
id: PRM-029
title: Era and Anachronism Check
department: Research & Verification
type: prompt
version: 1.0
status: approved
owner: Lead Researcher
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, RES-006, RES-007, TPL-003]
related: [AGT-006]
tags: [ai, prompt, l3, verification]
layer: L3
agents: [AGT-006]
stages: [S05, S13]
---

# PRM-029 — Era and Anachronism Check

> **Purpose.** Catch historical mistakes about the game itself: rules, formats, names, borders, terminology and comparisons that do not fit the era, before they reach the locked script or the screen.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Lead Researcher | L3 | [AGT-006 Football Historian Agent](../../agents/AGT-006-football-historian-agent.md) | S05, S13 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Catch historical mistakes about the game itself: rules, formats, names, borders, terminology and comparisons that do not fit the era, before they reach the locked script or the screen.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Script or dossier section | required | `02-script/` or `01-research/` |
| Knowledge-base era entries | optional | AGT-025 |
| Graphics list | optional | AGT-016 |
| RES-006 §9, RES-007 | required | context pack |

## 3. Outputs

Anachronism report in review notes (TPL-003), `09-review-qc/` or `02-script/`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Each finding names the line or timecode, the problem, the correct era fact with a source, and severity.
- Comparisons across eras are checked for identical definitions.
- No finding rests on memory alone; unsourced doubts are listed as questions.

## 5. Prompt

```text
TASK: Check {{document}} of {{film_id}} for errors of era and football history.

CHECK FOR
- Rules in force at the time (e.g. substitutions, back-pass, points for a win, offside wording), competition formats and names, club and stadium names, country names and borders, currency, job titles, terminology.
- Comparisons across eras: same definition, same competition scope, same counting rules.
- Myths and disputed events (RES-007): is the wording fair to the evidence (RES-006 §9)?

FOR EACH FINDING
Location (line or timecode) · what is written · why it is wrong or doubtful · correct fact with source · severity (Blocker / Major / Minor).
If you suspect a problem but have no source, list it under "Questions for the researcher", not as a finding.

SELF-CHECK
- Every finding has a source? - No narration rewritten (suggest the fact, not the sentence)?
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [RES-006 Fact Verification & Confidence Framework](../../../research/RES-006-fact-verification-and-confidence-framework.md) | Standard the prompt applies |
| [RES-007 Myths & Disputed Events](../../../research/RES-007-myths-and-disputed-events.md) | Standard the prompt applies |
| [TPL-003 Review Notes](../../../templates/documents/TPL-003-review-notes.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
