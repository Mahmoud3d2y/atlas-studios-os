---
id: PRM-036
title: Music Shortlist
department: Post-Production
type: prompt
version: 1.0
status: approved
owner: Sound Lead
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, AIS-002, LGL-001, BRD-006]
related: [AGT-018]
tags: [ai, prompt, l3, sound]
layer: L3
agents: [AGT-018]
stages: [S18]
---

# PRM-036 — Music Shortlist

> **Purpose.** Find licensed music that fits each scene's mood and tempo, so the Sound Lead chooses quickly and nothing is proposed that Atlas cannot use.
> **Standard.** Written, versioned and tested under [AIS-002 Prompt Library Standard](../../AIS-002-prompt-library-standard.md); runs inside the five-layer architecture of [AIS-001 §6](../../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture).

| Version | Owner | Layer | Agents | Stages | Golden set |
|---|---|---|---|---|---|
| 1.0 | Sound Lead | L3 | [AGT-018 Sound Designer Agent](../../agents/AGT-018-sound-designer-agent.md) | S18 | Not yet (from the third film) |

## Contents
1. [Purpose](#1-purpose)
2. [Inputs](#2-inputs)
3. [Outputs](#3-outputs)
4. [Expected Quality](#4-expected-quality)
5. [Prompt](#5-prompt)
6. [Test](#6-test)

---

## 1. Purpose

Find licensed music that fits each scene's mood and tempo, so the Sound Lead chooses quickly and nothing is proposed that Atlas cannot use.

## 2. Inputs

| Input | Required | Source |
|---|---|---|
| Locked script and scene emotions | required | `02-script/` |
| Library catalogues the company licenses | required | Sound Lead |
| Music used on recent Atlas films | optional | previous cue sheets |

## 3. Outputs

Music shortlist (S18 record), `06-motion-sound/AS-NNNN-music-shortlist.md`.

The output starts with the AIS-001 §8 header and ends with a handoff note.

## 4. Expected Quality

- Each suggestion has library, track ID, BPM, mood, licence type and restrictions.
- Only tracks from licensed libraries; never permitted use for music (LGL-001).
- Repeats from recent films flagged.

## 5. Prompt

```text
TASK: Build the music shortlist for {{film_id}}.

FOR EACH SCENE
- Target emotion and tempo, taken from the script's emotion plan.
- 3–5 tracks from licensed libraries only: library, track ID, BPM, mood, instrumentation, licence terms (YouTube monetisation, worldwide, duration limits).
- Flag any track used on an Atlas film in the last 12 months.

RULES
- Never propose music under permitted use (LGL-001).
- Never propose replacing original archive sound with other crowd or commentary as if original (BRD-006 §1).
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
| [BRD-006 Archive & Image Treatment](../../../brand/BRD-006-archive-and-image-treatment.md) | Standard the prompt applies |

## Related Documents
- [Prompt index](../README.md)

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
