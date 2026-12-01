---
id: AIS-002
title: Prompt Library Standard
department: Executive Office
type: standard
version: 1.1
status: approved
owner: CEO
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [AIS-001, PRD-008, COM-003]
related: [PRD-007, COM-010]
tags: [ai, prompts, versioning, evaluation]
---

# AIS-002 — Prompt Library Standard

> **Purpose.** How Atlas prompts are written, identified, versioned, tested, released and retired, so that every agent run can be repeated, audited and improved. The prompt library is the agents' working code: it is controlled like code.
> **Applies to.** Everyone who writes, changes or runs an agent prompt.
> **Authority.** Level 5 standard under [AIS-001 AI Workforce Operating Model](AIS-001-ai-workforce-operating-model.md) §6. Prompts never override [PRD-008](../production/PRD-008-ai-and-automation-in-production.md) red lines or a company standard; where a prompt and a standard differ, the standard wins and the prompt is fixed.

## Contents
1. [Library Structure](#1-library-structure)
2. [Prompt File Format](#2-prompt-file-format)
3. [Writing Rules](#3-writing-rules)
4. [Versioning](#4-versioning)
5. [Testing and Golden Sets](#5-testing-and-golden-sets)
6. [Running a Prompt](#6-running-a-prompt)
7. [Security and Data](#7-security-and-data)
8. [Retiring a Prompt](#8-retiring-a-prompt)

---

## 1. Library Structure

```text
ai/prompts/
  README.md                 index of every prompt
  core/                     L1 constitution (one prompt)
  workspace/                master prompts for single-workspace use (e.g. a custom GPT or Claude Project); always loaded after L1
  agents/                   L2 role prompts (one per agent card)
  research/                 L3 task prompts, by department
  verification/
  storytelling/
  writing/
  motion-graphics/
  editing/
  sound/
  thumbnail/
  seo/
  publishing/
  analytics/
  qa/
```

- **IDs:** `PRM-NNN`, issued in sequence via the [prompts index](prompts/README.md) and the [Document Register](../company/COM-004-document-register.md) §11a. File names `PRM-NNN-short-title.md` (COM-003 §4).
- **Layers:** L1 constitution, L2 role, L3 task (AIS-001 §6). L4 context packs and L5 output contracts are not stored as prompts: L4 is assembled per run from the repository; L5 is the template a task names.
- **One owner per prompt:** the human owner of the agent that runs it. The L1 constitution is owned by the CEO.
- A new department folder is created only when it holds its first prompt, with the CEO's approval.

## 2. Prompt File Format

Every prompt file has the COM-003 frontmatter with `type: prompt`, plus three fields:

```yaml
layer: L3                     # L1 | L2 | L3
agents: [AGT-008]             # agents that run it
stages: [S13, S27]            # stages it is used in (or "all")
```

Body, in this order:

| Section | Content |
|---|---|
| Header table | Version, owner, layer, agents, stages, golden-set status |
| 1. Purpose | What the prompt achieves and why it exists, in two or three sentences |
| 2. Inputs | Each input file or field, required or optional, and where it comes from |
| 3. Outputs | The file, template and location the run produces; the output header (AIS-001 §8) |
| 4. Expected Quality | Measurable bar for an acceptable output, and what makes a run fail |
| 5. Prompt | The prompt text in one ` ```text ` block, with `{{placeholders}}` for inputs |
| 6. Test | Golden-set location and result, or "not yet (from the third film)" |
| Dependencies, Revision History | As COM-003 |

## 3. Writing Rules

1. **Role, task, context, contract, check.** Every L3 prompt states the task, names the inputs it receives, names the template to fill, and ends with a self-check the agent runs before returning.
2. **Standards by reference, not by copy.** Quote the rule numbers (e.g. RES-006 §3) and let the context pack carry the text, so prompts do not drift from the standards.
3. **Say what not to do.** Each prompt names the refusals that matter for its task (for example "never write narration", "never mark a claim verified").
4. **Uncertainty is explicit.** Every prompt requires `UNVERIFIED` marks, confidence levels and the `needs_human` line.
5. **One job per L3 prompt.** A prompt produces one output at one stage for one owner; if its parts run at different stages or for different owners, split it.
6. **Model-neutral.** No reliance on one vendor's hidden features; tool use is described in plain words.
7. **Language:** prompt instructions in English; any text meant for screen in MSA, with the Arabic Language Agent check named in the contract.
8. **Short beats long.** If a rule does not change the output, delete it.
9. **Write when it repeats.** An L3 prompt is written when a task has run, or is certain to run, on two films; until then the agent card lists it as planned. Every agent has its L1 and L2 from day one.

## 4. Versioning

Prompts follow COM-003 §7 with these meanings:

| Change | Version | Approval | Test |
|---|---|---|---|
| Typos, formatting, comments outside the prompt block | `x.y → x.y+1` | Owner | None |
| Any change inside the prompt block that keeps scope and output contract | `x.y → x.y+1` | Owner | Golden set (when it exists) must score at least as well |
| Change of scope, authority, output contract or the L1 constitution | `x.y → x+1.0` | CEO | Golden set plus one supervised live run |

- A run always names the version it used (AIS-001 §8 header). Old versions stay recoverable from Git history; they are never edited in place.
- An L2 role prompt changes with its agent card: a major card change means a major prompt change.
- Changes come from the continuous-learning loop (S35–S36), AI incidents and owner observations, logged in the revision history with the film or incident that caused them.

## 5. Testing and Golden Sets

- From the third film, each L2 and L3 prompt gets a **golden set**: 3–10 real past inputs with the accepted human-corrected output and a short scoring rubric drawn from section 4 of the prompt.
- Golden sets live in `ai/evals/PRM-NNN/` (created with the first set); confidential material stays in the approved store and is referenced, not copied.
- **Score:** the owner (or, from scaling stage 2, a script) compares new outputs with the golden outputs on the rubric. A change is released only if it does not score lower on any rubric line that is marked critical (truth, rights, red lines).
- Results are recorded in section 6 of the prompt and in the revision history.

## 6. Running a Prompt

1. Load L1, the agent's L2 and the task's L3 from `main` (never an edited copy).
2. Assemble the L4 context pack: the inputs the L3 prompt names, latest approved versions.
3. Run; the output starts with the AIS-001 §8 header naming the three prompt versions.
4. A human owner reviews the output before use (level B) or spot-checks it (level A, as PRD-008 §2 allows).
5. Log the use in the project AI use log (PRD-008 §7).

A prompt changed during a run ("just this once") makes the output unusable in production until the change is versioned and released.

## 7. Security and Data

- No credentials, API keys, personal contact details or confidential project content in any prompt file.
- Prompts run only in tools approved under PRD-008 §8, respecting data classes.
- Prompts that process licensed material name the licence check (LGL-001 §7) as a precondition.

## 8. Retiring a Prompt

A prompt is archived when its task disappears, its agent retires or a new prompt replaces it. The file moves to `archive/` with `status: archived` and `superseded_by`; its ID is never reused.

---

## Dependencies
| Document | Why |
|---|---|
| [AIS-001 AI Workforce Operating Model](AIS-001-ai-workforce-operating-model.md) | Prompt layers, output header, KPIs |
| [PRD-008 AI & Automation in Production](../production/PRD-008-ai-and-automation-in-production.md) | Red lines, tools, AI use log |
| [COM-003 Documentation Standard](../company/COM-003-documentation-standard.md) | IDs, frontmatter, versioning |

## Related Documents
- [Prompt index](prompts/README.md)
- [PRD-007 Production Metrics & KPIs](../production/PRD-007-production-metrics-and-kpis.md)
- [COM-010 Governance & Continuous Improvement](../company/COM-010-governance-and-continuous-improvement.md)

## Future Improvements
- Automate golden-set scoring at scaling stage 2 (AIS-001 §13).
- Add a prompt change-impact report (which agents and films use a prompt).

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.1 | CEO | §1: `workspace/` folder for master prompts used in a single AI workspace (PRM-043) | Minor: COM-003 §7; DEC-020 |
| 2026-12-01 | 1.0 | CEO | Initial version: library structure, file format, writing rules, versioning, golden sets, running, security, retirement | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-015 |
