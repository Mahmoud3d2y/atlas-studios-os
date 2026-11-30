---
id: TPL-004
title: Revision Log
department: Production Management
type: template
version: 1.0
status: approved
owner: Head of Production
approver: Head of Production
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [PRD-002]
related: [PRD-007, DST-006]
tags: [template, revisions, tracking]
---

# TPL-004 — Revision Log

> **Purpose.** One log per film recording every note that required change, every return, every round, every escape and every change after lock. It is the source for revision KPIs and for the post-mortem.
> **Used at.** From the first return to G6; read at the day-28 post-mortem.
> **Save as.** `projects/AS-NNNN-slug/09-review-qc/AS-NNNN-revision-log.md`

---

<!-- COPY FROM HERE -->

# AS-NNNN — Revision Log

## 1. Rounds by Stage
| Stage | Deliverable | Round | Submitted | Decision | Decided by | Date | Approval for round 3+ |
|---|---|---|---|---|---|---|---|
| | | 1 | | Pass / Return | | | — |

## 2. Notes Resolution
| Note ID (review file #) | Stage | Severity | Reviewer | Resolution (fixed / declined + reason / Minor accepted) | Fixed in version | Re-checked by |
|---|---|---|---|---|---|---|

## 3. Escapes
Blockers found at a gate that an earlier gate should have caught.

| Found at (gate) | Should have been caught at | Issue | Why it was missed | Checklist change proposed |
|---|---|---|---|---|

## 4. Changes After Lock (PRD-002 §7)
| # | Locked item | Change requested | Requested by | Impact (downstream items) | Checks done | Decision (A role) | Date |
|---|---|---|---|---|---|---|---|

## 5. Right-to-Stop and Escalations
| Date | Raised by | Issue | Resolved by | Outcome |
|---|---|---|---|---|

## 6. Summary (completed at G6)
| Metric (PRD-007 §8) | Value |
|---|---|
| Total rounds | |
| Max rounds at any stage | |
| First-pass gate yield | |
| Escapes | |
| Changes after lock | |


<!-- COPY TO HERE -->

---

## Dependencies
| Document | Why |
|---|---|
| [PRD-002 Review & Approval Process](../../production/PRD-002-review-and-approval-process.md) | Revision tracking, round limits, change after lock |

## Related Documents
- [PRD-007 Production Metrics & KPIs](../../production/PRD-007-production-metrics-and-kpis.md)
- [DST-006 Post-Mortem Process](../../distribution/DST-006-post-mortem-process.md)

## Future Improvements
- Compute rounds, escapes and cycle time automatically from this log (PRD-008 §6).

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 1.0 | CEO | Initial version | Documentary Production System (DEC-008): every stage leaves a record |
