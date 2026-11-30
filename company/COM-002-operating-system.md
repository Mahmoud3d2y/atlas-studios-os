---
id: COM-002
title: Operating System
department: Company
type: process
version: 1.2
status: approved
owner: CEO
approver: Founder
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [COM-001, COM-003]
related: [COM-005, ORG-001, ORG-003, PRD-001, PRD-002, DST-005]
tags: [company, operating-system, cadence, decisions]
---

# COM-002 — Company Operating System

> **Purpose.** Defines how Atlas Studios runs week to week: goals, operating rhythm, decision rights, communication and escalation. It puts the [Charter](COM-001-charter.md) into practice.
> **Applies to.** All staff and freelancers.
> **Not covered here** (to avoid duplication): roles → [Departments & Organization](../organization/ORG-001-departments-and-organization.md); detailed approvals → [RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md) and Review & Approval Process (PRD-002); production steps → Production Pipeline (PRD-001); KPI definitions → KPI Framework (DST-005).

## Contents
1. [Operating Model at a Glance](#1-operating-model-at-a-glance)
2. [Goals & Measures](#2-goals--measures)
3. [Capacity & Output Policy](#3-capacity--output-policy)
4. [Working Week & Time Zone](#4-working-week--time-zone)
5. [Operating Cadence](#5-operating-cadence)
6. [Decision-Making](#6-decision-making)
7. [Escalation](#7-escalation)
8. [Communication & Systems of Record](#8-communication--systems-of-record)
9. [Working Norms](#9-working-norms)
10. [Operating Risks We Manage Continuously](#10-operating-risks-we-manage-continuously)

---

## 1. Operating Model at a Glance

```
 Charter (why)  ──►  Quarterly goals (what)  ──►  Monthly slate (which films)
        │                                                │
        ▼                                                ▼
 Policies & standards (the bar)       Production pipeline with stage gates (how)
                                                         │
                                                         ▼
                              Publish  ──►  Post-mortem  ──►  Lessons into documents
```

Three loops run the company:
1. **Strategy loop (quarterly):** set goals, choose content pillars, allocate budget.
2. **Production loop (weekly):** move each film through the pipeline gates on schedule.
3. **Learning loop (per film):** measure, run a post-mortem, change a document when a lesson repeats.

## 2. Goals & Measures

### 2.1 North Star
**Engaged watch hours per month from long-form documentaries.**
Watch hours capture both reach and whether people stay. We do not optimise for raw views, because the Charter puts trust before views.

### 2.2 Balanced scorecard

Each quarter we set targets in five areas. No area may be sacrificed to hit another.

| Area | Example measures | Why it matters |
|---|---|---|
| **Trust** | Factual corrections after publish (target 0); sentiment of comments; returning viewers | Charter §6.1 |
| **Craft** | Gate pass rate on first submission; QC defects found after publish (target 0) | Charter §6.2 |
| **Audience** | Watch hours; average % viewed; 30-second retention; CTR; subscribers from GCC markets | Growth |
| **Rights** | Copyright claims; strikes (target 0, always); claims resolved within 72h | Business survival |
| **Business** | Revenue (ads + sponsorship); cost per film; months of runway | Long-term independence |

Numeric targets are **not set in this document**. They are set each quarter in a quarterly goals document in `company/` (ID issued via the [Document Register](COM-004-document-register.md)) using the definitions in the KPI Framework (DST-005). Until we have three months of data, targets are labelled as assumptions.

## 3. Capacity & Output Policy

- **Starting output:** **2 long-form documentaries per month**, plus Shorts derived from each film.
- **Rule for increasing output:** output may increase only after **three consecutive months** in which every film passed all gates on schedule and no film had a post-publish correction or rights strike. The CEO approves the increase and logs it in the [Decision Log](COM-005-decision-log.md).
- **Rule for slipping:** if a film cannot pass a gate in time, the **publish date moves**, the standard does not. A missed slot is filled from the evergreen backlog (finished films held in reserve), never by rushing.
- **Evergreen reserve:** target one finished, approved film in reserve at all times once the team allows it.

## 4. Working Week & Time Zone

- **Company time zone:** Riyadh, AST (UTC+3). All deadlines are in AST unless stated.
- **Core working week:** Sunday–Thursday, matching our primary market. Team members in other countries agree their overlap hours with the Producer.
- **Core collaboration hours:** 11:00–16:00 AST, Sunday–Thursday.
- **Publishing times** are set by Distribution from audience data, not by the working week (see Publishing Manual, DST-002).
- **Ramadan and Eid:** the content calendar for these periods is planned at least one quarter ahead; working hours are adjusted and announced by the CEO.

## 5. Operating Cadence

### 5.1 Daily
| What | Who | Output |
|---|---|---|
| Async check-in by 11:00 AST: *done / doing / blocked* | Everyone | Post in team channel |
| Production board updated | Producer | Every film's current stage, owner, next gate date |

### 5.2 Weekly
| Day | Meeting (max length) | Chair | Output |
|---|---|---|---|
| Sunday | **Pipeline review** (30 min) | Head of Production | Every film's gate status confirmed; blockers given an owner and date |
| Sunday | **Leadership sync** (30 min, after pipeline review) | CEO | Cross-department blockers resolved; L3 decisions queued (ORG-004 §3.1) |
| Tuesday | **Story & packaging room** (45 min) | Editor-in-Chief | Ideas scored for greenlight; titles and thumbnails reviewed for upcoming films |
| Thursday | **Audience review** (30 min) | Head of Growth | Post-mortems of recent releases; lessons logged |

### 5.3 Monthly (first week)
| Meeting | Chair | Output |
|---|---|---|
| **Slate lock**: next month's films and publish dates fixed | CEO | Content calendar |
| **Business review**: revenue, costs, runway, sponsors, rights | CEO | Monthly business note |
| **Retrospective**: what slowed us down or lowered quality | Head of Production | One process change, assigned to a document owner |

### 5.4 Quarterly
| Meeting | Chair | Output |
|---|---|---|
| **Quarterly planning** | CEO | Quarter goals note; budget; hiring plan |
| **Charter & policy review** | CEO | Level 1–3 documents reviewed (see [Documentation Standard](COM-003-documentation-standard.md)) |
| **Knowledge base audit** | CEO | Audit checklist completed; fixes assigned |
| **Format review** | Editor-in-Chief | Which series/formats to grow, change or stop |

### 5.5 Annual
- **Strategy review** against the Ten-Year Strategy (COM-006) and the 2036 vision.
- **Team review:** roles, compensation, development plans.

### 5.6 Meeting rules
- Every meeting has a chair, an agenda shared 24h before, and written outcomes within 24h.
- Decisions made in a meeting are logged by the chair (see §6.4).
- If a meeting has no agenda, it is cancelled.

## 6. Decision-Making

### 6.1 Principles
1. **One decider per decision.** "The team" never decides. The decider is named before discussion.
2. **The Charter breaks ties.** When options compete, the one that better serves the Charter's production philosophy wins.
3. **Reversible vs irreversible.** Reversible decisions (a thumbnail swap, a Short, a script cut) are made fast by the owner. Irreversible or high-impact decisions follow §6.3.
4. **Disagree, then commit.** Anyone may challenge a decision before it is made, including the CEO's. Once made, everyone executes it.
5. **Write it down.** A decision that is not recorded can be re-opened by anyone.

### 6.2 Decision levels

| Level | Examples | Decided by | Recorded in |
|---|---|---|---|
| **L1 Operational** | Edit choices, scheduling within a week, Shorts selection | Task owner | Film folder / board |
| **L2 Film** | Greenlight, script lock, title & thumbnail, final cut, publish date | Gate owner per ORG-003 / PRD-002 | Film approval record |
| **L3 Company** | Process changes, quarterly targets, new formats, sponsors, hires, budget over plan | CEO | [Decision Log](COM-005-decision-log.md) |
| **L4 Foundational** | Charter changes, company direction, legal/rights risk acceptance, partnerships that bind the brand | Founder | [Decision Log](COM-005-decision-log.md) |

The full who-approves-what table lives in the [RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md). This document only sets the levels.

### 6.3 How an L3/L4 decision is made
1. Owner writes a one-page **decision record** (template to be issued as a TPL document): problem, options, recommendation, risks, Charter impact.
2. Consulted people comment within 2 working days.
3. Decider decides and states the reason.
4. Entry added to the Decision Log; affected documents updated within one week (versioned per [Documentation Standard](COM-003-documentation-standard.md)).

### 6.4 The right to stop
Anyone, at any level, may **stop a film from publishing** if they believe it contains an unverified claim, a rights problem, or something that breaks the Charter's "never do" list (Charter §8). They notify the Head of Production immediately; the film is held until the issue is resolved by the gate owner. Using this right in good faith is never penalised.

## 7. Escalation

| Situation | Escalate to | Within |
|---|---|---|
| A gate will be missed | Producer → Head of Production | As soon as known |
| Disagreement between two owners | Their common lead; then CEO | 1 working day |
| Factual error found after publish | Editor-in-Chief | 1 hour (Corrections Policy, RES-004) |
| Copyright claim or strike | Rights Manager → CEO | 1 hour for strikes, same day for claims |
| Public backlash or sensitive-topic complaint | CEO | 1 hour |
| Sponsor issue | CEO | Same day |

## 8. Communication & Systems of Record

| Tool / place | Used for | Not used for |
|---|---|---|
| **This knowledge base** (`atlas-studios-os`) | Policies, processes, standards, decisions | Daily chat |
| **Production board** | Status of every film, owner, gate dates | Discussions |
| **Film folder** (`projects/AS-NNNN-short-slug/`) | Research dossier, scripts, approvals, post-mortem | Raw footage |
| **Shared drive** | Raw footage, project files, exports, licences | Policies |
| **Team channel** | Quick questions, check-ins, announcements | Decisions (record them in the log) |

**Response times (working hours):** normal messages within 4 hours; anything blocking a gate within 1 hour; escalations per §7.

## 9. Working Norms

1. **Deadlines are owned by the Producer** and moved only by the Producer, with a written reason.
2. **Warn early.** "Late and warned" is acceptable once; "late and surprised" is not.
3. **Feedback is specific:** timestamped, with the reason and a proposed fix (e.g. `04:12 — music masks VO; drop 4 dB`).
4. **Critique the work, not the person.**
5. **Credit the team:** every film credits its crew in the description.
6. **Freelancers work to the same standards**, briefed with links to the relevant documents.
7. **If you repeat a process twice, propose a document change** to its owner.

## 10. Operating Risks We Manage Continuously

| Risk | Signal | Owner | Primary control |
|---|---|---|---|
| Copyright claims / strikes | Any claim in YouTube Studio | Rights Manager | Copyright & Fair Use Manual (LGL-001) |
| Factual error damaging trust | Comment or message flags an error | Editor-in-Chief | Research & Fact-Checking (RES-002), Corrections (RES-004) |
| Offending a club, nation or religion | Spike in negative comments | CEO | Editorial Standards & Ethics (RES-001) |
| Single-person dependency (e.g. only one editor) | One person on the critical path of every film | CEO | Hiring plan; freelancer bench (OPS-003) |
| Quality drift under schedule pressure | Gates passed late or with waivers | Head of Production | Output policy (§3); Review & Approval (PRD-002) |
| Platform dependency on YouTube | >90% of revenue from AdSense | CEO | Diversification in Ten-Year Strategy (COM-006) |

---

## Dependencies
| Document | Why |
|---|---|
| [Charter](COM-001-charter.md) | Every principle, priority and "never do" rule here comes from the Charter |
| [Documentation Standard](COM-003-documentation-standard.md) | Versioning, review cycle and audit rules referenced in §5 and §6 |

## Related Documents
- [Decision Log](COM-005-decision-log.md): where L3/L4 decisions are recorded
- [Departments & Organization](../organization/ORG-001-departments-and-organization.md) and [RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md): who holds each role and approval
- Production Pipeline (PRD-001) and Review & Approval Process (PRD-002): how films move through gates
- KPI Framework (DST-005): exact definitions of every measure in §2

## Future Improvements
- Set the first quarterly targets after three months of channel data (Q1 2027).
- Choose and document the production board tool (Notion, Trello or other) in Tools, Files & Asset Management (OPS-004).
- Build the decision record template and meeting notes template (TPL series).
- Review the Sunday–Thursday week once the team has members outside Saudi Arabia.
- Add an incident-response playbook for public backlash once the Editorial Standards are approved.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 1.2 | CEO | §5.2: added weekly Leadership sync; links to new ORG documents and Decision Log. Change group (Workflow) checked with ORG-001, ORG-003, ORG-004 | Organizational blueprint (DEC-007) |
| 2026-11-30 | 1.1 | Founder | Approval confirmed under COM-003 (Level 2, approver Founder) | Repository v1.0 freeze |
| 2026-11-30 | 1.1 | CEO | Brought to COM-003 standard: new ID and file name, department and type fields, H1 format, relative links, ID references mapped to new scheme. Fixed references to quarter goal notes, decision record template and project IDs | Repository v1.0 migration (minor: does not change what anyone does) |
| 2026-11-30 | 1.0 | CEO | Full rewrite to the governance standard: GCC focus and AST time zone; balanced scorecard replaces fixed targets; output set to 2 films/month with a scale-up rule; decision levels L1–L4 and right to stop; escalation table; operating risks. Role details, RACI and QC checklist moved out to ORG-001, ORG-003 and PRD-003 | Align with the approved Charter and the Founder's brief; remove duplication |
| 2026-11-30 | 0.1 | CEO | First draft (pre-governance) | Initial request |
