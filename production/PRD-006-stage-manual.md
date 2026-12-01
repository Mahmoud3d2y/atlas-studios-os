---
id: PRD-006
title: Stage Manual
department: Production Management
type: manual
version: 2.1
status: approved
owner: Head of Production
approver: CEO
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [PRD-001, PRD-002, ORG-003, ORG-004]
related: [PRD-007, PRD-008, DST-006, RES-002, RES-005, RES-006, RES-007, STY-002, STY-005, STY-003, PST-001, DST-001, LGL-001]
tags: [production, stages, checklists, definition-of-done]
---

# PRD-006 — Stage Manual

> **Purpose.** The working card for each of the 36 stages of the [Production Pipeline (PRD-001)](PRD-001-production-pipeline.md): why the stage exists, who owns it, what it needs and produces, the checklist, approvals, quality standards, common mistakes, failure conditions, definition of done, dependencies and KPIs.
> **Applies to.** Everyone who works on a stage. Read your stage card before starting the stage, and again before handing off.
> **Not covered here.** Craft detail (how to research, write, edit, mix) lives in the department manuals: RES-002 (with RES-005 to RES-007), STY-002, STY-003, STY-004, PRD-004, PRD-005, PST-001 to PST-004, DST-001, DST-002, LGL-001. Where a manual is not yet written, the stage card is the standard until it is.

## Contents
1. [How to Use This Manual](#1-how-to-use-this-manual)
2. [Rules for Every Stage](#2-rules-for-every-stage)
3. [Phase A — Development](#3-phase-a--development)
4. [Phase B — Research & Truth](#4-phase-b--research--truth)
5. [Phase C — Story](#5-phase-c--story)
6. [Phase D — Pre-Production](#6-phase-d--pre-production)
7. [Phase E — Post-Production](#7-phase-e--post-production)
8. [Phase F — Packaging & Release](#8-phase-f--packaging--release)
9. [Phase G — Audience & Learning](#9-phase-g--audience--learning)

---

## 1. How to Use This Manual

Each stage card has the same fields:

| Field | Meaning |
|---|---|
| **Purpose** | Why the stage exists; what goes wrong without it |
| **Owner** | **A** accountable (one role), **R** responsible, **C** consulted (role names from [ORG-002](../organization/ORG-002-role-cards.md)) |
| **Required inputs** | What must exist before the stage starts. Missing input = the stage does not start; the owner returns the hand-off (ORG-004 §7) |
| **Expected outputs** | What the stage produces, with file names in the project folder |
| **Dependencies** | Which stages or gates must be complete first; which stages it feeds; which documents govern it |
| **Approval requirements** | Who must accept the output before the next stage uses it |
| **Quality standards** | The measurable bar the output must meet |
| **KPIs** | What is measured at this stage ([PRD-007](PRD-007-production-metrics-and-kpis.md) has definitions and targets) |
| **Checklist** | The maker's self-check before submitting |
| **Common mistakes** | What experienced teams get wrong |
| **Failure conditions** | When the work is returned (R) or the film is stopped or escalated (S) |
| **Definition of Done** | One sentence: the state in which the stage is finished |

Severity words (Blocker, Major, Minor, Suggestion) follow [ORG-004 §5](../organization/ORG-004-communication-and-collaboration.md#5-feedback-standard). Returns follow [PRD-002 §5](PRD-002-review-and-approval-process.md#5-returning-work).

## 2. Rules for Every Stage

These apply to all 36 stages and are not repeated on each card.

1. **Start only with complete inputs.** Accepting an incomplete hand-off makes the receiving owner responsible for what is missing.
2. **Work in versioned files** named `AS-NNNN-<deliverable>-v0N` (ORG-004 §6).
3. **Leave the record.** The stage's output file is the record; it is created from the template where one exists and saved in the project folder named on the card.
4. **Self-check before submitting.** Tick every checklist item or write why it does not apply. A submission with unticked items is returned unread.
5. **Hand off in writing** with the hand-off note (ORG-004 §7). The next owner accepts or returns within 1 working day.
6. **Log AI use** in the project README if any AI tool touched the work (PRD-008 §7).
7. **Raise sensitivity early.** Any politics, religion, national identity, rivalry, minors, victims or private individuals is flagged to the Editor-in-Chief the day it appears (ORG-003 §6).
8. **Track time.** Record stage start and end dates on the production board; cycle time is a pipeline KPI.

---

## 3. Phase A — Development

### S01 — Topic Discovery

| Field | |
|---|---|
| **Purpose** | Keep a steady flow of strong, true, under-told football stories with emotional weight and relevance to Gulf and Arab audiences, so the slate is chosen from many options rather than filled with whatever is at hand. |
| **Owner** | A: Development Producer · R: Development Producer, Audience Analyst · C: Lead Researcher, Head Writer, anyone in the company (ideas are open to all) |
| **Required inputs** | Ideas backlog on the production board; audience signals (comments, searches, competitor gaps); calendar of anniversaries, tournaments and retirements; lessons from post-mortems (DST-006); never-do list (Charter §8). |
| **Expected outputs** | Idea card on the board: working title, one-line hook, the core true event, why now, why us, likely protagonist, initial source leads, first sensitivity flag, Idea Score (STY-001, when written; until then the 5-criteria score below). |
| **Dependencies** | Starts: continuous. Feeds: S02. Governing documents: COM-001, STY-001 (when written). |
| **Approval requirements** | None to create a card. Development Producer decides which cards move to S02 (weekly). |
| **Quality standards** | Each card scores 1–5 on five criteria: **Story** (conflict, stakes, change), **Truth** (can it be verified?), **Audience** (does our audience care?), **Distinctiveness** (has it been told well in Arabic?), **Feasibility** (sources, rights, cost). Cards with Truth or Feasibility ≤ 2 do not move on. |
| **KPIs** | Ideas added per month; % of ideas from audience signals; idea-to-greenlight conversion rate. |

**Checklist**
- [ ] The hook names a person or group, a conflict and what was at stake.
- [ ] The core event is real and at least one credible source is named.
- [ ] "Why now" and "why Atlas" are each answered in one line.
- [ ] Never-do list checked (no gambling angle, no unverifiable rumour, no mockery of a nation or club).
- [ ] Sensitivity flag set (none / low / high) with a reason.
- [ ] Five scores entered with one-line justification each.

**Common mistakes**
- Pitching a subject ("the history of club X") instead of a story (a person facing a choice under pressure).
- Choosing topics because they trend, without a story that lasts.
- Ignoring that the best footage is match footage we cannot use.

**Failure conditions**
- R: card has no story (no conflict or stakes) or no named source.
- S: topic breaches the Charter never-do list.

**Definition of Done:** the idea is on the board with a complete card and score, and the Development Producer has marked it "advance", "park" or "reject" with a reason.

### S02 — Opportunity Analysis

| Field | |
|---|---|
| **Purpose** | Test whether a promising idea is worth the company's scarce production capacity compared with the alternatives: demand, competition, timing, cost, risk and fit with the brand and slate. |
| **Owner** | A: Development Producer · R: Development Producer · C: Head of Growth, Head of Production, Rights Manager |
| **Required inputs** | Idea card scored ≥ 3 on every criterion; slate plan; budget envelope; competitor and search data. |
| **Expected outputs** | `00-planning/AS-NNNN-opportunity-analysis.md`: demand evidence (search interest in Arabic, comparable videos and their performance), competition (existing Arabic and English treatments and their gaps), timing (anniversaries, tournaments), estimated cost band, rights outlook, risks, slate fit (series, variety of eras, clubs and countries), recommendation. |
| **Dependencies** | After: S01. Feeds: S03, S04. Documents: STY-001 (when written), COM-002 §3. |
| **Approval requirements** | Development Producer recommends advance or park; Head of Growth confirms demand evidence. |
| **Quality standards** | Every claim about demand cites data (link or screenshot with date). Competition review covers at least the top 5 Arabic and top 5 English treatments. A distinct angle is stated: what we will show that others have not. |
| **KPIs** | Opportunity accuracy (predicted vs actual performance band, measured at day 28); analysis time per idea. |

**Checklist**
- [ ] Demand evidence with dates and sources.
- [ ] Top 5 Arabic and top 5 English treatments reviewed, gaps noted.
- [ ] Distinct angle in one sentence.
- [ ] Timing window, if any, with the latest safe G0 date.
- [ ] Cost band (low / standard / high) and the main cost driver.
- [ ] Rights outlook checked with the Rights Manager (no reliance on match footage).
- [ ] Slate fit: what this film adds to the current slate.

**Common mistakes**
- Treating high views on a competitor's video as proof our version will perform, without a distinct angle.
- Ignoring that a timing window forces a compressed schedule.
- Under-estimating archive cost.

**Failure conditions**
- R: no distinct angle; demand claims without evidence.
- S: rights outlook is "no legal way to show the core moments" and no alternative visual approach exists.

**Definition of Done:** the opportunity analysis is filed, has a recommendation, and the Head of Growth has confirmed the demand evidence.

### S03 — Audience Research

| Field | |
|---|---|
| **Purpose** | Understand who this film is for, what they already know and believe, what they want to feel, and what would make them click and stay, so the story and packaging are designed for real people in our primary markets. |
| **Owner** | A: Head of Growth · R: Audience Analyst · C: Development Producer, Packaging Lead, Community Manager |
| **Required inputs** | Opportunity analysis; channel analytics; comments and community posts; audience personas (DST-005, when written); regional notes for Saudi Arabia, UAE, Kuwait, Qatar, Bahrain and Oman. |
| **Expected outputs** | `00-planning/AS-NNNN-audience-brief.md`: target viewer, prior knowledge, common myths and misconceptions to address, emotional promise, questions viewers ask, regional sensitivities, three packaging concept directions, predicted performance band (for later comparison). |
| **Dependencies** | After: S02. Feeds: S04, S08, S28, S29. Documents: DST-005 (when written), COM-009 §4. |
| **Approval requirements** | Head of Growth approves the brief. |
| **Quality standards** | Every insight is backed by data or quoted audience comments (with links). Misconceptions are listed so research can confirm or correct them. Predictions are recorded before production starts. |
| **KPIs** | Prediction accuracy at day 28 (performance band hit or miss); % of briefs with recorded predictions. |

**Checklist**
- [ ] Target viewer described in one paragraph (age band, markets, football knowledge).
- [ ] Prior knowledge and myths listed.
- [ ] Emotional promise in one sentence ("You will feel…").
- [ ] At least 10 real audience questions or comments quoted.
- [ ] Regional sensitivities noted.
- [ ] Three packaging concept directions.
- [ ] Predicted performance band recorded with date.

**Common mistakes**
- Designing for "football fans" in general instead of a specific viewer.
- Letting audience appetite for a myth push the film towards repeating it.
- Skipping predictions, which makes later learning impossible.

**Failure conditions**
- R: insights without evidence; no predictions recorded.

**Definition of Done:** the audience brief is approved, contains predictions with a date, and is linked on the idea card.

### S04 — Greenlight Brief

| Field | |
|---|---|
| **Purpose** | Put the whole film on two pages so the company can make an informed yes or no: story, angle, sources, rights, look, packaging concept, risks, schedule and budget. |
| **Owner** | A: Editor-in-Chief (G0) · R: Development Producer · C: Head of Production, Rights Manager, Packaging Lead, Creative Director, Lead Researcher |
| **Required inputs** | Idea card; opportunity analysis; audience brief; rights feasibility note from the Rights Manager; capacity check from the Head of Production. |
| **Expected outputs** | `00-planning/AS-NNNN-greenlight-brief.md` from [TPL-014](../templates/documents/TPL-014-greenlight-and-research-brief.md): logline, angle, central question, protagonist, three-act sketch, known sources (tier), research questions, rights feasibility and visual approach, packaging concept, sensitivity assessment, target runtime, schedule, budget, kill criteria (what finding would stop the film). Project folder created from the template; project number issued. |
| **Dependencies** | After: S01–S03. Feeds: G0, then S05. Documents: STY-001 (when written), ORG-003 §2, CHK-001. |
| **Approval requirements** | **G0** per ORG-003: sign-offs by Head of Production (capacity), Rights Manager (feasibility), Packaging Lead (packaging concept); approval by the Editor-in-Chief; CEO informed at slate lock. |
| **Quality standards** | Logline in one sentence with protagonist, conflict and stakes. At least three credible sources named. Visual approach does not depend on unlicensed match footage. Kill criteria written. |
| **KPIs** | First-pass G0 yield; % of greenlit films later stopped for reasons knowable at G0. |

**Checklist**
- [ ] Logline, angle and central question written.
- [ ] Three-act sketch shows a turn and an ending.
- [ ] Research questions listed (what we must establish).
- [ ] Rights feasibility note attached and visual approach stated.
- [ ] Packaging concept (title direction and thumbnail idea) attached.
- [ ] Sensitivity assessment with mitigations.
- [ ] Schedule against PRD-001 §8 and WIP limits; budget band.
- [ ] Kill criteria written.
- [ ] Project folder and README created; gate log started.

**Common mistakes**
- A brief that sells the idea rather than describing the film and its risks.
- No kill criteria, so a film continues after its premise has collapsed.
- Packaging concept left for later.

**Failure conditions**
- R: missing sign-off, logline or kill criteria.
- S: Rights Manager rates the film "not feasible"; Editor-in-Chief finds a Tier 0 issue (COM-009 §1).

**Definition of Done:** G0 is signed in the project README gate log, the film has a project number, and the kick-off meeting is scheduled.

---

## 4. Phase B — Research & Truth

### S05 — Historical Research

| Field | |
|---|---|
| **Purpose** | Build the factual foundation of the film: what happened, when, to whom, why, and how we know, including context the audience needs and the competing accounts. |
| **Owner** | A: Lead Researcher · R: Researcher(s) · C: Head Writer (story questions), Archive Producer (visual leads) |
| **Required inputs** | Signed greenlight brief with research questions; Source Registry (RES-003, when written); access to archives, databases and press libraries. |
| **Expected outputs** | `01-research/AS-NNNN-research-dossier.md` from [TPL-002](../templates/documents/TPL-002-research-dossier.md): timeline, people, places, matches and numbers, quotes with original language and context, context section, competing accounts, open questions, archive and interview leads. |
| **Dependencies** | After: G0. Feeds: S06, S07, S14 (visual leads). Documents: [RES-002](../research/RES-002-research-and-verification-bible.md) steps R02–R04, R06, R08; [RES-001](../research/RES-001-editorial-standards-and-ethics.md). |
| **Approval requirements** | Lead Researcher accepts the dossier as complete before S06. |
| **Quality standards** | Every entry has at least one source with tier and access date. Quotes carry the original language text and the source of the translation. Contemporary sources are sought for every key event. Each research question in the brief is answered or marked open. |
| **KPIs** | Research completeness (% of research questions answered); source mix (% T1 sources); research cycle time. |

**Checklist**
- [ ] Every research question from the brief answered or marked open.
- [ ] Timeline complete with dates and sources.
- [ ] Every person named with role, dates and correct Arabic and Latin spelling.
- [ ] Numbers (scores, fees, attendances, stats) each sourced.
- [ ] Quotes in original language with context and translator noted.
- [ ] Competing accounts listed, not resolved by preference.
- [ ] Archive and interview leads passed to the Archive Producer.

**Common mistakes**
- Starting from Wikipedia and never leaving it.
- Collecting facts that fit the expected story and ignoring those that do not.
- Translating quotes loosely, then treating the translation as the quote.
- Confusing "widely reported" with "verified".

**Failure conditions**
- R: research questions left unanswered without a plan; sources missing.
- S: the core premise of the film is shown to be false (apply kill criteria, PRD-001 §11).

**Definition of Done:** every research question is answered or explicitly open, every entry is sourced, and the Lead Researcher has accepted the dossier for verification.

### S06 — Source Verification

| Field | |
|---|---|
| **Purpose** | Grade every source by reliability and independence, so the film's facts rest on the strongest available evidence and no claim rests on a single weak or circular source. |
| **Owner** | A: Lead Researcher · R: Researcher, Fact-Checker · C: Editor-in-Chief (disputes) |
| **Required inputs** | Research dossier; Source Registry; source tier definitions (below; RES-002 when written). |
| **Expected outputs** | Source list in the dossier with tier for each source, independence notes (which sources derive from which), and any source added to or flagged in the Source Registry. |
| **Dependencies** | After: S05. Feeds: S07. Documents: [RES-005](../research/RES-005-source-hierarchy-and-evidence-standard.md) (full source hierarchy), [RES-003](../research/RES-003-source-registry.md), RES-002 steps R05 and R07, PRD-007 §3. |
| **Approval requirements** | Lead Researcher signs the source list. |
| **Quality standards** | **Source tiers:** **T1 Primary**: official records, contemporaneous match reports and footage, court and federation documents, first-hand testimony on record. **T2 Reputable secondary**: established newspapers and broadcasters, books with citations, academic work. **T3 Unverified**: fan sites, social media, forums, uncited blogs, Wikipedia. **Source rule:** every claim needs ≥ 1 T1 source or ≥ 2 independent T2 sources; T3 is a lead, never evidence. |
| **KPIs** | Source credibility index (PRD-007 §3); % of claims with T1 support; circular-sourcing incidents. |

**Checklist**
- [ ] Every source tiered.
- [ ] Independence checked: secondary sources traced to their origin where possible.
- [ ] No claim supported only by T3.
- [ ] Conflicting sources recorded side by side.
- [ ] New sources added to the Source Registry with notes.

**Common mistakes**
- Counting five articles that copy one agency report as five sources.
- Trusting memoirs as neutral; they are first-hand but partial.
- Accepting a translated quote without the original.

**Failure conditions**
- R: any story-critical claim fails the source rule and is not marked disputed.

**Definition of Done:** every source is tiered and independence-checked, and every claim's support is recorded against the source rule.

### S07 — Fact Checking (Research)

| Field | |
|---|---|
| **Purpose** | Independently confirm that the research is correct before the story is built on it. A different person from the researcher checks the claims the story will rely on. |
| **Owner** | A: Editor-in-Chief (G1) · R: Fact-Checker · C: Lead Researcher |
| **Required inputs** | Research dossier with tiered sources; claims register (every claim, its sources, its status). |
| **Expected outputs** | Claims register with each claim marked **verified**, **disputed** (with the competing accounts), **unverified** (not to be used as fact) or **false**; spot-check record; [CHK-002](../templates/checklists/CHK-002-g1-research-locked.md). |
| **Dependencies** | After: S06. Feeds: G1, then S08. Documents: [RES-006](../research/RES-006-fact-verification-and-confidence-framework.md) (verification procedure and confidence levels), [RES-007](../research/RES-007-myths-and-disputed-events.md), RES-002 steps R09–R11, ORG-003 §6 and §9. |
| **Approval requirements** | **G1** per ORG-003: Fact-Checker's spot check signed; Editor-in-Chief approves. A "false" finding cannot be overridden. |
| **Quality standards** | The Fact-Checker re-traces at least 25 % of claims to the original source, including **all** story-critical claims (those the film's premise or turn depends on). Research completeness 100 % for story-critical claims; source credibility index 100 %. |
| **KPIs** | Spot-check error rate; first-pass G1 yield; claims changed after G1. |

**Checklist**
- [ ] Claims register complete and numbered.
- [ ] All story-critical claims re-traced to source by the Fact-Checker.
- [ ] Sample of other claims re-traced (≥ 25 % of total).
- [ ] Every claim has a status; disputed claims show both accounts.
- [ ] Unverified claims are marked "do not state as fact".
- [ ] Research hand-off meeting scheduled.

**Common mistakes**
- The researcher checking their own work.
- Spot-checking only easy claims.
- Marking a claim "verified" because it is famous.

**Failure conditions**
- R: spot check finds an error rate above 2 % or any error in a story-critical claim; the dossier returns to S05/S06 and the spot check restarts.
- S: a story-critical claim is false and the story cannot stand without it.

**Definition of Done:** G1 is signed, the claims register is locked (changes after this need the change-after-lock process, PRD-002 §7), and the research hand-off meeting has taken place.

---

## 5. Phase C — Story

### S08 — Story Discovery

| Field | |
|---|---|
| **Purpose** | Find the story inside the facts: the human centre, the central dramatic question, the emotional spine and the ending that gives the film meaning, without bending a single fact. |
| **Owner** | A: Head Writer · R: Head Writer (or Scriptwriter), Lead Researcher · C: Editor-in-Chief, Creative Director |
| **Required inputs** | Locked research dossier and claims register; greenlight brief; audience brief. |
| **Expected outputs** | `02-script/AS-NNNN-story-discovery.md` ([TPL-015](../templates/documents/TPL-015-documentary-outline.md) part A): protagonist and what they want, central question, stakes, the turn, the ending and its meaning, emotional spine (what the viewer should feel at start, middle and end), what the story is *not* about, list of the strongest verified moments. |
| **Dependencies** | After: G1. Feeds: S09. Documents: [STY-002](../storytelling/STY-002-storytelling-bible.md) §1–§3, [STY-005](../storytelling/STY-005-characters-and-narrative-devices.md) §1, COM-009 §6–§7. |
| **Approval requirements** | Editor-in-Chief agrees the central question and angle before S09. |
| **Quality standards** | The central question can be answered only by watching the film. The emotional spine is supported by verified moments, not by invented ones. The ending is true and earned. |
| **KPIs** | Narrative strength rubric (preliminary score, PRD-007 §4). |

**Checklist**
- [ ] Protagonist, want and obstacle in one sentence each.
- [ ] Central question in one sentence.
- [ ] Emotional spine mapped to verified moments.
- [ ] Ending stated and checked against the claims register.
- [ ] What we leave out, and why, listed.

**Common mistakes**
- Choosing the most famous facts instead of the most meaningful ones.
- An emotional spine that requires a motive no source supports.
- A protagonist who is a club or a trophy rather than a person or a group of people.

**Failure conditions**
- R: no clear central question; ending not supported by facts.

**Definition of Done:** the story discovery note is filed and the Editor-in-Chief has agreed the central question and angle in writing.

### S09 — Narrative Design

| Field | |
|---|---|
| **Purpose** | Design the structure before writing prose: the hook, the acts, the order of revelations, the rhythm of tension and release, and where each emotional and informational beat falls in time. |
| **Owner** | A: Editor-in-Chief · R: Head Writer · C: Creative Director, Lead Editor, Packaging Lead (hook and promise) |
| **Required inputs** | Agreed story discovery note; claims register; target runtime; packaging concept. |
| **Expected outputs** | `02-script/AS-NNNN-beat-sheet.md` from [TPL-015](../templates/documents/TPL-015-documentary-outline.md): cold open and hook (first 30 seconds), act structure with timings, beat list (each beat: claim IDs used, emotion, information, visual idea), emotional curve, revelation order, open loops and where they close, chapter points. |
| **Dependencies** | After: S08. Feeds: S10, S16 (visual ideas). Documents: [STY-002](../storytelling/STY-002-storytelling-bible.md) §4–§9, PRD-007 §4–§5. |
| **Approval requirements** | Editor-in-Chief approves the beat sheet. |
| **Quality standards** | The hook states or implies the central question within 30 seconds and matches the packaging promise. No flat stretch longer than 90 seconds without a turn, reveal or emotional shift. Every beat references claim IDs. Emotional pacing score ≥ 4.0 on the PRD-007 rubric. |
| **KPIs** | Narrative strength; emotional pacing (beat density, longest flat stretch). |

**Checklist**
- [ ] Hook written and tied to the packaging promise.
- [ ] Acts and timings add up to target runtime.
- [ ] Every beat has claim IDs, emotion and information.
- [ ] Emotional curve drawn; no flat stretch > 90 s.
- [ ] Open loops listed with where each closes.
- [ ] Chapter points proposed.

**Common mistakes**
- Chronology by default: starting at the beginning instead of at the most compelling question.
- A hook that promises something the film never delivers.
- Front-loading context, losing viewers before the story starts.

**Failure conditions**
- R: beats without claim IDs; hook disconnected from the film's payoff; emotional pacing < 4.0.

**Definition of Done:** the beat sheet is approved by the Editor-in-Chief and every beat traces to verified claims.

### S10 — Script Writing

| Field | |
|---|---|
| **Purpose** | Write narration that is true, vivid and made for the ear in Modern Standard Arabic, carrying the story along the approved beat sheet with room for pictures, sound and silence. |
| **Owner** | A: Head Writer · R: Scriptwriter · C: Lead Researcher, Narration Director |
| **Required inputs** | Approved beat sheet; claims register; STY-003 Scriptwriting Manual and STY-004 Arabic Language & Style Guide (when written). |
| **Expected outputs** | `02-script/AS-NNNN-script-v0N.md` in two-column format (narration | picture/sound intention), with claim IDs inline for every factual statement, timings per section, and quotes marked with source. |
| **Dependencies** | After: S09. Feeds: S11. Documents: [STY-003](../storytelling/STY-003-scriptwriting-manual.md) (format, voice, quotations), [TPL-009](../templates/documents/TPL-009-documentary-script.md), STY-004 (when written). |
| **Approval requirements** | Head Writer accepts the draft for story editing. |
| **Quality standards** | Every factual sentence carries a claim ID. Words per minute fit the narration pace (approx. 120–140 spoken Arabic words per minute, assumption to calibrate). Space is left for pictures and sound to carry moments without narration. Language is MSA, clear when heard once. |
| **KPIs** | Drafts to lock; words per minute; claims without ID (target 0). |

**Checklist**
- [ ] Follows the approved beat sheet; deviations explained.
- [ ] Claim ID on every factual sentence.
- [ ] Runtime estimate within ±10 % of target.
- [ ] Read aloud by the writer at least once.
- [ ] Moments of silence or natural sound marked.
- [ ] No invented dialogue, inner thoughts or motives.

**Common mistakes**
- Writing to be read, not heard (long subordinate clauses, ambiguous pronouns).
- Narrating what the picture already shows.
- Adjectives doing the work that facts should do.
- Adding new facts during writing that were never verified.

**Failure conditions**
- R: factual sentences without claim IDs; runtime off by > 10 %; new unverified facts.

**Definition of Done:** a complete draft with claim IDs, timings and picture intentions is accepted by the Head Writer for story editing.

### S11 — Story Editing

| Field | |
|---|---|
| **Purpose** | Make the script as strong as it can be: structure, clarity, emotional truth, fairness and the payoff of the hook, tested by hearing it aloud with the people who will make the film. |
| **Owner** | A: Editor-in-Chief · R: Head Writer · C: Creative Director, Narration Director, Lead Editor, Fact-Checker (table read) |
| **Required inputs** | Script draft accepted by the Head Writer; beat sheet; audience brief. |
| **Expected outputs** | Story-edit notes ([TPL-003](../templates/documents/TPL-003-review-notes.md)); table-read notes; revised script versions; entries in the film's revision log. |
| **Dependencies** | After: S10. Feeds: S12. Documents: [STY-003 §8](../storytelling/STY-003-scriptwriting-manual.md#8-story-quality-review) Story Quality Review, [CHK-010](../templates/checklists/CHK-010-story-quality-review.md), ORG-004 §3.2 (table read), COM-009 §6. |
| **Approval requirements** | Editor-in-Chief signs the Story Quality Review (CHK-010): historical integrity pass, narrative strength and pacing ≥ 4.0, seven-dimension pass rule (STY-003 §8.2). |
| **Quality standards** | Narrative strength ≥ 4.0 and emotional pacing ≥ 4.0 (PRD-007 §4–§5). Fairness test: each side of a dispute would recognise its position. The hook is paid off. |
| **KPIs** | Narrative strength; revision rounds; table-read retention markers (would you keep watching at 0:30, 2:00, midpoint?). |

**Checklist**
- [ ] Table read held; notes filed.
- [ ] Narrative strength and emotional pacing scored by the EIC.
- [ ] Fairness test passed.
- [ ] Hook payoff confirmed.
- [ ] All notes answered in the revision log (fixed, or declined with reason).

**Common mistakes**
- Line-editing words before fixing structure.
- Cutting context that prevents unfairness to a club or nation.
- Endless rounds because notes are inconsistent rather than because the script is weak.

**Failure conditions**
- R: narrative strength < 4.0 after round 2 → escalation per PRD-002 §6.
- S: story does not work at all after round 3 → EP decides reshape or stop.

**Definition of Done:** the Editor-in-Chief has signed narrative review and the revised script is handed to the language edit.

### S12 — Arabic Language Edit

| Field | |
|---|---|
| **Purpose** | Ensure the narration is correct, elegant, consistent Modern Standard Arabic that sounds natural spoken aloud, with every name and term spelled and pronounced correctly. |
| **Owner** | A: Head Writer · R: Arabic Language Editor · C: Narration Director |
| **Required inputs** | Script after narrative review; STY-004 Arabic Language & Style Guide and COM-007 Glossary (when written). |
| **Expected outputs** | Language-edited script; `02-script/AS-NNNN-pronunciation-sheet.md` (names, places, foreign terms, with vowelling and audio reference where needed); glossary additions. |
| **Dependencies** | After: S11. Feeds: S13, S20. Documents: STY-004, COM-007 (when written). |
| **Approval requirements** | Arabic Language Editor signs the language edit. |
| **Quality standards** | Zero grammatical errors; consistent transliteration of names; vowelling (tashkeel) added where a word could be misread; no change to meaning (any meaning change goes back to the Head Writer and the Fact-Checker). |
| **KPIs** | Language errors found at VO or QC (target 0); pronunciation pickups at S20. |

**Checklist**
- [ ] Grammar and style checked against STY-004.
- [ ] Names transliterated consistently with the glossary.
- [ ] Pronunciation sheet complete for every proper noun and foreign term.
- [ ] Tashkeel on ambiguous words.
- [ ] No meaning changed; any proposed change flagged.

**Common mistakes**
- Over-formal language that sounds stiff when spoken.
- Inconsistent spelling of the same player across script, graphics and subtitles.
- Changing meaning while "improving" a sentence.

**Failure conditions**
- R: meaning changed without fact-check; pronunciation sheet incomplete.

**Definition of Done:** the script is language-clean, the pronunciation sheet is complete, and the Arabic Language Editor has signed.

### S13 — Script Fact-Check

| Field | |
|---|---|
| **Purpose** | Confirm that every factual statement, implication and quote in the final script is true as written, at the resolution we tell it, after all story and language edits. |
| **Owner** | A: Editor-in-Chief (G2) · R: Fact-Checker · C: Lead Researcher, Head Writer |
| **Required inputs** | Language-edited script with claim IDs; claims register. |
| **Expected outputs** | `02-script/AS-NNNN-fact-check-log.md`: every sentence with a claim checked, status, and fix; implication check (does the sequence imply something untrue?); locked script; [CHK-003](../templates/checklists/CHK-003-g2-script-locked.md). |
| **Dependencies** | After: S12. Feeds: G2, then S14–S20. Documents: [RES-006 §8](../research/RES-006-fact-verification-and-confidence-framework.md#8-verification-after-research-script-and-screen), COM-009 §6. |
| **Approval requirements** | **G2** per ORG-003: Fact-Checker, Creative Director (tone) and Arabic Language Editor sign; Editor-in-Chief approves (EP if the EIC wrote the script). |
| **Quality standards** | 100 % of factual sentences checked; 0 open Blocker or Major notes; implications checked as well as literal statements. |
| **KPIs** | Script errors found at S13 (lower over time is good); errors found after G2 (target 0); first-pass G2 yield. |

**Checklist**
- [ ] Every factual sentence checked against the claims register.
- [ ] Implication and juxtaposition check done.
- [ ] Quotes match originals and translations are faithful.
- [ ] Numbers and dates match across the script.
- [ ] Disputed claims are presented as disputed.
- [ ] Locked script saved; version recorded in the gate log.

**Common mistakes**
- Checking facts but not what the order of sentences implies.
- Accepting rounding that changes meaning ("nearly 100,000" for 81,000).
- Skipping quotes because "they're from a famous interview".

**Failure conditions**
- R: any false or unverifiable statement; script returns to S10/S11 with the fact-check log.

**Definition of Done:** G2 is signed and the locked script version is recorded; any later change follows the change-after-lock process (PRD-002 §7).

---

## 6. Phase D — Pre-Production

### S14 — Visual Research

| Field | |
|---|---|
| **Purpose** | Find out what the film can actually show: what archive, photographs, documents, locations and reference material exist, what they look like, and what visual language suits this story. |
| **Owner** | A: Visual Director · R: Visual Director, Archive Producer · C: Creative Director, Lead Researcher, Rights Manager |
| **Required inputs** | Research dossier (archive leads); greenlight visual approach; locked script (from G2; scouting may start at G1); brand documents: [BRD-002](../brand/BRD-002-visual-direction-bible.md) Visual Direction Bible and its companions BRD-004 to BRD-006; BRD-001 (when written). |
| **Expected outputs** | `03-storyboard/AS-NNNN-visual-research.md`: visual inventory by beat (available, possible, unavailable), reference board (look, colour, typography, pace), visual treatment proposal ([TPL-012](../templates/documents/TPL-012-film-visual-treatment.md): motifs, archive, photographs, maps, graphics, reconstruction, location footage, interviews, pace, deviations), mood board on the shared drive. |
| **Dependencies** | After: G1 (scouting), G2 (treatment). Feeds: S15, S16, S17. Documents: [BRD-002](../brand/BRD-002-visual-direction-bible.md), [BRD-006](../brand/BRD-006-archive-and-image-treatment.md); BRD-001, PRD-005 (when written). |
| **Approval requirements** | Creative Director approves the visual treatment. |
| **Quality standards** | Every beat has at least one visual option marked with its availability and likely rights route. Treatment fits the brand and does not depend on unlicensed match footage. |
| **KPIs** | % of beats with an available visual; visual research cycle time. |

**Checklist**
- [ ] Visual inventory covers every beat.
- [ ] Availability and rights outlook marked per item.
- [ ] Treatment proposal with references.
- [ ] Gaps listed with proposed solutions (graphic, reconstruction, location, photograph).
- [ ] Treatment approved by the Creative Director.

**Common mistakes**
- Assuming footage seen online is licensable.
- Building a treatment around one spectacular clip with no rights route.
- Choosing a look before knowing what material exists.

**Failure conditions**
- R: beats without any visual option; treatment relies on assets with no rights route.

**Definition of Done:** the visual inventory and treatment are filed and the Creative Director has approved the treatment.

### S15 — Archive Sourcing & Rights Plan

| Field | |
|---|---|
| **Purpose** | Secure, or plan to secure, every third-party asset the film needs, with a recorded legal basis, cost and deadline, so that nothing in the edit later fails clearance. |
| **Owner** | A: Head of Production · R: Archive Producer, Clearance Coordinator · C: Rights Manager, Visual Director, Producer |
| **Required inputs** | Visual inventory; approved treatment; budget; [LGL-001 Copyright & Fair Use Manual](../legal/LGL-001-copyright-and-fair-use-manual.md); PRD-005 Archive & Footage Sourcing (when written). |
| **Expected outputs** | `08-rights/AS-NNNN-clearance-log.md` ([TPL-011](../templates/documents/TPL-011-clearance-log.md)) opened: every asset with ID, description, owner, source, legal basis (licence, permission, public domain, own material, permitted use under applicable law as assessed by the Rights Manager), cost, status (requested, quoted, licensed, refused), deadline; orders placed; media on the shared drive in `08-rights/` and `05-edit/` mirrors. |
| **Dependencies** | After: S14. Feeds: S16, S21, S27. Documents: [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md) §3–§11; LGL-002, PRD-005 (when written). |
| **Approval requirements** | Rights Manager approves the rights plan for every asset; Head of Production approves spend. |
| **Quality standards** | No asset enters the storyboard without a rights route. Every licence records territory (including all GCC markets), platform (YouTube and others planned), term and use. Backup option for every high-risk asset. |
| **KPIs** | % of planned assets licensed by G4; assets replaced for rights reasons after G3 (target ≤ 10 %); archive spend vs budget; copyright claims after publish (target 0). |

**Checklist**
- [ ] Every asset logged with ID and legal basis.
- [ ] Territory, platform, term and use recorded for each licence.
- [ ] Backup identified for every high-risk item.
- [ ] Orders and requests sent with deadlines before G4.
- [ ] Spend approved and recorded.

**Common mistakes**
- Treating "credited the source" as permission.
- Licensing for YouTube only and later wanting Shorts or a platform deal.
- Starting requests after the rough cut.

**Failure conditions**
- R: asset without legal basis appears in the storyboard.
- S: a story-critical asset is refused with no alternative → reshape the visual approach (Creative Director) or reshape the film (EIC).

**Definition of Done:** every planned asset has a rights route and status in the clearance log, and the Rights Manager has approved the plan.

### S16 — Storyboarding

| Field | |
|---|---|
| **Purpose** | Decide, line by line, what the viewer sees and hears, so that the editor builds a designed film rather than searching for one. This is the gate deliverable that editing depends on. |
| **Owner** | A: Creative Director (G3) · R: Visual Director · C: Head Writer, Lead Editor, Lead Motion Designer, Sound Lead, Archive Producer, Editor-in-Chief |
| **Required inputs** | Locked script; beat sheet; visual inventory and approved treatment; rights plan. |
| **Expected outputs** | `03-storyboard/AS-NNNN-storyboard.md` from [TPL-005](../templates/documents/TPL-005-storyboard-and-visual-plan.md): for every script line, the visual (asset ID or graphic ID or reconstruction ID), shot type, movement, on-screen text, sound intention, music intention, estimated duration, emotion; frames or animatic for key sequences on the shared drive. |
| **Dependencies** | After: G2, S14, S15. Feeds: S17, S18, S19, G3. Documents: [BRD-002](../brand/BRD-002-visual-direction-bible.md) §5–§8, §13, PRD-007 §6; PST-001 (when written). |
| **Approval requirements** | Storyboard review meeting; Editor-in-Chief (truth of visuals, reconstruction labels), Rights Manager (every asset has a route), Lead Editor (editability), Head Writer (fidelity) sign; Creative Director approves at G3. |
| **Quality standards** | 100 % of script lines have a planned visual. No placeholder ("TBD", "find in edit"). Every reconstruction, re-enactment or AI-assisted image is labelled on screen as such (ORG-003 §5, PRD-008). No static image held longer than 8 seconds without motion or intention. Visual density score ≥ 4.0 (PRD-007 §6). |
| **KPIs** | Visual density score; % lines with planned visual (target 100 %); storyboard revision rounds. |

**Checklist**
- [ ] Every script line has a visual with an asset, graphic or reconstruction ID.
- [ ] No placeholders.
- [ ] Reconstructions and illustrations labelled.
- [ ] Sound and music intentions per sequence.
- [ ] Durations add up to target runtime ±10 %.
- [ ] Key sequences boarded or animated.
- [ ] Every asset ID exists in the clearance log.

**Common mistakes**
- Literal illustration of every word ("he ran" → running footage) instead of meaning.
- Too many graphics, turning a documentary into a slideshow.
- Visuals that imply something the script does not claim (wrong match, wrong year, wrong player).

**Failure conditions**
- R: placeholders; assets without rights routes; unlabelled reconstructions; visual density < 4.0.

**Definition of Done:** the storyboard covers every line with a real, rights-routed visual and is approved by the Creative Director at G3.

### S17 — Motion Graphics Planning

| Field | |
|---|---|
| **Purpose** | Specify every graphic before it is built: data, maps, timelines, titles, lower thirds, quotes and explanatory animation, with verified content and a consistent style. |
| **Owner** | A: Creative Director · R: Lead Motion Designer · C: Fact-Checker, Visual Director, Lead Editor, Arabic Language Editor |
| **Required inputs** | Storyboard (draft or approved); claims register; [BRD-005 Graphics System](../brand/BRD-005-graphics-system.md) and [BRD-004 Typography, Colour & Readability](../brand/BRD-004-typography-colour-and-readability.md); PST-002 Motion Graphics Manual (when written). |
| **Expected outputs** | `06-motion-sound/AS-NNNN-graphics-list.md` from [TPL-016](../templates/documents/TPL-016-motion-graphics-plan.md): graphic ID, purpose, content (with claim ID for every number, name and date), Arabic text as approved by the Language Editor, style template, duration, complexity, build estimate. |
| **Dependencies** | After: S16 (draft). Feeds: S19, S23. Documents: [BRD-005](../brand/BRD-005-graphics-system.md); PST-002 (when written). |
| **Approval requirements** | Fact-Checker signs the content of every data graphic; Creative Director approves style and scope. |
| **Quality standards** | Every number on a graphic carries a claim ID. Arabic typography follows the brand system; right-to-left layout correct. Maps use internationally neutral borders and names checked for regional sensitivity. Build estimate fits schedule. |
| **KPIs** | Graphics changed after build for content errors (target 0); graphics build hours vs estimate. |

**Checklist**
- [ ] Every graphic has an ID that appears in the storyboard.
- [ ] Every figure, name and date has a claim ID.
- [ ] Arabic text approved by the Language Editor.
- [ ] Maps checked for borders and names.
- [ ] Build estimate per graphic and total.

**Common mistakes**
- Designing first and checking numbers later.
- Left-to-right layouts and broken Arabic letter joining.
- Maps with disputed borders or outdated names.

**Failure conditions**
- R: unsourced figures; graphics outside the brand system.

**Definition of Done:** every planned graphic is specified, fact-checked and approved in the graphics list.

### S18 — Music Direction

| Field | |
|---|---|
| **Purpose** | Decide the musical identity and emotional shape of the film: where music plays, what it does, where silence is stronger, and which licensed sources may be used. |
| **Owner** | A: Creative Director · R: Music Supervisor · C: Sound Lead, Lead Editor, Rights Manager |
| **Required inputs** | Storyboard with sound and music intentions; emotional curve from the beat sheet; BRD-003 Sonic Identity and PST-003 Sound, Music & Mix (when written); music library licences. |
| **Expected outputs** | `06-motion-sound/AS-NNNN-music-plan.md`: musical concept, cue plan (cue, in/out points, emotion, intensity), silence plan, source per cue (library, commissioned) with licence route, sonic logo placement. |
| **Dependencies** | After: S16. Feeds: S19, S25. Documents: [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md) §5 (music); BRD-003, PST-003 (when written). |
| **Approval requirements** | Creative Director approves the concept; Rights Manager confirms every source is licensable for all planned platforms and territories. |
| **Quality standards** | Music supports, never manipulates against the facts (COM-009 §5). Narration intelligibility first. Only licensed sources; no commercial tracks without written licence. Cultural appropriateness for the primary markets considered. |
| **KPIs** | Music-related copyright claims (target 0); cues replaced after G4. |

**Checklist**
- [ ] Concept matches the emotional curve.
- [ ] Every cue has a source and licence route.
- [ ] Silence planned where it serves the story.
- [ ] Cultural and religious sensitivities considered (e.g. sequences involving prayer or mourning).
- [ ] Rights Manager confirmation recorded.

**Common mistakes**
- Wall-to-wall music.
- Emotional music implying a judgement the facts do not support.
- Temp tracks that the team falls in love with but cannot license.

**Failure conditions**
- R: unlicensed sources; cue plan conflicts with narration.

**Definition of Done:** the music plan is approved by the Creative Director and every cue has a confirmed licence route.

### S19 — Editing Plan

| Field | |
|---|---|
| **Purpose** | Turn the storyboard into an executable post-production plan: project setup, media management, sequence order, rhythm targets, review points and the schedule to G5. |
| **Owner** | A: Head of Production · R: Lead Editor · C: Producer, Lead Motion Designer, Sound Lead, Colourist, Media Librarian |
| **Required inputs** | Storyboard; graphics list; music plan; clearance log status; PST-001 Editing Manual and PST-004 Colour & Delivery Specs (when written). |
| **Expected outputs** | Asset checklist for G3 ([CHK-013](../templates/checklists/CHK-013-asset-checklist.md)); `05-edit/AS-NNNN-editing-plan.md`: editor assignment, project template, media and proxy plan, rhythm targets per act (average shot length range, pace intentions), sequence build order, hand-off points to motion, sound and colour, review dates for G4 and G5, risk list. Edit project prepared, media ingested and logged (no cutting). |
| **Dependencies** | After: S16–S18. Feeds: G3, S21. Documents: PST-001, PST-004, OPS-004 (when written). |
| **Approval requirements** | Head of Production approves schedule and resources; signed at G3. |
| **Quality standards** | Schedule fits PRD-001 §8 and WIP limits. Media naming and folder structure follow OPS-004. Rhythm targets stated per act. Every dependency (VO, assets, graphics) has a date. |
| **KPIs** | Post-production schedule adherence; editing rhythm score at G4 (PRD-007 §7). |

**Checklist**
- [ ] Editor assigned and briefed.
- [ ] Project template created; media ingested and logged.
- [ ] Rhythm targets per act.
- [ ] Hand-off points and dates for motion, sound, colour.
- [ ] Review dates for G4 and G5 booked.
- [ ] Risks with owners.

**Common mistakes**
- Starting to cut "just to test" before G3.
- No media plan, causing lost files and relinking problems.
- Booking sound and colour without buffer.

**Failure conditions**
- R: plan does not fit schedule; dependencies without dates.

**Definition of Done:** the editing plan is approved, the edit project is ready, and the plan is attached to the G3 submission.

### S20 — Voiceover Recording

| Field | |
|---|---|
| **Purpose** | Record a narration performance that carries truth and emotion, in clear MSA, faithful to the locked script, to technical standards that need no rescue in the mix. |
| **Owner** | A: Creative Director (G3) · R: Narration Director, Voice Artist · C: Head Writer, Sound Lead, Arabic Language Editor |
| **Required inputs** | Locked script; pronunciation sheet; VO brief (tone, pace, character); PRD-004 Voiceover Manual (when written); booked studio or approved home set-up. |
| **Expected outputs** | `04-voiceover/AS-NNNN-session-notes.md` (takes chosen, pickups needed, deviations); raw and cleaned WAV on the shared drive; pickup list. |
| **Dependencies** | After: G2, S12. Feeds: G3, S21. Documents: PRD-004 (when written), ORG-003 §5 (synthetic voices: CEO only). |
| **Approval requirements** | **G3** per ORG-003: Head Writer signs fidelity to script; Creative Director approves the performance. |
| **Quality standards** | Word-for-word fidelity to the locked script; 100 % correct pronunciation per the sheet; technical spec per PRD-004 (noise floor, peaks, format); consistent tone across sessions. A human voice is the default; synthetic voice only with CEO approval and disclosure (PRD-008). |
| **KPIs** | Pickup rate (target ≤ 5 % of lines); pronunciation errors found after G3 (target 0). |

**Checklist**
- [ ] Recorded from the locked script version noted in the gate log.
- [ ] Pronunciation sheet followed; doubtful words recorded in alternatives.
- [ ] Technical check passed by the Sound Lead.
- [ ] Session notes filed with selected takes.
- [ ] Head Writer fidelity check signed.

**Common mistakes**
- Recording from an outdated script version.
- Over-dramatic performance that sounds like a trailer.
- Fixing pronunciation in the edit with word-splicing.

**Failure conditions**
- R: deviations from script; technical spec failure; mispronounced names.

**Definition of Done:** the approved narration is on the shared drive, session notes are filed, and the VO part of G3 is signed.

---

## 7. Phase E — Post-Production

### S21 — Assembly & Rough Cut

| Field | |
|---|---|
| **Purpose** | Build the whole film at full length to the storyboard so the team can judge whether the story works on screen, and lock the structure. |
| **Owner** | A: Executive Producer (G4) · R: Editor (Lead Editor supervises) · C: Producer, Editor-in-Chief, Creative Director, Rights Manager |
| **Required inputs** | **G3 signed**; approved VO; storyboard; available assets; editing plan. |
| **Expected outputs** | Assembly (internal); rough cut `AS-NNNN-cut-v0N` with temp graphics and temp music marked; editor's self-check ([CHK-014](../templates/checklists/CHK-014-editing-checklist.md)); rough-cut review notes; revision log entries; Shorts candidate moments marked. |
| **Dependencies** | After: G3. Feeds: G4, S22. Documents: PST-001 (when written), ORG-004 §3.2 (rough-cut review). |
| **Approval requirements** | **G4** per ORG-003: Editor-in-Chief (story), Creative Director (creative), Rights Manager (preliminary clearance) sign; Executive Producer approves. |
| **Quality standards** | Full length within ±10 % of target. Follows the storyboard; every deviation is noted with a reason. Every clip in the timeline has an asset ID in the clearance log. Editing rhythm and retention potential scored (PRD-007 §7, §9). |
| **KPIs** | Rough-cut revision rounds; deviation from storyboard (% of lines); editing rhythm score; retention potential score. |

**Checklist**
- [ ] Built to storyboard; deviations listed with reasons.
- [ ] Every clip traceable to an asset ID.
- [ ] Temp elements marked on screen.
- [ ] Runtime within ±10 %.
- [ ] Internal test screening at 0:30, 2:00 and midpoint ("would you keep watching?").
- [ ] Shorts candidates marked.

**Common mistakes**
- Re-writing the story in the edit instead of returning to G2 through the change process.
- Polishing a sequence before the whole film works.
- Using unlicensed "temp" footage that becomes hard to remove.

**Failure conditions**
- R: story does not work at length; uncleared material without asset IDs.
- S: two failed G4 rounds on the same Blocker → EP decides (PRD-002 §6).

**Definition of Done:** G4 is signed and the structure is locked; later structural changes need EP approval.

### S22 — Fine Cut

| Field | |
|---|---|
| **Purpose** | Refine rhythm, transitions, performance of the narration in picture, and emotional timing until the cut is ready to lock. |
| **Owner** | A: Head of Production · R: Editor · C: Lead Editor, Creative Director, Producer |
| **Required inputs** | G4 signed; consolidated rough-cut notes; licensed assets arriving. |
| **Expected outputs** | Fine cut versions; picture lock (`AS-NNNN-cut-lock`) with the editor's self-check ([CHK-014](../templates/checklists/CHK-014-editing-checklist.md)); hand-off packages (EDL/XML, references) for motion, sound and colour. |
| **Dependencies** | After: G4. Feeds: S23–S26. Documents: PST-001 (when written). |
| **Approval requirements** | Creative Director and Producer agree picture lock; recorded in the revision log. |
| **Quality standards** | All rough-cut Blocker and Major notes resolved. Rhythm within targets from the editing plan. Final runtime set. No new unverified content. |
| **KPIs** | Fine-cut rounds; editing rhythm score; days from G4 to lock. |

**Checklist**
- [ ] All G4 notes resolved and logged.
- [ ] Rhythm checked against act targets.
- [ ] Final runtime fixed.
- [ ] Hand-off packages exported and checked.
- [ ] Picture lock recorded.

**Common mistakes**
- "Unlocking" picture after sound and colour have started.
- Trimming breathing room so tightly that emotion has no time to land.

**Failure conditions**
- R: open Major notes at lock; hand-off packages incomplete.

**Definition of Done:** picture is locked, recorded in the revision log, and hand-off packages are accepted by motion, sound and colour.

### S23 — Motion Graphics Production

| Field | |
|---|---|
| **Purpose** | Build the planned graphics to brand and to fact, integrated in the locked cut. |
| **Owner** | A: Creative Director · R: Lead Motion Designer, Motion Designer(s) · C: Fact-Checker, Arabic Language Editor, Editor |
| **Required inputs** | Approved graphics list; picture lock; brand templates. |
| **Expected outputs** | Rendered graphics in the edit; motion project files on the shared drive; graphics QC record in `06-motion-sound/`. |
| **Dependencies** | After: S17, S22. Feeds: S26, S27. Documents: [BRD-004](../brand/BRD-004-typography-colour-and-readability.md), [BRD-005](../brand/BRD-005-graphics-system.md); PST-002 (when written). |
| **Approval requirements** | Fact-Checker re-checks the content on the rendered graphic; Creative Director approves style. |
| **Quality standards** | Content identical to the approved graphics list; Arabic typesetting correct; safe areas respected; legible on mobile screens. |
| **KPIs** | Graphics errors found at S27 or QC (target 0); build hours vs estimate. |

**Checklist**
- [ ] Every graphic matches the approved list word for word.
- [ ] Arabic text checked in render (joining, diacritics, direction).
- [ ] Mobile legibility checked.
- [ ] Project files saved with naming standard.

**Common mistakes**
- Last-minute number changes typed directly into the graphic without fact-check.
- Small text unreadable on phones, where most viewing happens.

**Failure conditions**
- R: content differs from the approved list; Arabic rendering errors.

**Definition of Done:** all graphics are in the cut, re-checked and approved.

### S24 — Sound Design

| Field | |
|---|---|
| **Purpose** | Build the world of the film through sound: atmosphere, crowd, effects and silence that make history feel present, without misrepresenting what happened. |
| **Owner** | A: Head of Production · R: Sound Lead, Sound Designer · C: Creative Director, Editor |
| **Required inputs** | Picture lock; storyboard sound intentions; licensed SFX libraries; PST-003 (when written). |
| **Expected outputs** | Sound design tracks; SFX source log (library and licence) in `06-motion-sound/`; sections 1–2 of [CHK-015](../templates/checklists/CHK-015-sound-design-and-mix-checklist.md). |
| **Dependencies** | After: S22. Feeds: S25. Documents: PST-003, BRD-003 (when written). |
| **Approval requirements** | Sound Lead approves; Creative Director reviews at G5. |
| **Quality standards** | Every effect from a licensed library or own recording. Added crowd or ambient sound on archive does not create a false impression (e.g. adding cheering to a silent stadium moment that was actually silent). |
| **KPIs** | Sound notes at G5; SFX licence issues (target 0). |

**Checklist**
- [ ] SFX source log complete.
- [ ] Archive sound enhancement does not alter meaning.
- [ ] Silence used where planned.
- [ ] Tracks organised for mix.

**Common mistakes**
- Over-designed sound that draws attention to itself.
- Generic crowd beds that contradict what we know of the moment.

**Failure conditions**
- R: unlicensed effects; sound that changes the meaning of archive.

**Definition of Done:** sound design is complete, logged and ready for the mix.

### S25 — Music & Mix

| Field | |
|---|---|
| **Purpose** | Place and edit the music to the film, then mix narration, sound and music to the technical and emotional standard, with narration always intelligible. |
| **Owner** | A: Head of Production · R: Sound Lead, Music Supervisor · C: Creative Director, Rights Manager |
| **Required inputs** | Music plan; licensed music; sound design; approved VO; picture lock; PST-003 and PST-004 (when written). |
| **Expected outputs** | Final mix; stems (narration, music, effects, ambience); music cue sheet with licences in `06-motion-sound/`; mix notes; [CHK-015](../templates/checklists/CHK-015-sound-design-and-mix-checklist.md) complete. |
| **Dependencies** | After: S18, S24. Feeds: S27, G5. Documents: PST-003, PST-004 (when written). |
| **Approval requirements** | Sound Lead signs at G5; Creative Director approves; Rights Manager receives the cue sheet. |
| **Quality standards** | Loudness and peak targets per PST-004 (planning assumption: −14 LUFS integrated for YouTube, true peak ≤ −1 dBTP). Narration intelligible over music at all times. Stems delivered for future versions and localisation. |
| **KPIs** | Mix passes QC first time; music claims after publish (target 0). |

**Checklist**
- [ ] Loudness and peaks measured and within spec.
- [ ] Narration intelligibility checked on phone speaker and headphones.
- [ ] Stems exported and named.
- [ ] Cue sheet complete with licence references.

**Common mistakes**
- Mixing only on studio monitors; most viewers listen on phones.
- Music swelling over key facts.

**Failure conditions**
- R: spec failure; cue sheet incomplete.

**Definition of Done:** the final mix and stems are delivered, the cue sheet is complete, and the Sound Lead has signed.

### S26 — Colour & Online

| Field | |
|---|---|
| **Purpose** | Give the film a consistent, intentional look and produce the online master to delivery spec, treating archive with respect (restoration, not falsification). |
| **Owner** | A: Head of Production · R: Colourist, Editor · C: Creative Director, Visual Director |
| **Required inputs** | Picture lock with graphics; [BRD-002](../brand/BRD-002-visual-direction-bible.md) §4 (Atlas grade), [BRD-006](../brand/BRD-006-archive-and-image-treatment.md); PST-004 Colour & Delivery Specs (when written). |
| **Expected outputs** | Graded, conformed online master; textless version; delivery files per spec. |
| **Dependencies** | After: S22, S23. Feeds: S27, S31. Documents: PST-004 (when written). |
| **Approval requirements** | Creative Director approves the grade at G5. |
| **Quality standards** | Consistent look by sequence type; archive restoration does not change content; colourised or upscaled archive labelled where it could be mistaken for original (PRD-008). |
| **KPIs** | Technical defects at QC; re-exports. |

**Checklist**
- [ ] Grade consistent across sequences.
- [ ] Archive treatment documented; colourisation or AI upscaling labelled.
- [ ] Master and textless exported to spec.
- [ ] Conform checked against picture lock.

**Common mistakes**
- Inconsistent grade between archive and graphics.
- Colourising archive without disclosure.

**Failure conditions**
- R: spec failure; unlabelled colourised archive.

**Definition of Done:** the online master and textless version are exported to spec and approved by the Creative Director.

### S27 — Final Fact-Check & Rights Clearance

| Field | |
|---|---|
| **Purpose** | Prove, on the finished picture and sound, that every claim is true and every asset is cleared, so that the Rights key can be turned and G5 passed. |
| **Owner** | A: Executive Producer (G5) · R: Fact-Checker, Rights Manager, Clearance Coordinator · C: Editor, Producer |
| **Required inputs** | Online master; final mix; fact-check log from S13; clearance log; cue sheet; SFX log. |
| **Expected outputs** | Final fact-check log (every on-screen and spoken claim with timecode); completed clearance log (every asset with timecode and legal basis); asset checklist for G5 ([CHK-013](../templates/checklists/CHK-013-asset-checklist.md)); [CHK-006](../templates/checklists/CHK-006-g5-final-cut.md). |
| **Dependencies** | After: S22–S26. Feeds: G5, S28–S31. Documents: RES-002, [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md) §10, §13; LGL-002 (when written). |
| **Approval requirements** | **G5** per ORG-003: Fact-Checker (final fact-check), Rights Manager (**Rights key**), Creative Director (brand), Sound Lead (mix) sign; Executive Producer approves. |
| **Quality standards** | 100 % of on-screen text, graphics, captions and narration checked at timecode. 100 % of third-party assets with a recorded legal basis covering all GCC territories and planned platforms. 0 open Blocker or Major notes. |
| **KPIs** | Late findings (Blockers at G5 that should have been caught at G2–G4, the "escape rate"); first-pass G5 yield. |

**Checklist**
- [ ] Final fact-check with timecodes complete.
- [ ] Every asset in the timeline matched to the clearance log by timecode.
- [ ] Licences cover territory, platform, term and use.
- [ ] Music cue sheet and SFX log verified.
- [ ] Sponsor disclosure checked (if sponsored).
- [ ] Rights key turned in writing.

**Common mistakes**
- Checking the script again instead of the actual screen and sound.
- Missing small items: background photos, logos, newspaper front pages, fonts.

**Failure conditions**
- R: any unverified claim or uncleared asset; the specific items return to the stage that introduced them.
- S: an uncleared story-critical asset with no alternative → EP decides; only the CEO can accept a rights risk, in writing (ORG-003 §3).

**Definition of Done:** G5 is signed, the Rights key is turned, and the master is frozen for QC and packaging.

---

## 8. Phase F — Packaging & Release

Packaging work starts with the concept at G0 and runs as a parallel track (PRD-001 §7). Stages S28–S30 are finalised after G5 on the frozen master.

### S28 — Thumbnail Development

| Field | |
|---|---|
| **Purpose** | Create the image that earns the click honestly: one clear idea, one emotion, readable at small size, true to what the film shows. |
| **Owner** | A: Head of Growth · R: Packaging Lead, Thumbnail Designer · C: Editor-in-Chief (truth veto), Creative Director (brand veto), Rights Manager |
| **Required inputs** | Packaging concept from G0; audience brief; frozen master (stills); cleared images; DST-001 Title & Thumbnail Standards (when written). |
| **Expected outputs** | `07-packaging/AS-NNNN-thumbnail-brief.md`; [CHK-016](../templates/checklists/CHK-016-thumbnail-checklist.md) for the final thumbnail and each alternate; 3–5 thumbnail options; test results (internal panel or platform test); final thumbnail and two alternates for testing after launch; source of every image element recorded. |
| **Dependencies** | After: G0 (concept), G5 (final). Feeds: S30, S31. Documents: [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md) §4.3, §6; [BRD-004](../brand/BRD-004-typography-colour-and-readability.md); DST-001 (when written). |
| **Approval requirements** | Packaging review: Editor-in-Chief (truth), Creative Director (brand), Rights Manager (images cleared); Head of Growth approves. |
| **Quality standards** | Every image element cleared and recorded. Shows something that is in the film or faithfully represents it. Legible at 160 px width. Arabic text, if any, ≤ 4 words and correctly rendered. No fake reactions, misleading arrows or invented scenes. |
| **KPIs** | CTR at 24 h and 7 days vs channel median (DST-005); packaging truth check first-pass rate. |

**Checklist**
- [ ] Each option tested at mobile size.
- [ ] Image sources recorded and cleared.
- [ ] Truth check: shown moment exists in the film.
- [ ] Brand check passed.
- [ ] Final plus two alternates prepared.

**Common mistakes**
- Clickbait that the film does not honour (it damages retention and trust).
- Using a player's photo from an agency without a licence.
- Too many elements.

**Failure conditions**
- R: truth veto or brand veto; uncleared elements.

**Definition of Done:** the final thumbnail and alternates are approved, cleared and filed.

### S29 — Title Development

| Field | |
|---|---|
| **Purpose** | Write a title in Arabic that creates curiosity and states the promise of the film truthfully, works with the thumbnail, and can be found in search. |
| **Owner** | A: Head of Growth · R: Packaging Lead · C: Editor-in-Chief (truth veto), Head Writer, Arabic Language Editor, Audience Analyst |
| **Required inputs** | Packaging concept; audience brief; search terms; final thumbnail direction; locked script. |
| **Expected outputs** | `07-packaging/AS-NNNN-titles.md`: 10+ title options, shortlist of 3 with rationale, final title and test alternates. |
| **Dependencies** | After: G0 (direction), S28. Feeds: S30. Documents: DST-001, STY-004 (when written). |
| **Approval requirements** | Editor-in-Chief truth check; Head of Growth approves. |
| **Quality standards** | True and fair (no claim the film does not make). Complements rather than repeats the thumbnail. Correct MSA. Primary keyword present where natural. Fits mobile display (front-load the key words; assumption ≤ 60 characters). |
| **KPIs** | CTR; search impressions share at day 28; truth complaints in comments (target 0). |

**Checklist**
- [ ] At least 10 options written.
- [ ] Shortlist tested with the thumbnail.
- [ ] Truth and language checks signed.
- [ ] Final and alternates recorded.

**Common mistakes**
- Title and thumbnail saying the same thing.
- Superlatives that are not true ("the greatest ever").
- Translated English title patterns that sound unnatural in Arabic.

**Failure conditions**
- R: truth veto; language errors.

**Definition of Done:** the final title and alternates are approved and recorded.

### S30 — SEO & Metadata Preparation

| Field | |
|---|---|
| **Purpose** | Prepare everything the platform and the viewer need around the film: description, chapters, tags, subtitles, cards, end screens, playlists, sources and disclosures, all accurate. |
| **Owner** | A: Head of Growth · R: Publishing Manager, Localization & Subtitles Specialist · C: Fact-Checker, Arabic Language Editor, Rights Manager, Head of Partnerships (sponsor) |
| **Required inputs** | Frozen master; locked script; beat sheet chapter points; final title and thumbnail; clearance log (credits); DST-002 Publishing Manual (when written). |
| **Expected outputs** | `07-packaging/AS-NNNN-metadata-pack.md`: description (summary, sources section, credits, disclosures), chapters with timecodes, tags, category, language settings, subtitles (Arabic; English if planned), end screen and card plan, playlist, scheduled time; subtitle files on the shared drive. |
| **Dependencies** | After: G5, S28, S29. Feeds: S31. Documents: DST-002 (when written). |
| **Approval requirements** | Fact-Checker checks the description; Rights Manager checks credits and disclosures; Head of Growth approves. |
| **Quality standards** | Description contains no claim that is not in the fact-check log. Sources section lists key sources. Chapters match timecodes exactly. Subtitles 100 % match the final narration and on-screen text, timed correctly. AI-use and sponsor disclosures present where required (PRD-008, COM-008). Publish time chosen for Gulf prime time (assumption: 19:00–22:00 AST, to be validated by data). |
| **KPIs** | Metadata completeness (100 %); subtitle error rate; search traffic share. |

**Checklist**
- [ ] Description written and fact-checked.
- [ ] Sources and credits included.
- [ ] Chapters checked against the master.
- [ ] Subtitles proofread against the final mix.
- [ ] Disclosures in place.
- [ ] End screens, cards, playlist planned.
- [ ] Publish date and time set.

**Common mistakes**
- Auto-generated subtitles left uncorrected.
- Chapters from an earlier cut.
- Missing credits for licensed material when the licence requires them.

**Failure conditions**
- R: any unverified claim in the description; subtitle mismatch; missing required credit.

**Definition of Done:** the metadata pack is complete, checked and approved, and subtitles are final.

### S31 — Final QC & Department Sign-off

| Field | |
|---|---|
| **Purpose** | Catch every remaining defect on the exact files that will be published, then collect every department's signature and the three keys before release. |
| **Owner** | A: Executive Producer (G6) · R: QA Lead, QC Reviewer · C: every department head on the sign-off sheet |
| **Required inputs** | Final master; subtitles; metadata pack; thumbnail; clearance log; PRD-003 Final QC Standard (when written). |
| **Expected outputs** | `09-review-qc/AS-NNNN-qc-report.md` (defects with timecode and severity, fixed and re-checked); department sign-off sheet ([PRD-002 §8](PRD-002-review-and-approval-process.md#8-department-release-sign-off)); release approval record; [CHK-007](../templates/checklists/CHK-007-g6-release-approval.md). |
| **Dependencies** | After: S27–S30. Feeds: G6, S32. Documents: PRD-003 (when written), ORG-003 §3. |
| **Approval requirements** | **G6** per ORG-003: QA key (QA Lead), Editorial key (Editor-in-Chief), Rights key confirmed (Rights Manager), Packaging Lead and Publishing Manager sign; department sign-off sheet complete; go/no-go meeting; Executive Producer gives release approval. |
| **Quality standards** | Full watch-through of the final file by a reviewer who did not work on the film, on desktop and phone. 0 Blocker and 0 Major defects; Minor defects accepted only in writing by the EP. Packaging truth checked against the final film. |
| **KPIs** | QC defects by severity; defects found after publish (target 0); first-pass G6 yield. |

**Checklist**
- [ ] Full watch-through on the exact upload file, desktop and phone.
- [ ] Picture, sound, loudness, graphics, subtitles, spelling checked.
- [ ] Thumbnail, title and description checked against the film.
- [ ] Every defect logged, fixed and re-checked.
- [ ] Department sign-off sheet complete.
- [ ] Three keys turned; release approval recorded with date and time.

**Common mistakes**
- QC on a proxy or an earlier export.
- The editor doing QC on their own film.
- Accepting "we'll fix it after upload".

**Failure conditions**
- R: any open Blocker or Major; incomplete sign-off sheet.
- S: Editorial key refused (cannot be overridden) → the film returns to the stage that caused the issue.

**Definition of Done:** G6 is signed with release approval recorded, and the exact upload files are frozen.

### S32 — Publishing

| Field | |
|---|---|
| **Purpose** | Publish the approved film exactly as approved, at the planned time, with everything around it working, and start monitoring. |
| **Owner** | A: Head of Growth (G7) · R: Publishing Manager · C: Community Manager, Shorts Editor, Head of Partnerships |
| **Required inputs** | **G6 signed with release approval**; frozen upload files; metadata pack; thumbnail and alternates. |
| **Expected outputs** | [CHK-017](../templates/checklists/CHK-017-publishing-checklist.md) completed before upload; `10-release/AS-NNNN-publish-record.md`: upload file name and checksum, publish time, URL, settings screenshot, post-publish checks; community posts; Shorts and social plan launched; sponsor deliverables confirmed. |
| **Dependencies** | After: G6. Feeds: G7, S33, S34. Documents: DST-002, DST-003 (when written). |
| **Approval requirements** | **G7** per ORG-003: Publishing Manager submits; Head of Growth signs after the post-publish check. |
| **Quality standards** | Uploaded file matches the approved master (file name and checksum). Within 30 minutes of going live: playback, subtitles, chapters, end screens, cards, description links, thumbnail and title verified on desktop and mobile. Comments monitored for the first 24 hours. |
| **KPIs** | On-time publish; post-publish defects (target 0); time to fix any defect. |

**Checklist**
- [ ] Release approval present in the gate log.
- [ ] Upload file name and checksum match.
- [ ] Settings, subtitles, chapters, cards and end screens verified live.
- [ ] Publish record filed with URL and time.
- [ ] Community Manager on watch for the first 24 hours.
- [ ] Shorts and social schedule started (never before the film).

**Common mistakes**
- Uploading an earlier export.
- Public link shared before release.
- Not checking the live page on mobile.

**Failure conditions**
- R: mismatch with approved files → unpublish (set to private) and escalate to the EP within 1 hour.
- Any factual error found after publish → corrections process (RES-004, when written).

**Definition of Done:** the film is live and verified, the publish record is filed, and G7 is signed.

---

## 9. Phase G — Audience & Learning

### S33 — Community Engagement

| Field | |
|---|---|
| **Purpose** | Respect the audience after release: answer questions, take corrections seriously, protect a civil space, and capture what viewers tell us. |
| **Owner** | A: Head of Growth · R: Community Manager · C: Editor-in-Chief (corrections), Lead Researcher, Rights Manager |
| **Required inputs** | Published film; DST-004 Community Management (when written); response guide for this film (key facts, sources, sensitive points). |
| **Expected outputs** | `10-release/AS-NNNN-community-log.md`: themes, notable comments, questions answered, correction claims and their outcome, moderation actions, ideas for future films (to the ideas backlog). |
| **Dependencies** | After: G7. Feeds: S34, S35, S01. Documents: DST-004, RES-004 (when written). |
| **Approval requirements** | Corrections are decided by the Editor-in-Chief (ORG-003 §6), never by the Community Manager. |
| **Quality standards** | Every claim of a factual error is logged and investigated within 48 hours. Replies are courteous, in MSA, never argue about rivalries. Pinned comment with sources and corrections when relevant. |
| **KPIs** | Response time; correction claims investigated within 48 h (target 100 %); comment sentiment. |

**Checklist**
- [ ] Pinned comment posted.
- [ ] First 24 h, 72 h and 7 days monitored.
- [ ] Correction claims logged and sent to the EIC.
- [ ] Themes and ideas recorded.

**Common mistakes**
- Defending a mistake instead of checking it.
- Engaging with rivalry flame wars.

**Failure conditions**
- Escalate immediately: legal threats, harassment, a credible claim of a factual error.

**Definition of Done:** the community log is current through day 28 and summarised for the post-mortem; monitoring continues at a lower intensity to day 90.

### S34 — Performance Analysis

| Field | |
|---|---|
| **Purpose** | Measure what actually happened, compare it with what we predicted, and explain the difference with evidence. |
| **Owner** | A: Head of Growth · R: Audience Analyst · C: Packaging Lead, Producer, Head Writer |
| **Required inputs** | Platform analytics; predictions from S03 and G6; community log; DST-005 KPI Framework (when written). |
| **Expected outputs** | Performance reports at **day 1, 7, 28 and 90** in `11-post-mortem/` from [TPL-006](../templates/documents/TPL-006-performance-report.md): views, CTR, average view duration and percentage, retention curve with annotated drops and spikes, traffic sources, geography (GCC breakdown), returning vs new viewers, subscribers gained, comments themes, Shorts contribution, comparison with predictions and channel medians. |
| **Dependencies** | After: G7. Feeds: S35. Documents: DST-005 (when written), PRD-007 §10. |
| **Approval requirements** | Head of Growth approves each report. |
| **Quality standards** | Data screenshots or exports dated; retention drops mapped to timecodes and story beats; claims about causes labelled "evidence" or "hypothesis". |
| **KPIs** | Reports on time (target 100 %); prediction accuracy. |

**Checklist**
- [ ] Data exported with date.
- [ ] Retention curve annotated against the beat sheet.
- [ ] Comparison with predictions and medians.
- [ ] Hypotheses separated from evidence.

**Common mistakes**
- Judging a film on day-1 views alone.
- Explaining every drop with a story rather than evidence.

**Failure conditions**
- R: report without beat mapping or predictions comparison.

**Definition of Done:** the day-90 performance report is filed and approved.

### S35 — Post-Mortem Review

| Field | |
|---|---|
| **Purpose** | Turn the film's results and production history into specific lessons and owned actions, without blame. |
| **Owner** | A: Head of Growth · R: Head of Growth, Producer · C: Editor-in-Chief, Head Writer, Lead Editor, Packaging Lead, Creative Director, Head of Production, QA Lead |
| **Required inputs** | Performance reports; community log; revision log; review notes; gate log with dates; cycle times; QC report; [DST-006 Post-Mortem Process](../distribution/DST-006-post-mortem-process.md). |
| **Expected outputs** | Post-mortem reports at **day 7, 28 and 90** from [TPL-007](../templates/documents/TPL-007-post-mortem-report.md): what worked, what failed, unexpected successes, audience behaviour, production bottlenecks, documentation improvements, knowledge gained, actions with owner and date. |
| **Dependencies** | After: S34 (per milestone). Feeds: S36. Documents: DST-006, COM-010. |
| **Approval requirements** | Head of Growth approves; Executive Producer reviews day-90 report. |
| **Quality standards** | Blameless; every finding backed by a record; every lesson specific enough to change a document, checklist or behaviour; every action has an owner and a date. |
| **KPIs** | Actions per post-mortem; % actions closed within one quarter; repeat findings (the same lesson twice is a system failure). |

**Checklist**
- [ ] Inputs gathered before the meeting.
- [ ] All nine sections of TPL-007 completed.
- [ ] Each lesson tagged to a document or stage.
- [ ] Actions with owner and date.

**Common mistakes**
- Celebrating success without asking why.
- Blaming individuals.
- Lessons too general to act on ("communicate better").

**Failure conditions**
- R: actions without owners; lessons without evidence.

**Definition of Done:** the day-90 post-mortem is approved and every action is in the Improvement Register.

### S36 — Knowledge Base Update

| Field | |
|---|---|
| **Purpose** | Write what the film taught us into the company's documents, so the knowledge outlives the people who learned it. |
| **Owner** | A: Executive Producer (G8) · R: Knowledge & Asset Manager, owners of affected documents · C: Head of Production, Chief of Staff |
| **Required inputs** | Approved post-mortem actions; COM-010 AIP process; COM-003 documentation standard. |
| **Expected outputs** | Document changes merged (minor) or AIPs registered (major); Source Registry additions; glossary additions; football knowledge-base entries enriched with corrections, story notes and open questions ([KNW-001](../knowledge/KNW-001-football-knowledge-base-standard.md) §7); lessons added to the relevant manuals; project archived on the shared drive per OPS-004; [CHK-009](../templates/checklists/CHK-009-g8-closed.md). |
| **Dependencies** | After: S35 (day 90). Feeds: G8; future films via S01. Documents: COM-003, COM-004, COM-010, COM-011. |
| **Approval requirements** | **G8**: Knowledge & Asset Manager confirms updates; Head of Production confirms production lessons; Executive Producer closes the film. |
| **Quality standards** | Every post-mortem action that changes a document is either merged or registered as an AIP with a number. Project folder complete (every gate record present). |
| **KPIs** | Days from day-90 post-mortem to G8 (target ≤ 10); documents updated per film. |

**Checklist**
- [ ] Each action mapped to a document, register or behaviour change.
- [ ] Minor changes merged with revision history lines.
- [ ] Major changes registered as AIPs.
- [ ] Source Registry and glossary updated.
- [ ] Football knowledge base updated and entry IDs listed (KNW-001 §7 definition of done).
- [ ] Project folder audited for completeness.

**Common mistakes**
- Keeping lessons in a post-mortem that nobody reads again.
- Changing a document without the revision history and change-group check.

**Failure conditions**
- R: actions not mapped; project folder incomplete.

**Definition of Done:** G8 is signed and the film's status is `closed`.

---

## Dependencies
| Document | Why |
|---|---|
| [PRD-001 Production Pipeline](PRD-001-production-pipeline.md) | Phases, stage list and gates this manual details |
| [PRD-002 Review & Approval Process](PRD-002-review-and-approval-process.md) | How each stage's output is reviewed, returned and signed |
| [ORG-003 RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md) | Gate approvers and vetoes |
| [ORG-004 Communication & Collaboration System](../organization/ORG-004-communication-and-collaboration.md) | Feedback standard, revisions, hand-offs, film meetings |

## Related Documents
- [PRD-007 Production Metrics & KPIs](PRD-007-production-metrics-and-kpis.md): definitions of every KPI named on the cards
- [PRD-008 AI & Automation in Production](PRD-008-ai-and-automation-in-production.md): what AI may do at each stage
- [DST-006 Post-Mortem Process](../distribution/DST-006-post-mortem-process.md)
- [ORG-002 Role Cards](../organization/ORG-002-role-cards.md)
- Department manuals (planned): RES-002, STY-001 to STY-004, PRD-003 to PRD-005, PST-001 to PST-004, DST-001 to DST-005

## Future Improvements
- As each department manual is written, move craft detail out of the stage card and link to the manual; keep the card as the checklist.
- Calibrate numeric standards marked as assumptions (words per minute, title length, publish time, loudness) after the first six films.
- Add estimated effort (person-days) per stage after cycle-time data exists.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 2.1 | CEO | Template and self-check links for existing outputs: TPL-014 (S04), TPL-015 (S08–S09), TPL-016 (S17), CHK-013 (S19, S27), CHK-014 (S21–S22), CHK-015 (S24–S25), CHK-016 (S28), CHK-017 (S32); checklists restate existing standards | Minor: COM-003 §7; DEC-017 |
| 2026-12-01 | 2.0 | CEO | S36: football knowledge-base update added to outputs and checklist (KNW-001) | Major: new step; DEC-016 |
| 2026-12-01 | 1.5 | CEO | Visual stage cards (S14, S16, S17, S23, S26, S28) link to the Visual Direction set; the S14 treatment uses TPL-012; no change to stage requirements | Minor: COM-003 §7 |
| 2026-12-01 | 1.4 | CEO | Rights stage cards (S15, S18, S27, S28) link to LGL-001 and TPL-011; no change to stage requirements (the S27 private-upload claim check is set in LGL-001 §13 and CHK-006) | Minor: COM-003 §7 |
| 2026-12-01 | 1.3 | CEO | S05 links to RES-001 now that it is approved | Minor: COM-003 §7 |
| 2026-11-30 | 1.2 | CEO | Story stage cards (S08–S11) link to the Storytelling Bible; S11 approval is now the full Story Quality Review (adds clarity, emotional impact and originality to the existing narrative and pacing thresholds) | DEC-010 |
| 2026-11-30 | 1.1 | CEO | Research stage cards (S05–S07, S13) now link to the Research Bible and its standards; no change to stage requirements (RES-005 keeps the same tiers and source rule) | DEC-009 |
| 2026-11-30 | 1.0 | CEO | Initial version: 36 stage cards with purpose, owner, inputs, outputs, dependencies, approvals, quality standards, KPIs, checklist, common mistakes, failure conditions and definition of done | Founder brief "Documentary Production System" (2026-11-30); DEC-008 |
