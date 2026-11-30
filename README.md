---
id: ATL-README
title: Atlas Studios OS — Repository Front Page
version: 1.0
status: approved
owner: CEO
approver: CEO
created: 2026-11-30
last_reviewed: 2026-11-30
next_review: 2027-03-01
depends_on: [ATL-00.1, ATL-00.2]
related: [ATL-00]
tags: [atlas-studios, readme]
---

# Atlas Studios OS

**The operating system of Atlas Studios (أطلس ستوديوز)**: the permanent knowledge base for a premium media company producing Arabic-language football documentaries.

> **Quality** before quantity · **Truth** before speed · **Story** before information · **Emotion** before statistics · **History** before opinion
>
> *Views are important. Trust is more important.*

Everything Atlas Studios does is defined here: why we exist, how we are organised, how a film moves from idea to publish, the standards it must meet, and the templates and checklists people use every day. If it is not in this repository, it is not company policy.

## Table of Contents
1. [About Atlas Studios](#1-about-atlas-studios)
2. [Start Here](#2-start-here)
3. [Repository Structure](#3-repository-structure)
4. [Document Hierarchy](#4-document-hierarchy)
5. [How Documents Work](#5-how-documents-work)
6. [Build Status & Roadmap](#6-build-status--roadmap)
7. [How to Contribute](#7-how-to-contribute)
8. [Using This Repository](#8-using-this-repository)
9. [Confidentiality](#9-confidentiality)

---

## 1. About Atlas Studios

| | |
|---|---|
| **What we make** | Story-driven football documentaries, built to the craft standard of Netflix, HBO and Prime, optimised for YouTube |
| **Primary markets** | Saudi Arabia · UAE · Kuwait · Qatar · Bahrain · Oman |
| **Secondary markets** | All Arabic-speaking audiences |
| **Language** | Modern Standard Arabic (الفصحى) |
| **Mission** | Create the definitive Arabic football documentary brand |

Full statement: [Charter](company/00.1%20-%20Company%20-%20Charter.md).

## 2. Start Here

New to Atlas Studios? Read these in order:

| # | Document | Why read it | Time |
|---|---|---|---|
| 1 | [Charter](company/00.1%20-%20Company%20-%20Charter.md) | Mission, values, promises, what we never do | 10 min |
| 2 | [Operating System](company/00%20-%20Company%20-%20Operating%20System.md) | How the company runs: cadence, decisions, escalation | 15 min |
| 3 | [Knowledge Base Governance](company/00.2%20-%20Company%20-%20Knowledge%20Base%20Governance.md) | How documents are written, versioned and approved; full document register | 15 min |
| 4 | Departments & Organization *(planned)* | Who does what | — |
| 5 | Production Pipeline *(planned)* | How a film is made, gate by gate | — |

## 3. Repository Structure

```
atlas-studios-os/
├─ README.md        You are here
├─ company/         Charter, operating system, governance, decision log, strategy, finance, sponsorship
├─ departments/     Organization, role cards, RACI, hiring, freelancers, tools, security
├─ research/        Editorial standards & ethics, research & fact-checking, source registry, corrections
├─ storytelling/    Idea evaluation, story structure, scriptwriting, Arabic style guide
├─ production/      Production pipeline, voiceover, footage sourcing, review & approval, final QC
├─ visual/          Brand bible, visual identity & motion, colour & delivery, sonic identity
├─ editing/         Editing manual; sound, music & mix
├─ youtube/         Titles & thumbnails, publishing, Shorts & social, community, KPIs, post-mortems
├─ legal/           Copyright & fair use, licence register, contracts & releases
├─ templates/       Blank templates (TPL-*); checklists/ holds gate and QC checklists (CHK-*)
├─ projects/        One folder per film: AS-YYYY-NNN - Working Title/
└─ archive/         Deprecated documents (never deleted)
```

Which document lives in which folder is defined in [Governance §2](company/00.2%20-%20Company%20-%20Knowledge%20Base%20Governance.md#2-knowledge-base-structure).

## 4. Document Hierarchy

A lower level may never contradict a higher one.

| Level | Documents |
|---|---|
| **1** | Charter |
| **2** | Operating System · Knowledge Base Governance |
| **3 — Policies** | Editorial Standards & Ethics · Brand Bible · Copyright & Fair Use · Sponsorship & Brand Safety |
| **4 — Processes & manuals** | Organization & RACI · Production Pipeline · Review & Approval · craft manuals |
| **5 — Tools** | Standards, templates, checklists |

## 5. How Documents Work

Every document follows the standard in [Governance](company/00.2%20-%20Company%20-%20Knowledge%20Base%20Governance.md):

- **File name:** `NN.x - Domain - Title.md`, permanent ID `ATL-NN.x`
- **Frontmatter:** id, title, version, status, owner, approver, review dates, dependencies, related documents
- **Footer:** Dependencies · Related Documents · Future Improvements · Revision History
- **Versions:** `0.x` draft → `1.0` approved; minor (`1.1`) for clarifications, major (`2.0`) for changes to how people work
- **Status:** `draft` → `in-review` → `approved` → `deprecated` (moved to `archive/`)

## 6. Build Status & Roadmap

Atlas Studios is built **one document at a time**: write, review, refine, commit, then continue.

| Phase | Goal | Status |
|---|---|---|
| **1. Foundation** | The company can make decisions | In progress |
| 2. Craft | The company can make one excellent film | Not started |
| 3. Audience | The company can grow | Not started |
| 4. Business | The company can last ten years | Not started |

**Phase 1 progress**

| ID | Document | Status | Version |
|---|---|---|---|
| ATL-00.2 | [Knowledge Base Governance](company/00.2%20-%20Company%20-%20Knowledge%20Base%20Governance.md) | approved | 1.1 |
| ATL-00.1 | [Charter](company/00.1%20-%20Company%20-%20Charter.md) | approved | 1.0 |
| ATL-00 | [Operating System](company/00%20-%20Company%20-%20Operating%20System.md) | approved | 1.0 |
| ATL-01 / 01.1 / 01.2 | Organization, Role Cards, RACI & Approval Matrix | planned | — |
| ATL-03 | Editorial Standards & Ethics | planned | — |
| ATL-12 | Copyright & Fair Use Manual | planned | — |
| ATL-07 / ATL-09 | Production Pipeline, Review & Approval, gate checklists | planned | — |

The complete list of planned documents is the [Document Register](company/00.2%20-%20Company%20-%20Knowledge%20Base%20Governance.md#14-document-register).

## 7. How to Contribute

1. **Find the owner.** Every document names an owner role in its frontmatter. Changes go through them.
2. **Branch.** Create a branch named `doc/ATL-NN-short-description`.
3. **Edit to the standard.** Update `version`, `last_reviewed` and add a Revision History line (date, version, author, change, reason).
4. **Check the change group.** If the document belongs to a change group (Governance §7), check the other documents in the group.
5. **Open a pull request** with: what changed, why, which documents were checked. The document's approver merges it.
6. **Major changes** are also recorded in the Decision Log (ATL-00.3).

Commit messages: `Add|Update|Rewrite|Deprecate <ID> <Title> v<version>`, e.g. `Update ATL-07 Production Pipeline v1.2`.

## 8. Using This Repository

- **On GitHub:** browse and read; links work from this page.
- **In Obsidian (recommended for daily use):** clone the repository and open the folder as a vault. Documents link to each other with `[[wikilinks]]`, which Obsidian resolves; GitHub shows them as plain text.
- **Footage and large media never go in this repository.** They live on the shared drive (see Tools, Files & Asset Management, ATL-15).

## 9. Confidentiality

This repository is **private** and contains internal company information. Do not share documents outside Atlas Studios without CEO approval. Public-facing text (for example, the audience promises) will be published separately.

---

## Dependencies
| Document | Why |
|---|---|
| [Charter](company/00.1%20-%20Company%20-%20Charter.md) | Mission, markets and philosophy summarised in §1 |
| [Knowledge Base Governance](company/00.2%20-%20Company%20-%20Knowledge%20Base%20Governance.md) | Structure, hierarchy, document standard and register summarised in §3–§6 |

## Related Documents
- [Operating System](company/00%20-%20Company%20-%20Operating%20System.md)

## Future Improvements
- Update the Phase 1 progress table each time a document is approved (part of every document commit).
- Add a pull-request template (`.github/pull_request_template.md`) with the change-group check.
- Add an automated check that flags documents past their `next_review` date.
- Add an Arabic summary of §1 and §2 for Arabic-speaking staff.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-11-30 | 1.0 | CEO | Full front page: about, start-here path, structure, hierarchy, document standard, build status, contribution workflow, Obsidian/GitHub usage, confidentiality. GitHub-compatible links | Founder asked for README first; it is the entry point for every new team member |
| 2026-11-30 | 0.1 | CEO | Short folder overview | Initial reorganization |
