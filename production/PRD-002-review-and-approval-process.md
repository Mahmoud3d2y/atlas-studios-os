---
id: PRD-002
title: Review & Approval Process
department: Production Management
type: process
version: 1.0
status: approved
owner: Head of Production
approver: CEO
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [PRD-001, ORG-003, ORG-004]
related: [PRD-006, PRD-007, COM-005, COM-009, COM-010]
tags: [production, review, approval, gates, revisions, sign-off]
---

# PRD-002 — Review & Approval Process

> **Purpose.** How work is submitted, reviewed, returned, revised and approved at every stage and gate of the [Production Pipeline (PRD-001)](PRD-001-production-pipeline.md), so that weak work never moves forward and every decision leaves a record.
> **Applies to.** Every maker, reviewer and approver on a film; the Producer, who runs the loop; the Head of Production, who owns it.
> **Not covered here.** Who signs which gate → [ORG-003 §2](../organization/ORG-003-raci-and-approval-matrix.md#2-stage-gates-and-who-signs-them). How to write a note (Where/What/Why/Fix and severity) → [ORG-004 §5](../organization/ORG-004-communication-and-collaboration.md#5-feedback-standard). Meeting formats → [ORG-004 §3.2](../organization/ORG-004-communication-and-collaboration.md#32-film-meetings).

## Contents
1. [Principles](#1-principles)
2. [The Review Loop](#2-the-review-loop)
3. [Submitting Work for Review or a Gate](#3-submitting-work-for-review-or-a-gate)
4. [Review Decisions](#4-review-decisions)
5. [Returning Work](#5-returning-work)
6. [Revision Tracking, Round Limits and Escalation](#6-revision-tracking-round-limits-and-escalation)
7. [Changing Something After It Is Locked](#7-changing-something-after-it-is-locked)
8. [Department Release Sign-off](#8-department-release-sign-off)
9. [Gate Reference G0–G8](#9-gate-reference-g0g8)
10. [Service Levels](#10-service-levels)
11. [Records and Audit](#11-records-and-audit)

---

## 1. Principles

1. **A gate is binary.** It passes or it does not. There is no "pass with conditions" for Blocker or Major notes.
2. **Return early, return precisely.** The cheapest place to fix a problem is the stage that created it. Reviewers return work to that stage, not merely to the previous step.
3. **Every return explains itself.** A return without a reason and a standard is invalid (ORG-004 §5).
4. **One voice to the maker.** The Producer consolidates notes; the maker never receives contradictory instructions.
5. **Approvers are not authors.** An approver who rewrites the work becomes its maker and loses the right to approve it (ORG-003 §10).
6. **Silence is not approval** for an accountable role or a key holder.
7. **Every review leaves a record** in the film folder: review notes, the decision, and the revision log entry.

## 2. The Review Loop

```text
   ┌──────────┐   ┌───────────┐   ┌──────────┐   ┌─────────────┐   ┌──────────────────────────┐
   │ 1 SUBMIT │──►│ 2 INTAKE  │──►│ 3 REVIEW │──►│ 4 CONSOLIDATE│──►│ 5 DECIDE                 │
   │  maker   │   │  Producer │   │ reviewers│   │   Producer   │   │ A role: Pass · Pass-Minor │
   └──────────┘   └─────┬─────┘   └──────────┘   └─────────────┘   │ · Return · Stop           │
        ▲               │ incomplete                                └──────┬─────────┬──────────┘
        │               ▼                                                  │ Return  │ Pass
        │         returned unread                                          ▼         ▼
        │                                                         ┌──────────────┐  ┌────────────┐
        └─────────────────────────────────────────────────────────│ 6 REVISE     │  │ 7 SIGN &   │
                         re-submit with change note               │ maker, logged│  │ HAND OFF   │
                                                                  └──────────────┘  └────────────┘
```

| Step | Who | What happens | Time limit |
|---|---|---|---|
| 1 Submit | Maker | Posts the submission packet (§3) | — |
| 2 Intake | Producer | Checks the packet is complete; incomplete packets are returned unread with the missing items named | 4 working hours |
| 3 Review | Reviewers named in ORG-003 / the stage card | Each writes notes in the review notes file ([TPL-003](../templates/documents/TPL-003-review-notes.md)) | 2 working days (1 for re-reviews) |
| 4 Consolidate | Producer | Merges notes into one numbered list, removes duplicates, flags conflicts; the A role resolves conflicts | 1 working day |
| 5 Decide | Accountable role | Chooses one outcome (§4) and records it | Same day as consolidation |
| 6 Revise | Maker | Fixes, records each note's resolution in the revision log ([TPL-004](../templates/documents/TPL-004-revision-log.md)), re-submits with a change note | As set in the return notice |
| 7 Sign & hand off | A role; maker | A role signs the stage or gate; maker sends the hand-off note (ORG-004 §7) | Same day |

## 3. Submitting Work for Review or a Gate

A submission packet has five parts. The Producer returns it unread if any part is missing.

| Part | Content |
|---|---|
| **Deliverable** | Versioned file or link (`AS-NNNN-<deliverable>-v0N`) |
| **Stage or gate** | Which stage card or gate the submission is for |
| **Self-check** | The stage checklist from [PRD-006](PRD-006-stage-manual.md), every item ticked or explained; for gates, the gate checklist (CHK-001 to CHK-009) |
| **Change note** | For re-submissions: which numbered notes are addressed and how |
| **Records** | Links to the records the stage must leave (PRD-001 §9) |

## 4. Review Decisions

| Outcome | Meaning | Allowed when | Next step |
|---|---|---|---|
| **Pass** | The work meets the standard | No open notes above Suggestion | Sign; hand off |
| **Pass – Minor accepted** | Meets the standard; listed Minor notes are accepted as they are | Only Minor or Suggestion notes open, and the A role accepts each Minor **in writing** | Sign; accepted Minors recorded in the revision log |
| **Return** | Does not meet the standard | Any Blocker or Major note, or Minors the A role will not accept | Return notice (§5); maker revises |
| **Stop / escalate** | The work cannot reach the standard within this film's premise, time or budget | Kill criteria met; repeated failure (§6); Tier 0 issue | Decision by the gate's A role or the EP (PRD-001 §11) |

A reviewer may not approve "subject to" a fix that has not been made. If the fix is small, the maker makes it and the reviewer re-checks the same day.

## 5. Returning Work

### 5.1 The return notice
Every return uses this notice, at the top of the review notes file:

```text
RETURN NOTICE · Film AS-NNNN · Deliverable <name> v0N · Gate/Stage <Gx/Sxx> · Date
Decision: RETURNED by <role>
Why (summary): <one or two sentences: the main reason the work is not ready>
Standard not met: <document and section, e.g. PRD-006 S16 quality standards; PRD-007 §6>
Notes to fix: <numbers of Blocker and Major notes>
Return to stage: <Sxx, the stage that created the problem>
Re-submit by: <date>   Round: <n of 2>
What will make it pass: <the test the re-submission must meet>
```

### 5.2 Where work goes back to
Work returns to the stage that created the defect. Downstream stages that depended on it are re-checked after the fix.

| Defect found | Typically found at | Return to | Also re-check |
|---|---|---|---|
| False, unverified or single-source claim | S13, S27, S31 | S05–S07 (research) | S10–S13 script lines using it; graphics; description |
| Story structure or hook does not work | S11, S21 | S09 (narrative design) | S10–S13, storyboard |
| Language error | S20, S31 | S12 | VO pickup; subtitles |
| Visual implies something untrue (wrong match, year, player) | S16, S21, S27 | S16 (storyboard) | Clearance log |
| Asset without legal basis | S16, S21, S27 | S15 (rights plan) | Storyboard; cut |
| Unlabelled reconstruction or AI-generated image | S16, S27, S31 | S16 / S23 | QC |
| Graphic with wrong figure | S23, S27, S31 | S17 (graphics list) and the fact source | Final fact-check |
| Mix or loudness failure | S25, S31 | S25 | QC |
| Packaging not true to the film | S28–S31 | S28 / S29 | Metadata |
| Description or subtitle error | S30, S31 | S30 | QC |

### 5.3 What a return is not
- It is not a rejection of the person. Returns are about the work and the standard.
- It is not a chance to reopen decisions signed at an earlier gate, unless raised as a Blocker with a reason (ORG-004 §6). Reopening a gate is decided by that gate's A role.

## 6. Revision Tracking, Round Limits and Escalation

### 6.1 The revision log
Each film has one revision log in `09-review-qc/` ([TPL-004](../templates/documents/TPL-004-revision-log.md)). Every note that was not accepted as is gets a line: note ID, stage, severity, reviewer, resolution (fixed / declined with reason / accepted Minor), version where fixed, re-checked by. The log is the source for revision KPIs (PRD-007 §8) and for the post-mortem.

### 6.2 Round limits
| Round | Allowed by | What happens |
|---|---|---|
| 1–2 | Normal | Standard loop |
| 3 | Head of Production approves | Producer writes a one-paragraph cause: unclear brief, inconsistent notes, skill gap or genuinely hard problem |
| 4 | Executive Producer approves | Short review meeting (30 min): EP decides to continue with changes (new maker, reviewer or scope), reshape, or stop |
| 5+ | Not allowed | The film is reshaped or stopped (PRD-001 §11) |

### 6.3 Never let weak work progress
- **No next stage on an open return.** The next stage does not start until the return is closed. Preparation work listed on the next stage card (e.g. ingest and logging in S19) may continue.
- **Same Blocker twice** at the same gate → automatic escalation to the EP, whatever the round count.
- **Late discovery** of a Blocker that an earlier gate should have caught is recorded as an "escape" in the revision log, with the gate that missed it. Escapes are reviewed in the post-mortem; repeated escapes trigger a checklist change.
- **Schedule pressure is never a reason to pass a gate.** The release date moves (PRD-001 §8).

## 7. Changing Something After It Is Locked

Locked items: the claims register (G1), the script (G2), the storyboard and VO (G3), the structure (G4), picture, sound and clearance (G5), the release package (G6).

| Step | Who | What |
|---|---|---|
| 1 Request | Anyone | Change request in the revision log: what, why, which locked item |
| 2 Impact | Producer | Lists every downstream deliverable affected (VO pickups, graphics, subtitles, clearance, schedule, cost) |
| 3 Checks | Fact-Checker / Rights Manager / Language Editor as relevant | New or changed claims are verified; new assets cleared |
| 4 Decide | A role of the gate that locked the item | Approve or refuse; after G5, only Blocker and Major fixes are allowed (ORG-004 §6) |
| 5 Apply | Makers | Change applied; downstream items updated; versions recorded |

A changed fact after G2 always goes back through the Fact-Checker before the change reaches VO, graphics or subtitles.

## 8. Department Release Sign-off

Publishing cannot happen until every department that touched the film has signed. The sheet is part of G6 and is saved as `09-review-qc/AS-NNNN-release-signoff.md`. Each signer certifies only their own area. While one person holds several roles (ORG-001 §5), they sign each line in the named role; separation rules still apply.

| # | Department / role | Certifies | Key? |
|---|---|---|---|
| 1 | Research & Fact-checking (Lead Researcher, Fact-Checker) | Final fact-check complete at timecode; description and subtitles contain no unverified claim | — |
| 2 | Story (Head Writer) | Film matches the locked script and approved changes | — |
| 3 | Language (Arabic Language Editor) | Narration, on-screen text, title, description and subtitles are correct MSA; names consistent | — |
| 4 | Narration (Narration Director) | Final VO is approved; all pickups in | — |
| 5 | Creative & Brand (Creative Director) | Look, sound and packaging meet brand documents | — |
| 6 | Editing (Lead Editor) | Master is the locked, conformed version; technical specs met | — |
| 7 | Motion (Lead Motion Designer) | All graphics final and matched to the approved list | — |
| 8 | Sound & Music (Sound Lead) | Final mix within spec; stems and cue sheet delivered | — |
| 9 | Localization (Localization & Subtitles Specialist) | Subtitles match final narration and timing | — |
| 10 | Packaging (Packaging Lead) | Thumbnail and title final, cleared and true | — |
| 11 | Publishing (Publishing Manager) | Metadata pack, schedule and upload files ready | — |
| 12 | Partnerships (Head of Partnerships), if sponsored | Sponsor obligations and disclosure met (COM-008) | — |
| 13 | Production (Head of Production) | Gate log complete; budget closed or reconciled; records filed | — |
| 14 | **Rights (Rights Manager)** | Every asset has a recorded legal basis | **Rights key** |
| 15 | **Quality (QA Lead)** | Final QC passed (PRD-003) | **QA key** |
| 16 | **Editorial (Editor-in-Chief)** | Truth, fairness, packaging honesty, Charter §8 | **Editorial key** |
| — | **Release approval (Executive Producer)** | All lines above signed; release approved with date and time | — |

## 9. Gate Reference G0–G8

| Gate | Submitted by | Entry criteria (summary) | Evidence | Approved by | Decision within |
|---|---|---|---|---|---|
| G0 Greenlight | Development Producer | S01–S04 done; sign-offs HOP, RM, PKG | Greenlight brief, CHK-001 | EIC | 2 working days |
| G1 Research locked | Lead Researcher | Claims register complete; spot check passed | Dossier, claims register, CHK-002 | EIC | 2 working days |
| G2 Script locked | Head Writer | Narrative review, language edit, fact-check done | Locked script, fact-check log, CHK-003 | EIC (EP if EIC wrote it) | 2 working days |
| G3 Edit-ready | Producer | Storyboard covers 100 % of lines with rights-routed visuals; VO approved; editing plan approved | Storyboard, VO session notes, rights plan, editing plan, CHK-004 | CD | 2 working days |
| G4 Rough cut approved | Producer | Full-length cut to storyboard; story works | Rough cut, review notes, CHK-005 | EP | 2 working days after review |
| G5 Final cut & rights cleared | Producer | Picture and sound final; final fact-check; Rights key | Master, logs, CHK-006 | EP | 1 working day after review |
| G6 QC, packaging & release | Producer | QC passed; packaging final; department sign-off sheet; three keys | QC report, sign-off sheet, CHK-007 | EP (release approval) | Go/no-go meeting |
| G7 Published | Publishing Manager | Live and verified | Publish record, CHK-008 | Head of Growth | Same day |
| G8 Closed | Head of Growth | Day-90 post-mortem; KB updates merged or registered | Post-mortem, AIP numbers, CHK-009 | EP | 10 working days after day 90 |

Detailed approvers and sign-offs are in [ORG-003 §2](../organization/ORG-003-raci-and-approval-matrix.md#2-stage-gates-and-who-signs-them).

## 10. Service Levels

| Activity | Standard |
|---|---|
| Intake check of a submission | 4 working hours |
| First review | 2 working days |
| Re-review | 1 working day |
| Consolidation of notes | 1 working day |
| Gate decision after consolidation | Same working day |
| Hand-off acceptance | 1 working day |
| Post-publish defect: decision to fix or unpublish | 1 hour (EP) |

Missed service levels are tracked as pipeline KPIs (PRD-007 §8). A reviewer who cannot meet a deadline says so before it, not after.

## 11. Records and Audit

Every loop produces records that feed the knowledge base:

| Record | Template | Feeds |
|---|---|---|
| Review notes and return notices | [TPL-003](../templates/documents/TPL-003-review-notes.md) | Revision log; post-mortem |
| Revision log | [TPL-004](../templates/documents/TPL-004-revision-log.md) | Revision KPIs; escapes; post-mortem |
| Signed gate checklists | CHK-001 to CHK-009 | Gate log; audit |
| Release sign-off sheet | §8 | G6; audit |
| Change requests after lock | Revision log | Post-mortem |

**Audit.** Each month the QA Lead audits one film's records end to end (all gates present, signed in order, by the right roles, with no Blocker or Major open at pass). Findings go to the Head of Production and into the COM-010 audit programme. A gate signed out of order or by the wrong role is a process breach recorded in the post-mortem.

---

## Dependencies
| Document | Why |
|---|---|
| [PRD-001 Production Pipeline](PRD-001-production-pipeline.md) | Stages and gates this process controls |
| [ORG-003 RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md) | Approvers, keys and vetoes |
| [ORG-004 Communication & Collaboration System](../organization/ORG-004-communication-and-collaboration.md) | Feedback standard, revisions, hand-offs, meetings |

## Related Documents
- [PRD-006 Stage Manual](PRD-006-stage-manual.md)
- [PRD-007 Production Metrics & KPIs](PRD-007-production-metrics-and-kpis.md)
- [COM-005 Decision Log](../company/COM-005-decision-log.md) (overrides of vetoes)
- [COM-009 Decision Framework](../company/COM-009-decision-framework.md)
- [COM-010 Governance & Continuous Improvement](../company/COM-010-governance-and-continuous-improvement.md)

## Future Improvements
- Replace manual intake checks with production-board rules (a gate card cannot move without its checklist and sign-offs).
- Set gate-specific service levels from one quarter of data.
- Add a review-quality score (were notes specific, standard-based, consistent?) for reviewers.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 1.0 | CEO | Initial version: review loop, submission packet, four decisions, return notice and return-to map, revision log, round limits and escalation, change after lock, department release sign-off, gate reference G0–G8, service levels, records and audit | Founder brief "Documentary Production System" (2026-11-30); DEC-008 |
