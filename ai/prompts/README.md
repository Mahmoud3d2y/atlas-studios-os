# Prompt Library

> **Purpose.** The versioned prompts the Atlas AI agents run on: one constitution (L1), one role prompt per agent (L2) and task prompts by department (L3).
> **Owner.** CEO (each prompt: its owner) · **ID code:** `PRM` · Standard: [AIS-002 Prompt Library Standard](../AIS-002-prompt-library-standard.md) · Architecture: [AIS-001 §6](../AIS-001-ai-workforce-operating-model.md#6-prompt-architecture)

## What belongs here
Approved prompts in the format of AIS-002 §2: `core/` (L1), `workspace/` (master prompts for one AI workspace), `agents/` (L2), and one folder per department for L3 task prompts.

## What does not belong here
Context packs and outputs (project folders); golden sets (`ai/evals/`, from the third film); credentials or confidential material (never).

## How to run a prompt
L1 + the agent's L2 + the task's L3, loaded from `main`, plus the context pack the L3 prompt lists. Record the three versions in the output header (AIS-002 §6).

## Prompts
| ID | Prompt | Layer | Agents | Owner | Version |
|---|---|---|---|---|---|
| PRM-001 | [Atlas Agent Constitution](core/PRM-001-atlas-constitution.md) | L1 | All agents | CEO | 1.0 |
| PRM-043 | [Atlas Executive Team Master Prompt](workspace/PRM-043-atlas-executive-team-master-prompt.md) ("Atlas GPT"; single-workspace use, after PRM-001) | L2 (workspace) | All agents, by role | CEO | 1.0 |
| PRM-002 | [CEO Agent Role Prompt](agents/PRM-002-ceo-agent-role.md) | L2 | AGT-001 | Founder/CEO | 1.0 |
| PRM-003 | [Executive Producer Agent (Orchestrator) Role Prompt](agents/PRM-003-executive-producer-agent-role.md) | L2 | AGT-002 | Executive Producer | 1.0 |
| PRM-004 | [Documentation Manager Agent Role Prompt](agents/PRM-004-documentation-manager-agent-role.md) | L2 | AGT-003 | Knowledge & Asset Manager | 1.0 |
| PRM-005 | [Development Scout Agent Role Prompt](agents/PRM-005-development-scout-agent-role.md) | L2 | AGT-004 | Development Producer | 1.0 |
| PRM-006 | [Research Director Agent Role Prompt](agents/PRM-006-research-director-agent-role.md) | L2 | AGT-005 | Lead Researcher | 1.0 |
| PRM-007 | [Football Historian Agent Role Prompt](agents/PRM-007-football-historian-agent-role.md) | L2 | AGT-006 | Lead Researcher | 1.0 |
| PRM-008 | [Archivist Agent Role Prompt](agents/PRM-008-archivist-agent-role.md) | L2 | AGT-007 | Archive Producer | 1.0 |
| PRM-009 | [Fact Checker Agent Role Prompt](agents/PRM-009-fact-checker-agent-role.md) | L2 | AGT-008 | Fact-Checker | 1.0 |
| PRM-010 | [Story Editor Agent Role Prompt](agents/PRM-010-story-editor-agent-role.md) | L2 | AGT-009 | Head Writer | 1.0 |
| PRM-011 | [Scriptwriter Agent Role Prompt](agents/PRM-011-scriptwriter-agent-role.md) | L2 | AGT-010 | Head Writer | 1.0 |
| PRM-012 | [Hook Engineer Agent Role Prompt](agents/PRM-012-hook-engineer-agent-role.md) | L2 | AGT-011 | Head Writer | 1.0 |
| PRM-013 | [Arabic Language Agent Role Prompt](agents/PRM-013-arabic-language-agent-role.md) | L2 | AGT-012 | Arabic Language Editor | 1.0 |
| PRM-014 | [Standards & Ethics Agent Role Prompt](agents/PRM-014-standards-and-ethics-agent-role.md) | L2 | AGT-013 | Editor-in-Chief | 1.0 |
| PRM-015 | [Creative Director Agent Role Prompt](agents/PRM-015-creative-director-agent-role.md) | L2 | AGT-014 | Creative Director | 1.0 |
| PRM-016 | [Visual Director Agent Role Prompt](agents/PRM-016-visual-director-agent-role.md) | L2 | AGT-015 | Visual Director | 1.0 |
| PRM-017 | [Motion Graphics Director Agent Role Prompt](agents/PRM-017-motion-graphics-director-agent-role.md) | L2 | AGT-016 | Lead Motion Designer | 1.0 |
| PRM-018 | [Video Editor Agent Role Prompt](agents/PRM-018-video-editor-agent-role.md) | L2 | AGT-017 | Lead Editor | 1.0 |
| PRM-019 | [Sound Designer Agent Role Prompt](agents/PRM-019-sound-designer-agent-role.md) | L2 | AGT-018 | Sound Lead | 1.0 |
| PRM-020 | [Rights & Clearance Agent Role Prompt](agents/PRM-020-rights-and-clearance-agent-role.md) | L2 | AGT-019 | Rights Manager | 1.0 |
| PRM-021 | [QA Manager Agent Role Prompt](agents/PRM-021-quality-assurance-manager-agent-role.md) | L2 | AGT-020 | QA Lead | 1.0 |
| PRM-022 | [Thumbnail Director Agent Role Prompt](agents/PRM-022-thumbnail-director-agent-role.md) | L2 | AGT-021 | Packaging Lead | 1.0 |
| PRM-023 | [SEO Director Agent Role Prompt](agents/PRM-023-seo-director-agent-role.md) | L2 | AGT-022 | Packaging Lead | 1.0 |
| PRM-024 | [Publishing & Community Agent Role Prompt](agents/PRM-024-publishing-and-community-agent-role.md) | L2 | AGT-023 | Publishing Manager | 1.0 |
| PRM-025 | [Analytics Director Agent Role Prompt](agents/PRM-025-analytics-director-agent-role.md) | L2 | AGT-024 | Audience Analyst | 1.0 |
| PRM-026 | [Knowledge Curator Agent Role Prompt](agents/PRM-026-knowledge-curator-agent-role.md) | L2 | AGT-025 | Knowledge & Asset Manager | 1.0 |
| PRM-027 | [Research Plan and Source Sweep](research/PRM-027-research-plan-and-source-sweep.md) | L3 | AGT-005 | Lead Researcher | 1.0 |
| PRM-028 | [Claims Consistency and Evidence Check](verification/PRM-028-claims-consistency-and-evidence-check.md) | L3 | AGT-008 | Fact-Checker | 1.0 |
| PRM-029 | [Era and Anachronism Check](verification/PRM-029-era-and-anachronism-check.md) | L3 | AGT-006 | Lead Researcher | 1.0 |
| PRM-030 | [Story Discovery and Structure Options](storytelling/PRM-030-story-discovery-and-structure-options.md) | L3 | AGT-009 | Head Writer | 1.0 |
| PRM-031 | [Script Draft Diagnostic](storytelling/PRM-031-draft-diagnostic.md) | L3 | AGT-009, AGT-011 | Head Writer | 1.0 |
| PRM-032 | [Script Mechanics Check](writing/PRM-032-script-mechanics-check.md) | L3 | AGT-010 | Head Writer | 1.0 |
| PRM-033 | [Arabic Language Check](writing/PRM-033-arabic-language-check.md) | L3 | AGT-012 | Arabic Language Editor | 1.0 |
| PRM-034 | [Graphics List and Data Check](motion-graphics/PRM-034-graphics-list-and-data-check.md) | L3 | AGT-016 | Lead Motion Designer | 1.0 |
| PRM-035 | [Cut Metrics and Asset Reconciliation](editing/PRM-035-cut-metrics-and-asset-reconciliation.md) | L3 | AGT-017 | Lead Editor | 1.0 |
| PRM-036 | [Music Shortlist](sound/PRM-036-music-shortlist.md) | L3 | AGT-018 | Sound Lead | 1.0 |
| PRM-037 | [Thumbnail Concepts and Promise Test](thumbnail/PRM-037-thumbnail-concepts-and-promise-test.md) | L3 | AGT-021 | Packaging Lead | 1.0 |
| PRM-038 | [Metadata Draft](seo/PRM-038-metadata-draft.md) | L3 | AGT-022 | Packaging Lead | 1.0 |
| PRM-039 | [Comment Triage](publishing/PRM-039-comment-triage.md) | L3 | AGT-023 | Publishing Manager | 1.0 |
| PRM-040 | [Performance Report and Retention Annotation](analytics/PRM-040-performance-report-and-retention-annotation.md) | L3 | AGT-024 | Audience Analyst | 1.0 |
| PRM-041 | [Gate Pre-Check](qa/PRM-041-gate-pre-check.md) | L3 | AGT-020, AGT-002 | QA Lead | 1.0 |
| PRM-042 | [Music and SFX Cue Sheet](sound/PRM-042-cue-sheet.md) | L3 | AGT-018 | Sound Lead | 1.0 |

**Next number:** PRM-044. New L3 prompts are added when a task repeats on two films (AIS-002 §3).

*Update this index in the same commit as any prompt added, versioned or retired.*
