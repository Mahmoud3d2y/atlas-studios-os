# Changelog — Atlas Studios Repository

Architecture versions of `atlas-studios-os` (folders, naming rules, document standard). Rules: [COM-003 §18](company/COM-003-documentation-standard.md#18-repository-versioning--backward-compatibility). Adding documents inside existing folders does not change the repository version.

## [1.4] — 2026-12-01 — Production tools

Approved by the Founder ("Transition from Documentation to Production", 2026-12-01; pilot film AS-0001 approved). Minor architecture change (COM-003 §18): one new top-level folder.

- New top-level folder `tools/` (owner: Head of Production) for scripts that remove repetitive production work. First tool: `build_workspace_pack.py` (PRM-043 §7).
- `dist/` (build output) added to `.gitignore`.

## [1.3] — 2026-12-01 — Football knowledge base

Approved by the CEO under the Founder brief "Execution System & Long-Term Architecture"; DEC-016. Minor architecture change (COM-003 §18): one new top-level folder and a new department code.

- New top-level folder `knowledge/` (owner: Editor-in-Chief), code `KNW`, with 15 entity folders; entries are records with IDs `KB-XXX-NNNN` (KNW-001 §2), not listed in the Document Register. Subfolders approved by the folder owner as required by COM-003 §2.
- Documents: KNW-001 Football Knowledge Base Standard, TPL-013 Knowledge Base Entry; RES-002 2.0, PRD-006 2.0, CHK-009 2.0; COM-003 1.4.
- Built to be moved intact into a separate `atlas-football-knowledge` repository later (KNW-001 §11).

## [1.2] — 2026-12-01 — Prompt library

Approved by the CEO under the same Founder brief; DEC-015. Minor architecture change (COM-003 §18): a new document type.

- New document type `prompt` (COM-003 1.3 §3), with three extra frontmatter fields defined in AIS-002 §2.
- `ai/prompts/` created with `core/`, `agents/` and twelve department folders (AIS-002 §1); `ai/evals/` reserved for golden sets.
- Documents: AIS-002 Prompt Library Standard; PRM-001 to PRM-042.

## [1.1] — 2026-12-01 — Execution layer

Approved by the CEO under the Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-014. Minor architecture change (COM-003 §18): one new top-level folder and new document codes; nothing renamed or moved.

### Structure
- New top-level folder `ai/` (owner: CEO) with `agents/` and (planned) `prompts/`.
- New document codes: `AIS` (AI system documents), `AGT` (agent cards), `PRM` (prompts).

### Documents
- AIS-001 AI Workforce Operating Model; AGT-001 to AGT-025 agent cards.
- COM-003 1.2 (folder table, file names), README 2.2, `.github/CODEOWNERS` (`/ai/`).

### Not changed
- The three-repository split (`atlas-studios-os`, `atlas-football-knowledge`, `atlas-productions`) is a roadmap item only, to be considered after about 20–30 films.

## [1.0] — 2026-11-30 — Architecture freeze

Approved by the Founder after the repository audit (2026-11-30).

### Structure
- Top-level folders: `company/`, `organization/`, `operations/`, `research/`, `storytelling/`, `production/`, `post-production/`, `brand/`, `distribution/`, `legal/`, `assets/`, `templates/` (`documents/`, `checklists/`, `project/`), `projects/`, `archive/`, `.github/`.
- Renamed: `youtube/` → `distribution/`, `editing/` → `post-production/`, `visual/` → `brand/`, `departments/` → `organization/`.
- Added: `operations/`, `assets/`, `.github/` (CODEOWNERS, PR template), `CHANGELOG.md`, `.gitattributes`, a README in every folder, project skeleton `templates/project/AS-0000-template/`.

### Standards
- COM-003 Documentation Standard introduced (replaces ATL-00.2 Knowledge Base Governance, now archived).
- COM-004 Document Register introduced, with migration map from `ATL-NN` IDs.
- Document IDs `CODE-NNN`, file names `CODE-NNN-short-title.md`, project IDs `AS-NNNN`.
- Relative Markdown links replace wikilinks.
- Statuses: draft, review, approved, archived.

### Documents migrated
- `00.1 - Company - Charter.md` → `company/COM-001-charter.md` (v1.1)
- `00 - Company - Operating System.md` → `company/COM-002-operating-system.md` (v1.1)
- `00.2 - Company - Knowledge Base Governance.md` → `archive/` (superseded by COM-003, COM-004)

## [0.1] — 2026-11-30
- Initial folder layout set by the Founder.
