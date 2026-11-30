---
id: RES-006
title: Fact Verification & Confidence Framework
department: Research & Verification
type: standard
version: 1.0
status: approved
owner: Lead Researcher
approver: Editor-in-Chief
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [RES-002, RES-005]
related: [RES-007, PRD-006, PRD-007, COM-009]
tags: [research, verification, fact-checking, confidence, claims]
---

# RES-006 — Fact Verification & Confidence Framework

> **Purpose.** A repeatable way to verify every factual claim: what a claim is, what evidence each kind of claim needs, how many independent confirmations, how confidence is graded, how it is cited, how conflicts are recorded, and the final verification procedure the Fact-Checker follows.
> **Applies to.** Researchers (R05), Fact-Checkers (R09, S13, S27) and the Editor-in-Chief (G1, G2, G5).
> **Not covered here.** How sources are ranked → [RES-005](RES-005-source-hierarchy-and-evidence-standard.md). Myths and disputes → [RES-007](RES-007-myths-and-disputed-events.md).

## Contents
1. [What Counts as a Claim](#1-what-counts-as-a-claim)
2. [The Claim Record](#2-the-claim-record)
3. [Minimum Evidence by Claim Type](#3-minimum-evidence-by-claim-type)
4. [The Independence Test](#4-the-independence-test)
5. [Confidence Levels](#5-confidence-levels)
6. [Package Evidence and Confidence Ratings](#6-package-evidence-and-confidence-ratings)
7. [Final Verification Procedure](#7-final-verification-procedure)
8. [Verification After Research: Script and Screen](#8-verification-after-research-script-and-screen)
9. [Language for Uncertainty](#9-language-for-uncertainty)

---

## 1. What Counts as a Claim

A **claim** is any statement or implication about the real world that a viewer could take as true. Claims are recorded **atomically**: one claim, one fact.

| Kind | Example | Must be verified? |
|---|---|---|
| **Explicit fact** | "He scored in the 89th minute." | Yes |
| **Number** | "81,000 people were in the stadium." | Yes, with counting rule |
| **Quote** | "He said: …" | Yes, against the original |
| **Description of a state** | "The dressing room was silent." | Yes; needs a witness or contemporary report |
| **Causal claim** | "The defeat led to his resignation." | Yes; cause and sequence both |
| **Superlative or first** | "The first Arab player to…" | Yes; highest bar |
| **Implication** | Showing a crying fan over news of a transfer implies the fan was crying about it | Yes (§8) |
| **Visual claim** | Footage presented as a specific match | Yes (RES-005 §8) |
| **Interpretation** | "This was the most important win in the club's history." | Must be attributed or argued from facts; marked as interpretation |

Each claim gets an ID `C-NNN` in the film's claims register. Scripts, graphics, descriptions and subtitles reference these IDs.

## 2. The Claim Record

Every claim in the claims register carries these fields:

| Field | Content |
|---|---|
| **Claim ID** | `C-NNN` |
| **Claim** | The atomic statement, worded exactly as it may be used |
| **Type** | From §3 |
| **Story-critical?** | Yes if the premise or a turn depends on it |
| **Required evidence** | From §3 for this type |
| **Supporting citations** | Source IDs with location (Atlas Citation Style, RES-002 §9) |
| **Confirmations** | Number of independent confirmations, after the independence test (§4) |
| **Potential conflicts** | Contradicting sources and contradiction register reference (RES-002 R07) |
| **Confidence level** | A, B, C, D or X (§5) |
| **Status** | Verified (A/B), disputed (C), unverified (D), false (X) |
| **Verified by / date** | Fact-Checker initials and date (R09) |
| **Usage note** | How it may be stated (e.g. "attribute to the club", "state as disputed") |

## 3. Minimum Evidence by Claim Type

"T1" and "T2" are defined in [RES-005 §2](RES-005-source-hierarchy-and-evidence-standard.md#2-evidence-tiers-and-the-source-rule). "Independent" is defined in §4. These are **minimums**; the Fact-Checker may require more.

| # | Claim type | Minimum evidence for confidence A or B | Notes |
|---|---|---|---|
| 1 | **Match result and score** | 1 T1 (official record or contemporary report) + 1 independent confirmation | Check whether the result was later changed (forfeit, annulled) |
| 2 | **Date, venue, competition** | 1 T1 + 1 independent | Note time zone and calendar |
| 3 | **Line-ups, scorers, minutes, cards** | Official match report, or 2 independent contemporary reports | Minutes vary between sources; state the source used |
| 4 | **Attendance** | 1 T1 with the counting basis (official, estimated) | Give "about" or a range when sources differ |
| 5 | **Statistics and records** (caps, goals, titles) | 1 official compilation or 2 independent reputable databases, plus the counting rule | Story-critical records also checked against primary records |
| 6 | **Transfer fees, wages, finances** | 1 T1 (contract, club accounts, official statement) or 2 independent reputable reports | "Reported" fees are stated as reported, with currency and year |
| 7 | **Quote** | The original (recording, transcript or first publication) in its original language | Never from a secondary paraphrase; context recorded |
| 8 | **Biographical facts** (birth, death, nationality, clubs) | 1 T1 (official record) or 2 independent T2 | Names checked with the Language Editor |
| 9 | **Description of a scene or state** (mood, weather, dressing room) | A first-hand witness on record or a contemporary report | Attributed if from one witness |
| 10 | **Motive, thought or feeling of a person** | The person's own words on record, or a close witness on record | Always attributed ("he later said…"); never inferred |
| 11 | **Causal claim** ("X led to Y") | Evidence of sequence **and** evidence of the link (statement by the decision-maker or independent analysis) | Otherwise present as sequence only |
| 12 | **Superlative, first, only, record** | Positive evidence plus a documented search for counter-examples; 2 independent T2 at least | Prefer precise wording ("the first … in the World Cup finals") |
| 13 | **Allegation of wrongdoing** (crime, corruption, fixing, doping, abuse) | Judicial finding or official sanction; or at least 2 independent T1/T2 investigative sources plus legal review | Right of reply considered; EIC and Rights Manager decide |
| 14 | **Death, injury, disaster figures** | Official figures with date; independent reporting | Figures change over time; state the date of the figure |
| 15 | **Political, religious or national-identity statement** | 2 independent T1/T2 sources plus EIC review | Attribute interpretations; avoid taking sides |
| 16 | **Visual identification** (this footage shows that match/person) | Matching to the match record (kits, stadium, scoreboard, people) or holder's catalogue confirmed | RES-005 §8 |

## 4. The Independence Test

Two confirmations count as two only if they pass all four checks:

| Check | Question | If "no" |
|---|---|---|
| 1 Origin | Do they come from different original observations or records? | Count once |
| 2 Copying | Does one cite, copy or paraphrase the other (or a common source)? | Count once |
| 3 Witness | Are they the same person speaking at different times? | Count once |
| 4 Interest | Do they share an interest that could produce the same error (same club, same federation, same government)? | Count, but note the shared interest; seek a source outside it for story-critical claims |

## 5. Confidence Levels

| Level | Name | Definition | Status | How it may be used in a film |
|---|---|---|---|---|
| **A** | **Confirmed** | Meets or exceeds the minimum evidence; no credible contradicting evidence | Verified | Stated as fact |
| **B** | **Supported** | Meets the minimum evidence; minor unresolved differences in detail (e.g. minute, attendance range) or a shared-interest note | Verified | Stated as fact, with wording that respects the uncertainty ("about", "in the final minutes") or attribution where natural |
| **C** | **Disputed** | Credible sources disagree and the evidence does not settle it | Disputed | Presented as disputed, with the main accounts fairly stated (RES-007 §5). EIC approval |
| **D** | **Unconfirmed** | Below the minimum evidence (e.g. single secondary source, single witness for a factual claim) | Unverified | Not stated as fact. Only as an attributed claim when the attribution itself is the point ("he always claimed that…"), with EIC approval; otherwise omitted |
| **X** | **False** | Contradicted by stronger evidence | False | Only to correct it (myth-busting, RES-007), never as fact |

Rules:
- The confidence level is set by the researcher (provisional, R05) and confirmed or changed by the Fact-Checker (final, R09).
- **Story-critical claims must be A or B**, or presented as disputed (C) by EIC decision. A story whose turn depends on a D claim must be reshaped.
- Nobody can raise a confidence level without new evidence. The EIC may decide how a C claim is presented but cannot convert an X claim into anything else (ORG-003 §9).

## 6. Package Evidence and Confidence Ratings

Each research package states two ratings in its header (RES-002 §8).

**Evidence rating** (quality of the evidence base):

| Rating | Definition |
|---|---|
| **A** | ≥ 60 % of claims used as fact have T1 support; all story-critical claims have T1 support |
| **B** | ≥ 40 % T1 support; all story-critical claims meet the source rule with at least one T1 or two independent T2 |
| **C** | Source rule met for all story-critical claims, but relying mainly on T2 |
| **D** | Any story-critical claim fails the source rule (G1 cannot pass) |

**Confidence rating** (how certain the story is): the percentage of story-critical claims at confidence A or B, plus the number at C. Example: "92 % A/B; 2 disputed (C)".

## 7. Final Verification Procedure

The Fact-Checker follows these steps at R09 (research) and adapts them at S13 (script) and S27 (screen).

| Step | Action | Record |
|---|---|---|
| 1 | **Scope.** List all story-critical claims (100 % checked) and draw a sample of other claims (≥ 25 %, chosen to include every claim type present) | Spot-check record |
| 2 | **Re-trace.** For each claim, open the cited source at the cited location. Does it say exactly this, in this context? | Tick or finding |
| 3 | **Independence.** Re-apply §4 to the confirmations | Confirmations count |
| 4 | **Minimum evidence.** Compare with §3 for the claim type | Pass / fail |
| 5 | **Conflicts.** Check the contradictions register and search for contradicting evidence the researcher may have missed (at least one targeted search for story-critical claims) | Conflict notes |
| 6 | **Confidence.** Confirm or change the level, with reason | Final level |
| 7 | **Usage note.** Confirm how the claim may be stated | Usage note |
| 8 | **Error rate.** Errors found ÷ claims checked. If > 2 %, or any error in a story-critical claim, return the package (PRD-002 §5) and re-check after the fix with a new sample | Rate |
| 9 | **Sign.** Fact-Checker signs the verified claims register and CHK-002 | Signature and date |

An **error** is any of: the source does not say what is cited; wrong date, number, name or sequence; independence miscounted so that the minimum is not actually met; confidence level higher than the evidence supports.

## 8. Verification After Research: Script and Screen

| Stage | Additional checks |
|---|---|
| **S13 Script fact-check** | Every factual sentence has a claim ID; wording does not exceed the claim's confidence; **implications**: does the order of sentences or a juxtaposition imply a cause, motive or link that is not verified? Rounding and adjectives do not change meaning |
| **S17/S23 Graphics** | Every number, name and date on a graphic matches its claim exactly |
| **S27 Final fact-check** | Every spoken and on-screen claim at timecode; **visual implications**: footage shows what the narration says it shows (right match, year, person); reconstructions labelled; music and sound do not imply a judgement the facts do not support (COM-009 §5) |
| **S30 Description and subtitles** | Description adds no claim not in the register; subtitles match the verified script |

## 9. Language for Uncertainty

Uncertainty is shown precisely, never with vague hedges. The Arabic Language Editor maintains the approved phrasing; the following are the defaults.

| Situation | Approved approach (Arabic examples) | Not allowed |
|---|---|---|
| Number differs between sources (B) | «نحو ٨٠ ألف متفرج» / «بين ٧٥ و٨٠ ألفاً بحسب المصادر» | Picking the most dramatic number |
| Attributed account (B or D) | «بحسب ما رواه لاحقاً…» / «كما قال في مذكراته…» | Stating it as fact |
| Disputed (C) | «تختلف الروايات: … بينما …» | «يُقال إن…» without naming who |
| Unknown | «لا توجد وثيقة تحسم ذلك» | Filling the gap |
| Myth corrected (X) | «الرواية الشائعة تقول… لكن الوثائق تُظهر…» | Repeating the myth without correction |

---

## Dependencies
| Document | Why |
|---|---|
| [RES-002 Research & Historical Verification Bible](RES-002-research-and-verification-bible.md) | Workflow steps R05 and R09 that use this framework |
| [RES-005 Source Hierarchy & Evidence Standard](RES-005-source-hierarchy-and-evidence-standard.md) | Tiers, reliability and source rule |

## Related Documents
- [RES-007 Myths & Disputed Events](RES-007-myths-and-disputed-events.md)
- [PRD-006 Stage Manual](../production/PRD-006-stage-manual.md), stages S07, S13, S27
- [PRD-007 Production Metrics & KPIs](../production/PRD-007-production-metrics-and-kpis.md), §3
- [COM-009 Decision Framework](../company/COM-009-decision-framework.md), §6

## Future Improvements
- Add worked examples of each claim type from Atlas films.
- Calibrate the evidence-rating thresholds after six films.
- Build the claims register as a database with automatic checks for missing fields.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 1.0 | CEO | Initial version: claim definition, claim record, minimum evidence for 16 claim types, independence test, confidence levels A–X, package ratings, 9-step verification procedure, later-stage checks, language for uncertainty | Founder brief "Research & Historical Verification Bible" (2026-11-30); DEC-009 |
