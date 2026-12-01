---
id: COM-011
title: Improvement Register
department: Executive Office
type: register
version: 1.0
status: approved
owner: Chief of Staff
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [COM-010, DST-006, COM-003]
related: [TPL-007, CHK-009, KNW-001, AIS-001, AIS-002, BRD-007]
tags: [register, lessons-learned, continuous-improvement, aip]
---

# COM-011 — Improvement Register

> **Purpose.** The company's single list of lessons learned, the actions they created, the Atlas Improvement Proposals (AIPs) they became, and the six-way learning check of every film. Nothing learned is lost in a meeting note: if it is not in this register and then in a document, it did not happen.
> **Applies to.** Everyone who writes a post-mortem, runs a review, finds a defect or has an idea. Maintained by the Chief of Staff; reviewed at the weekly leadership sync and the quarterly learning review.
> **Authority.** The register of [COM-010 §4–§5](COM-010-governance-and-continuous-improvement.md#4-continuous-improvement-system) and [DST-006 §8](../distribution/DST-006-post-mortem-process.md#8-actions-and-follow-through).

## Contents
1. [How to Use the Register](#1-how-to-use-the-register)
2. [Six-Way Learning Check per Film](#2-six-way-learning-check-per-film)
3. [Lessons and Actions](#3-lessons-and-actions)
4. [Atlas Improvement Proposals](#4-atlas-improvement-proposals)
5. [Notes for Planned Documents](#5-notes-for-planned-documents)
6. [Repeated Findings](#6-repeated-findings)

---

## 1. How to Use the Register

- **Lesson** (`LSN-NNNN`): one finding that passed the four tests of DST-006 §6 (specific, evidenced, causal, actionable), tagged with stage, area and document.
- **Action** (`ACT-NNNN`): what will change, in which document, prompt, template, agent, asset or knowledge entry, with owner and due date.
- **AIP** (`AIP-NNN`): a lesson seen twice, or any change to what someone does, decides or checks (COM-010 §5).
- Rows are never deleted. Closed and declined items keep their outcome and reason.
- Status values: `open` · `in progress` · `done` · `declined` · `merged into <ID>`.
- An action overdue by more than 30 days is escalated to the CEO (DST-006 §8).

## 2. Six-Way Learning Check per Film

After every film's day-90 post-mortem (S35–S36), the Knowledge & Asset Manager completes one row. G8 checks it ([CHK-009](../templates/checklists/CHK-009-g8-closed.md)). Each cell says *updated* (with IDs), *no change needed* (with a reason) or *action open* (with the ACT ID).

| Film | 1. Football knowledge base (KNW-001) | 2. Prompts (AIS-002) | 3. Templates and checklists | 4. Best practices (manuals) | 5. AI agents (AIS-001 §14) | 6. Standards and assets (BRD-007, policies) | Completed by / date |
|---|---|---|---|---|---|---|---|

**What each column asks**

| # | Question | Evidence |
|---|---|---|
| 1 | Did every A/B fact about a recurring entity, every dispute and every myth enter the knowledge base? Were audience corrections applied? | Entry IDs; RES-002 R12 record |
| 2 | Which prompts produced outputs that needed heavy correction or caused a defect? What changed, and did it pass its golden set? | PRM IDs and versions; AI incident log |
| 3 | Did a template or checklist miss something that a review caught? | TPL/CHK IDs and new versions |
| 4 | What did the team do better than the manual says, or what did the manual get wrong? | STY, RES, BRD, PST, DST changes or AIPs |
| 5 | Agent acceptance rate, defect escapes, escalation quality this film; any card or authority change? | Agent KPI report (AIS-001 §10); AGT versions |
| 6 | Did any standard or library asset slow the work, fail, or get deviated from (a deviation used in three films becomes a proposal, BRD-002 §17)? | Deviations in the treatment; BRD-007 release requests |

## 3. Lessons and Actions

| Lesson | Film | Stage | Area | Lesson (four tests) | Action | Target (document / prompt / template / agent / asset / KB) | Owner | Due | Status | Closed (date, evidence) |
|---|---|---|---|---|---|---|---|---|---|---|

Areas: Truth, Story, Picture, Sound, Packaging, Audience, Process, Tools, People, AI, Knowledge (DST-006 §6 plus AI and Knowledge).

## 4. Atlas Improvement Proposals

| AIP | Title | Proposed by / date | From lessons | Documents (change group) | Triage | Decision (by, date) | Implemented (version) | Measured and closed |
|---|---|---|---|---|---|---|---|---|

Format and lifecycle: COM-010 §5.

## 5. Notes for Planned Documents

Lessons that belong to a document not yet written, so it is written with them from the start (DST-006 §7).

| Planned document | Lesson or action | Added (date) |
|---|---|---|

## 6. Repeated Findings

A finding that recurs reopens the earlier action and is reported at the quarterly learning review (DST-006 §8–§9).

| Finding | First seen (LSN) | Seen again (LSN) | Reopened action | Root-cause note |
|---|---|---|---|---|

---

## Dependencies
| Document | Why |
|---|---|
| [COM-010 Governance & Continuous Improvement](COM-010-governance-and-continuous-improvement.md) | Improvement system and AIP lifecycle |
| [DST-006 Post-Mortem Process](../distribution/DST-006-post-mortem-process.md) | Lessons, routing and follow-through |
| [COM-003 Documentation Standard](COM-003-documentation-standard.md) | How changes reach documents |

## Related Documents
- [TPL-007 Post-Mortem Report](../templates/documents/TPL-007-post-mortem-report.md), [CHK-009 G8 Closed](../templates/checklists/CHK-009-g8-closed.md)
- [KNW-001 Football Knowledge Base Standard](../knowledge/KNW-001-football-knowledge-base-standard.md), [AIS-001](../ai/AIS-001-ai-workforce-operating-model.md), [AIS-002](../ai/AIS-002-prompt-library-standard.md), [BRD-007](../brand/BRD-007-asset-library-standard.md)

## Future Improvements
- Move the register to a database view (one row per item, filters by film, area and owner) at scaling stage 2 (AIS-001 §13); keep this file as the export.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version: lessons, actions, AIPs, six-way learning check per film, notes for planned documents, repeated findings | Founder brief "Execution System & Long-Term Architecture", continuous learning (2026-12-01); DEC-019 |
