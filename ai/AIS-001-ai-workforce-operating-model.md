---
id: AIS-001
title: AI Workforce Operating Model
department: Executive Office
type: process
version: 1.2
status: approved
owner: CEO
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [COM-001, COM-009, ORG-002, ORG-003, PRD-006, PRD-008, RES-001, LGL-001]
related: [PRD-001, PRD-007, COM-010, BRD-002, STY-002, RES-002]
tags: [ai, agents, workforce, automation, execution]
---

# AIS-001 — AI Workforce Operating Model

> **Purpose.** How Atlas Studios works as an AI-first documentary company: the 25 specialised AI agents, what each may and may not do, how they receive work, hand it on, escalate and improve, and how humans stay accountable. The agents are the execution layer of the operating manuals: they apply the standards; they do not replace them.
> **Applies to.** Every person who runs, configures or relies on an AI agent, and every agent prompt in `ai/`.
> **Authority.** Level 4 process under [PRD-008 AI & Automation in Production](../production/PRD-008-ai-and-automation-in-production.md), whose red lines bind every agent. Agent cards live in [`ai/agents/`](agents/README.md); agent prompts in the [prompt library](prompts/README.md) under [AIS-002](AIS-002-prompt-library-standard.md).

## Contents
1. [Position: AI-First, Human-Accountable](#1-position-ai-first-human-accountable)
2. [Principles](#2-principles)
3. [The Workforce at a Glance](#3-the-workforce-at-a-glance)
4. [Authority and Autonomy](#4-authority-and-autonomy)
5. [Agent Card Standard](#5-agent-card-standard)
6. [Prompt Architecture](#6-prompt-architecture)
7. [Orchestration Across the Pipeline](#7-orchestration-across-the-pipeline)
8. [Communication Rules](#8-communication-rules)
9. [Escalation](#9-escalation)
10. [Quality, Evaluation and KPIs](#10-quality-evaluation-and-kpis)
11. [Knowledge and Memory](#11-knowledge-and-memory)
12. [Tools, Data and Security](#12-tools-data-and-security)
13. [Scaling Path](#13-scaling-path)
14. [Changing the Workforce](#14-changing-the-workforce)

---

## 1. Position: AI-First, Human-Accountable

**AI-first** means every recurring task is first designed as an agent task with a versioned prompt, a defined input, a template output and a test. People spend their time on judgement, taste, relationships and sign-off.

**Human-accountable** means every agent has a named human owner (a role from [ORG-002](../organization/ORG-002-role-cards.md)) who answers for its output as if they had produced it (PRD-008 §2, level B). No agent signs a gate, turns a key, publishes, pays, signs, or speaks for Atlas outside the company.

The goal is **more films at the same or higher quality**: agents remove searching, formatting, checking, logging and first drafts of non-narrative material, so that a small team can make many films without lowering the bar.

## 2. Principles

| # | Principle | In practice |
|---|---|---|
| A1 | **One agent, one job.** | Narrow agents with clear inputs and outputs beat one general assistant. |
| A2 | **Agents work in files, not in chat.** | Every output is a file in the project or knowledge folder, in a template, with a header (§8). Nothing important lives only in a conversation. |
| A3 | **No agent is a source.** | Facts from an agent are leads until traced to T1/T2 sources (PRD-008 red line 1; RES-005). |
| A4 | **Show the work.** | Every claim an agent writes carries its source or "UNVERIFIED"; every judgement carries its reasons and a confidence. |
| A5 | **Humans decide, agents prepare.** | Agents recommend; the RACI in ORG-003 decides. |
| A6 | **Versioned like code.** | Agent cards and prompts are versioned, reviewed and tested before change (§14). |
| A7 | **Every film trains the system.** | After each film, agents, prompts, templates and the knowledge base are updated from the post-mortem (continuous learning loop). |
| A8 | **Fail loud.** | An agent that lacks input, finds a conflict or hits a red line stops and escalates; it never fills gaps by guessing. |

## 3. The Workforce at a Glance

| ID | Agent | Division | Human owner | Main stages | Level |
|---|---|---|---|---|---|
| [AGT-001](agents/AGT-001-ceo-agent.md) | CEO Agent | Executive | Founder / CEO | Strategy, portfolio, decisions | B |
| [AGT-002](agents/AGT-002-executive-producer-agent.md) | Executive Producer Agent (orchestrator) | Executive | Executive Producer | All stages, gates | A/B |
| [AGT-003](agents/AGT-003-documentation-manager-agent.md) | Documentation Manager Agent | Executive | Knowledge & Asset Manager | S36, all documents | A/B |
| [AGT-004](agents/AGT-004-development-scout-agent.md) | Development Scout Agent | Editorial | Development Producer | S01–S04 | B |
| [AGT-005](agents/AGT-005-research-director-agent.md) | Research Director Agent | Editorial | Lead Researcher | S05–S07 | B |
| [AGT-006](agents/AGT-006-football-historian-agent.md) | Football Historian Agent | Editorial | Lead Researcher | S05, S08, S13 | B |
| [AGT-007](agents/AGT-007-archivist-agent.md) | Archivist Agent | Editorial | Archive Producer | S05, S14–S15 | B |
| [AGT-008](agents/AGT-008-fact-checker-agent.md) | Fact Checker Agent | Editorial | Fact-Checker | S07, S13, S27, S30 | B |
| [AGT-009](agents/AGT-009-story-editor-agent.md) | Story Editor Agent | Writing | Head Writer | S08–S11 | B |
| [AGT-010](agents/AGT-010-scriptwriter-agent.md) | Scriptwriter Agent | Writing | Head Writer | S09–S10 | B |
| [AGT-011](agents/AGT-011-hook-engineer-agent.md) | Hook Engineer Agent | Writing | Head Writer | S09–S11, S29 | B |
| [AGT-012](agents/AGT-012-arabic-language-agent.md) | Arabic Language Agent | Writing | Arabic Language Editor | S12, S23, S30 | B |
| [AGT-013](agents/AGT-013-standards-and-ethics-agent.md) | Standards & Ethics Agent | Editorial | Editor-in-Chief | G0, G2, G5, G6 | B |
| [AGT-014](agents/AGT-014-creative-director-agent.md) | Creative Director Agent | Creative | Creative Director | S14–S31 brand checks | B |
| [AGT-015](agents/AGT-015-visual-director-agent.md) | Visual Director Agent | Creative | Visual Director | S14, S16 | B |
| [AGT-016](agents/AGT-016-motion-graphics-director-agent.md) | Motion Graphics Director Agent | Production | Lead Motion Designer | S17, S23 | B |
| [AGT-017](agents/AGT-017-video-editor-agent.md) | Video Editor Agent | Production | Lead Editor | S19, S21–S22 | A/B |
| [AGT-018](agents/AGT-018-sound-designer-agent.md) | Sound Designer Agent | Production | Sound Lead | S18, S24–S25 | A/B |
| [AGT-019](agents/AGT-019-rights-and-clearance-agent.md) | Rights & Clearance Agent | Rights | Rights Manager | S15, S27, after publish | A/B |
| [AGT-020](agents/AGT-020-quality-assurance-manager-agent.md) | Quality Assurance Manager Agent | Quality | QA Lead | S31, every gate pre-check | A/B |
| [AGT-021](agents/AGT-021-thumbnail-director-agent.md) | Thumbnail Director Agent | Audience | Packaging Lead | S28 | B |
| [AGT-022](agents/AGT-022-seo-director-agent.md) | SEO Director Agent | Audience | Packaging Lead | S29–S30 | B |
| [AGT-023](agents/AGT-023-publishing-and-community-agent.md) | Publishing & Community Agent | Audience | Publishing Manager | S32–S33 | A/B |
| [AGT-024](agents/AGT-024-analytics-director-agent.md) | Analytics Director Agent | Audience | Audience Analyst | S03, S34–S35 | A/B |
| [AGT-025](agents/AGT-025-knowledge-curator-agent.md) | Knowledge Curator Agent | Knowledge | Knowledge & Asset Manager | S36, football knowledge base | B |

Roles beyond the founder's list and why: **Development Scout** (ideas are the start of every film), **Arabic Language** (MSA quality is our moat), **Standards & Ethics** (RES-001 pre-checks at scale), **Rights & Clearance** (rights are our biggest risk), **Publishing & Community** (release and correction requests), **Knowledge Curator** (the football knowledge base must grow after every film).

## 4. Authority and Autonomy

Agents work at the control levels of [PRD-008 §2](../production/PRD-008-ai-and-automation-in-production.md#2-three-levels-of-control):

| Level | Agent may | Example |
|---|---|---|
| **A Automate** | Act without per-item review on internal, reversible, checkable work | File naming, logs, checklists pre-filled, timing calculations, link checks |
| **B Assist** | Draft, analyse, check, propose; a named person verifies every item before use | Research leads, beat-sheet options, graphics lists, metadata drafts, QC reports |
| **C Human only** | Nothing beyond spelling or format aid | Every narration line (red line 4), gate decisions, keys, legal bases, publishing, external communication |

**Never, for any agent:** state an unverified fact as true; write or rewrite narration for the locked script (PRD-008 red line 4); generate a depiction of a real person or event presented as real (red lines 2–3); sign a gate or turn a key; send anything outside Atlas; publish; spend money; change an approved document without the owner's approval (COM-003); put confidential material in an unapproved tool (red line 5).

**Decision authority** in each agent card is therefore one of: *recommend*, *prepare for decision*, *execute (level A tasks listed)*, *block and escalate* (an agent may refuse to pass on work that breaks a Tier 0 rule).

## 5. Agent Card Standard

Each agent has one card in `ai/agents/AGT-NNN-slug.md` with these sections, in this order: **Mission · Responsibilities · Inputs · Outputs · KPIs · Quality Standards · Communication Rules · Escalation · Decision Authority · Prompt Architecture · Interaction with Other Agents**, then Dependencies, Revision History.

Rules: one human owner; outputs name a template or file path; KPIs are measurable; every escalation names a human role. Cards are versioned under COM-003 §7. The common rules of this document apply to every agent and are not repeated in the cards.

## 6. Prompt Architecture

Every agent runs on five layers, assembled in this order:

| Layer | What it is | Where it lives | Changes |
|---|---|---|---|
| **L1 Constitution** | The rules every agent obeys: Tier 0 (truth, rights, dignity), red lines, language, output header, escalation | `ai/prompts/core/` (one shared prompt) | Rarely; CEO approval |
| **L2 Role** | The agent's identity, mission, scope, authority and refusals, from its card | `ai/prompts/agents/` | With the card |
| **L3 Task** | A specific, versioned task prompt (e.g. "build a claims register from these sources") | `ai/prompts/<department>/` | Often; owner approval and regression test |
| **L4 Context pack** | The inputs for this run: project files, standards excerpts, knowledge-base entries, glossary | Assembled per run from the repository | Per run |
| **L5 Output contract** | The template or schema to fill and the self-check the agent runs before returning | `templates/` and the task prompt | With the template |

**Assembly rule:** an agent run always states which version of L1, L2 and L3 it used (§8). A run with an unversioned or edited-on-the-fly prompt is not used in production.

## 7. Orchestration Across the Pipeline

**The orchestrator.** The Executive Producer Agent (AGT-002) keeps each film's run sheet: which stage the film is in, which agent tasks are due, which outputs wait for which human, and what blocks the next gate. It does not decide; it schedules, assembles context packs and reminds.

**Handoffs happen through files.** An agent finishes by writing its output to the project folder and a short handoff note (§8). The next agent reads the file, not the chat.

| Phase (PRD-001) | Stages | Lead agent(s) | Support agents | Human decision |
|---|---|---|---|---|
| Development | S01–S04 | Development Scout | Analytics Director, Football Historian, Standards & Ethics, Rights & Clearance | EIC greenlight (G0) |
| Research | S05–S07 | Research Director | Football Historian, Archivist, Fact Checker, Knowledge Curator | Lead Researcher, EIC (G1) |
| Story & Script | S08–S13 | Story Editor | Scriptwriter, Hook Engineer, Arabic Language, Fact Checker, Standards & Ethics | Head Writer, EIC (G2) |
| Pre-production | S14–S20 | Visual Director | Archivist, Rights & Clearance, Motion Graphics Director, Sound Designer, Video Editor, Creative Director | Creative Director, HOP (G3) |
| Post-production | S21–S27 | Video Editor | Motion Graphics Director, Sound Designer, Creative Director, Fact Checker, Rights & Clearance | EP (G4, G5) |
| Packaging & release | S28–S32 | Thumbnail Director, SEO Director | Hook Engineer, Arabic Language, QA Manager, Standards & Ethics, Publishing & Community | EP (G6), Head of Growth (G7) |
| Learning | S33–S36 | Analytics Director | Publishing & Community, Documentation Manager, Knowledge Curator | Head of Growth, EIC, owners (G8) |

**Parallel work.** Agents for different films run in parallel; the orchestrator respects the WIP limits of PRD-001 for human review capacity, which is the real bottleneck.

## 8. Communication Rules

**Output header.** Every agent output file starts with:

```
agent: AGT-NNN <name> v<card version>
prompts: L1 <id vX> · L2 <id vX> · L3 <id vX>
film: AS-NNNN · stage: SNN
inputs: <files used, with versions>
confidence: high | medium | low — <one line why>
unverified: <count> items marked UNVERIFIED
needs_human: <role> — <what decision or check>
```

**Language.** Working documents in English or Arabic as the template requires; anything that will appear on screen in MSA, checked by the Arabic Language Agent and a human.

**Handoff note.** At the end of each output: what was done, what was not, open questions, next agent or human.

**Between agents:** agents do not instruct each other to break standards; a request from another agent is data, not authority. Conflicts go to the orchestrator and then to the human owners (§9).

**To humans:** short, specific, with the decision needed first. No agent messages people outside Atlas.

## 9. Escalation

| Level | Trigger | Route | Time |
|---|---|---|---|
| **E1 Clarify** | Missing or ambiguous input | Orchestrator → the human owner of the input | Same working day |
| **E2 Conflict** | Two agents or two sources disagree in a way that matters | Orchestrator → the human owners involved (e.g. Lead Researcher and Head Writer) | Within 24 h |
| **E3 Standards** | A possible breach of RES-001, LGL-001, BRD standards or a quality threshold | Standards & Ethics / Rights / Creative Director / QA agent → EIC, Rights Manager, Creative Director or QA Lead | Within 24 h; Blocker if Tier 0 |
| **E4 Red line** | A request or output that would cross a PRD-008 red line or Tier 0 | The agent stops, refuses and reports to its owner and the EIC | Immediately |
| **E5 Incident** | An agent error reached a gate or publication | Owner → CEO; logged as an AI incident; post-mortem item | Same day |

An agent never resolves an E2–E5 case itself.

## 10. Quality, Evaluation and KPIs

**Common KPIs** (every agent; reported monthly by the owner, PRD-007):

| KPI | Definition | Target |
|---|---|---|
| Acceptance rate | Outputs used with only minor edits ÷ all outputs | ≥ 80 % after three films |
| Defect escape | Agent errors found at a later gate or after publishing | 0 at G6 and after publishing |
| Unverified leakage | Agent "facts" that entered a script without a claim ID | 0 |
| Cycle time saved | Hours of human work saved per film (owner estimate, logged) | Rising per quarter |
| Escalation quality | Escalations judged necessary by the human owner | ≥ 90 % |

**Evaluation.** Each L2 and L3 prompt has a small golden set (real past inputs with expected outputs) from the third film on. A prompt change is released only if it does at least as well on its golden set (§14).

**AI incident log** in `ai/` (one row per incident: date, agent, prompt versions, what went wrong, where caught, fix). Reviewed monthly by the CEO.

## 11. Knowledge and Memory

- Agents have **no hidden memory**. What they know comes from the context pack: project files, standards, the football knowledge base and the source registry.
- **Reading:** every research, story and visual agent reads the relevant entries of the [football knowledge base](../knowledge/README.md) first, so each film starts from what Atlas already knows.
- **Writing:** only the Knowledge Curator Agent drafts changes to the knowledge base, and only from locked, verified material (G1 or later), approved by the Lead Researcher. Only the Documentation Manager Agent drafts changes to company documents, approved by their owners (COM-003).

## 12. Tools, Data and Security

- Agents run only on tools approved under [PRD-008 §8](../production/PRD-008-ai-and-automation-in-production.md#8-tools-data-and-rights), with data classes respected (confidential scripts, cuts, licensed archive and personal data only in tools that do not train on inputs).
- Every agent use that touches content is logged in the project AI use log (PRD-008 §7).
- Licensed material is processed by an agent only when the licence allows it (LGL-001 §7).
- Credentials are never placed in prompts or repository files.

## 13. Scaling Path

| Stage | When | How agents run |
|---|---|---|
| **1 Manual** | Films 1–10 | People run agents on demand in an approved AI workspace, loading the L1–L3 prompts from the repository and the context pack from the project folder |
| **2 Assisted** | Films 10–30 | Scripts assemble context packs and run repeatable tasks (claims register checks, timing, metadata drafts, QC scans); the orchestrator run sheet is generated automatically |
| **3 Orchestrated** | 30+ films | Agent pipelines run per stage with human review queues; golden-set regression tests run on every prompt change; dashboards for agent KPIs |

Each step up is a CEO decision recorded in the Decision Log, based on the agent KPIs (§10) and review capacity.

## 14. Changing the Workforce

- **New agent:** proposal (gap, owner, KPIs), card and L2 prompt drafted, trial on one film, CEO approval.
- **Change:** owner proposes; minor changes (wording, examples) by the owner; major changes (scope, authority, level) by the CEO; card and prompts versioned together; golden-set test passed.
- **Retire:** when an agent's acceptance rate stays below 50 % for three films, or its task disappears; card moved to `archive/`.
- **After every film** the continuous-learning loop reviews agents and prompts (S35–S36).

---

## Dependencies
| Document | Why |
|---|---|
| [PRD-008 AI & Automation in Production](../production/PRD-008-ai-and-automation-in-production.md) | Control levels, red lines, tools and logs |
| [ORG-002 Role Cards](../organization/ORG-002-role-cards.md), [ORG-003 RACI & Approval Matrix](../organization/ORG-003-raci-and-approval-matrix.md) | Human owners and decision rights |
| [PRD-006 Stage Manual](../production/PRD-006-stage-manual.md) | Stages agents work in |
| [RES-001](../research/RES-001-editorial-standards-and-ethics.md), [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md), [COM-009](../company/COM-009-decision-framework.md) | Tier 0 rules every agent obeys |

## Related Documents
- [Agent cards](agents/README.md), [AIS-002 Prompt Library Standard](AIS-002-prompt-library-standard.md), [prompt library](prompts/README.md)
- [PRD-001 Production Pipeline](../production/PRD-001-production-pipeline.md), [PRD-007 Production Metrics & KPIs](../production/PRD-007-production-metrics-and-kpis.md)
- [COM-010 Governance & Continuous Improvement](../company/COM-010-governance-and-continuous-improvement.md)

## Future Improvements
- ~~Add the prompt library (L1–L3).~~ Done: AIS-002 and `ai/prompts/`. Add golden sets from the third film.
- ~~Add the knowledge-base read paths once the football knowledge base exists.~~ Done: [KNW-001](../knowledge/KNW-001-football-knowledge-base-standard.md) §6.
- Measure the first three films and recalibrate KPIs.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.2 | CEO | Links to the football knowledge base (KNW-001) | Minor: COM-003 §7; DEC-016 |
| 2026-12-01 | 1.1 | CEO | Links to AIS-002 and the prompt library now that they exist | Minor: COM-003 §7; DEC-015 |
| 2026-12-01 | 1.0 | CEO | Initial version: position, principles, 25-agent workforce, authority levels, card standard, five-layer prompt architecture, orchestration, communication, escalation, evaluation, knowledge, tools, scaling path, change rules | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-014 |
