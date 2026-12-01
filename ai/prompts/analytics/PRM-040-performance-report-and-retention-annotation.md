---
id: PRM-040
title: Performance Report and Retention Annotation
department: Audience Development
type: prompt
version: 1.0
status: approved
owner: Audience Analyst
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, PRD-007, TPL-006, DST-006]
related: [AGT-024]
tags: [ai, prompt, l3, analytics]
layer: L3
agents: [AGT-024]
stages: [S34, S35]
---

# PRM-040 — Performance Report and Retention Annotation

> **Purpose.** Fill the performance report on time and annotate the retention curve against the script and cut, separating what happened from why we think it happened.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Audience Analyst | L3 | [AGT-024 Analytics Director Agent](../../agents/AGT-024-analytics-director-agent.md) | S34, S35 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Fill the performance report on time and annotate the retention curve against the script and cut, separating what happened from why we think it happened.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Analytics export for day 1/7/28/90 | required | YouTube Analytics |
| Final script with timecodes | required | `02-script/` |
| Channel medians | required | previous reports |
| TPL-006 | required | context pack |

## 3. Outputs

Performance report (TPL-006), `11-post-mortem/AS-NNNN-performance-dNN.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Numbers copied exactly from the export, with date and sample size.
- Every drop or rise over the threshold annotated with the script line or scene.
- Causes labelled as hypotheses with a proposed test.

## 5. Prompt

```text
TASK: Fill the day-{{day}} performance report for {{film_id}}.

STEPS
1. Fill TPL-006 numbers from the export: views, CTR, average view duration, retention at 30 s, 1 min, 25/50/75 %, subscribers, traffic sources, top regions (Gulf markets first).
2. Compare each with the channel median and the film's target.
3. Annotate the retention curve: every drop or rise > {{threshold}} points within 30 s → timecode → scene and script line → what happens on screen.
4. Hypotheses: for each annotation, a possible cause labelled HYPOTHESIS and a way to test it in a future film.

RULES
- Fact vs hypothesis always labelled. - State sample sizes; no conclusions from tiny samples.
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [PRD-007 Production Metrics & KPIs](../../../production/PRD-007-production-metrics-and-kpis.md) | Standard the prompt applies |
| [TPL-006 Performance Report](../../../templates/documents/TPL-006-performance-report.md) | Standard the prompt applies |
| [DST-006 Post-Mortem Process](../../../distribution/DST-006-post-mortem-process.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
