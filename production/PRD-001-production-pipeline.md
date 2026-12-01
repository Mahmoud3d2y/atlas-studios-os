---
id: PRD-001
title: Production Pipeline
department: Production Management
type: process
version: 1.1
status: approved
owner: Head of Production
approver: CEO
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [COM-001, COM-002, ORG-003, ORG-004, COM-009]
related: [PRD-002, PRD-006, PRD-007, PRD-008, DST-006, ORG-001, ORG-002, COM-010]
tags: [production, pipeline, lifecycle, gates, phases]
---

# PRD-001 — Production Pipeline

> **Purpose.** The single map of how an Atlas Studios documentary is made, from the first idea to the last lesson learned months after release: seven phases, thirty-six stages and nine quality gates (G0–G8), what each phase must deliver, who owns it, and which records it leaves behind.
> **Applies to.** Every long-form film, every person and freelancer who works on one, from Stage 1 (founding team) to Stage 3 (full studio).
> **Authority.** Approved by the CEO because it crosses every department (COM-003 §8). Who signs each gate is set in [ORG-003 §2](../organization/ORG-003-raci-and-approval-matrix.md#2-stage-gates-and-who-signs-them); if this document and ORG-003 disagree on an approver, ORG-003 applies.
> **Not covered here.** The detailed card for each stage → [PRD-006 Stage Manual](PRD-006-stage-manual.md). How reviews, returns and gate sign-offs run → [PRD-002 Review & Approval Process](PRD-002-review-and-approval-process.md). How quality is measured → [PRD-007 Production Metrics & KPIs](PRD-007-production-metrics-and-kpis.md). What AI may and may not do → [PRD-008 AI & Automation in Production](PRD-008-ai-and-automation-in-production.md). Learning after release → [DST-006 Post-Mortem Process](../distribution/DST-006-post-mortem-process.md).

## Contents
1. [Principles of the Pipeline](#1-principles-of-the-pipeline)
2. [The Lifecycle at a Glance](#2-the-lifecycle-at-a-glance)
3. [The Seven Phases](#3-the-seven-phases)
4. [Stage Index](#4-stage-index)
5. [Quality Gates](#5-quality-gates)
6. [Hard Rules: What May Never Overlap](#6-hard-rules-what-may-never-overlap)
7. [Parallel Tracks: What Runs Alongside](#7-parallel-tracks-what-runs-alongside)
8. [Standard Schedule and Capacity](#8-standard-schedule-and-capacity)
9. [Records Every Stage Leaves Behind](#9-records-every-stage-leaves-behind)
10. [Film Status and the Production Board](#10-film-status-and-the-production-board)
11. [Stopping, Pausing and Reshaping a Film](#11-stopping-pausing-and-reshaping-a-film)
12. [Reactive and Time-Sensitive Films](#12-reactive-and-time-sensitive-films)
13. [How the Pipeline Improves Itself](#13-how-the-pipeline-improves-itself)

---

## 1. Principles of the Pipeline

The pipeline is the Charter's production philosophy turned into a sequence. Each principle below explains a design choice in this document.

| # | Principle | What it means in the pipeline | Charter root |
|---|---|---|---|
| 1 | **Truth is locked before story is written.** | No script work before research is locked at G1. Writers shape verified material; they do not hunt for facts that fit a story. | Truth before speed; History before opinion |
| 2 | **Story is locked before pictures are planned.** | No storyboard before the script is locked at G2. Pictures serve the story, not the reverse. | Story before information |
| 3 | **Pictures are planned before anything is cut.** | No editing before the storyboard and voiceover are approved at G3. An editor never "finds the film" in a timeline with no plan. | Quality before quantity; Professionalism before convenience |
| 4 | **Nothing ships until every department signs.** | Release needs the department sign-off sheet complete and the three keys turned at G6. | Truth before speed |
| 5 | **Weak work never moves forward.** | A gate is passed or failed, never "passed with notes to fix later" for Blocker or Major notes (ORG-004 §5). | Quality before quantity |
| 6 | **Make, check and approve are separate people.** | The maker of a deliverable never approves its gate (ORG-002 §2.2, ORG-003 §10). | Professionalism before convenience |
| 7 | **Every stage leaves a record.** | Each stage has a required record (§9). If it is not in the film folder, it did not happen. | Professionalism before convenience |
| 8 | **The film is not finished when it is published.** | Phase G runs for 90 days after release and ends only when lessons are written back into the knowledge base (G8). | Trust over views |
| 9 | **Machines assist; people decide.** | AI and automation may speed up search, transcription, logging and checks. Judgements about truth, story, emotion and taste stay with named people (PRD-008). | Emotion before statistics |

## 2. The Lifecycle at a Glance

```text
PHASE A  DEVELOPMENT ............ S01 Topic Discovery → S02 Opportunity Analysis → S03 Audience Research → S04 Greenlight Brief
                                   ═══ G0 GREENLIGHT ═══
PHASE B  RESEARCH & TRUTH ....... S05 Historical Research → S06 Source Verification → S07 Fact Checking (research)
                                   ═══ G1 RESEARCH LOCKED ═══
PHASE C  STORY .................. S08 Story Discovery → S09 Narrative Design → S10 Script Writing → S11 Story Editing
                                   → S12 Arabic Language Edit → S13 Script Fact-Check
                                   ═══ G2 SCRIPT LOCKED ═══
PHASE D  PRE-PRODUCTION ......... S14 Visual Research → S15 Archive Sourcing & Rights Plan → S16 Storyboarding
                                   → S17 Motion Graphics Planning → S18 Music Direction → S19 Editing Plan → S20 Voiceover Recording
                                   ═══ G3 EDIT-READY (storyboard + voiceover approved) ═══
PHASE E  POST-PRODUCTION ........ S21 Assembly & Rough Cut
                                   ═══ G4 ROUGH CUT APPROVED ═══
                                   S22 Fine Cut → S23 Motion Graphics Production → S24 Sound Design → S25 Music & Mix
                                   → S26 Colour & Online → S27 Final Fact-Check & Rights Clearance
                                   ═══ G5 FINAL CUT & RIGHTS CLEARED ═══
PHASE F  PACKAGING & RELEASE .... S28 Thumbnail Development → S29 Title Development → S30 SEO & Metadata Preparation
                                   → S31 Final QC & Department Sign-off
                                   ═══ G6 QC, PACKAGING & RELEASE APPROVED (three keys) ═══
                                   S32 Publishing
                                   ═══ G7 PUBLISHED ═══
PHASE G  AUDIENCE & LEARNING .... S33 Community Engagement → S34 Performance Analysis → S35 Post-Mortem Review
                                   → S36 Knowledge Base Update
                                   ═══ G8 CLOSED (lessons in the knowledge base) ═══
```

The brief named 24 stages. The pipeline adds twelve that a premium documentary cannot skip: the Greenlight Brief (S04), Arabic Language Edit (S12), Script Fact-Check (S13), Archive Sourcing & Rights Plan (S15), Voiceover Recording (S20), the four post-production build stages (S21–S23, S26), Final Fact-Check & Rights Clearance (S27), Final QC & Department Sign-off (S31), and the split of editing into rough and fine cut. Rights appear as a stage of their own because rights risk is the company's largest single risk (COM-002 §10).

## 3. The Seven Phases

Each phase is defined by the same nine fields. Stage-level detail is in [PRD-006](PRD-006-stage-manual.md).

### 3.1 Phase A — Development (S01–S04 → G0)

| Field | Definition |
|---|---|
| **Purpose** | Choose the right films. Find topics with a true, untold or under-told story that our Gulf audience will care about, that we can tell to our quality bar, legally, within capacity. |
| **Owner** | Development Producer (R) · Editor-in-Chief (A for G0) |
| **Inputs** | Ideas backlog; audience data and comments (Audience Analyst); calendar of anniversaries and tournaments; slate gaps from the monthly slate lock (COM-002 §5); lessons from earlier post-mortems. |
| **Outputs** | Scored idea; opportunity analysis; audience brief; rights feasibility note; packaging concept; greenlight brief with logline, angle, risks, budget and schedule. |
| **Deliverables** | `00-planning/AS-NNNN-greenlight-brief.md` and the signed G0 checklist ([CHK-001](../templates/checklists/CHK-001-g0-greenlight.md)). |
| **Quality gate** | **G0 Greenlight.** A film without a one-sentence logline, a credible source base and a rights path does not pass. |
| **Approval process** | Development Producer submits → Head of Production (capacity), Rights Manager (feasibility), Packaging Lead (packaging concept) sign → Editor-in-Chief approves → CEO informed at slate lock. |
| **Risks** | Choosing topics for views over truth; topics that depend on match footage we cannot license; topics that touch national or religious sensitivities without a plan; over-filling the slate. |
| **Success criteria** | ≥ 80 % of greenlit films reach G7 without being stopped for a reason knowable at G0; development cycle ≤ 5 working days per idea; packaging concept at G0 still recognisable in the final title and thumbnail. |

### 3.2 Phase B — Research & Truth (S05–S07 → G1)

| Field | Definition |
|---|---|
| **Purpose** | Establish what is true, how we know it, and what remains disputed, before anyone writes a line of narration. |
| **Owner** | Lead Researcher (R) · Editor-in-Chief (A for G1) |
| **Inputs** | Greenlight brief; research questions; Source Registry (RES-003, when written); archive leads. |
| **Outputs** | Research dossier: timeline, people, places, numbers, quotes, each with sources and tier; claims register with verification status; disputed-points list; archive and interview leads. |
| **Deliverables** | `01-research/AS-NNNN-research-dossier.md` ([TPL-002](../templates/documents/TPL-002-research-dossier.md)); claims register; signed [CHK-002](../templates/checklists/CHK-002-g1-research-locked.md). |
| **Quality gate** | **G1 Research locked.** Research cannot proceed to story until every claim the story will rely on is verified or explicitly marked disputed (PRD-007 §3). |
| **Approval process** | Lead Researcher submits → Fact-Checker spot-checks sources → Editor-in-Chief approves → research hand-off meeting (ORG-004 §3.2). |
| **Risks** | Single-source claims; circular sourcing (outlets copying one another); fan-site myths; translation errors from English, Spanish or Portuguese sources; quotes without original context. |
| **Success criteria** | 100 % of story-critical claims meet the source rule; 0 facts changed after G2 because research was wrong; 0 corrections after publish traceable to research. |

### 3.3 Phase C — Story (S08–S13 → G2)

| Field | Definition |
|---|---|
| **Purpose** | Turn verified material into a story with a protagonist, a conflict, stakes, a turn and an ending that lands, written in clear, beautiful Modern Standard Arabic for the ear. |
| **Owner** | Head Writer (R) · Editor-in-Chief (A for G2) |
| **Inputs** | Locked research dossier; claims register; greenlight brief (angle, packaging promise); audience brief. |
| **Outputs** | Story discovery note (the central question and emotional spine); beat sheet and structure; script drafts; story-edit notes; language-edit notes; script fact-check log; pronunciation sheet. |
| **Deliverables** | `02-script/AS-NNNN-script-v0N.md` up to the locked script; fact-check log; signed [CHK-003](../templates/checklists/CHK-003-g2-script-locked.md). |
| **Quality gate** | **G2 Script locked.** Scripts cannot proceed to pictures until they pass narrative review (narrative strength ≥ 4.0 on the PRD-007 rubric), language edit and a full fact-check. |
| **Approval process** | Head Writer submits → table read → Fact-Checker (every claim), Creative Director (tone), Arabic Language Editor (language) sign → Editor-in-Chief approves (EP if EIC wrote it). |
| **Risks** | Information dumps instead of story; invented dialogue or motives; opinion presented as history; hook that the film does not pay off; written Arabic that does not sound natural when spoken. |
| **Success criteria** | Script locked within 2 revision rounds; narrative strength ≥ 4.0; predicted retention markers met at table read; no claim added after G2 without re-check. |

### 3.4 Phase D — Pre-Production (S14–S20 → G3)

| Field | Definition |
|---|---|
| **Purpose** | Design every second of the film before anyone cuts it: what the viewer sees, hears and feels at each line, where every picture comes from and on what legal basis, and how it will be built. |
| **Owner** | Visual Director (R for the storyboard) · Producer (R for the plan) · Creative Director (A for G3) |
| **Inputs** | Locked script; research dossier (archive leads); brand documents (BRD-001 to BRD-003, when written); budget; rights feasibility note. |
| **Outputs** | Visual research board; archive and asset list with a rights plan per item; storyboard (line-by-line visual plan); graphics list and motion plan; music direction and cue plan; editing plan; recorded and approved voiceover. |
| **Deliverables** | `03-storyboard/AS-NNNN-storyboard.md` ([TPL-005](../templates/documents/TPL-005-storyboard-and-visual-plan.md)); `06-motion-sound/` graphics list and music plan; `05-edit/` editing plan; `04-voiceover/` session notes; `08-rights/` clearance log opened; signed [CHK-004](../templates/checklists/CHK-004-g3-edit-ready.md). |
| **Quality gate** | **G3 Edit-ready.** Editing cannot begin until the storyboard and the voiceover are approved. 100 % of script lines have a planned visual; every planned asset has a source and a rights route. |
| **Approval process** | Producer submits → storyboard review meeting → Head Writer (VO fidelity), Editor-in-Chief (truth of visuals, labelled reconstructions), Rights Manager (rights plan), Lead Editor (editability), Head of Production (schedule and budget) sign → Creative Director approves. |
| **Risks** | Planning with assets we cannot license; "we'll find something in the edit" placeholders; reconstructions that look like real footage; voiceover recorded before final script changes; music chosen before the edit's emotion is designed. |
| **Success criteria** | 0 unplanned assets at rough cut; ≤ 10 % of planned assets replaced for rights reasons after G3; VO pickups ≤ 5 % of lines. |

### 3.5 Phase E — Post-Production (S21–S27 → G4, G5)

| Field | Definition |
|---|---|
| **Purpose** | Build the film to the plan and to the craft bar: cut, graphics, sound, music, mix and colour, then prove every fact and every asset is clean. |
| **Owner** | Lead Editor (R) · Executive Producer (A for G4 and G5) |
| **Inputs** | Approved storyboard, editing plan, VO, cleared or clearing assets, graphics list, music plan. |
| **Outputs** | Assembly; rough cut; fine cut; finished motion graphics; sound design; music edit; final mix and stems; colour-graded online master; final fact-check log; completed clearance log. |
| **Deliverables** | Versioned cuts `AS-NNNN-cut-v0N`; review notes per cut ([TPL-003](../templates/documents/TPL-003-review-notes.md)); revision log ([TPL-004](../templates/documents/TPL-004-revision-log.md)); `08-rights/` clearance log complete; signed [CHK-005](../templates/checklists/CHK-005-g4-rough-cut.md) and [CHK-006](../templates/checklists/CHK-006-g5-final-cut.md). |
| **Quality gate** | **G4 Rough cut approved** (story works at full length, structure locked). **G5 Final cut & rights cleared** (picture locked, sound final, every claim re-checked, Rights key turned). |
| **Approval process** | Producer submits each cut → consolidated review (ORG-004 §4.2) → sign-offs per ORG-003 §2 → Executive Producer approves. |
| **Risks** | Re-writing the story in the edit; late archive that fails clearance; music masking narration; graphics with unverified numbers; picture changes after lock; schedule compression eating the mix. |
| **Success criteria** | Rough cut approved in ≤ 2 rounds; 0 Blocker notes at G5 that could have been caught at G3 or G4; mix and loudness pass PST-003 / PST-004 first time; editing rhythm and visual density scores ≥ 4.0 (PRD-007). |

### 3.6 Phase F — Packaging & Release (S28–S32 → G6, G7)

| Field | Definition |
|---|---|
| **Purpose** | Earn the click honestly and release the film flawlessly: thumbnail, title, description, chapters, subtitles, metadata, final QC, every department's sign-off, the three keys, and publication. |
| **Owner** | Packaging Lead and Publishing Manager (R) · Executive Producer (A for G6) · Head of Growth (A for G7) |
| **Inputs** | Final master; packaging concept from G0; audience brief; locked script (for the description and chapters); clearance log; sponsor obligations, if any. |
| **Outputs** | Thumbnail options and test results; title options and final title; description, chapters, tags, subtitles (Arabic, plus English where planned); QC report; department sign-off sheet; release approval record; publish record. |
| **Deliverables** | `07-packaging/` package; `09-review-qc/` QC report and sign-off sheet; `10-release/` publish record; signed [CHK-007](../templates/checklists/CHK-007-g6-release-approval.md) and [CHK-008](../templates/checklists/CHK-008-g7-published.md). |
| **Quality gate** | **G6 QC, packaging & release approved.** Publishing cannot happen until every department has signed the sheet and the Editorial, Rights and QA keys are turned. **G7 Published** (live, correct, monitored). |
| **Approval process** | Packaging Lead and Publishing Manager submit → go/no-go meeting → three key holders turn keys → Executive Producer gives release approval → Publishing Manager publishes → Head of Growth signs G7. |
| **Risks** | Clickbait that the film does not honour; thumbnails using uncleared images; wrong names or dates in the description; subtitle errors; publishing at the wrong time for the Gulf audience; uploading the wrong master. |
| **Success criteria** | 0 Blocker or Major defects found after publish; packaging truth check passed first time; publish on the scheduled date and hour; CTR and early retention at or above the channel median (DST-005). |

### 3.7 Phase G — Audience & Learning (S33–S36 → G8)

| Field | Definition |
|---|---|
| **Purpose** | Serve the audience after release, measure what really happened, and turn every film into company knowledge so the next film is better. |
| **Owner** | Head of Growth (R and A for post-mortems) · Executive Producer (A for G8) · Knowledge & Asset Manager (R for the knowledge base update) |
| **Inputs** | Analytics (YouTube Studio and other platforms); comments and community posts; predictions recorded at G0 and G6; production records (revision logs, cycle times, review notes). |
| **Outputs** | Community log; performance reports at day 1, 7, 28 and 90; post-mortem reports at day 7, 28 and 90; lessons learned; improvement proposals; updated documents. |
| **Deliverables** | `11-post-mortem/` performance reports ([TPL-006](../templates/documents/TPL-006-performance-report.md)) and post-mortem reports ([TPL-007](../templates/documents/TPL-007-post-mortem-report.md)); entries in the Improvement Register (COM-011); signed [CHK-009](../templates/checklists/CHK-009-g8-closed.md). |
| **Quality gate** | **G8 Closed.** A film is closed only when the day-90 post-mortem is done, every action has an owner and date, and the knowledge base updates it triggered are merged or registered as proposals. |
| **Approval process** | Head of Growth submits → Knowledge & Asset Manager confirms the knowledge base update → Head of Production confirms production lessons → Executive Producer closes the film. |
| **Risks** | Explaining results with stories instead of data; blaming people instead of fixing systems; lessons written and never applied; ignoring corrections the audience points out. |
| **Success criteria** | 100 % of films closed within 100 days of publish; every post-mortem produces at least one specific, owned action; ≥ 70 % of actions closed within one quarter (COM-010). |

## 4. Stage Index

Full stage cards (purpose, owner, inputs, outputs, checklist, approval, quality standards, common mistakes, failure conditions, definition of done, dependencies and KPIs) are in [PRD-006](PRD-006-stage-manual.md). Role abbreviations follow [ORG-003 §1](../organization/ORG-003-raci-and-approval-matrix.md#1-how-to-read-this-matrix).

| Stage | Name | Phase | Accountable | Responsible | Main output | Leads to |
|---|---|---|---|---|---|---|
| S01 | Topic Discovery | A | DEV | DEV, Audience Analyst | Scored idea card | S02 |
| S02 | Opportunity Analysis | A | DEV | DEV, GRO | Opportunity analysis | S03 |
| S03 | Audience Research | A | GRO | Audience Analyst | Audience brief | S04 |
| S04 | Greenlight Brief | A | EIC | DEV | Greenlight brief | **G0** |
| S05 | Historical Research | B | RES | Researcher | Research dossier draft | S06 |
| S06 | Source Verification | B | RES | Researcher, FC | Tiered source list | S07 |
| S07 | Fact Checking (research) | B | EIC | FC | Claims register | **G1** |
| S08 | Story Discovery | C | HW | HW, RES | Story discovery note | S09 |
| S09 | Narrative Design | C | EIC | HW | Beat sheet and structure | S10 |
| S10 | Script Writing | C | HW | Scriptwriter | Script drafts | S11 |
| S11 | Story Editing | C | EIC | HW | Story-edit notes, revised script | S12 |
| S12 | Arabic Language Edit | C | HW | Arabic Language Editor | Language-edited script, pronunciation sheet | S13 |
| S13 | Script Fact-Check | C | EIC | FC | Script fact-check log | **G2** |
| S14 | Visual Research | D | Visual Director | Visual Director, Archive Producer | Visual research board | S15, S16 |
| S15 | Archive Sourcing & Rights Plan | D | HOP | Archive Producer, Clearance Coordinator | Asset list with rights route | S16 |
| S16 | Storyboarding | D | CD | Visual Director | Storyboard | S17–S19 |
| S17 | Motion Graphics Planning | D | CD | MO | Graphics list and motion plan | S19 |
| S18 | Music Direction | D | CD | Music Supervisor | Music direction and cue plan | S19 |
| S19 | Editing Plan | D | HOP | Lead Editor | Editing plan | **G3** |
| S20 | Voiceover Recording | D | CD | ND, Voice Artist | Approved narration | **G3** |
| S21 | Assembly & Rough Cut | E | EP | ED | Rough cut | **G4** |
| S22 | Fine Cut | E | HOP | ED | Fine cut, picture lock | S23–S26 |
| S23 | Motion Graphics Production | E | CD | MO, Motion Designer | Finished graphics | S26 |
| S24 | Sound Design | E | HOP | SND, Sound Designer | Sound design | S25 |
| S25 | Music & Mix | E | HOP | SND, Music Supervisor | Final mix and stems | S27 |
| S26 | Colour & Online | E | HOP | Colourist, ED | Online master | S27 |
| S27 | Final Fact-Check & Rights Clearance | E | EP | FC, RM | Final fact-check log, completed clearance log | **G5** |
| S28 | Thumbnail Development | F | GRO | PKG, Thumbnail Designer | Final thumbnail | S30 |
| S29 | Title Development | F | GRO | PKG | Final title | S30 |
| S30 | SEO & Metadata Preparation | F | GRO | PUB, Localization Specialist | Metadata pack, subtitles | S31 |
| S31 | Final QC & Department Sign-off | F | EP | QA, QC Reviewer | QC report, sign-off sheet | **G6** |
| S32 | Publishing | F | GRO | PUB | Publish record | **G7** |
| S33 | Community Engagement | G | GRO | Community Manager | Community log | S34 |
| S34 | Performance Analysis | G | GRO | Audience Analyst | Performance reports | S35 |
| S35 | Post-Mortem Review | G | GRO | GRO, Producer | Post-mortem reports | S36 |
| S36 | Knowledge Base Update | G | EP | KAM, document owners | Updated documents, improvement proposals | **G8** |

## 5. Quality Gates

A gate is a decision, not a meeting. It passes only when the gate checklist is complete, every required sign-off is recorded, and no Blocker or Major note is open. How a gate is submitted, reviewed, returned and signed is in [PRD-002](PRD-002-review-and-approval-process.md). Who signs is in [ORG-003 §2](../organization/ORG-003-raci-and-approval-matrix.md#2-stage-gates-and-who-signs-them).

| Gate | Name | The film cannot move on until… | Checklist |
|---|---|---|---|
| **G0** | Greenlight | the story, source base, rights path, packaging concept, capacity and budget are credible and written down | [CHK-001](../templates/checklists/CHK-001-g0-greenlight.md) |
| **G1** | Research locked | every claim the story will rely on is verified to the source rule or marked disputed, and the Fact-Checker's spot check passes | [CHK-002](../templates/checklists/CHK-002-g1-research-locked.md) |
| **G2** | Script locked | the script passes narrative review, language edit and a full fact-check | [CHK-003](../templates/checklists/CHK-003-g2-script-locked.md) |
| **G3** | Edit-ready | the storyboard is approved (every line has a planned visual with a source and a rights route) and the voiceover is approved | [CHK-004](../templates/checklists/CHK-004-g3-edit-ready.md) |
| **G4** | Rough cut approved | the story works at full length and the structure is locked | [CHK-005](../templates/checklists/CHK-005-g4-rough-cut.md) |
| **G5** | Final cut & rights cleared | picture and sound are final, every claim is re-checked on screen, and the Rights key is turned | [CHK-006](../templates/checklists/CHK-006-g5-final-cut.md) |
| **G6** | QC, packaging & release approved | QC passes, packaging is true, every department has signed the sheet and the three keys are turned | [CHK-007](../templates/checklists/CHK-007-g6-release-approval.md) |
| **G7** | Published | the film is live and verified correct on the platform, and monitoring has started | [CHK-008](../templates/checklists/CHK-008-g7-published.md) |
| **G8** | Closed | the day-90 post-mortem is done and its knowledge base updates are merged or registered | [CHK-009](../templates/checklists/CHK-009-g8-closed.md) |

## 6. Hard Rules: What May Never Overlap

These rules have no exceptions below the CEO, and the CEO may not waive rules 1, 5 or 6 (Tier 0, COM-009 §1).

1. **No script before G1.** Writers may read the dossier draft and sketch a story discovery note during research, but no draft script is written until research is locked.
2. **No storyboard before G2.** Visual research (S14) and archive scouting may start at G1; the storyboard itself is drawn only against a locked script.
3. **No voiceover recording before G2.** Pickups after G2 are allowed only for lines changed through the change-after-lock process (PRD-002 §7).
4. **No editing before G3.** No assembly, rough cut or "test sequence" from production material until the storyboard and VO are approved. Editors may prepare projects, ingest and log material, and build templates (S19).
5. **No locked picture with an unverified claim.** Any claim on screen (narration, text, graphic, caption) is re-checked at S27.
6. **No publication without the three keys and the department sign-off sheet.** The Publishing Manager may not schedule, upload as public, premiere or share a link to an unreleased film.
7. **No gate skipped, merged or signed retroactively.** A gate signed after the next stage started is recorded as a process breach in the post-mortem.

## 7. Parallel Tracks: What Runs Alongside

Some work runs alongside the main sequence. Parallel tracks never pass a gate for the main sequence; they feed it.

| Track | Starts | Must be complete by | Owner | Why it runs in parallel |
|---|---|---|---|---|
| **Rights & clearance** | G0 (feasibility) → S15 (plan) | G5 (Rights key) | Rights Manager | Licences take weeks; starting late forces bad substitutions |
| **Packaging** | G0 (concept) | G6 | Packaging Lead | Title and thumbnail shape the promise the film must keep; developing them only at the end produces clickbait or weak packaging |
| **Archive sourcing** | G1 (scouting) | G4 (all material in hand) | Archive Producer | Archive availability changes the storyboard |
| **Localization** | G5 (locked script and picture) | G6 | Localization & Subtitles Specialist | Subtitles need locked picture |
| **Shorts & social** | G4 (candidate moments marked) | G7 + 14 days | Shorts Editor | Shorts are cut from the locked film; never released before the film |
| **Sponsor obligations** | G0 (if sponsored) | G6 | Head of Partnerships | Disclosure and deliverables must be checked by Rights and Editorial (COM-008) |

## 8. Standard Schedule and Capacity

**Assumption.** The schedule below is the planning standard for a 20–30 minute film at Stage 1–2 staffing. It will be recalibrated after the first six films using cycle-time data (PRD-007 §8).

| Phase | Stages | Working days | Cumulative (weeks) |
|---|---|---|---|
| A Development | S01–S04 | 5 | 1 |
| B Research & Truth | S05–S07 | 10 | 3 |
| C Story | S08–S13 | 10 | 5 |
| D Pre-Production | S14–S20 | 8 | 6.6 |
| E Post-Production | S21–S27 | 15 | 9.6 |
| F Packaging & Release | S28–S32 | 4 (packaging runs in parallel from G0) | 10.4 |
| G Audience & Learning | S33–S36 | 90 calendar days after publish | — |

**Capacity rules** (COM-002 §3: 2 films per month):

- Films are staggered so that each department works on one film per phase at a time. With a 10-week cycle and two releases a month, about five films are in production at once.
- **Work-in-progress limits:** at most 2 films in Phase B, 2 in Phase C, 1 in Phase D, 2 in Phase E and 1 in Phase F at any time. The Head of Production refuses a new G0 that would break a limit.
- A film that misses its gate date by more than 5 working days is reviewed at the weekly pipeline review; the remedy is to move the release date, never to cut a stage.
- Release dates are announced publicly only after G5.

## 9. Records Every Stage Leaves Behind

Every stage produces its record as part of the work, not after it. These records are the raw material for post-mortems and for the knowledge base. Where a template exists, the record is created from it. In the target state the production board creates the record file and gate checklist automatically when a stage opens (PRD-008 §6).

| Record | Created at | Location (project folder) | Template |
|---|---|---|---|
| Idea card, opportunity analysis, audience brief, greenlight brief | S01–S04 | `00-planning/` | Greenlight brief (STY-001, when written) |
| Kick-off note, schedule, budget | After G0 | `00-planning/` | ORG-004 §3.2 |
| Research report (dossier), source list, claims register | S05–S07 | `01-research/` | [TPL-002](../templates/documents/TPL-002-research-dossier.md) |
| Story discovery note, beat sheet, script versions, fact-check log, pronunciation sheet | S08–S13 | `02-script/` | STY-002, STY-003 (when written) |
| Storyboard and visual plan, visual research board | S14, S16 | `03-storyboard/` | [TPL-005](../templates/documents/TPL-005-storyboard-and-visual-plan.md) |
| VO brief and session notes | S20 | `04-voiceover/` | PRD-004 (when written) |
| Editing plan, review notes per cut | S19, S21–S22 | `05-edit/` | [TPL-003](../templates/documents/TPL-003-review-notes.md) |
| Graphics list, music cue sheet, mix notes | S17–S18, S23–S25 | `06-motion-sound/` | PST-002, PST-003 (when written) |
| Packaging tests and final package, metadata pack | S28–S30 | `07-packaging/` | DST-001 (when written) |
| Clearance log | S15 → S27 | `08-rights/` | [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md), [TPL-011](../templates/documents/TPL-011-clearance-log.md) |
| **Review notes** for every review | Every review | Folder of the reviewed deliverable | [TPL-003](../templates/documents/TPL-003-review-notes.md) |
| **Revision log** (one per film, all stages) | First return | `09-review-qc/` | [TPL-004](../templates/documents/TPL-004-revision-log.md) |
| Signed gate checklists, QC report, department sign-off sheet | Each gate | `09-review-qc/` | CHK-001 to CHK-009 |
| Publish record, community log | S32–S33 | `10-release/` | DST-002 (when written) |
| **Performance reports** (day 1, 7, 28, 90) | S34 | `11-post-mortem/` | [TPL-006](../templates/documents/TPL-006-performance-report.md) |
| **Post-mortem reports and lessons learned** (day 7, 28, 90) | S35 | `11-post-mortem/` | [TPL-007](../templates/documents/TPL-007-post-mortem-report.md) |
| AI use log | Any stage that used AI | Project README | PRD-008 §7 |
| Gate log | Each gate | Project README | Project template |

## 10. Film Status and the Production Board

The project README `status` field and the production board column always match the film's current phase.

| Status | Phase | Entered when |
|---|---|---|
| `idea` | A | Idea card created (S01) |
| `greenlit` | A → B | G0 signed |
| `research` | B | Research starts (S05) |
| `script` | C | G1 signed |
| `pre-production` | D | G2 signed |
| `post` | E | G3 signed |
| `review` | F | G5 signed |
| `published` | G | G7 signed |
| `closed` | — | G8 signed |
| `on-hold` | any | Paused under §11 |
| `stopped` | any | Stopped under §11 |
| `archived` | — | Stopped films after 12 months, or by EP decision |

## 11. Stopping, Pausing and Reshaping a Film

Stopping a weak film early is a success of the system, not a failure of the team. The cost of a stopped film is a lesson; the cost of a published weak film is trust.

| Decision | When | Who decides | Record |
|---|---|---|---|
| **Stop** | Story does not survive research (core claim false or unprovable); rights path closed; sensitivity risk not manageable; two gate failures on the same Blocker | Gate's accountable role, EP informed; CEO if after G3 | Stop note in `00-planning/`, Decision Log if after G3 |
| **Pause** | Waiting on a source, licence or interview that will change the film | Head of Production | Board status `on-hold` with review date |
| **Reshape** | Research reveals a better or different true story | Editor-in-Chief; returns the film to G0 with a revised brief | Revised greenlight brief, G0 re-signed |
| **Right to stop** | Anyone, any time before publish (COM-002 §6.4) | Resolved by the current gate's accountable role | Note in the revision log |

Any stage may also return work to an earlier stage under [PRD-002 §5](PRD-002-review-and-approval-process.md#5-returning-work).

## 12. Reactive and Time-Sensitive Films

Anniversaries, retirements, deaths and tournament moments create pressure to publish fast. The Charter answers this: truth before speed.

- There is **no fast track that skips a gate.** A reactive film may compress stage durations, run reviews in a same-day window, and use a smaller format (shorter runtime, fewer graphics), but it passes every gate in order.
- The minimum reactive cycle is **10 working days** from G0 to G7 (assumption, to be tested).
- Obituary and anniversary films are prepared in advance: the Development Producer keeps a list of likely moments, and research for them may be locked (G1) months ahead.
- If a reactive film cannot meet the gates in time, it is not made. A late, true, excellent film outlives a fast, flawed one.

## 13. How the Pipeline Improves Itself

- Every film ends with G8; post-mortem actions that affect this pipeline become Atlas Improvement Proposals (AIPs) under [COM-010](../company/COM-010-governance-and-continuous-improvement.md).
- The Head of Production reviews pipeline metrics (PRD-007 §8) monthly and proposes changes quarterly.
- Changes to stages or gates are major changes in the **Workflow** change group (COM-003 §14): ORG-003, PRD-001, PRD-002, PRD-006 and the gate checklists are checked together and the change is logged in the Decision Log.
- Films in production follow the pipeline version in force at their greenlight; a major change applies from their next gate (COM-003 §7).

---

## Dependencies
| Document | Why |
|---|---|
| [COM-001 Charter](../company/COM-001-charter.md) | Production philosophy and never-do list the pipeline enforces |
| [COM-002 Operating System](../company/COM-002-operating-system.md) | Capacity policy (2 films per month), cadence, right to stop |
| [ORG-003 RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md) | Who signs each gate; three keys |
| [ORG-004 Communication & Collaboration System](../organization/ORG-004-communication-and-collaboration.md) | Film meetings, review protocol, feedback standard, hand-offs |
| [COM-009 Decision Framework](../company/COM-009-decision-framework.md) | Order of precedence when stages conflict |

## Related Documents
- [PRD-002 Review & Approval Process](PRD-002-review-and-approval-process.md)
- [PRD-006 Stage Manual](PRD-006-stage-manual.md)
- [PRD-007 Production Metrics & KPIs](PRD-007-production-metrics-and-kpis.md)
- [PRD-008 AI & Automation in Production](PRD-008-ai-and-automation-in-production.md)
- [DST-006 Post-Mortem Process](../distribution/DST-006-post-mortem-process.md)
- [COM-010 Governance & Continuous Improvement](../company/COM-010-governance-and-continuous-improvement.md)
- [ORG-001 Departments & Organization](../organization/ORG-001-departments-and-organization.md) and [ORG-002 Role Cards](../organization/ORG-002-role-cards.md)

## Future Improvements
- Recalibrate stage durations and WIP limits after the first six films (cycle-time data from PRD-007).
- Add a short-format pipeline variant (Shorts-first series) once DST-003 is written.
- Configure the production board so that opening a stage creates its record file and checklist automatically.
- Add a co-production and commissioned-film variant (partner approvals, delivery specs) when the first such deal is signed.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.1 | CEO | Stage records table links to LGL-001 and TPL-011 | Minor: COM-003 §7 |
| 2026-11-30 | 1.0 | CEO | Initial version: 7 phases, 36 stages, gates G0–G8 (G3 redefined as Edit-ready, G8 Closed added), hard rules, parallel tracks, standard schedule and WIP limits, stage records, film status, stop/pause/reshape, reactive films. Change group Workflow checked: ORG-003 v2.0, ORG-004 v2.0, PRD-002, PRD-006, CHK-001 to CHK-009 issued together | Founder brief "Documentary Production System" (2026-11-30); DEC-008 |
