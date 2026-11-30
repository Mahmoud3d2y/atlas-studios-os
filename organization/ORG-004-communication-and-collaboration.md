---
id: ORG-004
title: Communication & Collaboration System
department: Executive Office
type: process
version: 2.0
status: approved
owner: CEO
approver: CEO
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [COM-002, ORG-001, ORG-003]
related: [ORG-002, COM-009, COM-010, PRD-001, PRD-002, PRD-006, DST-006]
tags: [organization, communication, meetings, reviews, feedback, conflict]
---

# ORG-004 — Communication & Collaboration System

> **Purpose.** Defines how departments communicate: film meetings, reviews, feedback, revisions, hand-offs, conflict resolution, creative disagreements and documentation updates, so that every interaction follows a repeatable system instead of personal habit.
> **Applies to.** Everyone, including freelancers.
> **Not covered here.** Company meeting cadence (daily, weekly, monthly, quarterly) → [COM-002 §5](../company/COM-002-operating-system.md#5-operating-cadence). Who approves → [ORG-003](ORG-003-raci-and-approval-matrix.md). How to weigh competing priorities → [COM-009](../company/COM-009-decision-framework.md).

## Contents
1. [Principles](#1-principles)
2. [Where Communication Happens](#2-where-communication-happens)
3. [Meetings](#3-meetings)
4. [Reviews](#4-reviews)
5. [Feedback Standard](#5-feedback-standard)
6. [Revisions](#6-revisions)
7. [Hand-offs](#7-hand-offs)
8. [Conflict Resolution](#8-conflict-resolution)
9. [Creative Disagreements](#9-creative-disagreements)
10. [Documentation Updates](#10-documentation-updates)
11. [External Communication](#11-external-communication)

---

## 1. Principles

1. **Written by default.** If it matters tomorrow, it is written today, in the right place.
2. **One place for each thing.** Film matters on the film's board card and folder; decisions in the Decision Log; rules in documents.
3. **One voice per film.** The Producer is the single point of contact for a film's team and freelancers.
4. **Feedback is a deliverable.** It has a format, a deadline and an owner, like any other deliverable.
5. **Argue with reasons, decide by role, then commit.** Disagreement is welcome before a decision and closed after it.
6. **Respect always.** Critique the work, never the person (COM-002 §9).

## 2. Where Communication Happens

| Need | Channel | Rule |
|---|---|---|
| Quick question | Team channel / department thread | Answer within 4 working hours (1 hour if a gate is blocked) |
| Anything about a film | Film's board card, film folder | The card holds status and links; the folder holds documents |
| Feedback on a deliverable | Review notes file in the film folder (`05-edit/AS-NNNN-review-rough-cut.md` etc.) | Never only in chat |
| Decision (L3/L4) | Decision record + [Decision Log](../company/COM-005-decision-log.md) | Within 24 hours of the decision |
| Rule or process | The owning document, via pull request | COM-003 §17 |
| Urgent escalation (error after publish, strike, backlash) | Direct call/message to the escalation owner, then written record | COM-002 §7 |
| Announcement | Team channel post with link | Pinned for a week |

## 3. Meetings

### 3.1 Company meetings
Daily check-ins, the weekly pipeline review, Story & Packaging room and Audience review, and monthly and quarterly meetings are defined in [COM-002 §5](../company/COM-002-operating-system.md#5-operating-cadence). In addition:

| Meeting | When | Chair | Attendees | Output |
|---|---|---|---|---|
| **Leadership sync** (30 min) | Weekly, after the pipeline review | CEO | Leadership team (ORG-001 §3) | Cross-department blockers resolved; L3 decisions queued |

### 3.2 Film meetings
Every film has the same meeting set, linked to its gates.

| Meeting | When | Chair | Attendees | Purpose | Output |
|---|---|---|---|---|---|
| **Kick-off** (30 min) | After G0 | Producer | EIC, RES, HW, CD, PKG, RM | Align on story, angle, look, packaging promise, risks, schedule | Kick-off note in `00-planning/` |
| **Research hand-off** (30 min) | At G1 | Lead Researcher | HW, FC, Archive Producer | Walk through dossier, disputed points, archive availability | Questions list |
| **Table read** (45 min) | Before G2 | Head Writer | EIC, CD, ND, ED, FC | Hear the script aloud; test the hook | Script notes |
| **Storyboard review** (60 min) | Before G3 | Producer | CD, Visual Director, HW, EIC, RM, Lead Editor, MO, SND | Walk the storyboard line by line; confirm every visual, label and rights route | Consolidated notes; G3 sign-offs |
| **VO session** | After G2 | Narration Director | Voice Artist, HW (optional) | Record narration | Session notes |
| **Rough-cut review** (60 min) | G4 | Producer | EP, EIC, CD, ED, RM | Story and creative review | Consolidated notes |
| **Final-cut review** (45 min) | G5 | Producer | EP, CD, FC, RM, SND, MO | Final creative, fact and rights review | Consolidated notes; G5 sign-offs |
| **Go / no-go** (15 min) | G6 | EP | EIC, RM, QA, PKG, PUB | Three keys; release approval | Release approval record |
| **Post-mortem** (30–60 min) | Day 7, day 28 and day 90 | Head of Growth | EIC, HW, ED, PKG, PRD (day 28 also CD, HOP, QA, RES) | What worked, what failed, what we learned ([DST-006](../distribution/DST-006-post-mortem-process.md)) | Post-mortem report; actions in COM-011 |

### 3.3 Meeting rules
- Agenda shared 24 hours before (Go/no-go: the three keys' status instead).
- A chair and a note-taker are named; notes are filed within 24 hours.
- Each item ends with one of: **decision** (with decider), **action** (with owner and date), or **parked** (with date to revisit).
- No agenda, no meeting. A meeting that can be a written review becomes a written review.
- Attendance: required roles only; others read the notes.

## 4. Reviews

### 4.1 Review types

| Review | Reviewer | Looks at | Standard used |
|---|---|---|---|
| Editorial review | EIC | Story, fairness, truth of packaging | RES-001, STY-002 |
| Fact-check | Fact-Checker | Every claim, number, name, date | RES-002 |
| Creative review | CD (or Visual Director) | Look, sound, brand | BRD-001 to BRD-003 |
| Rights review | RM | Legal basis of every asset | LGL-001 |
| Technical review | Lead Editor / Sound Lead | Technical quality | PST-001 to PST-004 |
| QC | QA / QC Reviewer | Everything, on final export | PRD-003 |
| Packaging review | GRO, EIC, CD | Title, thumbnail, description | DST-001 |

### 4.2 Review protocol
1. **Submit:** the Producer posts the deliverable (versioned file or link), the gate it is for, what changed since last version, and the deadline.
2. **Review window:** reviewers have **2 working days** (1 day for re-reviews). Silence by the deadline counts as "no notes" for C roles, but **never** for the A role or a key holder.
3. **Notes:** each reviewer writes notes in the review file using the feedback standard (§5).
4. **Consolidate:** the Producer merges all notes into one numbered list, flags conflicts between reviewers, and sends it to the maker within 1 working day.
5. **Resolve conflicts:** conflicting notes are settled by the gate's accountable role (ORG-003 §2) before the maker starts.
6. **Sign:** when the deliverable meets the gate, the A role signs the gate log.

## 5. Feedback Standard

Every note has four parts:

| Part | Example |
|---|---|
| **Where** (timecode, page, line, frame) | `12:41` |
| **What** (observation) | Music masks the narration on "the final whistle". |
| **Why** (standard or reason) | PST-003: narration intelligibility first. |
| **Proposed fix** | Dip music 4 dB from 12:39 to 12:46. |

Each note carries a **severity**:

| Severity | Meaning | Must be fixed before the gate? |
|---|---|---|
| **Blocker** | Untrue, unsafe, uncleared, or breaks the Charter | Yes; the gate cannot pass |
| **Major** | Clearly lowers quality or breaks a standard | Yes |
| **Minor** | Small defect | Yes, unless the A role accepts it in writing |
| **Suggestion** | Optional improvement | Maker decides |

Notes that say only "I don't like it" are not valid; the reviewer must give a reason and a fix.

## 6. Revisions

- **Version naming:** `AS-NNNN-<deliverable>-v01`, `v02`… Every version has a short change note listing which numbered notes it addresses.
- **Round limits:** a stage normally takes **2 revision rounds**. A **3rd round** needs the Head of Production's approval; a **4th** needs the Executive Producer, and triggers a short review of why (was the brief unclear? were notes inconsistent?).
- **Scope control:** notes may not reopen a decision already signed at an earlier gate (e.g. the story angle after G2) unless the reviewer raises it as a Blocker with a reason. Reopening a gate is decided by that gate's A role.
- **Late changes:** after G5, only Blocker and Major fixes are allowed; anything else waits for a future film or a re-upload decision by the EP.

## 7. Hand-offs

Every hand-off between departments includes a **hand-off note** in the film folder:

```text
Film: AS-NNNN  ·  From: <role>  ·  To: <role>  ·  Gate: Gx  ·  Date
Delivered: <files and versions>
Decisions made: <key choices and why>
Open questions / risks: <list>
What I need back, and by when: <list>
```

A hand-off is complete only when the receiving role confirms it in the board card ("accepted" or "returned, because…") within 1 working day.

## 8. Conflict Resolution

Conflicts about work (not about people) follow three levels. Each level has a time limit, so no conflict blocks a film for long.

| Level | Who | Time limit | How |
|---|---|---|---|
| **1. Direct** | The two people | 1 working day | Talk, using the standards and COM-009 as the reference |
| **2. Common manager** | First manager both report to (ORG-001 §3) | 1 working day | Hears both sides in writing (half a page each), decides |
| **3. Executive** | EP (film matters) or CEO (company matters) | 2 working days | Decides; records it in the film record or Decision Log |

Rules:
- The decider at each level is the role, not the most senior or loudest person.
- Vetoes (ORG-003 §9) are not conflicts: they are resolved by fixing the issue or by the named override authority.
- Conflicts involving behaviour, respect or workload go to the person's manager and the Operations Manager, confidentially, not through this table.

## 9. Creative Disagreements

Creative disagreements are expected; this protocol keeps them productive.

1. **Name it.** "We disagree on the opening sequence."
2. **State options.** Each side writes its option in two or three lines.
3. **Give reasons that refer to something shared:** the Charter's priorities, COM-009, the brief, the brand, audience evidence. "I prefer it" is not a reason.
4. **Test if cheap and reversible.** If both options can be made quickly (two thumbnails, two openings in a rough cut), make both and test (A/B test, table read, small screening).
5. **Decide by role.** The accountable role in ORG-003 §5 decides, within 1 working day, and states the reason.
6. **Commit.** Everyone executes the decision fully.
7. **Learn.** The disagreement and the result are noted for the post-mortem; if the losing option would have been better, that becomes a lesson, not a blame.

## 10. Documentation Updates

| Situation | Action | Who |
|---|---|---|
| A rule is unclear | Ask the document owner; owner clarifies with a minor version | Owner |
| A lesson repeats (seen in two films) | Raise an improvement proposal (COM-010) | Anyone |
| A process changed in practice | Owner updates the document before the next film uses it | Owner |
| A major change is approved | Owner announces in the team channel with a 3-line summary and link; changes apply from the next gate of each film | Owner |
| Change touches a change group | Owner checks the group documents in the same pull request | Owner, KAM verifies |

Nobody follows an unwritten new rule; nobody follows an outdated written one. If practice and document differ, raise it the same day.

## 11. External Communication

| Who we talk to | Who speaks for Atlas Studios | Rule |
|---|---|---|
| Freelancers | Producer (film), department head (other work) | One contact per freelancer per film |
| Rights holders, archives, agencies | Archive Producer / Rights Manager | Requests in writing; licences filed in LGL-002 |
| Sponsors and partners | Head of Partnerships; CEO signs | No editorial promises, ever |
| Press, federations, clubs, public statements | CEO only | Prepared with EIC and RM |
| Audience (comments, messages) | Community Manager | DST-004; errors escalated within 1 hour |

---

## Dependencies
| Document | Why |
|---|---|
| [COM-002 Operating System](../company/COM-002-operating-system.md) | Company cadence, response times and escalation this document builds on |
| [ORG-001 Departments & Organization](ORG-001-departments-and-organization.md) | Departments and reporting lines used for escalation |
| [ORG-003 RACI & Approval Matrix](ORG-003-raci-and-approval-matrix.md) | Accountable roles that decide reviews and disagreements |

## Related Documents
- [ORG-002 Role Cards](ORG-002-role-cards.md)
- [COM-009 Decision Framework](../company/COM-009-decision-framework.md)
- [COM-010 Governance & Continuous Improvement](../company/COM-010-governance-and-continuous-improvement.md)
- [PRD-001 Production Pipeline](../production/PRD-001-production-pipeline.md), [PRD-002 Review & Approval Process](../production/PRD-002-review-and-approval-process.md)
- [DST-006 Post-Mortem Process](../distribution/DST-006-post-mortem-process.md)

## Future Improvements
- Turn the hand-off note and kick-off note into templates (review notes: [TPL-003](../templates/documents/TPL-003-review-notes.md)).
- Measure review turnaround and revision rounds per stage once the production board is chosen (OPS-004).
- Add a communication guide for Arabic and English mixed teams.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 2.0 | CEO | Added storyboard review meeting before G3; post-mortems at day 7, 28 and 90 per DST-006. Change group Workflow checked with ORG-003 v2.0 and PRD-001 | Documentary Production System; DEC-008 |
| 2026-11-30 | 1.0 | CEO | Initial version: channels, leadership and film meetings, review protocol, feedback standard with severities, revision limits, hand-offs, conflict levels, creative disagreement protocol, documentation updates, external communication | Founder brief "Company Architecture" (2026-11-30) |
