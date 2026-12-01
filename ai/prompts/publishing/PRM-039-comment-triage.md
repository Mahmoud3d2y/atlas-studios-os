---
id: PRM-039
title: Comment Triage
department: Publishing & SEO
type: prompt
version: 1.0
status: approved
owner: Publishing Manager
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, RES-001, CHK-008]
related: [AGT-023]
tags: [ai, prompt, l3, publishing]
layer: L3
agents: [AGT-023]
stages: [S33]
---

# PRM-039 — Comment Triage

> **Purpose.** Sort the audience's comments so people see correction claims, important questions and abuse first, and catch every possible error in a published film within 24 hours.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Publishing Manager | L3 | [AGT-023 Publishing & Community Agent](../../agents/AGT-023-publishing-and-community-agent.md) | S33 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Sort the audience's comments so people see correction claims, important questions and abuse first, and catch every possible error in a published film within 24 hours.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Comment export | required | YouTube Studio |
| Claims register | required | `01-research/` |
| RES-001 §12 corrections rules | required | context pack |

## 3. Outputs

Comment triage report, `10-release/AS-NNNN-comment-triage-YYYY-MM-DD.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every comment that disputes a fact is listed with the claim ID it concerns.
- Categories consistent; abusive or legal-risk comments flagged.
- No replies posted.

## 5. Prompt

```text
TASK: Triage comments on {{film_id}} for {{date_range}}.

CATEGORIES
1. Correction claims (a viewer says a fact is wrong) — list each with the claim ID it concerns and whether the viewer offers a source. ALWAYS first.
2. Sensitive (politics, religion, tragedy, living people, legal threats).
3. Questions worth answering.
4. Praise and ideas for future films.
5. Spam and abuse.

For 1: E3 to the Editor-in-Chief within 24 h. For 3–4: optional draft replies (MSA, friendly, no new facts without a claim ID); sensitive topics get no draft.

RULE: never post or reply. A person does.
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
| [CHK-008 G7 Published](../../../templates/checklists/CHK-008-g7-published.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
