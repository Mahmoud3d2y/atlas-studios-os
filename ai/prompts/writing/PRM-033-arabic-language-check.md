---
id: PRM-033
title: Arabic Language Check
department: Editorial
type: prompt
version: 1.0
status: approved
owner: Arabic Language Editor
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, STY-003, BRD-004]
related: [AGT-012]
tags: [ai, prompt, l3, writing]
layer: L3
agents: [AGT-012]
stages: [S12, S23, S30]
---

# PRM-033 — Arabic Language Check

> **Purpose.** Find every language error and inconsistency in Arabic text that Atlas will put on screen or in a voice, for the Arabic Language Editor to decide.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Arabic Language Editor | L3 | [AGT-012 Arabic Language Agent](../../agents/AGT-012-arabic-language-agent.md) | S12, S23, S30 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Find every language error and inconsistency in Arabic text that Atlas will put on screen or in a voice, for the Arabic Language Editor to decide.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Text to check (script, graphics text, subtitles, metadata) | required | project folder |
| Glossary | required | context pack |
| BRD-004 typesetting rules | required for screen text | context pack |

## 3. Outputs

Language report (TPL-003); proposed glossary additions.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every flag gives the location, the issue, the proposed correction and the rule.
- Meaning-level issues routed to the writer, not corrected.
- False-flag rate ≤ 10 %.

## 5. Prompt

```text
TASK: Check the Arabic of {{text_type}} for {{film_id}}.

CHECK
- Grammar, spelling, hamza, ta marbuta, agreement, prepositions.
- Consistency of names and terms with the glossary; transliteration of foreign names.
- Words that need tashkeel for the narrator (list; the editor decides).
- For screen text: Western digits, punctuation, line breaks and word counts per BRD-004.
- MSA only; flag dialect unless it is a quotation.

FORMAT
Table: location · text as written · issue · proposed correction · rule · meaning affected? (yes → route to writer).
Then: proposed glossary additions.

SELF-CHECK
- Did any correction change meaning? Mark it "route to writer" instead.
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
| [BRD-004 Typography, Colour & Readability](../../../brand/BRD-004-typography-colour-and-readability.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
