---
id: COM-004
title: Document Register
department: Company
type: register
version: 1.15
status: approved
owner: CEO
approver: CEO
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [COM-003]
related: [COM-001, COM-002]
tags: [register, documentation]
---

# COM-004 — Document Register

> **Purpose.** The single list of every document ID in Atlas Studios: issued, planned, approved or archived, with owner, status and version. IDs are issued here and nowhere else.
> **Applies to.** Every document owner. Update this register in the same commit as any document you add, version or archive.

## Contents
1. [How to Use This Register](#1-how-to-use-this-register)
2. [Company (COM)](#2-company-com)
3. [Organization (ORG)](#3-organization-org)
4. [Operations (OPS)](#4-operations-ops)
5. [Research (RES)](#5-research-res)
6. [Storytelling (STY)](#6-storytelling-sty)
7. [Production (PRD)](#7-production-prd)
8. [Post-Production (PST)](#8-post-production-pst)
9. [Brand (BRD)](#9-brand-brd)
10. [Distribution (DST)](#10-distribution-dst)
11. [Legal (LGL)](#11-legal-lgl)
    - [11a. AI Workforce (AIS, AGT, PRM)](#11a-ai-workforce-ais-agt-prm)
    - [11b. Knowledge (KNW)](#11b-knowledge-knw)
12. [Templates (TPL) & Checklists (CHK)](#12-templates-tpl--checklists-chk)
13. [Archived Documents](#13-archived-documents)
14. [ID Migration Map (pre-v1.0)](#14-id-migration-map-pre-v10)

---

## 1. How to Use This Register

- **New document:** take the next free number in the department's table, add a row with status `planned` or `draft`, then create the file (see [Documentation Standard §4](COM-003-documentation-standard.md#4-document-ids--file-naming)).
- **Status values:** `planned` (ID reserved, no file yet) · `draft` · `review` · `approved` · `archived`.
- **Phase** refers to the build roadmap: 1 Foundation · 2 Craft · 3 Audience · 4 Business.
- Rows are never deleted. Archived documents move to §13.

## 2. Company (COM)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| COM-001 | [Charter](COM-001-charter.md) | CEO | 1 | 1 | approved | 2.0 | 2027-03-01 |
| COM-002 | [Operating System](COM-002-operating-system.md) | CEO | 2 | 1 | approved | 1.2 | 2027-03-01 |
| COM-003 | [Documentation Standard](COM-003-documentation-standard.md) | CEO | 2 | 1 | approved | 1.6 | 2027-03-01 |
| COM-004 | [Document Register](COM-004-document-register.md) | CEO (maintained by Knowledge & Asset Manager) | 5 | 1 | approved | 1.13 | 2027-03-01 |
| COM-005 | [Decision Log](COM-005-decision-log.md) | CEO | 5 | 1 | approved | 1.0 | 2027-03-01 |
| COM-006 | Ten-Year Strategy | CEO | 2 | 4 | planned | — | — |
| COM-007 | Glossary (Arabic / English) | Arabic Language Editor | 5 | 4 | planned | — | — |
| COM-008 | Sponsorship & Brand-Safety Policy | CEO (maintained by Head of Partnerships) | 3 | 4 | planned | — | — |
| COM-009 | [Decision Framework](COM-009-decision-framework.md) | CEO | 3 | 1 | approved | 1.0 | 2027-03-01 |
| COM-010 | [Governance & Continuous Improvement](COM-010-governance-and-continuous-improvement.md) | CEO | 4 | 1 | approved | 1.1 | 2027-03-01 |
| COM-011 | [Improvement Register](COM-011-improvement-register.md) | Chief of Staff | 5 | 1 | approved | 1.0 | 2027-03-01 |
| COM-012 | [Long-Term Repository Architecture Roadmap](COM-012-long-term-repository-architecture.md) | CEO | 4 | 1 | approved | 1.0 | 2027-06-01 |

## 3. Organization (ORG)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| ORG-001 | [Departments & Organization](../organization/ORG-001-departments-and-organization.md) | CEO | 4 | 1 | approved | 1.1 | 2027-03-01 |
| ORG-002 | [Role Cards](../organization/ORG-002-role-cards.md) | CEO | 4 | 1 | approved | 1.1 | 2027-03-01 |
| ORG-003 | [RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md) | CEO | 4 | 1 | approved | 2.0 | 2027-03-01 |
| ORG-004 | [Communication & Collaboration System](../organization/ORG-004-communication-and-collaboration.md) | CEO | 4 | 1 | approved | 2.0 | 2027-03-01 |

## 4. Operations (OPS)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| OPS-001 | Finance & Film Budgeting | Operations Manager | 4 | 4 | planned | — | — |
| OPS-002 | Hiring & Onboarding | Operations Manager | 4 | 4 | planned | — | — |
| OPS-003 | Freelancer Manual | Operations Manager | 4 | 4 | planned | — | — |
| OPS-004 | Tools, Files & Asset Management | Knowledge & Asset Manager | 4 | 4 | planned | — | — |
| OPS-005 | Security & Access | Operations Manager | 4 | 4 | planned | — | — |

## 5. Research (RES)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| RES-001 | [Editorial Standards & Ethics](../research/RES-001-editorial-standards-and-ethics.md) | Editor-in-Chief | 3 | 1 | approved | 1.1 | 2027-03-01 |
| RES-002 | [Research & Historical Verification Bible](../research/RES-002-research-and-verification-bible.md) | Lead Researcher | 4 | 1 | approved | 2.0 | 2027-03-01 |
| RES-003 | [Source Registry](../research/RES-003-source-registry.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |
| RES-004 | Corrections Policy | Editor-in-Chief | 4 | 3 | planned | — | — |
| RES-005 | [Source Hierarchy & Evidence Standard](../research/RES-005-source-hierarchy-and-evidence-standard.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |
| RES-006 | [Fact Verification & Confidence Framework](../research/RES-006-fact-verification-and-confidence-framework.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |
| RES-007 | [Myths & Disputed Events](../research/RES-007-myths-and-disputed-events.md) | Lead Researcher | 4 | 1 | approved | 1.0 | 2027-03-01 |

## 6. Storytelling (STY)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| STY-001 | Idea Evaluation & Greenlight | Development Producer | 4 | 2 | planned | — | — |
| STY-002 | [Storytelling Bible](../storytelling/STY-002-storytelling-bible.md) | Head Writer | 4 | 1 | approved | 1.0 | 2027-03-01 |
| STY-003 | [Scriptwriting Manual](../storytelling/STY-003-scriptwriting-manual.md) | Head Writer | 4 | 1 | approved | 1.0 | 2027-03-01 |
| STY-004 | Arabic Language & Style Guide | Arabic Language Editor | 4 | 2 | planned | — | — |
| STY-005 | [Characters & Narrative Devices](../storytelling/STY-005-characters-and-narrative-devices.md) | Head Writer | 4 | 1 | approved | 1.0 | 2027-03-01 |

## 7. Production (PRD)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| PRD-001 | [Production Pipeline](../production/PRD-001-production-pipeline.md) | Head of Production | 4 | 1 | approved | 1.1 | 2027-03-01 |
| PRD-002 | [Review & Approval Process](../production/PRD-002-review-and-approval-process.md) | Head of Production | 4 | 1 | approved | 1.0 | 2027-03-01 |
| PRD-003 | Final QC Standard | QA Lead | 5 | 2 | planned | — | — |
| PRD-004 | Voiceover Manual | Narration Director | 4 | 2 | planned | — | — |
| PRD-005 | Archive & Footage Sourcing | Head of Production | 4 | 2 | planned | — | — |
| PRD-006 | [Stage Manual](../production/PRD-006-stage-manual.md) | Head of Production | 4 | 1 | approved | 2.1 | 2027-03-01 |
| PRD-007 | [Production Metrics & KPIs](../production/PRD-007-production-metrics-and-kpis.md) | Head of Production | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRD-008 | [AI & Automation in Production](../production/PRD-008-ai-and-automation-in-production.md) | Head of Production | 3 | 1 | approved | 2.0 | 2027-03-01 |

## 8. Post-Production (PST)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| PST-001 | Editing Manual | Lead Editor | 4 | 2 | planned | — | — |
| PST-002 | Motion Graphics Manual | Lead Motion Designer | 4 | 2 | planned | — | — |
| PST-003 | Sound, Music & Mix | Sound Lead | 4 | 2 | planned | — | — |
| PST-004 | Colour & Delivery Specs | Lead Editor | 5 | 2 | planned | — | — |

## 9. Brand (BRD)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| BRD-001 | Brand Bible | Creative Director | 3 | 2 | planned | — | — |
| BRD-002 | [Visual Direction Bible](../brand/BRD-002-visual-direction-bible.md) | Creative Director | 4 | 1 | approved | 1.1 | 2027-03-01 |
| BRD-003 | Sonic Identity | Creative Director | 4 | 4 | planned | — | — |
| BRD-004 | [Typography, Colour & Readability](../brand/BRD-004-typography-colour-and-readability.md) | Creative Director | 5 | 1 | approved | 1.0 | 2027-03-01 |
| BRD-005 | [Graphics System](../brand/BRD-005-graphics-system.md) | Creative Director | 5 | 1 | approved | 1.1 | 2027-03-01 |
| BRD-006 | [Archive & Image Treatment](../brand/BRD-006-archive-and-image-treatment.md) | Creative Director | 5 | 1 | approved | 1.0 | 2027-03-01 |
| BRD-007 | [Asset Library Standard](../brand/BRD-007-asset-library-standard.md) | Creative Director | 5 | 1 | approved | 1.0 | 2027-03-01 |

## 10. Distribution (DST)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| DST-001 | Title & Thumbnail Standards | Packaging Lead | 4 | 3 | planned | — | — |
| DST-002 | Publishing Manual | Publishing Manager | 4 | 3 | planned | — | — |
| DST-003 | Shorts & Social | Head of Growth | 4 | 3 | planned | — | — |
| DST-004 | Community Management | Head of Growth | 4 | 3 | planned | — | — |
| DST-005 | KPI Framework | Head of Growth | 4 | 3 | planned | — | — |
| DST-006 | [Post-Mortem Process](../distribution/DST-006-post-mortem-process.md) | Head of Growth | 4 | 1 | approved | 2.0 | 2027-03-01 |

## 11. Legal (LGL)

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| LGL-001 | [Copyright & Fair Use Manual](../legal/LGL-001-copyright-and-fair-use-manual.md) | Rights Manager | 3 | 1 | approved | 1.0 | 2027-03-01 |
| LGL-002 | Licence Register | Rights Manager | 5 | 2 | planned | — | — |
| LGL-003 | Contracts & Releases | Rights Manager | 4 | 4 | planned | — | — |

## 11a. AI Workforce (AIS, AGT, PRM)

Added in Repository v1.1; prompts added in v1.2. Prompt details: [prompt index](../ai/prompts/README.md).

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| AIS-001 | [AI Workforce Operating Model](../ai/AIS-001-ai-workforce-operating-model.md) | CEO | 4 | 1 | approved | 1.2 | 2027-03-01 |
| AIS-002 | [Prompt Library Standard](../ai/AIS-002-prompt-library-standard.md) | CEO | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-001 | [CEO Agent](../ai/agents/AGT-001-ceo-agent.md) | Founder/CEO | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-002 | [Executive Producer Agent (Orchestrator)](../ai/agents/AGT-002-executive-producer-agent.md) | Executive Producer | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-003 | [Documentation Manager Agent](../ai/agents/AGT-003-documentation-manager-agent.md) | Knowledge & Asset Manager | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-004 | [Development Scout Agent](../ai/agents/AGT-004-development-scout-agent.md) | Development Producer | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-005 | [Research Director Agent](../ai/agents/AGT-005-research-director-agent.md) | Lead Researcher | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-006 | [Football Historian Agent](../ai/agents/AGT-006-football-historian-agent.md) | Lead Researcher | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-007 | [Archivist Agent](../ai/agents/AGT-007-archivist-agent.md) | Archive Producer | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-008 | [Fact Checker Agent](../ai/agents/AGT-008-fact-checker-agent.md) | Fact-Checker | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-009 | [Story Editor Agent](../ai/agents/AGT-009-story-editor-agent.md) | Head Writer | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-010 | [Scriptwriter Agent](../ai/agents/AGT-010-scriptwriter-agent.md) | Head Writer | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-011 | [Hook Engineer Agent](../ai/agents/AGT-011-hook-engineer-agent.md) | Head Writer | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-012 | [Arabic Language Agent](../ai/agents/AGT-012-arabic-language-agent.md) | Arabic Language Editor | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-013 | [Standards & Ethics Agent](../ai/agents/AGT-013-standards-and-ethics-agent.md) | Editor-in-Chief | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-014 | [Creative Director Agent](../ai/agents/AGT-014-creative-director-agent.md) | Creative Director | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-015 | [Visual Director Agent](../ai/agents/AGT-015-visual-director-agent.md) | Visual Director | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-016 | [Motion Graphics Director Agent](../ai/agents/AGT-016-motion-graphics-director-agent.md) | Lead Motion Designer | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-017 | [Video Editor Agent](../ai/agents/AGT-017-video-editor-agent.md) | Lead Editor | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-018 | [Sound Designer Agent](../ai/agents/AGT-018-sound-designer-agent.md) | Sound Lead | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-019 | [Rights & Clearance Agent](../ai/agents/AGT-019-rights-and-clearance-agent.md) | Rights Manager | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-020 | [QA Manager Agent](../ai/agents/AGT-020-quality-assurance-manager-agent.md) | QA Lead | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-021 | [Thumbnail Director Agent](../ai/agents/AGT-021-thumbnail-director-agent.md) | Packaging Lead | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-022 | [SEO Director Agent](../ai/agents/AGT-022-seo-director-agent.md) | Packaging Lead | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-023 | [Publishing & Community Agent](../ai/agents/AGT-023-publishing-and-community-agent.md) | Publishing Manager | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-024 | [Analytics Director Agent](../ai/agents/AGT-024-analytics-director-agent.md) | Audience Analyst | 5 | 1 | approved | 1.1 | 2027-03-01 |
| AGT-025 | [Knowledge Curator Agent](../ai/agents/AGT-025-knowledge-curator-agent.md) | Knowledge & Asset Manager | 5 | 1 | approved | 1.2 | 2027-03-01 |
| PRM-001 | [Atlas Agent Constitution](../ai/prompts/core/PRM-001-atlas-constitution.md) | CEO | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-002 | [CEO Agent Role Prompt](../ai/prompts/agents/PRM-002-ceo-agent-role.md) | Founder/CEO | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-003 | [Executive Producer Agent (Orchestrator) Role Prompt](../ai/prompts/agents/PRM-003-executive-producer-agent-role.md) | Executive Producer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-004 | [Documentation Manager Agent Role Prompt](../ai/prompts/agents/PRM-004-documentation-manager-agent-role.md) | Knowledge & Asset Manager | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-005 | [Development Scout Agent Role Prompt](../ai/prompts/agents/PRM-005-development-scout-agent-role.md) | Development Producer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-006 | [Research Director Agent Role Prompt](../ai/prompts/agents/PRM-006-research-director-agent-role.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-007 | [Football Historian Agent Role Prompt](../ai/prompts/agents/PRM-007-football-historian-agent-role.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-008 | [Archivist Agent Role Prompt](../ai/prompts/agents/PRM-008-archivist-agent-role.md) | Archive Producer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-009 | [Fact Checker Agent Role Prompt](../ai/prompts/agents/PRM-009-fact-checker-agent-role.md) | Fact-Checker | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-010 | [Story Editor Agent Role Prompt](../ai/prompts/agents/PRM-010-story-editor-agent-role.md) | Head Writer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-011 | [Scriptwriter Agent Role Prompt](../ai/prompts/agents/PRM-011-scriptwriter-agent-role.md) | Head Writer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-012 | [Hook Engineer Agent Role Prompt](../ai/prompts/agents/PRM-012-hook-engineer-agent-role.md) | Head Writer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-013 | [Arabic Language Agent Role Prompt](../ai/prompts/agents/PRM-013-arabic-language-agent-role.md) | Arabic Language Editor | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-014 | [Standards & Ethics Agent Role Prompt](../ai/prompts/agents/PRM-014-standards-and-ethics-agent-role.md) | Editor-in-Chief | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-015 | [Creative Director Agent Role Prompt](../ai/prompts/agents/PRM-015-creative-director-agent-role.md) | Creative Director | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-016 | [Visual Director Agent Role Prompt](../ai/prompts/agents/PRM-016-visual-director-agent-role.md) | Visual Director | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-017 | [Motion Graphics Director Agent Role Prompt](../ai/prompts/agents/PRM-017-motion-graphics-director-agent-role.md) | Lead Motion Designer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-018 | [Video Editor Agent Role Prompt](../ai/prompts/agents/PRM-018-video-editor-agent-role.md) | Lead Editor | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-019 | [Sound Designer Agent Role Prompt](../ai/prompts/agents/PRM-019-sound-designer-agent-role.md) | Sound Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-020 | [Rights & Clearance Agent Role Prompt](../ai/prompts/agents/PRM-020-rights-and-clearance-agent-role.md) | Rights Manager | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-021 | [QA Manager Agent Role Prompt](../ai/prompts/agents/PRM-021-quality-assurance-manager-agent-role.md) | QA Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-022 | [Thumbnail Director Agent Role Prompt](../ai/prompts/agents/PRM-022-thumbnail-director-agent-role.md) | Packaging Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-023 | [SEO Director Agent Role Prompt](../ai/prompts/agents/PRM-023-seo-director-agent-role.md) | Packaging Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-024 | [Publishing & Community Agent Role Prompt](../ai/prompts/agents/PRM-024-publishing-and-community-agent-role.md) | Publishing Manager | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-025 | [Analytics Director Agent Role Prompt](../ai/prompts/agents/PRM-025-analytics-director-agent-role.md) | Audience Analyst | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-026 | [Knowledge Curator Agent Role Prompt](../ai/prompts/agents/PRM-026-knowledge-curator-agent-role.md) | Knowledge & Asset Manager | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-027 | [Research Plan and Source Sweep](../ai/prompts/research/PRM-027-research-plan-and-source-sweep.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-028 | [Claims Consistency and Evidence Check](../ai/prompts/verification/PRM-028-claims-consistency-and-evidence-check.md) | Fact-Checker | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-029 | [Era and Anachronism Check](../ai/prompts/verification/PRM-029-era-and-anachronism-check.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-030 | [Story Discovery and Structure Options](../ai/prompts/storytelling/PRM-030-story-discovery-and-structure-options.md) | Head Writer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-031 | [Script Draft Diagnostic](../ai/prompts/storytelling/PRM-031-draft-diagnostic.md) | Head Writer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-032 | [Script Mechanics Check](../ai/prompts/writing/PRM-032-script-mechanics-check.md) | Head Writer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-033 | [Arabic Language Check](../ai/prompts/writing/PRM-033-arabic-language-check.md) | Arabic Language Editor | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-034 | [Graphics List and Data Check](../ai/prompts/motion-graphics/PRM-034-graphics-list-and-data-check.md) | Lead Motion Designer | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-035 | [Cut Metrics and Asset Reconciliation](../ai/prompts/editing/PRM-035-cut-metrics-and-asset-reconciliation.md) | Lead Editor | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-036 | [Music Shortlist](../ai/prompts/sound/PRM-036-music-shortlist.md) | Sound Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-037 | [Thumbnail Concepts and Promise Test](../ai/prompts/thumbnail/PRM-037-thumbnail-concepts-and-promise-test.md) | Packaging Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-038 | [Metadata Draft](../ai/prompts/seo/PRM-038-metadata-draft.md) | Packaging Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-039 | [Comment Triage](../ai/prompts/publishing/PRM-039-comment-triage.md) | Publishing Manager | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-040 | [Performance Report and Retention Annotation](../ai/prompts/analytics/PRM-040-performance-report-and-retention-annotation.md) | Audience Analyst | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-041 | [Gate Pre-Check](../ai/prompts/qa/PRM-041-gate-pre-check.md) | QA Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-042 | [Music and SFX Cue Sheet](../ai/prompts/sound/PRM-042-cue-sheet.md) | Sound Lead | 5 | 1 | approved | 1.0 | 2027-03-01 |
| PRM-043 | [Atlas Executive Team Master Prompt](../ai/prompts/workspace/PRM-043-atlas-executive-team-master-prompt.md) | CEO | 5 | 1 | approved | 1.0 | 2027-03-01 |

## 11b. Knowledge (KNW)

Added in Repository v1.3. Knowledge-base entries (`KB-XXX-NNNN`) are records listed in their [folder indexes](../knowledge/README.md), not here.

| ID | Title | Owner | Level | Phase | Status | Version | Next review |
|---|---|---|---|---|---|---|---|
| KNW-001 | [Football Knowledge Base Standard](../knowledge/KNW-001-football-knowledge-base-standard.md) | Lead Researcher | 5 | 1 | approved | 1.0 | 2027-03-01 |

## 12. Templates (TPL) & Checklists (CHK)

| ID | Title | Parent | Owner | Status | Version |
|---|---|---|---|---|---|
| TPL-001 | [Document Template](../templates/documents/TPL-001-document-template.md) | COM-003 | CEO | approved | 1.0 |
| TPL-002 | [Research Package (Dossier)](../templates/documents/TPL-002-research-dossier.md) | RES-002 | Lead Researcher | approved | 2.0 |
| TPL-003 | [Review Notes](../templates/documents/TPL-003-review-notes.md) | PRD-002 | Head of Production | approved | 1.0 |
| TPL-004 | [Revision Log](../templates/documents/TPL-004-revision-log.md) | PRD-002 | Head of Production | approved | 1.0 |
| TPL-005 | [Storyboard & Visual Plan](../templates/documents/TPL-005-storyboard-and-visual-plan.md) | PRD-006 (S16) | Visual Director | approved | 1.0 |
| TPL-006 | [Performance Report](../templates/documents/TPL-006-performance-report.md) | DST-006 | Head of Growth | approved | 1.0 |
| TPL-007 | [Post-Mortem Report](../templates/documents/TPL-007-post-mortem-report.md) | DST-006 | Head of Growth | approved | 1.0 |
| TPL-008 | [Myth Investigation Record](../templates/documents/TPL-008-myth-investigation-record.md) | RES-007 | Lead Researcher | approved | 1.0 |
| TPL-009 | [Documentary Script](../templates/documents/TPL-009-documentary-script.md) | STY-003 | Head Writer | approved | 1.0 |
| TPL-010 | [Editorial Referral Record](../templates/documents/TPL-010-editorial-referral-record.md) | RES-001 | Editor-in-Chief | approved | 1.0 |
| TPL-011 | [Clearance Log](../templates/documents/TPL-011-clearance-log.md) | LGL-001 | Rights Manager | approved | 1.0 |
| TPL-012 | [Film Visual Treatment](../templates/documents/TPL-012-film-visual-treatment.md) | BRD-002 | Creative Director | approved | 1.0 |
| TPL-013 | [Knowledge Base Entry](../templates/documents/TPL-013-knowledge-base-entry.md) | KNW-001 | Lead Researcher | approved | 1.0 |
| TPL-014 | [Greenlight & Research Brief](../templates/documents/TPL-014-greenlight-and-research-brief.md) | PRD-006 (S04) | Development Producer | approved | 1.0 |
| TPL-015 | [Documentary Outline (Beat Sheet)](../templates/documents/TPL-015-documentary-outline.md) | STY-002 | Head Writer | approved | 1.0 |
| TPL-016 | [Motion Graphics Plan](../templates/documents/TPL-016-motion-graphics-plan.md) | BRD-005 | Lead Motion Designer | approved | 1.0 |
| CHK-001 | [G0 Greenlight Checklist](../templates/checklists/CHK-001-g0-greenlight.md) | PRD-001 | Head of Production | approved | 2.0 |
| CHK-002 | [G1 Research Locked Checklist](../templates/checklists/CHK-002-g1-research-locked.md) | PRD-001 | Head of Production | approved | 2.0 |
| CHK-003 | [G2 Script Locked Checklist](../templates/checklists/CHK-003-g2-script-locked.md) | PRD-001 | Head of Production | approved | 3.0 |
| CHK-004 | [G3 Edit-Ready Checklist](../templates/checklists/CHK-004-g3-edit-ready.md) | PRD-001 | Head of Production | approved | 1.1 |
| CHK-005 | [G4 Rough Cut Checklist](../templates/checklists/CHK-005-g4-rough-cut.md) | PRD-001 | Head of Production | approved | 2.0 |
| CHK-006 | [G5 Final Cut & Rights Checklist](../templates/checklists/CHK-006-g5-final-cut.md) | PRD-001 | Head of Production | approved | 3.0 |
| CHK-007 | [G6 Release Approval Checklist](../templates/checklists/CHK-007-g6-release-approval.md) | PRD-001 | Head of Production | approved | 2.0 |
| CHK-008 | [G7 Published Checklist](../templates/checklists/CHK-008-g7-published.md) | PRD-001 | Head of Production | approved | 1.0 |
| CHK-009 | [G8 Closed Checklist](../templates/checklists/CHK-009-g8-closed.md) | PRD-001 | Head of Production | approved | 3.0 |
| CHK-010 | [Story Quality Review Scorecard](../templates/checklists/CHK-010-story-quality-review.md) | STY-003 | Head Writer | approved | 1.0 |
| CHK-011 | [Editorial Key Review](../templates/checklists/CHK-011-editorial-key-review.md) | RES-001 | Editor-in-Chief | approved | 1.0 |
| CHK-012 | [Visual Direction Review](../templates/checklists/CHK-012-visual-direction-review.md) | BRD-002 | Creative Director | approved | 1.0 |
| CHK-013 | [Asset Checklist](../templates/checklists/CHK-013-asset-checklist.md) | LGL-001, BRD-006 | Archive Producer | approved | 1.0 |
| CHK-014 | [Editing Checklist](../templates/checklists/CHK-014-editing-checklist.md) | BRD-002 | Lead Editor | approved | 1.0 |
| CHK-015 | [Sound Design & Mix Checklist](../templates/checklists/CHK-015-sound-design-and-mix-checklist.md) | PRD-006 | Sound Lead | approved | 1.0 |
| CHK-016 | [Thumbnail Checklist](../templates/checklists/CHK-016-thumbnail-checklist.md) | RES-001 | Packaging Lead | approved | 1.0 |
| CHK-017 | [Publishing Checklist](../templates/checklists/CHK-017-publishing-checklist.md) | PRD-006 | Publishing Manager | approved | 1.0 |

Further templates and checklists are issued with the document they serve.

**Owners.** Document owners follow [ORG-001 §6](../organization/ORG-001-departments-and-organization.md#6-department-specifications): the department head who does the work owns the manual; the division head is folder owner and approver (COM-003 §2, §8).

## 13. Archived Documents

| Former ID | Title | Archived | Superseded by | Location |
|---|---|---|---|---|
| ATL-00.2 | Knowledge Base Governance | 2026-11-30 | COM-003, COM-004 | [archive](../archive/00.2%20-%20Company%20-%20Knowledge%20Base%20Governance.md) |

## 14. ID Migration Map (pre-v1.0)

Before Repository v1.0, documents used `ATL-NN` IDs. Any old reference maps as follows:

| Old | New | Old | New | Old | New |
|---|---|---|---|---|---|
| ATL-00 | COM-002 | ATL-03.2 | RES-004 | ATL-09 | PRD-002 |
| ATL-00.1 | COM-001 | ATL-04 | RES-002 | ATL-09.1 | PRD-003 |
| ATL-00.2 | COM-003 / COM-004 | ATL-04.1 | RES-003 | ATL-10 | DST-002 |
| ATL-00.3 | COM-005 | ATL-05 | STY-001 | ATL-10.1 | DST-003 |
| ATL-00.4 | COM-006 | ATL-05.1 | STY-002 | ATL-10.2 | DST-004 |
| ATL-00.5 | COM-007 | ATL-05.2 | STY-003 | ATL-11 | DST-005 |
| ATL-01 | ORG-001 | ATL-06 | DST-001 | ATL-11.1 | DST-006 |
| ATL-01.1 | ORG-002 | ATL-07 | PRD-001 | ATL-12 | LGL-001 |
| ATL-01.2 | ORG-003 | ATL-07.1 | PRD-004 | ATL-12.1 | LGL-002 |
| ATL-02 | BRD-001 | ATL-07.2 | PRD-005 | ATL-12.2 | LGL-003 |
| ATL-02.1 | BRD-002 | ATL-08 | PST-001 | ATL-13 | OPS-001 |
| ATL-02.2 | BRD-003 | ATL-08.1 | PST-002 | ATL-13.1 | COM-008 |
| ATL-03 | RES-001 | ATL-08.2 | PST-003 | ATL-14 | OPS-002 |
| ATL-03.1 | STY-004 | ATL-08.3 | PST-004 | ATL-14.1 | OPS-003 |
| | | | | ATL-15 | OPS-004 |
| | | | | ATL-15.1 | OPS-005 |

---

## Dependencies
| Document | Why |
|---|---|
| [Documentation Standard](COM-003-documentation-standard.md) | Defines IDs, statuses and levels used here |

## Related Documents
- [Charter](COM-001-charter.md)
- [Operating System](COM-002-operating-system.md)

## Future Improvements
- Generate this register automatically from frontmatter (GitHub Action) so it can never drift from the files.
- Add an "overdue review" view once documents reach their first review date.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.15 | CEO | COM-003 1.6 (`tools/` folder, Repository v1.4) | Pilot film AS-0001 |
| 2026-12-01 | 1.14 | CEO | PRM-043 Atlas Executive Team Master Prompt; AIS-002 1.1 | DEC-020 |
| 2026-12-01 | 1.13 | CEO | Continuous learning: COM-011 Improvement Register approved; new COM-012 Long-Term Repository Architecture Roadmap; DST-006 2.0, CHK-009 3.0, COM-010 1.1; own row corrected to the current version | DEC-019 |
| 2026-12-01 | 1.12 | CEO | Asset library: new BRD-007 Asset Library Standard; BRD-002 1.1, BRD-005 1.1, COM-003 1.5 | DEC-018 |
| 2026-12-01 | 1.11 | CEO | Production template set: TPL-014 to TPL-016, CHK-013 to CHK-017; PRD-006 2.1 | DEC-017 |
| 2026-12-01 | 1.10 | CEO | Football knowledge base: new §11b with KNW-001; TPL-013; RES-002 2.0, PRD-006 2.0, CHK-009 2.0, AIS-001 1.2, AGT-025 1.2, COM-003 1.4 (Repository v1.3) | DEC-016 |
| 2026-12-01 | 1.9 | CEO | Prompt library: AIS-002 and PRM-001 to PRM-042 in §11a; AIS-001 1.1, AGT-001 to AGT-025 1.1; COM-003 1.3 (Repository v1.2) | DEC-015 |
| 2026-12-01 | 1.8 | CEO | Execution layer: new §11a AI Workforce with AIS-001 and AGT-001 to AGT-025 (Repository v1.1); PRD-008 2.0; COM-003 1.2 | DEC-014 |
| 2026-12-01 | 1.7 | CEO | Visual Direction Bible: BRD-002 retitled "Visual Direction Bible" and approved (moved to phase 1); new BRD-004 Typography, Colour & Readability, BRD-005 Graphics System, BRD-006 Archive & Image Treatment, TPL-012 Film Visual Treatment, CHK-012 Visual Direction Review; CHK-004 1.1, CHK-005 2.0, CHK-006 3.0; PRD-006 1.5, PRD-008 1.3, ORG-001 1.1 | DEC-013 |
| 2026-12-01 | 1.6 | CEO | Copyright & Fair Use: LGL-001 approved; new TPL-011 Clearance Log; CHK-006 2.0; PRD-001 1.1, PRD-006 1.4, PRD-008 1.2, RES-001 1.1 (links) | DEC-012 |
| 2026-12-01 | 1.5 | CEO | Editorial Standards & Ethics: RES-001 approved; new TPL-010 Editorial Referral Record and CHK-011 Editorial Key Review; CHK-001 2.0, CHK-003 3.0, CHK-007 2.0; RES-002 1.1, PRD-006 1.3, PRD-008 1.1 (links) | DEC-011 |
| 2026-11-30 | 1.4 | CEO | Storytelling Bible: STY-002 retitled "Storytelling Bible" and approved with STY-003 (both moved to phase 1); new STY-005 Characters & Narrative Devices, TPL-009 Documentary Script, CHK-010 Story Quality Review Scorecard; CHK-003 2.0, PRD-006 1.2 | DEC-010 |
| 2026-11-30 | 1.3 | CEO | Research Bible: RES-002 retitled "Research & Historical Verification Bible" and approved (moved to phase 1); RES-003 approved; new RES-005, RES-006, RES-007, TPL-008; TPL-002 2.0, CHK-002 2.0, PRD-006 1.1 | DEC-009 |
| 2026-11-30 | 1.2 | CEO | Documentary Production System: PRD-001, PRD-002, DST-006 approved (DST-006 moved to phase 1); new PRD-006 Stage Manual, PRD-007 Production Metrics & KPIs, PRD-008 AI & Automation in Production; TPL-002 to TPL-007; CHK-001 to CHK-009; ORG-003 2.0, ORG-004 2.0, ORG-002 1.1 | DEC-008 |
| 2026-11-30 | 1.1 | CEO | Added COM-009, COM-010, COM-011 (planned), ORG-004; COM-005 and ORG-001 to ORG-004 approved; COM-001 2.0; owners of planned documents reassigned to department heads per ORG-001 | Organizational blueprint (DEC-007) |
| 2026-11-30 | 1.0 | CEO | Initial register with department IDs, archive and migration map | Split from former Knowledge Base Governance (repository audit R8) |
