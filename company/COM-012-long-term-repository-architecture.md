---
id: COM-012
title: Long-Term Repository Architecture Roadmap
department: Executive Office
type: process
version: 1.0
status: approved
owner: CEO
approver: CEO
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-06-01
depends_on: [COM-003, KNW-001, AIS-001, AIS-002, BRD-007]
related: [COM-005, COM-010, PRD-001]
tags: [roadmap, architecture, repositories, scaling]
---

# COM-012 — Long-Term Repository Architecture Roadmap

> **Purpose.** The agreed long-term shape of Atlas Studios' repositories, when to move to it and how, so that the work done now stays simple and the move later is cheap. **This is a roadmap, not an instruction: nothing in §2 is implemented until the CEO records a decision under §4.**
> **Applies to.** The CEO, the Knowledge & Asset Manager and every folder owner when they create structure.
> **Authority.** Recorded under the Founder brief "Execution System & Long-Term Architecture" (2026-12-01): *remain inside the current repository until about 20–30 documentaries; optimise for simplicity now and scalability later.* Repository changes follow [COM-003 §18](COM-003-documentation-standard.md#18-repository-versioning--backward-compatibility).

## Contents
1. [Today: One Repository](#1-today-one-repository)
2. [Target: Three Repositories](#2-target-three-repositories)
3. [Rules That Keep the Split Cheap](#3-rules-that-keep-the-split-cheap)
4. [When to Split](#4-when-to-split)
5. [How to Split](#5-how-to-split)
6. [Risks](#6-risks)

---

## 1. Today: One Repository

Everything lives in `atlas-studios-os`: company documents, standards, templates, the AI workforce (`ai/`), the football knowledge base (`knowledge/`), brand assets (`assets/`) and the film folders (`projects/`). One place to search, one history, one review flow. At our size this is the fastest and safest choice.

## 2. Target: Three Repositories

| Repository | Holds | Main users | Owner |
|---|---|---|---|
| `atlas-studios-os` | Company, organization, operations, standards and manuals, templates, AI workforce and prompts, brand assets register | Staff and leaders | CEO |
| `atlas-football-knowledge` | The football knowledge base (`knowledge/`), with the Source Registry data and the myth file if their owners agree | Researchers, writers, AI agents; possibly partners later | Editor-in-Chief |
| `atlas-productions` | One folder per film: `AS-0001-pablo-aimar/`, `AS-0002-…/` with the project skeleton | Film teams, including freelancers | Head of Production |

**Folder names in `atlas-productions` keep the permanent film ID** (`AS-0001-pablo-aimar`, not `001-pablo-aimar`): the ID is referenced from claims, clearance logs, knowledge entries and prompts (COM-003 §4.3), and a shorter prefix would break those references.

## 3. Rules That Keep the Split Cheap

These apply **now**, so that moving later is a copy, not a rewrite:

| Rule | Where it is already required |
|---|---|
| Knowledge entries link only inside `knowledge/`; company documents are cited by ID in plain text; films are cited by `AS-NNNN` and claim ID, never by path | KNW-001 §11 |
| Film folders contain documents only and refer to standards by ID; media lives on the shared drive | COM-003 §4.3, `projects/` README |
| Prompts are loaded by ID and version; context packs name inputs by ID | AIS-001 §6, AIS-002 §6 |
| Brand assets are indexed by `LIB-` ID; heavy files already live outside Git | BRD-007 §1, §8 |
| Every ID scheme is permanent and global (`COM-`, `KB-`, `PRM-`, `AS-`, `LIB-`) | COM-003 §4 |

## 4. When to Split

The CEO reviews these triggers at each quarterly planning. A split happens when **any one** is met, and is recorded in the Decision Log (COM-005) as a major repository change (Repository v2.0).

| Trigger | Repository affected |
|---|---|
| About 20–30 films published (the Founder's planning point) | All three |
| The first freelancer or external partner needs repository access to film material (audit recommendation R12: they must never see company finance, contracts or strategy) | `atlas-productions` first, even if earlier than 20 films |
| The knowledge base is to be shared outside Atlas (partner, licensing, public product) | `atlas-football-knowledge` |
| Repository size or search speed hurts daily work (e.g. clone > 1 GB, or searches routinely return film noise) | The heaviest part |
| Different review rhythms clash (knowledge edits daily, standards quarterly) | `atlas-football-knowledge` |

Until a trigger is met, **do not split**. A split made early costs more in links, permissions and habits than it saves.

## 5. How to Split

When the decision is recorded:

1. **Freeze** the affected folders for one working day; tag the last single-repository state (`v-mono-final`).
2. **Extract with history** (e.g. `git filter-repo --path knowledge/`) into the new private repository, so every entry keeps its history.
3. **Replace links** that crossed the boundary with ID references and a short "where to find it" line; run the link check in all repositories.
4. **Set ownership:** README, CODEOWNERS and access per repository; freelancers get `atlas-productions` only.
5. **Point the agents:** update context-pack paths in AIS-001 §11 and the prompts that load knowledge or project files (major prompt versions under AIS-002 §4).
6. **Update the standards:** COM-003 §2 folder table, COM-004 register sections, CHANGELOG (v2.0), README homepage.
7. **Verify** on one live film end to end (research read pack, script claim IDs, clearance log, post-mortem, knowledge update) before closing the change.

## 6. Risks

| Risk | Mitigation |
|---|---|
| Broken references between repositories | ID-only references (§3); link check in each repository |
| Knowledge and films drift apart | Knowledge updates stay a G8 pass line (CHK-009); the six-way check in COM-011 |
| Agents load stale context | Context packs name repository and version; AIS-001 header records inputs |
| Freelancers see too much | Split `atlas-productions` at the first freelancer, not later |
| Split too early | Triggers in §4 only; quarterly review |

---

## Dependencies
| Document | Why |
|---|---|
| [COM-003 Documentation Standard](COM-003-documentation-standard.md) | IDs, folders, repository versioning |
| [KNW-001 Football Knowledge Base Standard](../knowledge/KNW-001-football-knowledge-base-standard.md) | Portability of the knowledge base |
| [AIS-001 AI Workforce Operating Model](../ai/AIS-001-ai-workforce-operating-model.md), [AIS-002 Prompt Library Standard](../ai/AIS-002-prompt-library-standard.md) | Context packs and prompt loading |
| [BRD-007 Asset Library Standard](../brand/BRD-007-asset-library-standard.md) | Asset tiers |

## Related Documents
- [COM-005 Decision Log](COM-005-decision-log.md), [COM-010 Governance & Continuous Improvement](COM-010-governance-and-continuous-improvement.md)
- [CHANGELOG](../CHANGELOG.md)

## Future Improvements
- Add measured repository size and search times to the quarterly review once the first ten films exist.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version: target three-repository architecture, rules that keep the split cheap, triggers, migration steps, risks; roadmap only | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-019 |
