---
id: COM-005
title: Decision Log
department: Company
type: register
version: 1.0
status: approved
owner: CEO
approver: CEO
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [COM-002, COM-003]
related: [COM-009, COM-010, ORG-003]
tags: [decisions, register]
---

# COM-005 — Decision Log

> **Purpose.** The permanent record of every L3 (company) and L4 (foundational) decision, every major document change, and every override of a veto. If a decision is not here, anyone may reopen it (COM-002 §6.1).
> **Applies to.** The CEO and every decider of an L3/L4 decision. Entries are added within 24 hours of the decision.

## Contents
1. [How to Record a Decision](#1-how-to-record-a-decision)
2. [Log](#2-log)

---

## 1. How to Record a Decision

- Add a row at the **top** of the log with the next `DEC-NNN` number. Never edit or delete a past row; a reversed decision gets a new row that references the old one.
- **Level:** L3 or L4 (COM-002 §6.2), or **DOC** (major document change) or **OVR** (override of a veto, ORG-003 §9).
- **Record:** link to the decision record, document or pull request where the reasoning lives.

## 2. Log

| ID | Date | Level | Decision | Decided by | Reason | Record |
|---|---|---|---|---|---|---|
| DEC-020 | 2026-12-01 | L4 / DOC | Adopt the Founder's "Atlas GPT" master prompt as PRM-043 for running Atlas in a single AI workspace, loaded after the PRM-001 constitution (which wins on conflict); reconciled with approved standards: department flow extended with Arabic Language, Rights, Sound, Release and Learning and mapped to gates G1–G8; knowledge-base updates proposed for Lead Researcher approval; six-way learning check; decision order truth, rights and dignity, trust, story, consistency, growth, efficiency; narration ban stated | CEO | Founder request (2026-12-01) | [PRM-043](../ai/prompts/workspace/PRM-043-atlas-executive-team-master-prompt.md) |
| DEC-019 | 2026-12-01 | L3 / DOC | Close the continuous-learning loop: COM-011 Improvement Register (lessons, actions, AIPs, repeated findings) and a six-way learning check after every film (knowledge base, prompts, templates, best practices, AI agents, standards and assets) as a G8 pass line; DST-006 2.0 routes lessons to agents, prompts, knowledge entries, templates and assets. Adopt the three-repository architecture (`atlas-studios-os`, `atlas-football-knowledge`, `atlas-productions`) as a roadmap only (COM-012): stay in one repository until about 20–30 films or an earlier trigger (first freelancer needing film access, external use of the knowledge base); film folders keep their `AS-NNNN` IDs | CEO | Founder brief "Execution System & Long-Term Architecture", piece 6 | [COM-011](COM-011-improvement-register.md), [COM-012](COM-012-long-term-repository-architecture.md), [DST-006 v2.0](../distribution/DST-006-post-mortem-process.md), [CHK-009 v3.0](../templates/checklists/CHK-009-g8-closed.md) |
| DEC-018 | 2026-12-01 | L4 / DOC | Adopt the Asset Library Standard: two storage tiers (repository `assets/` for small final files and the register; shared-drive `ATLAS-LIBRARY/` mirror for heavy and source files); 12 asset categories incl. maps, motion templates, archive graphics, LUTs, colour presets, DaVinci Resolve and After Effects; IDs `LIB-<CAT>-NNN`; file names with version last; released files never overwritten, films pin library versions; Creative Director approves releases; build from the library, never from scratch; SFX and music kept as references only | CEO | Founder brief "Execution System & Long-Term Architecture", piece 5 | [BRD-007](../brand/BRD-007-asset-library-standard.md), [asset register](../assets/README.md) |
| DEC-017 | 2026-12-01 | L4 / DOC | Complete the production template set: new TPL-014 Greenlight & Research Brief, TPL-015 Documentary Outline, TPL-016 Motion Graphics Plan, and self-check checklists CHK-013 Asset, CHK-014 Editing, CHK-015 Sound Design & Mix, CHK-016 Thumbnail, CHK-017 Publishing; existing templates kept for evidence matrix (TPL-002), script (TPL-009), storyboard (TPL-005), performance review (TPL-006) and post-mortem (TPL-007); stage-by-stage map in the templates index | CEO | Founder brief "Execution System & Long-Term Architecture", piece 4 | [Templates index](../templates/README.md), [PRD-006 v2.1](../production/PRD-006-stage-manual.md) |
| DEC-016 | 2026-12-01 | L3 / DOC | Adopt the Football Knowledge Base: new top-level folder `knowledge/` (owner Editor-in-Chief, Repository v1.3); 15 entity types with schemas and core fields; atomic facts with confidence, Source Registry IDs and the film claim that verified them; only A/B facts stated as facts, C as disputes, D/X only as myths or open questions; carry-over rule (a KB fact used in a film becomes a claim again; story-critical claims always fully re-verified); enrichment after G1, G2, G5 and S36 as a G8 pass line; Knowledge Curator Agent drafts, Lead Researcher approves; built to move into its own repository later | CEO | Founder brief "Execution System & Long-Term Architecture", piece 3 | [KNW-001](../knowledge/KNW-001-football-knowledge-base-standard.md), [TPL-013](../templates/documents/TPL-013-knowledge-base-entry.md), [RES-002 v2.0](../research/RES-002-research-and-verification-bible.md), [CHK-009 v2.0](../templates/checklists/CHK-009-g8-closed.md) |
| DEC-015 | 2026-12-01 | L3 / DOC | Adopt the Prompt Library: prompts are controlled like code under AIS-002 (new document type `prompt`, IDs PRM-NNN, one owner each, MAJOR.MINOR versions, any change inside a prompt tested on its golden set from the third film, scope or contract changes approved by the CEO, a run always names its prompt versions); library of one L1 constitution, 25 L2 role prompts and 16 L3 task prompts across 12 department folders; L3 prompts written when a task repeats; Repository v1.2 | CEO | Founder brief "Execution System & Long-Term Architecture", piece 2 | [AIS-002](../ai/AIS-002-prompt-library-standard.md), [prompt library](../ai/prompts/README.md), [CHANGELOG](../CHANGELOG.md) |
| DEC-014 | 2026-12-01 | L3 / DOC | Adopt the AI Workforce Operating Model (execution layer): AI-first, human-accountable; 25 agents with one human owner each, working at PRD-008 levels A/B only and never at level C; five-layer prompt architecture (constitution, role, task, context pack, output contract) with versioned prompts; Executive Producer Agent as orchestrator; handoffs through files with a standard output header; escalation E1–E5; agent KPIs and golden-set testing; scaling path manual (films 1–10), assisted (10–30), orchestrated (30+). PRD-008 2.0 adds level B story assist (questions, structural options, diagnostics) at S08, S09 and S11; red line 4 kept: no AI-written narration (Founder decision 2026-12-01). New top-level folder `ai/` (Repository v1.1). Three-repository split recorded as roadmap only | CEO | Founder brief "Execution System & Long-Term Architecture" | [AIS-001](../ai/AIS-001-ai-workforce-operating-model.md), [agent cards](../ai/agents/README.md), [PRD-008 v2.0](../production/PRD-008-ai-and-automation-in-production.md), [CHANGELOG](../CHANGELOG.md) |
| DEC-013 | 2026-12-01 | L3 / DOC | Adopt the Visual Direction Bible: the Atlas look ("night, sand and one point of gold") and seven signatures; ten visual principles; standards with why, use, avoid, mistakes, quality and checklist for 30 visual topics; three type voices (Noto Kufi Arabic, IBM Plex Sans Arabic, Noto Naskh Arabic; OFL); six-colour palette with one gold focus per frame; right-to-left motion, timelines and charts; Western digits; reconstructions only as labelled line drawings, never photo-real; archive in original ratio, restored never invented (no face restoration or generative fill); 25 fps UHD master; per-film visual treatment and Creative Director review at G4 and G5 | CEO | Founder brief "Visual Direction Bible" | [BRD-002](../brand/BRD-002-visual-direction-bible.md), [BRD-004](../brand/BRD-004-typography-colour-and-readability.md), [BRD-005](../brand/BRD-005-graphics-system.md), [BRD-006](../brand/BRD-006-archive-and-image-treatment.md), [CHK-012](../templates/checklists/CHK-012-visual-direction-review.md) |
| DEC-012 | 2026-12-01 | L3 / DOC | Adopt the Copyright & Fair Use Manual (Level 3 policy): license first; six accepted legal bases; permitted use only with a signed four-question assessment that holds under US law and the law of the company's GCC country, within Atlas limits (match footage ≤ 10 s per clip and ≤ 60 s per film, always commented; never music, stock or packaging); risk ratings R1–R3 with CEO written acceptance for R3; licence minimums (YouTube monetisation, worldwide incl. all GCC); private-upload Content ID check at S27; claims within 72 h; counsel review before the first film | CEO | Planned Level 3 policy; approved as next document by the Founder ("yes go") | [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md), [TPL-011](../templates/documents/TPL-011-clearance-log.md), [CHK-006 v2.0](../templates/checklists/CHK-006-g5-final-cut.md) |
| DEC-011 | 2026-12-01 | L3 / DOC | Adopt Editorial Standards & Ethics (Level 3 policy): ten editorial commitments; right of reply before serious criticism; neutrality on politics and religion with the neighbour test; status words and legal review for allegations; privacy, minors and distressing-content limits; no payment for testimony and no deception without a CEO decision; labelled reconstructions; packaging promise test; no sponsor editorial input and no subject-funded films in the main series; interim corrections classes and times; editorial referrals; Editorial key review at G6 | CEO | Planned Level 3 policy; next document after the Storytelling Bible, approved by the Founder ("ok go") | [RES-001](../research/RES-001-editorial-standards-and-ethics.md), [TPL-010](../templates/documents/TPL-010-editorial-referral-record.md), [CHK-011](../templates/checklists/CHK-011-editorial-key-review.md) |
| DEC-010 | 2026-11-30 | L3 / DOC | Adopt the Storytelling & Documentary Scriptwriting Bible: the one question (why watch to the last second), 16 creative principles, story spine, 10-part standard structure, hook frameworks, curiosity loop ledger, 10-emotion architecture, scene design, character rules, narrative device library with forbidden devices, MSA narration standard, quote and dialogue rules; every script must pass the Story Quality Review (historical integrity pass/fail) before G2 | CEO (as Editor-in-Chief in Stage 1) | Founder brief "Storytelling & Documentary Scriptwriting Bible" | [STY-002](../storytelling/STY-002-storytelling-bible.md), [STY-003](../storytelling/STY-003-scriptwriting-manual.md), [STY-005](../storytelling/STY-005-characters-and-narrative-devices.md), [CHK-010](../templates/checklists/CHK-010-story-quality-review.md) |
| DEC-009 | 2026-11-30 | L3 / DOC | Adopt the Research & Historical Verification Bible: 16 research principles, 12-step research workflow, 21-item research package, Atlas Citation Style, source hierarchy for 25 source types, minimum evidence for 16 claim types, confidence levels A–X, myth investigation and fair presentation of disputes, Source Registry and Myth File | CEO (as Editor-in-Chief in Stage 1) | Founder brief "Research & Historical Verification Bible" | [RES-002](../research/RES-002-research-and-verification-bible.md), [RES-005](../research/RES-005-source-hierarchy-and-evidence-standard.md), [RES-006](../research/RES-006-fact-verification-and-confidence-framework.md), [RES-007](../research/RES-007-myths-and-disputed-events.md), [RES-003](../research/RES-003-source-registry.md) |
| DEC-008 | 2026-11-30 | L3 / DOC | Adopt the Documentary Production System: 7 phases, 36 stages, gates G0–G8; G3 redefined as Edit-ready (no editing before storyboard and VO approval); new G8 Closed after the day-90 post-mortem; department release sign-off before publishing; review loop with return notices and round limits; production KPIs and rubrics; AI red lines and human control by stage | CEO | Founder brief "Documentary Production System" | [PRD-001](../production/PRD-001-production-pipeline.md), [PRD-002](../production/PRD-002-review-and-approval-process.md), [PRD-006](../production/PRD-006-stage-manual.md), [PRD-007](../production/PRD-007-production-metrics-and-kpis.md), [PRD-008](../production/PRD-008-ai-and-automation-in-production.md), [DST-006](../distribution/DST-006-post-mortem-process.md), [ORG-003 v2.0](../organization/ORG-003-raci-and-approval-matrix.md) |
| DEC-007 | 2026-11-30 | L3 | Adopt the organizational blueprint: 18 departments in 8 divisions, 46 roles, three-key release approval, communication system, decision framework, governance and improvement process | CEO | Founder brief "Company Architecture" | [ORG-001](../organization/ORG-001-departments-and-organization.md), [ORG-002](../organization/ORG-002-role-cards.md), [ORG-003](../organization/ORG-003-raci-and-approval-matrix.md), [ORG-004](../organization/ORG-004-communication-and-collaboration.md), [COM-009](COM-009-decision-framework.md), [COM-010](COM-010-governance-and-continuous-improvement.md) |
| DEC-006 | 2026-11-30 | L4 / DOC | Charter v2.0: add sixth priority "Professionalism over convenience" | Founder | Stated in Founder brief as company philosophy | [COM-001](COM-001-charter.md) |
| DEC-005 | 2026-11-30 | L4 | Freeze repository architecture as Atlas Studios Repository v1.0; approve COM-003 Documentation Standard 1.0 | Founder | Repository audit approved; stable base for hundreds of documents | [CHANGELOG](../CHANGELOG.md), [COM-003](COM-003-documentation-standard.md) |
| DEC-004 | 2026-11-30 | L4 | Approve all repository audit recommendations (department-code IDs, relative links, folder renames, operations/ and assets/, project template, governance split) | Founder | Fix naming and structure while only four documents exist | Repository audit v1 (2026-11-30) |
| DEC-003 | 2026-11-30 | L3 | Starting output 2 long-form films per month; scale only after 3 consecutive months passing every gate | CEO | Quality before quantity at a premium craft bar | [COM-002 §3](COM-002-operating-system.md#3-capacity--output-policy) |
| DEC-002 | 2026-11-30 | L4 | Approve the Charter (mission, GCC primary markets, MSA, production philosophy, never-do list incl. no gambling sponsors) | Founder | Foundation for every other document | [COM-001](COM-001-charter.md) |
| DEC-001 | 2026-11-30 | L4 | Build Atlas Studios as a documented company, one document at a time, in the private repository `atlas-studios-os` | Founder | Founder brief "CEO Initialization" | [README](../README.md) |

---

## Dependencies
| Document | Why |
|---|---|
| [COM-002 Operating System](COM-002-operating-system.md) | Defines decision levels and when a record is required |
| [COM-003 Documentation Standard](COM-003-documentation-standard.md) | Requires major changes to be logged |

## Related Documents
- [COM-009 Decision Framework](COM-009-decision-framework.md)
- [COM-010 Governance & Continuous Improvement](COM-010-governance-and-continuous-improvement.md)
- [ORG-003 RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md)

## Future Improvements
- Add a decision record template (TPL series) and link each entry to its record.
- Split by year once the log exceeds 200 entries.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 1.0 | CEO | Created with DEC-001 to DEC-007 backfilled from decisions made on 2026-11-30 | First major change after the freeze requires a log (COM-003 §7) |
