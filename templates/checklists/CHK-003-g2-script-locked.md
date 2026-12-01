---
id: CHK-003
title: G2 Script Locked Checklist
department: Production Management
type: checklist
version: 3.0
status: approved
owner: Head of Production
approver: Head of Production
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [PRD-001, PRD-002, ORG-003, STY-003, RES-001]
related: [PRD-006, PRD-007]
tags: [checklist, gate, g2]
---

# CHK-003 — G2 Script Locked Checklist

> **Purpose.** The pass criteria for gate G2. A film moves on only when every line is ticked (or marked N/A with a reason accepted by the approver), every sign-off is recorded, and no Blocker or Major note is open.
> **Used at.** Stages S08–S13; submitted by the Head Writer, approved by the Editor-in-Chief (Executive Producer if the EIC wrote the script) ([ORG-003 §2](../../organization/ORG-003-raci-and-approval-matrix.md#2-stage-gates-and-who-signs-them)).
> **Save as.** `projects/AS-NNNN-slug/09-review-qc/AS-NNNN-g2-checklist.md`

---

<!-- COPY FROM HERE -->

# AS-NNNN — G2 Script Locked

| Field | Value |
|---|---|
| Film | AS-NNNN — working title |
| Submitted by / date | Head Writer / |
| Submission round | 1 / 2 / 3 (approved by HOP) / 4 (approved by EP) |

## 1. Pass Criteria
- [ ] Story discovery note agreed by the EIC (S08)
- [ ] Beat sheet approved; every beat references claim IDs (S09)
- [ ] Hook within 30 s matches the packaging promise; longest flat stretch ≤ 90 s
- [ ] Every factual sentence in the script carries a claim ID (S10)
- [ ] Table read held and notes filed (S11)
- [ ] Story Quality Review passed on the final draft ([CHK-010](CHK-010-story-quality-review.md)): historical integrity pass, six-dimension average ≥ 4.0, none below 3
- [ ] Script in the TPL-009 format with spine, loop ledger, emotional map and scene cards
- [ ] Narrative strength ≥ 4.0 and emotional pacing ≥ 4.0, no sub-criterion at 1 (PRD-007 §4–§5)
- [ ] Fairness test passed for every dispute
- [ ] Editorial referrals decided; right of reply sent and recorded; legal review complete where required ([TPL-010](../documents/TPL-010-editorial-referral-record.md); RES-001 §3, §6, §13)
- [ ] Language edit signed; pronunciation sheet complete (S12)
- [ ] Full script fact-check done, including implications and quotes (S13)
- [ ] No open Blocker or Major notes; all notes resolved in the revision log
- [ ] Runtime estimate within ±10 % of target
- [ ] Locked script version recorded in the gate log

## 2. Evidence
| Record | Link / version |
|---|---|
| `02-script/AS-NNNN-script-v0N.md (locked)` | |
| `02-script/AS-NNNN-fact-check-log.md` | |
| `02-script/AS-NNNN-pronunciation-sheet.md` | |

## 3. Sign-offs
| Role | Name | Date | Signature / comment |
|---|---|---|---|
| Fact-Checker (script fact-check) | | | |
| Creative Director (tone) | | | |
| Arabic Language Editor (language) | | | |
| **Editor-in-Chief (Executive Producer if the EIC wrote the script) (approves)** | | | |

## 4. Decision
- [ ] **Pass**: gate log updated in the project README
- [ ] **Pass – Minor accepted** (notes accepted in writing): 
- [ ] **Return** (review notes file and return notice): 
- [ ] **Stop / escalate** (reason): 

<!-- COPY TO HERE -->

---

## Dependencies
| Document | Why |
|---|---|
| [PRD-001 Production Pipeline](../../production/PRD-001-production-pipeline.md) | Gate definitions |
| [PRD-002 Review & Approval Process](../../production/PRD-002-review-and-approval-process.md) | Submission, decisions and returns |
| [ORG-003 RACI & Approval Matrix](../../organization/ORG-003-raci-and-approval-matrix.md) | Approvers and sign-offs |

## Related Documents
- [PRD-006 Stage Manual](../../production/PRD-006-stage-manual.md): stage checklists behind these criteria
- [PRD-007 Production Metrics & KPIs](../../production/PRD-007-production-metrics-and-kpis.md): thresholds

## Future Improvements
- Enforce this checklist in the production board (PRD-008 §6, automation 3).

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 3.0 | CEO | Added editorial referrals, right of reply and legal review | DEC-011 |
| 2026-11-30 | 2.0 | CEO | Added Story Quality Review pass and script format criteria | DEC-010 |
| 2026-11-30 | 1.0 | CEO | Initial version | Documentary Production System (DEC-008) |
