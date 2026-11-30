---
id: ORG-003
title: RACI & Approval Matrix
department: Executive Office
type: standard
version: 2.0
status: approved
owner: CEO
approver: CEO
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [ORG-001, ORG-002, COM-002]
related: [PRD-001, PRD-002, PRD-006, PRD-007, PRD-008, DST-006, ORG-004, COM-009, COM-003]
tags: [organization, raci, approvals, gates]
---

# ORG-003 — RACI & Approval Matrix

> **Purpose.** States exactly who is Responsible, Accountable, Consulted and Informed for every recurring decision and deliverable at Atlas Studios, who must sign each stage gate, who has final approval before publishing, and who may veto or override.
> **Applies to.** Everyone. When this matrix and another document disagree on who approves something, this matrix applies and the conflict is logged in the Decision Log (COM-005).
> **Not covered here.** What happens inside each gate → [Production Pipeline (PRD-001)](../production/PRD-001-production-pipeline.md) and [Review & Approval Process (PRD-002)](../production/PRD-002-review-and-approval-process.md). Decision levels L1–L4 → [COM-002 §6](../company/COM-002-operating-system.md#6-decision-making).

## Contents
1. [How to Read This Matrix](#1-how-to-read-this-matrix)
2. [Stage Gates and Who Signs Them](#2-stage-gates-and-who-signs-them)
3. [Final Approval Before Publishing](#3-final-approval-before-publishing)
4. [Film RACI](#4-film-raci)
5. [Creative Decisions](#5-creative-decisions)
6. [Editorial and Sensitive-Topic Decisions](#6-editorial-and-sensitive-topic-decisions)
7. [Business Decisions and Spending Limits](#7-business-decisions-and-spending-limits)
8. [Documentation and Organization Decisions](#8-documentation-and-organization-decisions)
9. [Vetoes and Overrides](#9-vetoes-and-overrides)
10. [Delegation and Consolidated Roles](#10-delegation-and-consolidated-roles)

---

## 1. How to Read This Matrix

| Letter | Meaning | Rule |
|---|---|---|
| **R** | Responsible: does the work | One or more per row |
| **A** | Accountable: approves, and answers for the result | **Exactly one per row** |
| **C** | Consulted: gives input *before* the decision | Two-way; must reply within the deadline or is deemed to agree |
| **I** | Informed: told *after* the decision | One-way |

Role abbreviations (codes from [ORG-002](ORG-002-role-cards.md)):

| Abbr. | Role | Abbr. | Role |
|---|---|---|---|
| CEO | Founder / CEO (EXE-01) | ED | Editor (PRO-06) |
| EP | Executive Producer (EXE-02) | MO | Lead Motion Designer (PRO-09) |
| EIC | Editor-in-Chief (EDT-01) | SND | Sound Lead (PRO-11) |
| DEV | Development Producer (EDT-02) | QA | QA Lead (QA-01) |
| RES | Lead Researcher (EDT-03) | GRO | Head of Growth (AUD-01) |
| FC | Fact-Checker (EDT-05) | PKG | Packaging Lead (AUD-02) |
| HW | Head Writer (EDT-06) | PUB | Publishing Manager (AUD-04) |
| CD | Creative Director (CRE-01) | RM | Rights Manager (LEG-01) |
| ND | Narration Director (CRE-03) | OPS | Operations Manager (OPS-03) |
| VD | Visual Director (CRE-02) | LE | Lead Editor (PRO-05) |
| HOP | Head of Production (PRO-01) | KAM | Knowledge & Asset Manager (OPS-01) |
| PRD | Producer (PRO-02) | PAR | Head of Partnerships (PAR-01) |

## 2. Stage Gates and Who Signs Them

A film moves to the next stage only when its gate is signed in the project README gate log. Signatures are recorded by role and date on the gate checklist (CHK-001 to CHK-009). Gate content, entry criteria and the review loop are in [PRD-001 §5](../production/PRD-001-production-pipeline.md#5-quality-gates) and [PRD-002](../production/PRD-002-review-and-approval-process.md).

| Gate | Name | Submitted by | Approved by (A) | Required sign-offs before approval | Evidence in film folder |
|---|---|---|---|---|---|
| **G0** | Greenlight | DEV | **EIC** | HOP (capacity), RM (rights feasibility), PKG (packaging concept) | `00-planning/` greenlight brief |
| **G1** | Research locked | RES | **EIC** | FC (spot check of sources) | `01-research/` dossier |
| **G2** | Script locked | HW | **EIC** | FC (fact-check of script), CD (tone) | `02-script/` locked script, fact-check log |
| **G3** | Edit-ready: storyboard & voiceover approved | PRD | **CD** | HW (VO fidelity), EIC (truth of visuals, reconstruction labels), RM (rights plan), LE (editability), HOP (schedule, budget) | `03-storyboard/` storyboard, `04-voiceover/` session notes, `05-edit/` editing plan |
| **G4** | Rough cut approved | PRD | **EP** | EIC (story), CD (creative), RM (preliminary clearance) | `05-edit/` review notes |
| **G5** | Final cut & rights cleared | PRD | **EP** | FC (final fact-check), **RM (Rights key)**, CD (brand), SND (mix) | `05-edit/`, `08-rights/` clearance log |
| **G6** | QC, packaging & release approved | PRD | **EP** | **QA (QA key)**, **EIC (Editorial key)**, **RM (Rights key confirmed)**, PKG, PUB; department release sign-off sheet complete (PRD-002 §8) | `09-review-qc/`, `07-packaging/` |
| **G7** | Published | PUB | **GRO** | EP (release approval logged at G6) | `10-release/` publish record |
| **G8** | Closed | GRO | **EP** | KAM (knowledge base updated), HOP (production lessons) | `11-post-mortem/` day-90 post-mortem |

**Editing cannot begin until G3 is signed.** Editors may prepare projects and ingest and log material before G3, but may not assemble or cut (PRD-001 §6).

## 3. Final Approval Before Publishing

**The Executive Producer gives final release approval, and only when all three keys are turned.**

| Key | Held by | What it certifies | Can it be overridden? |
|---|---|---|---|
| **Editorial key** | Editor-in-Chief | Every claim verified (FC log complete), story fair, title/thumbnail/description truthful, no Charter §8 breach | **No.** |
| **Rights key** | Rights Manager | Every third-party asset has a recorded legal basis; sponsor disclosure correct | Only by the CEO, in writing, as an L4 risk acceptance |
| **QA key** | QA Lead | Final QC Standard (PRD-003) passed | Only by the EP, in writing, for non-editorial, non-rights defects |

Release approval is recorded at G6 with date, time and the three key holders' names. The Publishing Manager may not schedule a film without it.

## 4. Film RACI

| Activity | CEO | EP | EIC | DEV | RES | FC | HW | CD | ND | HOP | PRD | ED | MO | SND | QA | PKG | PUB | GRO | RM |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly slate lock | **A** | R | C | R | | | | C | | C | | | | | | | | C | I |
| Idea scoring & greenlight brief | | I | **A** | R | C | | | | | C | | | | | | C | | C | C |
| Research dossier | | | **A** | I | R | C | I | | | | I | | | | | | | | |
| Fact-check (script & cut) | | I | **A** | | R | R | C | | | | I | C | C | | | | | | |
| Outline & script | | I | **A** | C | C | C | R | C | I | | I | | | | | C | | | |
| Visual treatment | | C | C | | | | C | **A** | | C | I | C | C | C | | C | | | |
| Storyboard (R: Visual Director) | | | C | | | | C | **A** | | C | I | C | C | C | | | | | C |
| Editing plan (R: Lead Editor) | | | | | | | | C | | **A** | C | R | C | C | | | | | |
| Voice casting | | C | I | | | | C | **A** | R | I | I | | | | | | | | |
| VO recording | | | | | | | C | **A** | R | | R | I | | C | | | | | |
| Archive sourcing & clearance | | | | | C | | | | | **A** | R | I | | | | | | | R |
| Edit (assembly → final) | | C | C | | | | C | C | | **A** | R | R | R | R | | | | | |
| Motion graphics | | | | | C | C | | C | | **A** | I | C | R | | | | | | |
| Music & mix | | | | | | | | C | | **A** | I | C | | R | | | | | C |
| Final QC | | I | | | | | | | | C | R | C | C | C | **A** | | C | | |
| Title & thumbnail | | C | C | | | | C | C | | | I | | | | | R | I | **A** | C |
| Metadata, subtitles, scheduling | | I | C | | | | | | | | I | | | | | | R | **A** | C |
| Release approval | | **A** | R | | | | | | | I | I | | | | R | | I | I | R |
| Shorts & social | | | C | | | | | C | | | | C | | | | | | **A** | C |
| Day-7 / 28 / 90 post-mortem | I | C | C | C | | | C | C | | C | | C | | | C | C | C | **A** | |
| Film close-out (G8) and knowledge base update (R: KAM) | I | **A** | C | | | | | | | C | R | | | | | | | R | |
| Correction after publish | I | I | **A** | | R | R | | | | | | C | | | | | R | I | C |
| Copyright claim / dispute | I | I | | | | | | | | C | | C | | | | | C | I | **A** |

Bold **A** = the one accountable role. R also appears for EIC and RM in release approval because they turn their keys; the EP remains accountable.

## 5. Creative Decisions

| Decision | Recommends (R) | Decides (A) | Must consult (C) | Limit |
|---|---|---|---|---|
| Story structure and angle | HW | **EIC** | CD, EP | Within greenlight brief |
| Visual treatment, look, colour | Visual Director | **CD** | HOP, ED | Within budget and BRD documents |
| Storyboard approval (G3) | Visual Director | **CD** | HW, EIC, RM, LE, HOP | No editing before approval |
| Graphics style; use of reconstructions | MO | **CD** | EIC (truth), RM | Reconstructions always labelled |
| Music style | Music Supervisor | **CD** | SND, RM | Licensed sources only |
| Voice casting | ND | **CD** | EIC, OPS (rate) | Synthetic voices: CEO only |
| Script change after lock | ED or HW | **EIC** | FC, PRD | Re-check by FC before G5 |
| Title and thumbnail | PKG | **GRO** | EIC (truth veto), CD (brand veto) | DST-001 |
| Cut length / remove a sequence | ED | **EP** | EIC, CD | — |
| New series or format | DEV | **CEO** | EIC, CD, GRO | L3 decision |
| Brand change (logo, typography, sonic logo) | CD | **CEO** | GRO, KAM | Major version of BRD documents |

## 6. Editorial and Sensitive-Topic Decisions

| Decision | Decides (A) | Must consult (C) |
|---|---|---|
| Disputed fact (sources disagree) | **EIC** (may not override a "false" finding) | RES, FC |
| Topics touching politics, religion, national identity, or a club/nation rivalry in our primary markets | **EIC**, with **CEO** informed before G2 | RM, GRO |
| Naming or showing private individuals, minors, victims | **EIC** | RM |
| Use of AI-generated imagery or voice | **CEO** | EIC, CD, RM (rules: [PRD-008](../production/PRD-008-ai-and-automation-in-production.md)) |
| Public correction or apology | **EIC** (correction), **CEO** (apology/statement) | GRO, RM |

## 7. Business Decisions and Spending Limits

Amounts are **assumptions** for Stage 1–2 and are reviewed at quarterly planning (OPS-001 will replace this table when written).

| Decision | Decides (A) | Must consult (C) | Limit |
|---|---|---|---|
| Spend within an approved film budget | **HOP** | OPS | Up to the budget line |
| Unbudgeted spend | **OPS** ≤ SAR 2,000 · **CEO** ≤ SAR 20,000 · **Founder** above | Department head | Per item |
| Annual and quarterly budget | **CEO** | Leadership team | — |
| Freelancer selection and rate | **HOP** (production), **department head** (others) | OPS, RM (contract) | Within budget and OPS-003 rates |
| Hiring a staff role | **CEO** | Department head, OPS | Within hiring plan |
| Tool or subscription | **OPS** | KAM, users | Within budget |
| Sponsorship deal | **CEO** | PAR, EIC (editorial independence), RM | COM-008 |
| Licensing a film to a third party | **CEO** | PAR, RM | — |
| Accepting a rights risk | **CEO** (L4) | RM, external counsel | In writing only |

## 8. Documentation and Organization Decisions

| Decision | Decides (A) | Must consult (C) | Reference |
|---|---|---|---|
| Approve a document | Approver role in its frontmatter | Owner, reviewers | COM-003 §8 |
| Issue a document ID | **KAM** (register) | Folder owner | COM-004 |
| Archive a document | Approver role | KAM | COM-003 §6 |
| Repository structure change | **CEO** (minor) · **Founder** (major) | KAM | COM-003 §18 |
| Add/merge/remove a department or reporting line | **CEO** | Leadership team | ORG-001 §9 |
| Change an approval right in this matrix | **CEO** | Affected roles | Major version of this document |

## 9. Vetoes and Overrides

| Veto | Held by | Scope | Overridden by |
|---|---|---|---|
| **Truth veto** | Fact-Checker / Lead Researcher | Any claim found unverified or false | Nobody for "false"; EIC may rule on "disputed" |
| **Editorial veto** | Editor-in-Chief | Any content, title, thumbnail or description that is untrue, unfair or breaks Charter §8 | Nobody |
| **Rights veto** | Rights Manager | Any asset without a legal basis | CEO in writing (L4) |
| **Quality veto** | QA Lead | Any film failing PRD-003 | EP in writing, never for editorial or rights defects |
| **Brand veto** | Creative Director | Any deliverable breaking BRD documents | EP |
| **Right to stop** | Anyone | Any film, before publish | Resolved by the gate owner (COM-002 §6.4) |

Every override is recorded in the film's approval record and in the Decision Log with the reason.

## 10. Delegation and Consolidated Roles

- While one person holds several roles (ORG-001 §5), they sign each gate **in the role named in the matrix**, and the separation rules in ORG-002 §2.2 apply.
- When the accountable person is also the maker of the deliverable, accountability passes up one level (for example, a script written by the Editor-in-Chief is locked by the Executive Producer).
- Temporary delegation (leave, illness) is written in the team channel with start and end dates; vetoes cannot be delegated to someone who worked on the film.

---

## Dependencies
| Document | Why |
|---|---|
| [ORG-001 Departments & Organization](ORG-001-departments-and-organization.md) | Departments and authority summary this matrix details |
| [ORG-002 Role Cards](ORG-002-role-cards.md) | Role codes and approval authority per role |
| [COM-002 Operating System](../company/COM-002-operating-system.md) | Decision levels and right to stop |

## Related Documents
- [PRD-001 Production Pipeline](../production/PRD-001-production-pipeline.md) and [PRD-002 Review & Approval Process](../production/PRD-002-review-and-approval-process.md): gate content and evidence
- [PRD-006 Stage Manual](../production/PRD-006-stage-manual.md) and gate checklists CHK-001 to CHK-009
- [ORG-004 Communication & Collaboration System](ORG-004-communication-and-collaboration.md): how reviews and escalations run
- [COM-009 Decision Framework](../company/COM-009-decision-framework.md): how deciders weigh competing priorities

## Future Improvements
- Replace the spending limits with OPS-001 once written.
- Calibrate gate service levels (PRD-002 §10) after one quarter of data.
- Automate the gate log check (no G7 without three keys) in the production board.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 2.0 | CEO | G3 redefined as Edit-ready (storyboard and voiceover approved; new sign-offs EIC, RM, LE, HOP); G6 adds Rights key confirmation and department release sign-off sheet; new gate G8 Closed; RACI rows for storyboard, editing plan, close-out; day-90 post-mortem; abbreviations VD, LE. Change group Workflow checked: PRD-001, PRD-002, PRD-006, CHK-001 to CHK-009 issued together | Founder brief "Documentary Production System": editing cannot begin until storyboard approval; DEC-008 |
| 2026-11-30 | 1.0 | CEO | Initial version: gates G0–G7, three-key release approval, film RACI, creative, editorial, business and documentation decisions, vetoes and overrides, delegation | Founder brief "Company Architecture" (2026-11-30) |
