---
id: COM-010
title: Governance & Continuous Improvement
department: Company
type: process
version: 1.1
status: approved
owner: CEO
approver: CEO
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [COM-001, COM-002, COM-003]
related: [COM-004, COM-005, ORG-001, ORG-003, ORG-004, PRD-002, PRD-003, DST-006]
tags: [governance, audits, continuous-improvement, quality]
---

# COM-010 — Governance & Continuous Improvement

> **Purpose.** Shows how Atlas Studios governs itself (documentation, version control, approvals, quality reviews, audits) and how it gets better with every film: how lessons are captured, turned into proposals, decided, implemented and measured.
> **Applies to.** Leadership team, every document owner, the Knowledge & Asset Manager and anyone proposing an improvement.
> **Not covered here.** The detailed rules of each governance area live in the documents named in §1; this document only maps them and adds the audit and improvement processes.

## Contents
1. [Governance Map](#1-governance-map)
2. [Governance Calendar](#2-governance-calendar)
3. [Audit Programme](#3-audit-programme)
4. [Continuous Improvement System](#4-continuous-improvement-system)
5. [Atlas Improvement Proposals (AIP)](#5-atlas-improvement-proposals-aip)
6. [Measuring the System](#6-measuring-the-system)
7. [When the Process Is Not Followed](#7-when-the-process-is-not-followed)

---

## 1. Governance Map

Each governance area has one rule document, one owner and one control that proves it works.

| Area | Rules live in | Owner | Control | Evidence |
|---|---|---|---|---|
| **Documentation** | [COM-003](COM-003-documentation-standard.md) §1–16 | CEO; run by Knowledge & Asset Manager | Compliance checklist before review; quarterly documentation audit | Register (COM-004), audit report |
| **Version control** | COM-003 §7, §17–18; `CHANGELOG.md` | CEO; run by KAM | Pull requests reviewed by CODEOWNERS; tags for repository versions | Git history, CHANGELOG |
| **Decisions** | [COM-002 §6](COM-002-operating-system.md#6-decision-making), [COM-009](COM-009-decision-framework.md) | CEO | Decision records for L3/L4 | [Decision Log](COM-005-decision-log.md) |
| **Approvals** | [ORG-003](../organization/ORG-003-raci-and-approval-matrix.md); Review & Approval Process (PRD-002) | Executive Producer | Gate log signed per film; three keys before release | Project README gate log |
| **Quality reviews** | ORG-004 §4–6; Final QC Standard (PRD-003) | QA Lead | QC report per film; monthly defect trend | `09-review-qc/`, trend report |
| **Rights** | Copyright & Fair Use Manual (LGL-001) | Rights Manager | Clearance log per film; Rights key | `08-rights/`, Licence Register (LGL-002) |
| **Organization** | [ORG-001](../organization/ORG-001-departments-and-organization.md), [ORG-002](../organization/ORG-002-role-cards.md) | CEO | Role and reporting changes as L3 decisions | Decision Log |
| **Risk** | COM-002 §10 | CEO | Quarterly risk review | Quarterly planning notes |
| **Audits** | This document §3 | CEO | Audit calendar | Audit reports |
| **Continuous improvement** | This document §4–5 | CEO; run by Chief of Staff | AIP process; monthly retrospective | [Improvement Register (COM-011)](COM-011-improvement-register.md) |

## 2. Governance Calendar

All governance work fits into the cadence in COM-002 §5; no extra meetings are created.

| When | Governance activity | Lead |
|---|---|---|
| Every film | Gate log, three keys, QC report, post-mortems | EP, QA, Head of Growth |
| Weekly | Leadership sync: blockers, overdue approvals | CEO |
| Monthly (retrospective) | Triage new AIPs; QC defect trend; documentation health report | Head of Production, QA, KAM |
| Quarterly (planning week) | Documentation audit, film audit, process audit, access review, risk review, Level 1–3 document reviews | CEO with owners |
| Semi-annual | Rights audit; review of all Level 4–5 documents due | Rights Manager, owners |
| Annual | Company audit: Charter vs reality; Ten-Year Strategy review; organization review | CEO, Founder |

## 3. Audit Programme

Audits check that what we *say* we do is what we *actually* do. An auditor is never the owner of what is audited.

| Audit | Frequency | Auditor | Scope | Output |
|---|---|---|---|---|
| **Documentation audit** | Quarterly | CEO with KAM | Every document: owner, version, status, review dates, links, duplication, contradictions between levels (COM-003 §15) | Findings list; register updated |
| **Film audit** | Quarterly, 1 random published film | Someone who did not work on it (rotating department head) | Gate log complete and signed by correct roles; 5 random claims re-checked; 5 random assets' legal basis; QC report; post-mortems done | Audit report; lessons |
| **Process audit** | Quarterly | Chief of Staff | Revision rounds, review turnaround, gates passed late or with overrides, hand-off acceptance | Process report with 1–3 improvement proposals |
| **Rights audit** | Semi-annual | Rights Manager with external counsel | Licence register vs actual use; expiring licences; claims history | Rights report |
| **Access & security review** | Quarterly | Operations Manager | Who has access to what (OPS-005); remove leavers | Access register update |
| **Company audit** | Annual | CEO, presented to Founder | Charter promises vs evidence: corrections, complaints, sponsor independence, quality trend, team health | Annual report; Charter review |

**Finding severity and closure**

| Severity | Example | Fix by |
|---|---|---|
| **Critical** | Published film missing a rights key; unverified claim published | Immediate action (COM-002 §7); root cause within 5 working days |
| **Major** | Gate signed by the wrong role; overdue Level 1–3 review | 30 days |
| **Minor** | Broken link; missing revision line | Next monthly retrospective |

Every finding has an owner and a due date and is tracked in the [Improvement Register](COM-011-improvement-register.md) until closed.

## 4. Continuous Improvement System

```text
  Sources of lessons  ──►  Improvement Register  ──►  AIP  ──►  Decision  ──►  Document change  ──►  Measure
  (post-mortems, QC,        (COM-011)                (§5)      (owner /        (pull request,         (after 2 films
   audits, retros,                                              approver)       version bump)          or 1 quarter)
   complaints, ideas)
```

**Sources of lessons**
- Day-7 and day-28 post-mortems (DST-006).
- QC defect trends (QA monthly report).
- Monthly retrospective (COM-002 §5.3).
- Audit findings (§3).
- Audience complaints and corrections (RES-004, DST-004).
- Anyone's idea, at any time.

**Rules**
- A lesson seen **once** is noted in the post-mortem. A lesson seen **twice** becomes an AIP (ORG-004 §10).
- Improvements change **documents**, not just habits. If the fix is not written, it is not done.
- We change the process, not the bar: an improvement may make work faster or easier, never lower a standard without an L3 decision.
- No blame. The question is always "what in our system allowed this?", not "who did this?".

## 5. Atlas Improvement Proposals (AIP)

An AIP is a short written proposal to change how we work.

**Format** (one page, filed in the Improvement Register):

```text
AIP-NNN  ·  Title  ·  Proposed by: <role>  ·  Date
Problem: what goes wrong, with evidence (films, defects, data)
Proposal: what to change, in which document(s)
Expected effect: which measure improves, by how much
Cost / risk: time, money, side effects; Charter or Tier 0 impact (COM-009)
Change group: documents that must be checked together (COM-003 §14)
```

**Lifecycle**

| Step | Who | When |
|---|---|---|
| Submitted | Anyone | Any time |
| Triaged (accept for decision / merge with another / decline with reason) | Chief of Staff with Head of Production | Monthly retrospective |
| Decided | Owner of the affected document; its approver for major changes; CEO if several departments or an L3 matter | Within 2 weeks of triage |
| Implemented | Document owner, via pull request | Within 30 days of decision |
| Announced | Document owner | On merge (ORG-004 §10) |
| Measured and closed | Proposer with Audience Analyst / QA | After 2 films or 1 quarter |

Declined AIPs stay in the register with the reason, so the same idea is not re-argued without new evidence.

## 6. Measuring the System

The operating system itself has KPIs, reviewed quarterly:

| Measure | Target | Source |
|---|---|---|
| Overdue document reviews | 0 | Register (COM-004) |
| Audit findings closed on time | ≥ 90% | Improvement Register |
| Gates passed on first submission | ≥ 80% | Gate logs |
| Defects found after publish | 0 | QA, corrections |
| Overrides of vetoes | Trend down; each one explained | Decision Log |
| AIPs implemented per quarter | ≥ 3 (assumption) | Improvement Register |
| Average time from AIP to implementation | ≤ 45 days | Improvement Register |
| Time for a new team member to find any document | ≤ 2 minutes (sampled) | Onboarding check |

## 7. When the Process Is Not Followed

| Situation | Response |
|---|---|
| A step was skipped once | Record it in the film's gate log; fix the deliverable; ask "why was skipping easier than following?"; raise an AIP if the process is the problem |
| A step is skipped repeatedly by the same person | Manager conversation; training; reviewed in the person's next review |
| A process is regularly skipped by many people | The process is probably wrong: mandatory AIP review at the next retrospective |
| A Tier 0 breach (rights, truth, dignity) | Treated as Critical (§3); escalation per COM-002 §7; Decision Log entry |

---

## Dependencies
| Document | Why |
|---|---|
| [COM-001 Charter](COM-001-charter.md) | Values and promises the audits test |
| [COM-002 Operating System](COM-002-operating-system.md) | Cadence that hosts all governance activities |
| [COM-003 Documentation Standard](COM-003-documentation-standard.md) | Documentation and version-control rules mapped in §1 |

## Related Documents
- [COM-004 Document Register](COM-004-document-register.md)
- [COM-005 Decision Log](COM-005-decision-log.md)
- Improvement Register (COM-011): created when the first AIP or audit finding is recorded
- [ORG-001](../organization/ORG-001-departments-and-organization.md), [ORG-003](../organization/ORG-003-raci-and-approval-matrix.md), [ORG-004](../organization/ORG-004-communication-and-collaboration.md)
- Review & Approval Process (PRD-002), Final QC Standard (PRD-003), Post-Mortem Process (DST-006)

## Future Improvements
- Automate parts of the documentation audit (frontmatter, links, overdue reviews) with GitHub Actions (COM-003 Future Improvements).
- Add an audit report template and AIP template to `templates/documents/`.
- After the first annual company audit, decide whether to publish a short public "trust report" for the audience.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.1 | CEO | Links to COM-011 Improvement Register now that it exists | Minor: COM-003 §7; DEC-019 |
| 2026-11-30 | 1.0 | CEO | Initial version: governance map, calendar, audit programme, continuous improvement system, AIP process, system KPIs, non-compliance handling | Founder brief "Company Architecture" (2026-11-30) |
