---
id: README
title: Atlas Studios OS — Homepage
department: Company
type: readme
version: 2.5
status: approved
owner: CEO
approver: CEO
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [COM-001, COM-003]
related: [COM-002, COM-004]
tags: [readme, homepage]
---

# Atlas Studios OS

**The operating system of Atlas Studios (أطلس ستوديوز)**, a premium media company producing Arabic-language football documentaries.

> **Quality** before quantity · **Truth** before speed · **Story** before information · **Emotion** before statistics · **History** before opinion · **Professionalism** before convenience
>
> *Views are important. Trust is more important.*

**Repository v1.4** (architecture frozen 2026-11-30; `ai/`, prompt library, `knowledge/` and `tools/` added 2026-12-01) · [Changelog](CHANGELOG.md) · [Document Register](company/COM-004-document-register.md)

## Contents
1. [What Atlas Studios Is](#1-what-atlas-studios-is)
2. [Repository Philosophy](#2-repository-philosophy)
3. [Navigation Guide](#3-navigation-guide)
4. [Folder Structure](#4-folder-structure)
5. [Documentation Standards](#5-documentation-standards)
6. [Document Lifecycle](#6-document-lifecycle)
7. [Versioning System](#7-versioning-system)
8. [Contribution Workflow](#8-contribution-workflow)
9. [Build Status](#9-build-status)
10. [Using This Repository](#10-using-this-repository)
11. [Confidentiality](#11-confidentiality)

---

## 1. What Atlas Studios Is

| | |
|---|---|
| **What we make** | Story-driven football documentaries made to the craft standard of Netflix, HBO and Prime, optimised for YouTube |
| **Primary markets** | Saudi Arabia · UAE · Kuwait · Qatar · Bahrain · Oman |
| **Secondary markets** | All Arabic-speaking audiences |
| **Language** | Modern Standard Arabic (الفصحى) |
| **Mission** | Create the definitive Arabic football documentary brand |

We are a documentary **studio**, not a highlights or opinion channel. Full statement: [COM-001 Charter](company/COM-001-charter.md).

## 2. Repository Philosophy

This repository *is* the company. If a rule, process or decision is not here, it is not company policy.

1. **One source of truth.** Every rule lives in one document; everything else links to it.
2. **Purpose over volume.** A document exists only if someone uses it to decide or to do. We never write documents to increase the count.
3. **Every folder and every document has an owner role.**
4. **Built to last years.** Permanent IDs, stable folders, nothing deleted, every change traceable.
5. **Built one document at a time.** Write, review, refine, commit, then continue.
6. **Paper here, media elsewhere.** Git holds documents and small brand assets. Footage, audio and project files live on the shared drive.

## 3. Navigation Guide

**New to Atlas Studios?** Read in this order:

| # | Document | Why | Time |
|---|---|---|---|
| 1 | [COM-001 Charter](company/COM-001-charter.md) | Mission, values, promises, what we never do | 10 min |
| 2 | [COM-002 Operating System](company/COM-002-operating-system.md) | Cadence, decision levels, escalation | 15 min |
| 3 | [ORG-001 Departments & Organization](organization/ORG-001-departments-and-organization.md) | Departments, hierarchy, who decides what | 25 min |
| 4 | [ORG-002 Role Cards](organization/ORG-002-role-cards.md) | Your role: duties, authority, escalation | 10 min |
| 5 | [COM-003 Documentation Standard](company/COM-003-documentation-standard.md) | How every document is written and changed | 20 min |

**I want to…**

| I want to… | Go to |
|---|---|
| Understand why we make the choices we make | [Charter](company/COM-001-charter.md) |
| Know who decides or approves something | [ORG-003 RACI & Approval Matrix](organization/ORG-003-raci-and-approval-matrix.md) |
| Weigh truth vs story vs data in a decision | [COM-009 Decision Framework](company/COM-009-decision-framework.md) |
| Run a review, give feedback or resolve a disagreement | [ORG-004 Communication & Collaboration](organization/ORG-004-communication-and-collaboration.md) |
| Escalate a problem | [Operating System §7](company/COM-002-operating-system.md#7-escalation) |
| Propose an improvement | [COM-010 Governance & Continuous Improvement](company/COM-010-governance-and-continuous-improvement.md#5-atlas-improvement-proposals-aip) |
| Find any document, its owner or status | [Document Register](company/COM-004-document-register.md) |
| Write or change a document | [Documentation Standard](company/COM-003-documentation-standard.md) · [TPL-001 template](templates/documents/TPL-001-document-template.md) |
| Start a new documentary | [`templates/project/`](templates/project/AS-0000-template/README.md) · [projects/](projects/README.md) |
| Check editorial and fact-checking rules | [`research/`](research/README.md) |
| Write a story or script | [`storytelling/`](storytelling/README.md) |
| Follow the production steps and gates | [`production/`](production/README.md) |
| Edit, animate, mix or grade | [`post-production/`](post-production/README.md) |
| Use the logo, fonts or overlays | [`brand/`](brand/README.md) · [`assets/`](assets/README.md) |
| Publish, package or measure a film | [`distribution/`](distribution/README.md) |
| Check if we can use a clip, image or track | [`legal/`](legal/README.md) |
| Look up what Atlas already knows about a player, club, match or era | [`knowledge/`](knowledge/README.md) |
| Run or configure an AI agent | [`ai/`](ai/README.md) · [AIS-001 AI Workforce Operating Model](ai/AIS-001-ai-workforce-operating-model.md) |
| Handle money, hiring, freelancers or tools | [`operations/`](operations/README.md) |

## 4. Folder Structure

| Folder | Code | Contains | Owner |
|---|---|---|---|
| [`company/`](company/README.md) | COM | Charter, operating system, standard, register, decision log, strategy, policies | CEO |
| [`organization/`](organization/README.md) | ORG | Departments, role cards, RACI & approvals, communication system | CEO |
| [`operations/`](operations/README.md) | OPS | Finance, hiring, freelancers, tools, security | Operations Manager |
| [`research/`](research/README.md) | RES | Editorial standards & ethics, fact-checking, sources, corrections | Editor-in-Chief |
| [`storytelling/`](storytelling/README.md) | STY | Idea evaluation, story structure, scriptwriting, Arabic style | Editor-in-Chief |
| [`production/`](production/README.md) | PRD | Pipeline & gates, review & approval, QC, voiceover, sourcing | Head of Production |
| [`post-production/`](post-production/README.md) | PST | Editing, motion, sound & music, colour & delivery | Head of Production |
| [`brand/`](brand/README.md) | BRD | Brand bible, visual and sonic identity | Creative Director |
| [`distribution/`](distribution/README.md) | DST | Packaging, publishing, Shorts & social, community, analytics | Head of Growth |
| [`legal/`](legal/README.md) | LGL | Copyright & fair use, licences, contracts | Rights Manager |
| [`assets/`](assets/README.md) | — | Approved logos, fonts, icons, overlays, LUTs, templates | Creative Director |
| [`templates/`](templates/README.md) | TPL/CHK | Document templates, checklists, project skeleton | Process owners |
| [`projects/`](projects/README.md) | AS | One folder per film (documents only) | Head of Production |
| [`knowledge/`](knowledge/README.md) | KNW | Football knowledge base: players, clubs, matches, eras and more | Editor-in-Chief |
| [`ai/`](ai/README.md) | AIS/AGT/PRM | AI workforce: operating model, agent cards, [prompt library](ai/prompts/README.md) | CEO |
| [`tools/`](tools/README.md) | — | Production scripts (e.g. the AI workspace pack builder) | Head of Production |
| [`archive/`](archive/README.md) | — | Archived documents | CEO |

Every folder has its own README with what belongs there and an index. Owners are enforced in [`.github/CODEOWNERS`](.github/CODEOWNERS).

## 5. Documentation Standards

Summary only; the rules are in [COM-003](company/COM-003-documentation-standard.md).

- **File names:** `CODE-NNN-short-title.md`, e.g. `PRD-001-production-pipeline.md`. The ID is permanent.
- **Frontmatter:** id, title, department, type, version, status, owner, approver, review dates, dependencies, related documents.
- **Structure:** H1 title → purpose → contents → numbered sections → Dependencies → Related Documents → Future Improvements → Revision History.
- **Links:** relative Markdown links (work on GitHub and in Obsidian). Planned documents are cited by ID.
- **Hierarchy:** Charter › Operating System & Standard › Policies › Processes & Manuals › Standards, Templates & Checklists. Lower levels never contradict higher ones.

## 6. Document Lifecycle

```
Draft ──► Review ──► Approved ──► (minor / major updates) ──► Archived
```

| Status | Meaning |
|---|---|
| **Draft** | Being written; not policy |
| **Review** | Complete; waiting for reviewers and approver |
| **Approved** | In force; must be followed |
| **Archived** | No longer in force; kept in [`archive/`](archive/README.md) |

## 7. Versioning System

| What | Format | Rule |
|---|---|---|
| **Documents** | `MAJOR.MINOR` | `0.x` drafts; `1.0` on approval; minor = no change to what anyone does; major = changes what someone does, decides or checks |
| **Repository architecture** | `vMAJOR.MINOR`, Git tag + [CHANGELOG](CHANGELOG.md) | Minor = new folder or document type; major = renaming/moving folders or changing the naming scheme |
| **Projects** | `AS-NNNN` | Permanent, never reused |

Since v1.0 the architecture is frozen: structural changes need a written reason, CEO approval (Founder for major), a CHANGELOG entry and backward-compatible stubs at old paths.

## 8. Contribution Workflow

1. **Find the owner** in the document's frontmatter or the folder README.
2. **Reserve an ID** in the [Document Register](company/COM-004-document-register.md) if the document is new.
3. **Branch:** `doc/CODE-NNN-short-description` (structure: `repo/…`, films: `film/AS-NNNN`).
4. **Write to the standard**, starting from [TPL-001](templates/documents/TPL-001-document-template.md). Update version, review date and Revision History.
5. **Check the change group** (COM-003 §14).
6. **Commit:** `<Verb> <ID> <Title> v<version>`, e.g. `Update PRD-001 Production Pipeline v1.2`. One document per commit.
7. **Open a pull request** using the template; CODEOWNERS review it, the approver merges it.
8. **Major change?** Add a Decision Log entry and announce it to the team.

## 9. Build Status

The company is built in four phases, one document at a time.

| Phase | Goal | Status |
|---|---|---|
| 1. Foundation | The company can make decisions | In progress |
| 2. Craft | The company can make one excellent film | Not started |
| 3. Audience | The company can grow | Not started |
| 4. Business | The company can last ten years | Not started |

Live status of every document: [Document Register](company/COM-004-document-register.md).

## 10. Using This Repository

- **GitHub:** browse and read; all links work.
- **Obsidian (recommended for daily work):** clone and open the folder as a vault. In *Settings → Files & links*, turn **Use [[Wikilinks]]** off and set **New link format** to **Relative path to file**.
- **Large brand files** need Git LFS installed (see `.gitattributes`). Media never goes in Git.

## 11. Confidentiality

This repository is **private** and holds internal company information. Do not share documents outside Atlas Studios without CEO approval.

---

## Dependencies
| Document | Why |
|---|---|
| [COM-001 Charter](company/COM-001-charter.md) | Mission, markets and philosophy in §1–2 |
| [COM-003 Documentation Standard](company/COM-003-documentation-standard.md) | Rules summarised in §4–8 |

## Related Documents
- [COM-002 Operating System](company/COM-002-operating-system.md)
- [COM-004 Document Register](company/COM-004-document-register.md)
- [CHANGELOG](CHANGELOG.md)

## Future Improvements
- Add an Arabic summary of §1–3 for Arabic-speaking staff.
- Add status badges once automated checks (frontmatter, links, overdue reviews) run in GitHub Actions.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 2.5 | CEO | Repository v1.4: `tools/` in folder table | Pilot film AS-0001 approved by the Founder (2026-12-01) |
| 2026-12-01 | 2.4 | CEO | Repository v1.3: `knowledge/` in navigation and folder table | DEC-016 |
| 2026-12-01 | 2.3 | CEO | Repository v1.2: prompt library link | DEC-015 |
| 2026-12-01 | 2.2 | CEO | Repository v1.1: `ai/` folder in navigation and folder table | DEC-014 |
| 2026-11-30 | 2.1 | CEO | Navigation updated for ORG-001 to ORG-004, COM-009, COM-010; sixth priority added to tagline | Organizational blueprint (DEC-007) |
| 2026-11-30 | 2.0 | CEO | Redesigned as the company homepage: philosophy, navigation guide by task, folder owners and codes, standards summary, lifecycle, document and repository versioning, contribution workflow; removed duplicated progress table (now in COM-004) | Repository audit v1 and Founder brief; new structure for Repository v1.0 |
| 2026-11-30 | 1.0 | CEO | Full front page | Founder asked for README first |
| 2026-11-30 | 0.1 | CEO | Short folder overview | Initial reorganization |
