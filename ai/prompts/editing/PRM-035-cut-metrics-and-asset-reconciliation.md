---
id: PRM-035
title: Cut Metrics and Asset Reconciliation
department: Post-Production
type: prompt
version: 1.0
status: approved
owner: Lead Editor
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, BRD-002, TPL-011, LGL-001]
related: [AGT-017]
tags: [ai, prompt, l3, editing]
layer: L3
agents: [AGT-017]
stages: [S21, S22, S27]
---

# PRM-035 — Cut Metrics and Asset Reconciliation

> **Purpose.** Measure a cut against the BRD-002 pace and movement rules and reconcile every clip on the timeline with the clearance log, so the editors and the Rights Manager see problems before review.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Lead Editor | L3 | [AGT-017 Video Editor Agent](../../agents/AGT-017-video-editor-agent.md) | S21, S22, S27 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Measure a cut against the BRD-002 pace and movement rules and reconcile every clip on the timeline with the clearance log, so the editors and the Rights Manager see problems before review.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Timeline export (EDL/XML) and cut | required | `05-edit/` |
| Clearance log (TPL-011) | required | `08-rights/` |
| Visual treatment pace plan | required | TPL-012 |
| BRD-002 §8, §12–§15 | required | context pack |

## 3. Outputs

Cut metrics report and asset reconciliation (TPL-003), `05-edit/`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every timeline clip matched or listed as unmatched.
- Metrics computed per part: ASL, cut vs dissolve ratio, breathing shots, still-move scale and direction.
- Permitted-use durations summed per clip and per film.

## 5. Prompt

```text
TASK: Measure cut {{cut_version}} of {{film_id}} and reconcile its assets.

PART 1 — METRICS
Per part: average shot length vs target; share of cuts vs dissolves (≥ 90 % cuts); breathing shots per act; still moves over 108 % or with two directions; chapter dips present.

PART 2 — RECONCILIATION
Match each clip on the timeline (source file, in/out) to a clearance log row. List: unmatched clips; clips whose legal basis is missing; permitted-use (PU) clips with their duration, and PU totals per clip (≤ 10 s) and per film (≤ 60 s); licences expiring before release + 1 year.

FORMAT
Metrics table · reconciliation table · flags with severity. Unmatched or unlicensed clips are E3 to the Rights Manager.

SELF-CHECK
- Timecodes exact? - Did you make any editorial judgement? Report, do not decide.
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [BRD-002 Visual Direction Bible](../../../brand/BRD-002-visual-direction-bible.md) | Standard the prompt applies |
| [TPL-011 Clearance Log](../../../templates/documents/TPL-011-clearance-log.md) | Standard the prompt applies |
| [LGL-001 Copyright & Fair Use Manual](../../../legal/LGL-001-copyright-and-fair-use-manual.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
