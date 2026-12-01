---
id: PRM-038
title: Metadata Draft
department: Packaging
type: prompt
version: 1.0
status: approved
owner: Packaging Lead
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, RES-001, BRD-006, PRD-008]
related: [AGT-022]
tags: [ai, prompt, l3, seo]
layer: L3
agents: [AGT-022]
stages: [S30]
---

# PRM-038 — Metadata Draft

> **Purpose.** Draft the description, chapters and tags from the final script, true to the film and easy to find for Arabic-speaking viewers, with every factual line tied to a claim ID and the required disclosures included.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Packaging Lead | L3 | [AGT-022 SEO Director Agent](../../agents/AGT-022-seo-director-agent.md) | S30 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Draft the description, chapters and tags from the final script, true to the film and easy to find for Arabic-speaking viewers, with every factual line tied to a claim ID and the required disclosures included.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Final script and chapter timecodes | required | `02-script/`, `05-edit/` |
| Claims register | required | `01-research/` |
| Search demand notes | optional | AGT-022 research |
| Disclosure lines (BRD-006 §4, PRD-008 §7) | required | context pack |

## 3. Outputs

Metadata draft, `07-packaging/AS-NNNN-metadata.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every factual sentence has a claim ID.
- Description opening matches the film's promise; no clickbait.
- Required disclosures and source credits present.

## 5. Prompt

```text
TASK: Draft metadata for {{film_id}}.

PRODUCE
1. Description (MSA): first two lines state what the film is and its question; then a short summary; then chapters; then sources and credits; then disclosures (restoration, colourisation, reconstruction, AI use as required).
2. Chapters with timecodes, names from the chapter cards.
3. Tags: search phrases Arabic speakers use (with Gulf variants where relevant); no misleading or unrelated tags.
4. Claim-ID column for every factual sentence.

SELF-CHECK
- Any fact without a claim ID? - Any line that promises more than the film delivers? - Disclosures complete?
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
| [BRD-006 Archive & Image Treatment](../../../brand/BRD-006-archive-and-image-treatment.md) | Standard the prompt applies |
| [PRD-008 AI & Automation in Production](../../../production/PRD-008-ai-and-automation-in-production.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
