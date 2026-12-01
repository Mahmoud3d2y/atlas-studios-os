---
id: PRM-032
title: Script Mechanics Check
department: Editorial
type: prompt
version: 1.0
status: approved
owner: Head Writer
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, STY-003, TPL-009, PRD-008]
related: [AGT-010]
tags: [ai, prompt, l3, writing]
layer: L3
agents: [AGT-010]
stages: [S10]
---

# PRM-032 — Script Mechanics Check

> **Purpose.** Check the mechanics of a human-written script against STY-003 so writers fix errors before story editing: claim IDs, numbers, names, dates, sentence length for voice, quotes and timing.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Head Writer | L3 | [AGT-010 Scriptwriter Agent](../../agents/AGT-010-scriptwriter-agent.md) | S10 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Check the mechanics of a human-written script against STY-003 so writers fix errors before story editing: claim IDs, numbers, names, dates, sentence length for voice, quotes and timing.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Script draft (TPL-009) | required | `02-script/` |
| Claims register | required | `01-research/` |
| Glossary | required | context pack |
| STY-003 §2–§6 | required | context pack |

## 3. Outputs

Script check report (TPL-003), `02-script/`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- 100 % of factual sentences checked for claim IDs.
- Quotes compared character by character with the source transcript.
- No narration written or rewritten.

## 5. Prompt

```text
TASK: Check the mechanics of script {{draft_version}} of {{film_id}}.

CHECK
1. Every sentence with a number, date, name, score or factual claim has a claim ID in the claims column. List those without.
2. Numbers, names and dates follow STY-003 §5 and the glossary.
3. Quotes match the source transcript exactly (STY-003 §6); timecodes present.
4. Sentences longer than the STY-003 limit for voice; tongue-twisters; ambiguous pronouns. Flag only, do not rewrite.
5. Reading time per scene at the narration rate in STY-003; total vs target.
6. Spelling and grammar flags (Arabic Language Agent does the full language pass).

FORMAT
Table: line · issue type · what is wrong · rule · severity. Then timing table.

REFUSAL
If anyone asks you to draft or rewrite narration, refuse in one line and report E4 (red line 4).
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [STY-003 Scriptwriting Manual](../../../storytelling/STY-003-scriptwriting-manual.md) | Standard the prompt applies |
| [TPL-009 Documentary Script](../../../templates/documents/TPL-009-documentary-script.md) | Standard the prompt applies |
| [PRD-008 AI & Automation in Production](../../../production/PRD-008-ai-and-automation-in-production.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
