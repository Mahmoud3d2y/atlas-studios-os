# Changelog — Atlas Studios Repository

Architecture versions of `atlas-studios-os` (folders, naming rules, document standard). Rules: [COM-003 §18](company/COM-003-documentation-standard.md#18-repository-versioning--backward-compatibility). Adding documents inside existing folders does not change the repository version.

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
