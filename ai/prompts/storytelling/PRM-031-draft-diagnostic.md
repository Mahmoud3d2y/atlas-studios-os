---
id: PRM-031
title: Script Draft Diagnostic
department: Editorial
type: prompt
version: 1.0
status: approved
owner: Head Writer
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, CHK-010, STY-002, STY-003]
related: [AGT-009, AGT-011]
tags: [ai, prompt, l3, storytelling]
layer: L3
agents: [AGT-009, AGT-011]
stages: [S11]
---

# PRM-031 — Script Draft Diagnostic

> **Purpose.** Give the writers a fast, specific, standards-based diagnosis of a script draft before human story editing: where viewers may leave, what is unclear, what is set up and never paid off.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Head Writer | L3 | [AGT-009 Story Editor Agent](../../agents/AGT-009-story-editor-agent.md), [AGT-011 Hook Engineer Agent](../../agents/AGT-011-hook-engineer-agent.md) | S11 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Give the writers a fast, specific, standards-based diagnosis of a script draft before human story editing: where viewers may leave, what is unclear, what is set up and never paid off.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Script draft (TPL-009) | required | `02-script/` |
| CHK-010 Story Quality Review | required | context pack |
| Retention curves of past films | optional | AGT-024 |

## 3. Outputs

Diagnostic notes in TPL-003 review notes, `02-script/`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Each note: line reference, CHK-010 line or STY-002 section, the problem, why it matters, severity.
- Notes ranked by impact; at most 20.
- No rewritten lines.

## 5. Prompt

```text
TASK: Diagnose script draft {{draft_version}} of {{film_id}} against CHK-010 and STY-002.

LOOK FOR
- Hook: is the central question clear within the first 60 seconds? What is the first payoff and when?
- Retention risks: stretches over 90 s without new information, tension or image change; repeated information; slow act openings.
- Clarity: names, dates and stakes a first-time viewer cannot follow.
- Set-ups without payoffs; payoffs without set-ups; open loops never closed (curiosity loop ledger).
- Emotional curve: does it follow the plan; where is it flat?
- Historical integrity (pass/fail line of CHK-010): any compression or ordering that could mislead.
- Reading time per scene vs target.

FORMAT
Max 20 notes, ranked. Each: line/scene · problem · standard (CHK-010 line or STY-002 §) · why it matters · severity. Describe the problem; never supply replacement narration.

SELF-CHECK
- Any note that contains a rewritten sentence? Remove the sentence, keep the diagnosis.
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [CHK-010 Story Quality Review](../../../templates/checklists/CHK-010-story-quality-review.md) | Standard the prompt applies |
| [STY-002 Storytelling Bible](../../../storytelling/STY-002-storytelling-bible.md) | Standard the prompt applies |
| [STY-003 Scriptwriting Manual](../../../storytelling/STY-003-scriptwriting-manual.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
