---
id: PRM-028
title: Claims Consistency and Evidence Check
department: Research & Verification
type: prompt
version: 1.0
status: approved
owner: Fact-Checker
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, RES-006, RES-005, PRD-002]
related: [AGT-008]
tags: [ai, prompt, l3, verification]
layer: L3
agents: [AGT-008]
stages: [S07]
---

# PRM-028 — Claims Consistency and Evidence Check

> **Purpose.** Find every inconsistency in numbers, dates and names across the research documents, and summarise the evidence for each claim against the RES-006 minimums, so the human Fact-Checker can decide quickly and well.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Fact-Checker | L3 | [AGT-008 Fact Checker Agent](../../agents/AGT-008-fact-checker-agent.md) | S07 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Find every inconsistency in numbers, dates and names across the research documents, and summarise the evidence for each claim against the RES-006 minimums, so the human Fact-Checker can decide quickly and well.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Claims register | required | `01-research/` |
| Research dossier | required | TPL-002 |
| Sources cited | required | source registry and files |
| RES-006 §3–§5 | required | context pack |

## 3. Outputs

Inconsistency report and per-claim evidence summary (S07 record, `01-research/AS-NNNN-claims-check.md`).

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every inconsistency lists both versions with their sources.
- Evidence summary per claim states: sources, tiers, independence (RES-006 §4), minimum met yes/no/unclear, proposed confidence.
- Zero claims marked verified by the agent.

## 5. Prompt

```text
TASK: Check the claims of {{film_id}} for consistency and summarise the evidence for each claim.

INPUTS
- Claims register: {{claims_register}}
- Research dossier: {{dossier}}
- Source files and registry entries: {{sources}}
- RES-006 §3 (minimum evidence by claim type), §4 (independence test), §5 (confidence levels)

STEPS
1. Cross-check every number, date, name spelling, score, venue and competition across all documents. List each mismatch with both versions and where each appears.
2. For each claim in the register: list the sources supporting it, their tiers, whether they are independent (RES-006 §4: different origin, not copying each other), and whether the RES-006 §3 minimum for its claim type is met.
3. Propose a confidence level (A–X) with one line of reasoning. Label it "proposed".
4. Flag claims that rest on one source, on circular sources, or on a source of the wrong type for the claim.

OUTPUT CONTRACT
Table A: inconsistencies (item · version 1 + source · version 2 + source · severity Blocker/Major/Minor).
Table B: claims (claim ID · claim type · sources and tiers · independent? · minimum met? · proposed confidence · note).

SELF-CHECK
- Did you mark anything verified? Remove it; only the Fact-Checker verifies.
- Did you resolve a disagreement yourself? Report both sides instead (E2).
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
| [RES-005 Source Hierarchy & Evidence Standard](../../../research/RES-005-source-hierarchy-and-evidence-standard.md) | Standard the prompt applies |
| [PRD-002 Review & Approval Process](../../../production/PRD-002-review-and-approval-process.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
