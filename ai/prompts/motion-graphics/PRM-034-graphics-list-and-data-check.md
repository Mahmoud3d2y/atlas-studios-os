---
id: PRM-034
title: Graphics List and Data Check
department: Motion Graphics & Design
type: prompt
version: 1.0
status: approved
owner: Lead Motion Designer
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, BRD-005, BRD-004, TPL-012]
related: [AGT-016]
tags: [ai, prompt, l3, motion-graphics]
layer: L3
agents: [AGT-016]
stages: [S17]
---

# PRM-034 — Graphics List and Data Check

> **Purpose.** Build the film's graphics list from the locked script and treatment, with the template, claim ID and data source for every graphic, and check that data graphics are honest before a designer animates them.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Lead Motion Designer | L3 | [AGT-016 Motion Graphics Director Agent](../../agents/AGT-016-motion-graphics-director-agent.md) | S17 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Build the film's graphics list from the locked script and treatment, with the template, claim ID and data source for every graphic, and check that data graphics are honest before a designer animates them.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Locked script | required | `02-script/` |
| Visual treatment (TPL-012) | required | `03-storyboard/` |
| Claims register | required | `01-research/` |
| BRD-005 graphic types and templates | required | context pack |

## 3. Outputs

Graphics list and data sheets, `06-motion-sound/AS-NNNN-graphics-list.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every graphic has a type, template, claim ID(s), source and date.
- Comparisons use identical definitions; scales start at zero unless BRD-005 allows otherwise and it is labelled.
- Maps: era-correct names and borders; sensitive borders flagged.

## 5. Prompt

```text
TASK: Build and check the graphics list for {{film_id}}.

STEPS
1. Go through the locked script scene by scene. List every graphic needed: type (BRD-005), template, scene/line, on-screen text (as written by people), claim IDs, data source.
2. For each data graphic (chart, comparison, timeline, tactics): build the data sheet; check same definitions, same competitions, same counting rules, honest scale, source and date line.
3. For each map: era-correct place names and borders for the date shown; flag any sensitive border or territory for the Editor-in-Chief (E3).
4. Count graphics per type against the treatment.

FORMAT
Graphics table · data sheets · flags (Blocker/Major/Minor) · counts vs treatment.

SELF-CHECK
- Any graphic without a claim ID? - Any comparison with different definitions?
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [BRD-005 Graphics System](../../../brand/BRD-005-graphics-system.md) | Standard the prompt applies |
| [BRD-004 Typography, Colour & Readability](../../../brand/BRD-004-typography-colour-and-readability.md) | Standard the prompt applies |
| [TPL-012 Film Visual Treatment](../../../templates/documents/TPL-012-film-visual-treatment.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
