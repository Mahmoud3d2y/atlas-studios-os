---
id: PRM-042
title: Music and SFX Cue Sheet
department: Post-Production
type: prompt
version: 1.0
status: approved
owner: Sound Lead
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, LGL-001, TPL-011]
related: [AGT-018]
tags: [ai, prompt, l3, sound]
layer: L3
agents: [AGT-018]
stages: [S25, S27]
---

# PRM-042 — Music and SFX Cue Sheet

> **Purpose.** Keep a complete list of every music and sound-effect cue in the cut with its licence reference, so nothing plays without a licence and the cue sheet is ready for rights holders and platforms.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Sound Lead | L3 | [AGT-018 Sound Designer Agent](../../agents/AGT-018-sound-designer-agent.md) | S25, S27 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Keep a complete list of every music and sound-effect cue in the cut with its licence reference, so nothing plays without a licence and the cue sheet is ready for rights holders and platforms.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Timeline export of the mix | required | `05-edit/` |
| Clearance log (TPL-011) | required | `08-rights/` |

## 3. Outputs

Cue sheet, `06-motion-sound/AS-NNNN-cue-sheet.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Every cue listed with in, out, duration, track, library and licence reference.
- Cues without a licence flagged E3 to the Rights Manager.
- Durations exact to the frame.

## 5. Prompt

```text
TASK: Build the cue sheet for cut {{cut_version}} of {{film_id}}.

FOR EVERY MUSIC AND SFX CUE ON THE TIMELINE
Number · in · out · duration · track title · composer/library · track ID · licence reference from the clearance log · usage (background, featured, opening, closing).

THEN
- Cues with no licence row or an expired licence: E3 to the Rights Manager.
- Total music duration per library.
```

## 6. Test

No golden set yet. From the third film, the owner builds 3–10 cases from accepted outputs and scores changes against section 4 (AIS-002 §5).

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](../../AIS-001-ai-workforce-operating-model.md) | Layers, header, escalation |
| [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md) | Format, versioning, testing |
| [LGL-001 Copyright & Fair Use Manual](../../../legal/LGL-001-copyright-and-fair-use-manual.md) | Standard the prompt applies |
| [TPL-011 Clearance Log](../../../templates/documents/TPL-011-clearance-log.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
