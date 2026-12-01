---
id: DST-006
title: Post-Mortem Process
department: Audience Development
type: process
version: 2.0
status: approved
owner: Head of Growth
approver: CEO
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [PRD-001, PRD-007, COM-010]
related: [PRD-002, PRD-006, DST-005, COM-003, COM-011]
tags: [post-mortem, lessons-learned, performance, continuous-improvement]
---

# DST-006 — Post-Mortem Process

> **Purpose.** How every Atlas Studios film is reviewed after release, at day 7, day 28 and day 90, so that what worked, what failed and what we learned becomes specific actions and permanent updates to the knowledge base.
> **Applies to.** Every published film (stages S34–S36 of the [Production Pipeline](../production/PRD-001-production-pipeline.md)), and every stopped film after G3 (a shorter review, §2).
> **Not covered here.** How metrics are defined → [PRD-007](../production/PRD-007-production-metrics-and-kpis.md). How improvement proposals are decided → [COM-010 §5](../company/COM-010-governance-and-continuous-improvement.md#5-atlas-improvement-proposals-aip).

## Contents
1. [Principles](#1-principles)
2. [Schedule](#2-schedule)
3. [Inputs](#3-inputs)
4. [The Post-Mortem Meeting](#4-the-post-mortem-meeting)
5. [The Post-Mortem Report](#5-the-post-mortem-report)
6. [Writing a Good Lesson](#6-writing-a-good-lesson)
7. [From Lesson to Knowledge Base](#7-from-lesson-to-knowledge-base)
8. [Actions and Follow-through](#8-actions-and-follow-through)
9. [Learning Across Films](#9-learning-across-films)
10. [Roles](#10-roles)

---

## 1. Principles

1. **Blameless.** We examine decisions, systems and information, not people. Someone who admits a mistake in a post-mortem has helped the company.
2. **Evidence first.** Every finding cites a record: analytics, revision log, review notes, gate log, comments. Opinions are labelled as hypotheses.
3. **Predictions are the baseline.** We compare results with what we predicted at S03 and G6, not with our hopes.
4. **Success is studied as hard as failure.** Unexplained success cannot be repeated.
5. **No lesson without an action.** A lesson that changes nothing is a note, not a lesson.
6. **Same lesson twice is a system failure.** If a finding repeats, the previous action did not work and is reopened.

## 2. Schedule

| Milestone | Type | Length | Focus | Output |
|---|---|---|---|---|
| **Day 1** | Launch check (no meeting) | — | Defects, early CTR, first comments, correction claims | Day-1 performance report |
| **Day 7** | Early post-mortem | 30 min | Packaging (CTR), hook and early retention, launch execution, community | Day-7 post-mortem report |
| **Day 28** | Full post-mortem | 60 min | Whole film: story, craft, audience behaviour, production process, bottlenecks | Day-28 post-mortem report (main report) |
| **Day 90** | Long-tail review and close | 30 min | Search and suggested traffic, evergreen value, actions status, knowledge base updates | Day-90 report; G8 submission |
| **Quarterly** | Cross-film learning review | 90 min | Patterns across all films closed in the quarter | Quarterly learning review (§9) |
| **Annual** | Catalogue review | Half day | Evergreen performance of the whole catalogue; re-packaging candidates | Annual catalogue report |

**Stopped films.** A film stopped after G3 gets one 30-minute review within 10 working days of the stop, using sections 4, 6, 7 and 8 of the report.

## 3. Inputs

The Producer collects inputs into the report template ([TPL-007](../templates/documents/TPL-007-post-mortem-report.md)) **before** the meeting. No inputs, no meeting.

| Input | Source | Day 7 | Day 28 | Day 90 |
|---|---|---|---|---|
| Performance report | S34, [TPL-006](../templates/documents/TPL-006-performance-report.md) | ✓ | ✓ | ✓ |
| Predictions (performance band, retention potential) | Audience brief, G6 scorecard | ✓ | ✓ | ✓ |
| Community log | S33 | ✓ | ✓ | ✓ |
| Film production scorecard | PRD-007 §12 | | ✓ | ✓ |
| Gate log with planned and actual dates | Project README | | ✓ | |
| Revision log (rounds, escapes, late changes) | `09-review-qc/` | | ✓ | |
| Review notes and QC report | Film folder | | ✓ | |
| Budget vs actual | Head of Production | | ✓ | |
| AI use log | Project README | | ✓ | |
| Status of earlier actions | [Improvement Register (COM-011)](../company/COM-011-improvement-register.md) | | | ✓ |

## 4. The Post-Mortem Meeting

- **Chair:** Head of Growth. **Note-taker:** Producer.
- **Attendees** (ORG-004 §3.2): Editor-in-Chief, Head Writer, Lead Editor, Packaging Lead, Producer; at day 28 also Creative Director, Head of Production, QA Lead and Lead Researcher. Others read the report.
- **Agenda (day 28):**
  1. Results vs predictions (5 min)
  2. Retention curve walk-through against the beat sheet (10 min)
  3. What worked and why (10 min)
  4. What failed and why (10 min)
  5. Production process: bottlenecks, rounds, escapes (10 min)
  6. Lessons and actions (15 min)
- **Rules:** start from data; each person speaks to their own area first; disagreements are recorded, not forced to consensus; every lesson ends with an action, an owner and a date.

## 5. The Post-Mortem Report

Every report uses the same nine sections ([TPL-007](../templates/documents/TPL-007-post-mortem-report.md)). Day 7 completes sections 1, 2, 5 and 9 at minimum; day 28 completes all; day 90 updates 2, 3, 5 and 9 and adds the knowledge base status.

| # | Section | Questions it answers |
|---|---|---|
| 1 | **What worked** | Which decisions, at which stage, produced the best results? What evidence shows it? Should it become standard? |
| 2 | **What failed** | Where did the film fall short of its targets or our standards? At which stage was the cause introduced, and which gate should have caught it? |
| 3 | **Unexpected successes** | What performed better than predicted, and do we understand why? Which audiences or traffic sources surprised us? |
| 4 | **Audience behaviour** | Where did viewers drop or rewatch, and what was on screen then? What did comments ask, praise, dispute or correct? How did GCC markets differ? |
| 5 | **Production bottlenecks** | Which stages ran late or needed extra rounds? Where did hand-offs wait? Which reviews missed their service levels? Which escapes happened? |
| 6 | **Documentation improvements** | Which document, template or checklist was missing, unclear, wrong or ignored? What exact change is proposed? |
| 7 | **Knowledge gained** | What do we now know about our audience, our topics, our craft or our sources that we did not know before? |
| 8 | **Actions** | Action, owner, due date, type (document change, AIP, training, tool, experiment) |
| 9 | **Scorecard and prediction check** | Film scorecard (PRD-007 §12); predicted vs actual band; what we would predict differently next time |

## 6. Writing a Good Lesson

A lesson is accepted only if it passes all four tests.

| Test | Weak lesson | Strong lesson |
|---|---|---|
| **Specific** | "The intro was too long." | "Viewers dropped 22 % between 0:35 and 1:10 while the narration gave stadium history before stating the central question." |
| **Evidenced** | "People didn't like the music." | "Fourteen comments in the first week mentioned music drowning the narration at 8:00–9:30; mix notes show music at −12 dB there." |
| **Causal** | "Retention was low." | "The hook promised the final, which appears at 18:00; packaging and structure promised different films." |
| **Actionable** | "Be more careful with facts." | "Add 'implication check' to the S13 checklist and CHK-003 (owner: Lead Researcher, by next review)." |

Each lesson is tagged with **stage** (S01–S36), **area** (Truth, Story, Picture, Sound, Packaging, Audience, Process, Tools, People, AI, Knowledge) and **document** affected.

## 7. From Lesson to Knowledge Base

Stage S36 turns lessons into permanent changes. The Knowledge & Asset Manager routes each action to the owner of the affected document.

| Lesson area | Typical document to change | Owner |
|---|---|---|
| Truth and research | RES-001, RES-002, RES-003, PRD-006 S05–S07, S13, S27 | Editor-in-Chief, Lead Researcher |
| Story and script | STY-002, STY-003, STY-004, PRD-006 S08–S13 | Head Writer |
| Picture, graphics, edit | BRD-002, PST-001, PST-002, PST-004, PRD-006 S14–S23 | Creative Director, Lead Editor |
| Sound and music | BRD-003, PST-003 | Sound Lead |
| Packaging and publishing | DST-001, DST-002 | Packaging Lead, Publishing Manager |
| Audience and growth | DST-003 to DST-005 | Head of Growth |
| Rights | LGL-001, LGL-002, PRD-005 | Rights Manager |
| Process, gates, reviews | PRD-001, PRD-002, PRD-006, PRD-007, CHK-001 to CHK-009 | Head of Production |
| AI and tools | PRD-008, OPS-004 | Head of Production, Knowledge & Asset Manager |
| AI agents and prompts | AIS-001, agent cards (AGT), prompts (PRM) under AIS-002 | Agent owners; CEO for scope or authority changes |
| Football knowledge | Knowledge-base entries under KNW-001 | Lead Researcher |
| Templates and checklists | TPL and CHK documents | Owner of the parent process |
| Brand assets | Asset library under BRD-007 | Creative Director |
| People and roles | ORG-002, OPS-002, OPS-003 | CEO, Operations Manager |

**Routing rules (COM-003, COM-010):**
- A change that does not alter what anyone does (clarity, example, link) is made by the document owner as a minor version within 10 working days.
- A change that alters what someone does, decides or checks becomes an **AIP** with a number, decided under COM-010 §5.
- Where the affected document is still planned, the lesson is added to that document's entry in the Improvement Register so it is written in from the start.
- New verified sources go to the Source Registry (RES-003); new terms and spellings to the Glossary (COM-007).

**Six-way learning check.** After every film's day-90 post-mortem, the Knowledge & Asset Manager completes the film's row in COM-011 §2: what changed, with IDs, in (1) the football knowledge base, (2) prompts, (3) templates and checklists, (4) best practices in the manuals, (5) AI agents, and (6) standards and brand assets. Each cell is *updated*, *no change needed* (with a reason) or *action open*. G8 checks the row (CHK-009).

## 8. Actions and Follow-through

- Every action is entered in the **[Improvement Register (COM-011)](../company/COM-011-improvement-register.md)** with the film number, lesson, owner, due date and status.
- Open actions are reviewed at the weekly leadership sync (ORG-004 §3.1) and at each day-90 review.
- **Target:** ≥ 70 % of actions closed within one quarter (PRD-007 §10).
- An action overdue by more than 30 days is escalated to the CEO.
- A repeated finding reopens the earlier action and is reported at the quarterly learning review.

## 9. Learning Across Films

Each quarter the Head of Growth and Head of Production present a **quarterly learning review** at quarterly planning (COM-002 §5.4):

- Patterns across all films closed in the quarter (topics, structures, packaging styles, eras, markets).
- Prediction accuracy trend.
- Pipeline trends: cycle times, first-pass yield, escapes, revision rounds (PRD-007 §8).
- Actions closed, open, repeated.
- Proposed standard changes (AIPs) and targets to recalibrate (PRD-007 §13).

The review record is filed with the quarterly planning notes and summarised in the CEO's quarterly report.

## 10. Roles

| Role | Responsibility |
|---|---|
| Head of Growth | Owns this process; chairs post-mortems; approves reports; presents the quarterly learning review |
| Producer | Collects inputs; writes the report; tracks actions for the film |
| Audience Analyst | Performance reports (S34) |
| Community Manager | Community log and comment themes |
| Head of Production | Production bottlenecks and process lessons; confirms production lessons at G8 |
| Knowledge & Asset Manager | Routes actions to documents; confirms knowledge base updates at G8 |
| Executive Producer | Reviews the day-90 report; signs G8 |
| Document owners | Make or propose the changes routed to them |

---

## Dependencies
| Document | Why |
|---|---|
| [PRD-001 Production Pipeline](../production/PRD-001-production-pipeline.md) | Phase G and gate G8 |
| [PRD-007 Production Metrics & KPIs](../production/PRD-007-production-metrics-and-kpis.md) | Scorecard and metrics reviewed |
| [COM-010 Governance & Continuous Improvement](../company/COM-010-governance-and-continuous-improvement.md) | AIP process and Improvement Register |

## Related Documents
- [PRD-002 Review & Approval Process](../production/PRD-002-review-and-approval-process.md)
- [PRD-006 Stage Manual](../production/PRD-006-stage-manual.md), stages S33–S36
- [COM-003 Documentation Standard](../company/COM-003-documentation-standard.md)
- [ORG-004 Communication & Collaboration System](../organization/ORG-004-communication-and-collaboration.md)
- DST-005 KPI Framework (planned); [COM-011 Improvement Register](../company/COM-011-improvement-register.md)

## Future Improvements
- Generate the input pack automatically from the board and analytics (PRD-008 §6).
- Add an annual catalogue review procedure (re-packaging, updates, takedown decisions) once the catalogue exceeds 24 films.
- Build a searchable lessons index once COM-011 exists.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 2.0 | CEO | §7: routing for AI agents, prompts, football knowledge, templates and brand assets; six-way learning check after every film (COM-011 §2); §6: areas AI and Knowledge; §8: links to COM-011 now that it exists | Major: new step; DEC-019 |
| 2026-11-30 | 1.0 | CEO | Initial version: principles, day 1/7/28/90 schedule, inputs, meeting, nine-section report, lesson tests, routing to the knowledge base, actions, quarterly learning review, roles | Founder brief "Documentary Production System" (2026-11-30); DEC-008 |
