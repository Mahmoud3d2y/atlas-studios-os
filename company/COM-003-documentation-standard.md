---
id: COM-003
title: Documentation Standard
department: Company
type: standard
version: 1.6
status: approved
owner: CEO
approver: Founder
created: 2026-11-30
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [COM-001]
related: [COM-002, COM-004, COM-005]
tags: [documentation, standard, governance]
---

# COM-003 — Documentation Standard

> **Purpose.** The mandatory standard for every document, template, checklist, folder and project in the Atlas Studios repository. It defines how documents are named, identified, structured, formatted, linked, versioned, owned, reviewed and changed.
> **Applies to.** Everyone who creates or edits anything in `atlas-studios-os`: staff, freelancers and automated tools.
> **Authority.** Level 2. Only the [Charter](COM-001-charter.md) outranks it. A document that does not follow this standard cannot be approved.

## Contents
1. [Principles](#1-principles)
2. [Repository Structure & Folder Ownership](#2-repository-structure--folder-ownership)
3. [Document Types](#3-document-types)
4. [Document IDs & File Naming](#4-document-ids--file-naming)
5. [Frontmatter](#5-frontmatter)
6. [Status Labels & Lifecycle](#6-status-labels--lifecycle)
7. [Version Numbering](#7-version-numbering)
8. [Ownership & Approval](#8-ownership--approval)
9. [Document Hierarchy](#9-document-hierarchy)
10. [Required Document Structure](#10-required-document-structure)
11. [Markdown Conventions](#11-markdown-conventions)
12. [Writing & Formatting Rules](#12-writing--formatting-rules)
13. [Cross-Referencing](#13-cross-referencing)
14. [Dependencies & Change Groups](#14-dependencies--change-groups)
15. [Review Schedule](#15-review-schedule)
16. [Revision History](#16-revision-history)
17. [Git Workflow](#17-git-workflow)
18. [Repository Versioning & Backward Compatibility](#18-repository-versioning--backward-compatibility)
19. [Compliance Checklist](#19-compliance-checklist)
20. [Master Document Template](#20-master-document-template)

---

## 1. Principles

1. **One source of truth.** Every rule lives in exactly one document. Others link to it; they never restate it.
2. **Every document has a purpose.** A document exists only if someone uses it to decide or to do. No document is created to increase the count.
3. **Every document and every folder has one owner role.**
4. **Written beats remembered.** A process or decision that is not written down does not exist.
5. **Every change is traceable:** version, date, author, reason.
6. **Nothing is deleted.** Retired documents are archived.
7. **Consistency over personal style.** Two documents on different subjects should look like they were written by the same company.

## 2. Repository Structure & Folder Ownership

| Folder | Code | Contains | Owner role |
|---|---|---|---|
| `company/` | COM | Charter, operating system, documentation standard, register, decision log, strategy, glossary, sponsorship policy | CEO |
| `organization/` | ORG | Departments, role cards, RACI & approval matrix | CEO |
| `operations/` | OPS | Finance & budgeting, hiring, freelancers, tools, security, vendors | Operations Manager |
| `research/` | RES | Editorial standards & ethics, research & fact-checking, source registry, corrections | Editor-in-Chief |
| `storytelling/` | STY | Idea evaluation, story structure, scriptwriting, Arabic style guide | Editor-in-Chief |
| `production/` | PRD | Production pipeline & stage gates, review & approval, final QC, voiceover, footage sourcing | Head of Production |
| `post-production/` | PST | Editing, motion graphics, sound & mix, colour & delivery | Head of Production |
| `brand/` | BRD | Brand bible, visual identity, sonic identity | Creative Director |
| `distribution/` | DST | Packaging, publishing, Shorts & social, community, KPIs, post-mortems | Head of Growth |
| `legal/` | LGL | Copyright & fair use, licence register, contracts & releases | Rights Manager |
| `assets/` | — | Approved reusable brand files (see §4.5) | Creative Director |
| `templates/` | TPL / CHK | `documents/`, `checklists/`, `project/` | Owner of the parent process; folder: CEO |
| `projects/` | AS | One folder per film (documents only) | Head of Production |
| `knowledge/` | KNW | Football knowledge base: standard (KNW) and entries `KB-XXX-NNNN` in 15 entity folders (KNW-001 §2) | Editor-in-Chief |
| `tools/` | — | Production scripts; no documents (see `tools/README.md`) | Head of Production |
| `ai/` | AIS / AGT / PRM | AI workforce operating model, agent cards (`agents/`), prompt library (`prompts/`) | CEO |
| `archive/` | — | Archived documents | CEO |
| `.github/` | — | CODEOWNERS, pull-request template | CEO |

Rules:
- Each folder has a `README.md` stating purpose, owner, what belongs, what does not, and an index of its documents.
- Folder owners are enforced in `.github/CODEOWNERS`.
- Subfolders inside a domain folder are allowed only when the folder holds more than 15 documents, and need the folder owner's approval.
- New top-level folders follow §18.
- Until a role is filled, the CEO holds it. Documents always name the role, never the person.

## 3. Document Types

| Type | Answers | Example |
|---|---|---|
| `policy` | What we always / never do | RES-001 Editorial Standards & Ethics |
| `manual` | How a discipline is done well | STY-003 Scriptwriting Manual |
| `process` | Who does what, in which order | PRD-001 Production Pipeline |
| `standard` | The measurable bar | PRD-003 Final QC Standard |
| `register` | A living list of records | COM-004 Document Register |
| `template` | A blank to fill for each use | TPL-001 Document Template |
| `checklist` | Yes/no checks before moving on | CHK-001 Gate G1 Checklist |
| `readme` | What a folder or repository contains | `README.md` |
| `prompt` | The versioned instructions an AI agent runs on | PRM-001 Atlas Agent Constitution ([AIS-002](../ai/AIS-002-prompt-library-standard.md) adds the fields `layer`, `agents`, `stages`) |

## 4. Document IDs & File Naming

### 4.1 Documents
**Format:** `CODE-NNN-short-title.md`

| Part | Rule | Example |
|---|---|---|
| `CODE` | Department code from §2, uppercase | `PRD` |
| `NNN` | Three digits, issued in sequence by the folder owner via the [Document Register](COM-004-document-register.md) | `001` |
| `short-title` | Lowercase English, words separated by hyphens, max 6 words, no articles | `production-pipeline` |

- **The ID (`PRD-001`) is permanent.** It never changes, even if the title or file name changes, and is never reused after archiving.
- Only `a–z`, `0–9` and `-` in file names. No spaces, capitals (except the code), accents, Arabic or underscores.
- The title inside the document may be longer than the file name.

### 4.2 Templates and checklists
- Templates: `templates/documents/TPL-NNN-short-title.md`
- Checklists: `templates/checklists/CHK-NNN-short-title.md`
- Agent cards: `ai/agents/AGT-NNN-short-title.md`; prompts: `ai/prompts/<layer or department>/PRM-NNN-short-title.md` (AIS-001 §6)
- Numbering is company-wide and sequential. The frontmatter `related` field names the parent process.

### 4.3 Projects
- Folder: `projects/AS-NNNN-short-slug/` (four digits, permanent, never reset, never moved).
- The slug is the working title in lowercase English, max 5 words. It is **not** renamed when the final title changes; the project README holds the final title.
- Files inside a project: `AS-NNNN-short-description.md` (e.g. `AS-0001-research-dossier.md`).
- The project skeleton in `templates/project/` is copied for every new film. Folders are never created by hand.

### 4.4 Folder README files
Always `README.md`, uppercase.

### 4.5 Assets
- `<category>-<name>[-<variant>]-v<N>.<ext>`, lowercase kebab-case, version last: `logo-atlas-primary-dark-v1.svg`, `lower-third-name-role-v2.mogrt`. IDs, versioning and the register: [BRD-007 Asset Library Standard](../brand/BRD-007-asset-library-standard.md).
- Files over 10 MB use Git LFS.
- **Never in the repository:** footage, archive material, voice recordings, music or SFX libraries, edit project files, exports. They live on the shared drive (see OPS-004).

## 5. Frontmatter

Every document begins with YAML frontmatter. All fields are required unless marked optional.

```yaml
---
id: PRD-001                       # permanent ID
title: Production Pipeline        # full title, English
department: Production            # department name from §2
type: process                     # §3
version: 1.0                      # §7
status: approved                  # draft | review | approved | archived
owner: Head of Production         # role, never a person
approver: CEO                     # role, per §8
created: 2026-11-30               # YYYY-MM-DD
last_reviewed: 2026-11-30
next_review: 2027-03-01           # per §15
depends_on: [COM-001, RES-001]    # documents this one must not contradict
related: [PRD-002, LGL-001]       # useful companions
tags: [pipeline, stage-gates]     # optional; lowercase kebab-case
superseded_by:                    # optional; required when status is archived
---
```

## 6. Status Labels & Lifecycle

```
Draft ──► Review ──► Approved ──► (updates) ──► Archived
  ▲          │
  └──────────┘  (changes requested)
```

| Status | Value | Meaning | Who sets it | Version |
|---|---|---|---|---|
| **Draft** | `draft` | Being written; not policy | Owner | `0.x` |
| **Review** | `review` | Complete; awaiting reviewers and approver | Owner | `0.x` |
| **Approved** | `approved` | In force; must be followed | Approver | `1.0` and above |
| **Archived** | `archived` | No longer in force; kept for history | Approver | Last version unchanged |

Rules:
- Review: at least one reviewer who will use the document; comments within 3 working days.
- An approved document being revised stays `approved` at its current version until the revision is approved (the work happens on a branch, §17).
- Archiving: set `status: archived`, fill `superseded_by`, add a notice line under the title, move the file to `archive/` keeping its file name, update the register.

## 7. Version Numbering

Format `MAJOR.MINOR`.

| Change | Version | Approval | Example |
|---|---|---|---|
| Drafting | `0.1`, `0.2`… | None | First draft |
| First approval | `1.0` | Approver | Signed off |
| **Minor**: does not change what anyone does | `1.0 → 1.1` | Owner | Typos, clarity, examples, links, formatting |
| **Major**: changes what someone does, decides or checks | `1.1 → 2.0` | Approver + announcement | New step, rule, standard, approval or role |

- When in doubt, it is major.
- Every version change adds a revision history line (§16).
- Major changes are also recorded in the [Decision Log](COM-005-decision-log.md).
- Films in production follow the versions in force at their greenlight; a major change applies from their next stage gate.

## 8. Ownership & Approval

| Document level (§9) | Owner | Approver |
|---|---|---|
| Level 1 — Charter | CEO | Founder |
| Level 2 — Operating System, this Standard | CEO | Founder |
| Level 3 — Policies | Department head | CEO |
| Level 4 — Processes & manuals | Department head | Department head; CEO if the change crosses departments |
| Level 5 — Standards, templates, checklists | Process owner | Department head |

- The owner keeps the document true: reviews it on schedule, answers questions, proposes changes.
- The approver decides whether a change goes into force.
- Owner and approver may be the same role only at Level 4–5.

## 9. Document Hierarchy

| Level | Documents |
|---|---|
| 1 | Charter (COM-001) |
| 2 | Operating System (COM-002), Documentation Standard (COM-003) |
| 3 | Policies: Editorial Standards & Ethics (RES-001), Brand Bible (BRD-001), Copyright & Fair Use (LGL-001), Sponsorship & Brand Safety (COM-008) |
| 4 | Processes & manuals |
| 5 | Standards, templates, checklists, registers |

A lower level may never contradict a higher one. If it does, the higher level applies and the conflict is logged in the Decision Log until resolved.

## 10. Required Document Structure

Sections appear in this order. Headings are written exactly as shown.

| # | Section | Required |
|---|---|---|
| 1 | Frontmatter (§5) | Always |
| 2 | H1 title: `# CODE-NNN — Title` | Always |
| 3 | Purpose block: `> **Purpose.**` / `> **Applies to.**` (optional `> **Authority.**`, `> **Not covered here.**`) | Always |
| 4 | `## Contents` | When the document has more than 4 sections |
| 5 | Numbered body sections `## 1. …` | Always |
| 6 | `## Dependencies` (table: Document, Why) | Always |
| 7 | `## Related Documents` (list) | Always |
| 8 | `## Future Improvements` (list) | Always |
| 9 | `## Revision History` (table, §16) | Always |

A horizontal rule (`---`) separates the purpose block and contents from the body, and the body from the footer sections.

Templates and checklists use the same frontmatter and a shortened structure: title, purpose, the template body, revision history.

## 11. Markdown Conventions

**Headings**
- One H1 per document: the title.
- `##` for numbered sections (`## 3. Title`), `###` for subsections (`### 3.1 Title`), `####` only inside long manuals. Never skip a level.
- Headings in Title Case, no trailing punctuation, no links or bold inside headings.

**Text**
- **Bold** for key terms and for the single most important phrase of a paragraph. *Italics* for titles of films and for emphasis, sparingly. No underline, no colour.
- One sentence per line is not required; one idea per paragraph is.

**Lists**
- `-` for unordered lists, `1.` for ordered steps. Maximum two levels of nesting.
- `- [ ]` only in checklists that someone ticks.

**Tables**
- Use tables for anything compared across the same attributes (roles, stages, rules). First column is the item, header row always present.
- Keep cells short; long explanations go below the table.

**Code blocks and diagrams**
- Fenced blocks with a language tag: ` ```yaml `, ` ```text `. Folder trees and flow diagrams use ` ``` ` blocks with plain text characters.
- Mermaid diagrams are allowed (GitHub renders them).

**Callouts**
- Blockquotes (`>`) only for the purpose block, notices (archived, superseded) and direct quotations.

**Arabic text**
- Arabic terms inline follow the English term in brackets on first use: *Trust before views (الثقة قبل المشاهدات)*.
- Arabic paragraphs (narration samples, on-screen text) go inside an RTL block:
  ```html
  <div dir="rtl" lang="ar">
  النص العربي هنا
  </div>
  ```
- Never mix Arabic and English in the same table cell unless one translates the other.

**Line endings and encoding:** UTF-8, LF line endings, file ends with one newline, no trailing spaces.

## 12. Writing & Formatting Rules

| Item | Rule | Example |
|---|---|---|
| Language | Internal documents in English; Arabic for on-screen, narration and audience-facing text | — |
| Obligation | **must** = mandatory; **should** = expected unless a written reason exists; **may** = optional | "The editor must…" |
| Voice | Active, present tense, short sentences | "The Producer books the session." |
| Responsibility | Roles, never names | "Head of Production approves" |
| Dates | `YYYY-MM-DD` | 2027-01-15 |
| Times | 24-hour, Riyadh time (AST, UTC+3) unless stated | 14:00 AST |
| Durations / timecodes | `mm:ss` or `hh:mm:ss` | 04:12 |
| Numbers | Digits for 10 and above and for all measurements; words for one to nine in prose | 3 rounds, 45% |
| Currency | ISO code before amount | SAR 5,000; USD 1,200 |
| Units | SI with a space | 48 kHz, ‑14 LUFS, 10 MB |
| Abbreviations | Spell out on first use, then abbreviate | voiceover (VO) |
| Numbers and targets | State their source or label them **assumption** | "CTR 6% (assumption, review Q1 2027)" |

## 13. Cross-Referencing

- **Link format:** relative Markdown links that work on GitHub and in Obsidian: `[Production Pipeline](../production/PRD-001-production-pipeline.md)`.
- **Section links:** append the GitHub anchor: `[Stage gates](../production/PRD-001-production-pipeline.md#4-stage-gates)`.
- **No wikilinks** (`[[…]]`). Obsidian users set *Settings → Files & links → Use [[Wikilinks]]* to **off** and *New link format* to **Relative path to file**.
- **Planned documents** that do not exist yet are referred to by ID and title in plain text (e.g. *Corrections Policy (RES-004)*), not linked, so no link is ever broken. When the document is created, its owner converts these mentions to links (search the repository for the ID).
- **Link to the rule; do not restate it.** A one-line summary plus a link is allowed.
- Mention another document by **title and ID** the first time in a section: *Review & Approval Process (PRD-002)*.

## 14. Dependencies & Change Groups

- `depends_on` lists documents this one must stay consistent with. `related` lists useful companions.
- **Change groups** are documents that must be checked together. When one changes, its owner checks the others in the same pull request and records the result in the revision history ("Change group checked: no change needed" or the updates made).

| Group | Documents |
|---|---|
| **Workflow** | ORG-003 RACI · PRD-001 Pipeline · PRD-002 Review & Approval · gate checklists (CHK) |
| **Truth** | RES-001 Editorial Standards · RES-002 Research Manual · RES-004 Corrections · research dossier template |
| **Look & Sound** | BRD-001 Brand Bible · BRD-002 Visual Identity · BRD-003 Sonic Identity · PST-001 to PST-004 · PRD-003 Final QC |
| **Rights** | LGL-001 Copyright · LGL-002 Licence Register · PRD-005 Footage Sourcing · PST-003 Sound & Music |
| **Performance** | COM-002 Operating System §2 · DST-005 KPI Framework · DST-006 Post-Mortem · DST-001 Packaging |
| **People** | ORG-001 Organization · ORG-002 Role Cards · OPS-002 Hiring · OPS-003 Freelancers |
| **Standard** | COM-003 this Standard · COM-004 Register · TPL-001 Document Template · `.github/` files · README |

## 15. Review Schedule

| Documents | Review every | Reviewed by |
|---|---|---|
| Level 1–2 | 3 months (quarterly planning) | Owner, with approver |
| Level 3 policies | 3 months | Owner |
| Workflow change group | 3 months | Owner |
| Other Level 4–5 | 6 months | Owner |
| Templates & checklists | Whenever the parent changes, and at least every 6 months | Owner |

- A review that finds nothing to change updates `last_reviewed` and `next_review` only; version stays the same.
- Overdue reviews are listed in the [Document Register](COM-004-document-register.md) and raised at the monthly retrospective.
- **Repository audit** by the CEO every quarter: owners and dates complete, no overdue reviews, no duplicated rules, no contradictions between levels, no broken links, unused documents proposed for archiving.

## 16. Revision History

Table at the end of every document, newest first:

```markdown
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2027-01-15 | 1.1 | Head of Production | Clarified VO pickup rule in §4.2. Change group checked: no change needed | Editor feedback on AS-0003 |
| 2026-11-30 | 1.0 | CEO | Approved | — |
```

- **Author** is the role (a name may be added in brackets).
- **Change** says what changed and where (section numbers). **Reason** says why.
- Drafts may collapse into a single `0.x` line when approved.

## 17. Git Workflow

| Item | Rule |
|---|---|
| Main branch | `main` holds only approved documents and is never edited directly once a second contributor joins |
| Branch name | `doc/CODE-NNN-short-description` for documents, `repo/short-description` for structure, `film/AS-NNNN` for project work |
| Commit message | `<Verb> <ID> <Title> v<version>`; verbs: Add, Update, Rewrite, Archive, Fix. E.g. `Update PRD-001 Production Pipeline v1.2` |
| One subject per commit | One document per commit; structural changes in their own commits |
| Pull request | Uses `.github/pull_request_template.md`: what, why, version, change group check. Reviewed by CODEOWNERS |
| Merge | By the document's approver |
| Large files | Git LFS for `assets/` files over 10 MB; media never committed (§4.5) |

## 18. Repository Versioning & Backward Compatibility

- The **repository architecture** (top-level folders, naming rules, this Standard's structure) has its own version, recorded in `CHANGELOG.md` and tagged in Git (`v1.0`, `v1.1`, `v2.0`).
  - **Minor:** a new top-level folder, a new document type, a new department code.
  - **Major:** a rename or move of existing folders or a change to the ID or file-naming scheme.
- Adding documents inside existing folders does **not** change the repository version.
- Any structural change needs: a written reason, CEO approval (Founder for major), a CHANGELOG entry and a Decision Log entry.
- **Backward compatibility:** a renamed or moved document leaves a stub file at the old path for at least 12 months:
  ```markdown
  # Moved
  This document is now [PRD-001 Production Pipeline](../production/PRD-001-production-pipeline.md).
  ```
- IDs are never reused or renumbered.

## 19. Compliance Checklist

Before setting a document to `review`:

- [ ] File name follows §4 and the ID is in the register
- [ ] All frontmatter fields complete (§5)
- [ ] H1, purpose block, contents (if needed) and footer sections present, in order (§10)
- [ ] Headings follow §11; no skipped levels
- [ ] Roles, not names; must/should/may used correctly (§12)
- [ ] All links relative and working; planned documents referenced by ID only (§13)
- [ ] No rule copied from another document (§1)
- [ ] Change group checked (§14)
- [ ] Revision history line added (§16)
- [ ] Register and folder README updated

## 20. Master Document Template

The copyable template is [TPL-001 Document Template](../templates/documents/TPL-001-document-template.md). Its structure:

````markdown
---
id: CODE-NNN
title:
department:
type:
version: 0.1
status: draft
owner:
approver:
created: YYYY-MM-DD
last_reviewed: YYYY-MM-DD
next_review: YYYY-MM-DD
depends_on: []
related: []
tags: []
---

# CODE-NNN — Title

> **Purpose.**
> **Applies to.**

## Contents

---

## 1. Section

---

## Dependencies
| Document | Why |
|---|---|

## Related Documents
-

## Future Improvements
-

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| YYYY-MM-DD | 0.1 | | Initial draft | |
````

---

## Dependencies
| Document | Why |
|---|---|
| [Charter](COM-001-charter.md) | Values this Standard serves: trust, craft, ownership, long-term thinking |

## Related Documents
- [Operating System](COM-002-operating-system.md): cadence in which reviews and audits happen
- [Document Register](COM-004-document-register.md): every document, owner, status and version
- [Decision Log](COM-005-decision-log.md): record of major changes
- `CHANGELOG.md`: repository architecture versions

## Future Improvements
- Automated checks in GitHub Actions: frontmatter completeness, file-name pattern, broken links, overdue `next_review` dates.
- A script that regenerates the register and folder READMEs from frontmatter, so they never drift.
- Arabic version of §1 and §12 for Arabic-speaking staff.
- Decide whether published audience-facing texts (e.g. public promises) need a separate `public/` area.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.6 | CEO | §2: `tools/` folder (Repository v1.4) | Minor: COM-003 §7; pilot film AS-0001 |
| 2026-12-01 | 1.5 | CEO | §4.5: asset file names aligned with BRD-007 (version in every file name) | Minor: COM-003 §7; DEC-018 |
| 2026-12-01 | 1.4 | CEO | §2: new top-level folder `knowledge/` (code KNW; entry IDs per KNW-001) | Repository v1.3 (CHANGELOG); DEC-016 |
| 2026-12-01 | 1.3 | CEO | §3: new document type `prompt` | Repository v1.2 (CHANGELOG); DEC-015 |
| 2026-12-01 | 1.2 | CEO | §2: new top-level folder `ai/` (codes AIS, AGT, PRM); §4.2: file names for agent cards and prompts | Repository v1.1 (CHANGELOG); DEC-014 |
| 2026-11-30 | 1.1 | CEO | Links to the Decision Log now that COM-005 exists | Minor: COM-003 §13 planned-document rule |
| 2026-11-30 | 1.0 | Founder | Approved | Founder sign-off; Repository v1.0 freeze |
| 2026-11-30 | 0.9 | CEO | Initial version, submitted for Founder approval. Replaces the standard part of the former Knowledge Base Governance document (archived as `archive/00.2 - Company - Knowledge Base Governance.md`); department-code IDs, kebab-case file names, relative links, Draft/Review/Approved/Archived statuses, department field, folder ownership, Git workflow, repository versioning | Repository audit v1 approved by the Founder (2026-11-30) |
