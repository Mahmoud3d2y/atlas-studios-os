---
id: TPL-003
title: Review Notes
department: Production Management
type: template
version: 1.0
status: approved
owner: Head of Production
approver: Head of Production
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [PRD-002, ORG-004]
related: [PRD-006, PRD-007]
tags: [template, review, feedback]
---

# TPL-003 — Review Notes

> **Purpose.** One file per review of a deliverable version: every reviewer's notes in the Where/What/Why/Fix format, the consolidated list, rubric scores, and the decision, with a return notice when the work goes back.
> **Used at.** Every review at every stage and gate (PRD-002 §2).
> **Save as.** `projects/AS-NNNN-slug/<stage folder>/AS-NNNN-<deliverable>-v0N-review.md`

---

<!-- COPY FROM HERE -->

# AS-NNNN — Review: <deliverable> v0N

| Field | Value |
|---|---|
| Stage / gate | Sxx / Gx |
| Submitted by / date | |
| Reviewers (role) | |
| Review deadline | |
| Consolidated by (Producer) / date | |
| Decision by (A role) / date | |

## Return Notice (only if returned)
```text
Decision: RETURNED by <role>
Why (summary):
Standard not met:
Notes to fix:
Return to stage:
Re-submit by:            Round: <n of 2>
What will make it pass:
```

## 1. Reviewer Notes
| # | Reviewer | Where (timecode / page / line) | What | Why (standard) | Proposed fix | Severity |
|---|---|---|---|---|---|---|
| 1 | | | | | | Blocker / Major / Minor / Suggestion |

## 2. Conflicts Between Reviewers
| Notes | Conflict | Resolved by (A role) | Resolution |
|---|---|---|---|

## 3. Rubric Scores (where required, PRD-007 §2)
| Rubric | Scorer 1 | Scorer 2 | Average | Evidence |
|---|---|---|---|---|

## 4. Decision
- [ ] Pass
- [ ] Pass – Minor accepted (list notes accepted in writing): 
- [ ] Return (see notice above)
- [ ] Stop / escalate (reason):

Signed: <role>, <date>


<!-- COPY TO HERE -->

---

## Dependencies
| Document | Why |
|---|---|
| [PRD-002 Review & Approval Process](../../production/PRD-002-review-and-approval-process.md) | Review loop, decisions and return notice |
| [ORG-004 Communication & Collaboration System](../../organization/ORG-004-communication-and-collaboration.md) | Feedback standard and severities |

## Related Documents
- [PRD-006 Stage Manual](../../production/PRD-006-stage-manual.md)
- [PRD-007 Production Metrics & KPIs](../../production/PRD-007-production-metrics-and-kpis.md)

## Future Improvements
- Generate the file automatically when a submission is posted (PRD-008 §6).

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 1.0 | CEO | Initial version | Documentary Production System (DEC-008): every stage leaves a record |
