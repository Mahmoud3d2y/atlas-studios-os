---
id: PRM-027
title: Research Plan and Source Sweep
department: Research & Verification
type: prompt
version: 1.0
status: approved
owner: Lead Researcher
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, RES-002, RES-003, RES-005, TPL-002]
related: [AGT-005]
tags: [ai, prompt, l3, research]
layer: L3
agents: [AGT-005]
stages: [S05]
---

# PRM-027 — Research Plan and Source Sweep

> **Purpose.** Turn a greenlit brief into a research plan and a first, tiered list of sources and leads, so human researchers start from a map instead of a blank page. Speed without lowering the evidence bar of RES-002 and RES-005.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Lead Researcher | L3 | [AGT-005 Research Director Agent](../../agents/AGT-005-research-director-agent.md) | S05 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Turn a greenlit brief into a research plan and a first, tiered list of sources and leads, so human researchers start from a map instead of a blank page. Speed without lowering the evidence bar of RES-002 and RES-005.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Greenlight brief (S04) | required | project `00-planning/` |
| Knowledge-base read pack on the topic | optional | AGT-025 |
| RES-002 §5, RES-005, RES-003 entry format | required | context pack |
| Languages and archives available | optional | Lead Researcher |

## 3. Outputs

Research plan section and source list in the research dossier (TPL-002), `01-research/AS-NNNN-research-dossier.md`; proposed source registry rows (RES-003 format).

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every source row has: full citation (RES-002 §9), type, proposed tier with reason, access route, language.
- Leads and sources clearly separated; no item is called verified.
- Research questions cover every factual promise in the brief.
- Fails if any fact appears without a source or if a tier is presented as decided.

## 5. Prompt

```text
TASK: Build the research plan and first source sweep for {{film_id}} "{{working_title}}".

INPUTS
- Greenlight brief: {{brief}}
- Knowledge-base read pack: {{kb_pack}} (may be empty)
- Standards excerpts: RES-002 §5, RES-005 source hierarchy, RES-003 registry format

STEPS
1. List the research questions the film must answer to keep every promise in the brief. Group them: people, events, numbers, context, disputes.
2. For each question, list where the best evidence is likely to be (source types from RES-005), in priority order.
3. List the sources and leads you can identify from the inputs. For each: citation in Atlas style, type, proposed tier (T1/T2/T3) with one-line reason, language, access route. Mark items you only know of but have not seen as LEAD.
4. Flag early risks: single-source key facts, known myths (RES-007), living people facing allegations, archive likely to be hard to license.
5. Propose the first week's research priorities.

OUTPUT CONTRACT
Fill the "Research plan" and "Sources" sections of TPL-002 and a table of proposed RES-003 rows.

SELF-CHECK
- Does any sentence state a fact without a source? Mark it UNVERIFIED or remove it.
- Is every tier marked "proposed"?
- Did you quote, not paraphrase, any source text?
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [RES-002 Research & Verification Bible](../../../research/RES-002-research-and-verification-bible.md) | Standard the prompt applies |
| [RES-003 Source Registry](../../../research/RES-003-source-registry.md) | Standard the prompt applies |
| [RES-005 Source Hierarchy & Evidence Standard](../../../research/RES-005-source-hierarchy-and-evidence-standard.md) | Standard the prompt applies |
| [TPL-002 Research Dossier](../../../templates/documents/TPL-002-research-dossier.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
