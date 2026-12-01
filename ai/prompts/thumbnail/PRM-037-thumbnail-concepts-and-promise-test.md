---
id: PRM-037
title: Thumbnail Concepts and Promise Test
department: Packaging
type: prompt
version: 1.0
status: approved
owner: Packaging Lead
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, RES-001, BRD-004, LGL-001]
related: [AGT-021]
tags: [ai, prompt, l3, thumbnail]
layer: L3
agents: [AGT-021]
stages: [S28]
---

# PRM-037 — Thumbnail Concepts and Promise Test

> **Purpose.** Propose thumbnail concepts built from the film's strongest verified moments and cleared images, each tested against the packaging promise test and readability rules, for the Packaging Lead to choose.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Packaging Lead | L3 | [AGT-021 Thumbnail Director Agent](../../agents/AGT-021-thumbnail-director-agent.md) | S28 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Propose thumbnail concepts built from the film's strongest verified moments and cleared images, each tested against the packaging promise test and readability rules, for the Packaging Lead to choose.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Final cut stills and key moments | required | `05-edit/` |
| Clearance log (packaging rights) | required | `08-rights/` |
| Title options | optional | AGT-011 |
| Past CTR data | optional | AGT-024 |

## 3. Outputs

Concept sheet, `07-packaging/AS-NNNN-thumbnail-concepts.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- 5–8 concepts, each with image source and licence basis for packaging.
- Each passes the RES-001 §10 promise test or is dropped.
- No AI-generated faces or invented scenes.

## 5. Prompt

```text
TASK: Propose thumbnail concepts for {{film_id}}.

FOR EACH CONCEPT (5–8)
- Visual idea: which real image (asset ID), crop, focal point, gold point (BRD-002).
- Text (max 3 words, MSA), if any.
- Pairing with which title option.
- Promise test (RES-001 §10): does the film deliver exactly this, and when? Yes / No (drop if no).
- Rights: packaging allowed under the asset's licence? (never permitted use).
- Readability at phone size and contrast (BRD-004).

RULES
- No AI faces, no invented scenes, no fake expressions (PRD-008 §4, S28).
- Background clean-up or extension only on licensed images and only where allowed.
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [RES-001 Editorial Standards & Ethics](../../../research/RES-001-editorial-standards-and-ethics.md) | Standard the prompt applies |
| [BRD-004 Typography, Colour & Readability](../../../brand/BRD-004-typography-colour-and-readability.md) | Standard the prompt applies |
| [LGL-001 Copyright & Fair Use Manual](../../../legal/LGL-001-copyright-and-fair-use-manual.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
