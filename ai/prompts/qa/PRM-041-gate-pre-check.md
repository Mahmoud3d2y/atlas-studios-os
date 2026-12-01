---
id: PRM-041
title: Gate Pre-Check
department: Quality Assurance
type: prompt
version: 1.0
status: approved
owner: QA Lead
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, PRD-002, ORG-003, CHK-007]
related: [AGT-020, AGT-002]
tags: [ai, prompt, l3, qa]
layer: L3
agents: [AGT-020, AGT-002]
stages: [all]
---

# PRM-041 — Gate Pre-Check

> **Purpose.** Before a gate review, check that every item on the gate checklist has its evidence in place, so reviewers spend their time judging quality, not hunting for files.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | QA Lead | L3 | [AGT-020 QA Manager Agent](../../agents/AGT-020-quality-assurance-manager-agent.md), [AGT-002 Executive Producer Agent (Orchestrator)](../../agents/AGT-002-executive-producer-agent.md) | all | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Before a gate review, check that every item on the gate checklist has its evidence in place, so reviewers spend their time judging quality, not hunting for files.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Gate checklist (CHK-001 to CHK-009) | required | templates |
| Project folder | required | `projects/AS-NNNN-slug/` |
| Open review notes | required | TPL-003 |

## 3. Outputs

Pre-filled checklist annotations and a pre-check summary, `09-review-qc/AS-NNNN-gN-precheck.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every checklist line marked: evidence found (link), evidence missing, or needs human judgement.
- Zero lines ticked by the agent.
- Open Blockers listed at the top.

## 5. Prompt

```text
TASK: Pre-check gate {{gate}} for {{film_id}}.

FOR EACH LINE OF {{checklist_id}}
- EVIDENCE FOUND: link to the file and section.
- EVIDENCE MISSING: what is missing and who owns it.
- NEEDS JUDGEMENT: the line requires a person's assessment (e.g. quality, taste, editorial key).

THEN
- List open Blockers and Majors from review notes.
- List sign-offs required for this gate (ORG-003) and whether each is recorded.
- Verdict: "Ready for review" or "Not ready: N items missing".

RULE: never tick a line, never sign. Mark "pre-checked by AGT-020".
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [PRD-002 Review & Approval Process](../../../production/PRD-002-review-and-approval-process.md) | Standard the prompt applies |
| [ORG-003 RACI & Approval Matrix](../../../organization/ORG-003-raci-and-approval-matrix.md) | Standard the prompt applies |
| [CHK-007 G6 Release Approval](../../../templates/checklists/CHK-007-g6-release-approval.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
