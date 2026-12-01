---
id: BRD-007
title: Asset Library Standard
department: Creative & Visual Direction
type: standard
version: 1.0
status: approved
owner: Creative Director
approver: Creative Director
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [BRD-002, BRD-004, BRD-005, BRD-006, LGL-001, COM-003]
related: [TPL-016, CHK-012, CHK-013, AGT-014, AGT-016]
tags: [brand, assets, library, naming, versioning, resolve, after-effects]
---

# BRD-007 — Asset Library Standard

> **Purpose.** How Atlas stores, names, versions, approves and reuses the brand building blocks every film is made from: logos, fonts, icons, maps, motion templates, lower thirds, archive graphics, LUTs and colour presets, DaVinci Resolve and After Effects files, and references to sound effects and music. One library, one name for each thing, one current version: so any editor, anywhere, builds the same Atlas film.
> **Applies to.** Creative Director, Visual Director, motion designers, editors, colourists, sound team, Thumbnail Designer, Knowledge & Asset Manager, Media Librarian.
> **Authority.** Level 5 standard under [BRD-002 Visual Direction Bible](BRD-002-visual-direction-bible.md) §16–§17. Licences under [LGL-001](../legal/LGL-001-copyright-and-fair-use-manual.md). Film material (footage, archive, voice, music and SFX tracks) is **not** brand library material: it is handled per film through the clearance log (TPL-011) and, when written, OPS-004 Tools, Files & Asset Management.

## Contents
1. [Two Tiers of Storage](#1-two-tiers-of-storage)
2. [Library Structure](#2-library-structure)
3. [Asset IDs and Naming](#3-asset-ids-and-naming)
4. [Versioning](#4-versioning)
5. [Category Standards](#5-category-standards)
6. [Approval and Release](#6-approval-and-release)
7. [Reuse Rules](#7-reuse-rules)
8. [The Asset Register](#8-the-asset-register)
9. [Roles and KPIs](#9-roles-and-kpis)

---

## 1. Two Tiers of Storage

| Tier | Where | What | Why |
|---|---|---|---|
| **Tier 1: Repository** | `assets/` in this repository | Final, approved, small and licence-shareable files: SVG and PNG logos, fonts with licence files, icons, `.cube` LUTs, Resolve power grades and presets, Fusion title templates, `.mogrt` and rendered alpha templates under 100 MB (Git LFS over 10 MB), map base files, reference lists | Versioned with the standards that define them; every change reviewed; anyone can see the current version |
| **Tier 2: Shared library** | The Atlas library on the shared drive, folder `ATLAS-LIBRARY/`, mirroring the `assets/` folder names | Heavy and source files: `.aep` masters, `.psd` and `.ai` sources, Resolve project and Fusion source comps, licensed SFX and music libraries, rendered ProRes 4444 template sets | Too large or not redistributable for Git; same IDs, names and versions as Tier 1 |

- Every Tier 2 file has a row in the asset register (§8) with its path, so the repository stays the single index.
- **Never in either tier:** film footage, archive material, interview or voice recordings, edit projects of a film, exports. They belong to the film (COM-003 §4.5).

## 2. Library Structure

| Folder (`assets/` and `ATLAS-LIBRARY/`) | Category | Typical files |
|---|---|---|
| `logos/` | Logos and ident | `.svg`, `.png`; ident `.mov` (Tier 2) |
| `fonts/` | Typography | `.ttf`/`.otf` with `OFL.txt` per family |
| `icons/` | Icon set | `.svg` |
| `maps/` | Map bases and styles | `.svg`, `.geojson`, style sheets; era layers |
| `motion/` | Motion templates: titles, chapter cards, lower thirds, timelines, infographics, tactical boards, transitions | `.mogrt`, Fusion `.setting`, alpha renders; `.aep` masters (Tier 2) |
| `archive-graphics/` | Document cards, source tags, labels («صورة توضيحية», «صورة ملوّنة», reconstruction label), Night pillarbox frame | `.setting`, `.mogrt`, `.png` |
| `overlays/` | Textures: Atlas grain, Sand paper | `.mov`/`.png`, Resolve grain preset |
| `luts/` | LUTs | `.cube` |
| `colour-presets/` | Resolve power grades, colour-space transforms, the Atlas grade node tree | `.drx`, `.dpx` stills, preset `.xml` |
| `resolve/` | DaVinci Resolve project template, render presets, keyboard layout, Fusion macros | `.drp`, `.xml` (Tier 2 for project files) |
| `design-templates/` | Thumbnail, end-screen and community-post templates | `.psd` (Tier 2), `.png` previews |
| `audio/` | **References only:** sonic logo spec, approved SFX list, music reference lists, library licence IDs | `.md` |

A new category folder needs the Creative Director's approval and a row in this table.

## 3. Asset IDs and Naming

**Asset ID:** `LIB-<CAT>-NNN`, permanent, issued in the register (§8).

| Category | CAT | Category | CAT |
|---|---|---|---|
| Logos and ident | LOG | Overlays and textures | OVL |
| Fonts | FNT | LUTs | LUT |
| Icons | ICN | Colour presets | COL |
| Maps | MAP | Resolve | RSV |
| Motion templates | MOT | Design templates | DSN |
| Archive graphics | ARC | Audio references | AUD |

**File name:** `<category>-<name>[-<variant>]-v<N>.<ext>`, lowercase kebab-case (COM-003 §4.5), version last.

| Example | Meaning |
|---|---|
| `logo-atlas-primary-dark-v1.svg` | Primary logo, dark-background variant |
| `lower-third-name-role-v2.mogrt` | Lower third for name and role, version 2 |
| `chapter-card-standard-v1.setting` | Fusion chapter card |
| `lut-atlas-grade-rec709-v1.cube` | The Atlas grade LUT (BRD-002 §4) |
| `grain-atlas-fine-v1.mov` | Grain overlay |
| `map-base-mena-1950-v1.svg` | Middle East and North Africa base map, 1950 borders |

**Names inside software** (presets, macros, node labels) use `ATLAS_<NAME>_v<N>` as in BRD-002 (e.g. `ATLAS_GRAIN_v1`, `ATLAS_PAPER_v1`), so the editor sees the same version as the file.

## 4. Versioning

- **A released file is never overwritten.** Any change makes a new file `vN+1`; the old version stays available so older projects still open and match.
- **Major visual change** (new look, new layout, changed motion): new version, Creative Director approval, announced; films in post-production keep their pinned version unless the Creative Director decides otherwise.
- **Fix** (a typo in a template, a broken expression, a wrong colour value): new version, owner approval, announced; films not yet at G5 move to the fix.
- **Pinning:** each film records the library versions it used in its visual treatment (TPL-012) and editing plan, so a film can be rebuilt or versioned years later.
- **Deprecation:** a superseded version is marked `deprecated` in the register; it moves to `_archive/` in the same category after the last film using it reaches G8. Never deleted while a published film depends on it.
- Library releases follow the standards: a change to BRD-002, BRD-004 or BRD-005 and its assets ship in the same release (BRD-002 §17).

## 5. Category Standards

| Category | Standard | Source of truth |
|---|---|---|
| **Logos and ident** | Primary, reversed and mono versions; Arabic and Latin lockups; clear space and minimum size defined in the file's register row; ident used only as the approved file, never re-edited (BRD-005) | Creative Director |
| **Typography** | Only the families of BRD-004 (Noto Kufi Arabic, IBM Plex Sans Arabic, Noto Naskh Arabic, IBM Plex Sans/Serif), each with its OFL licence file and a register row; no other font installed on edit stations for Atlas work | BRD-004 |
| **Icons** | One stroke weight and grid; drawn in Sand on Night; meaning written in the register; never coloured by nation or club | BRD-005 |
| **Maps** | Base maps from licensed or public-domain data with the source and licence recorded; an era layer per period with borders and names as of that date; sensitive borders reviewed by the Editor-in-Chief before release; style per BRD-005 maps | BRD-005, KNW-001 |
| **Motion templates** | One master per BRD-005 graphic type; built at UHD, 25 fps, Atlas ease, right-to-left motion, one gold point; text fields editable, everything else locked; preview render and instructions in the register | BRD-002, BRD-005 |
| **Lower thirds** | Templates for name and role, place and date, source line, quote attribution; Arabic text fields with automatic Western digits; tested at phone size | BRD-004, BRD-005 |
| **Archive graphics** | Night pillarbox with grain for 4:3; document card on Sand paper; source tag and the on-screen labels exactly as worded in BRD-006 and RES-001 | BRD-006 |
| **LUTs and colour presets** | The Atlas grade only for present-day footage; never applied to archive (BRD-006 §1); Rec. 709 SDR; each preset tested on the reference reel before release | BRD-002 §4, §16 |
| **DaVinci Resolve** | One project template (bins, timelines, colour management, render presets for master and YouTube) and the Fusion versions of the motion templates; Resolve version recorded in the register | BRD-002 §16 |
| **After Effects** | Masters for complex templates (`.aep`, Tier 2) with organised comps, named layers and a "README" comp; exported as `.mogrt` or alpha renders for Resolve; AE version recorded | BRD-005 |
| **SFX** | Reference list only: approved designed sounds and licensed library IDs; no whoosh-driven transitions (BRD-002 §14); files stay in the licensed library (Tier 2) under its licence | LGL-001, BRD-003 (planned) |
| **Music references** | Reference lists by mood and tempo with library and track IDs, for briefing only; a reference is never placed in a film without its licence in the clearance log | LGL-001 |

## 6. Approval and Release

1. **Request:** a gap or improvement is raised (by a designer, a post-mortem action, or a deviation used in three films, BRD-002 §17).
2. **Build** on a working copy, following §5.
3. **Test:** used on the reference reel or a sample sequence at UHD, on a phone and a large screen; Arabic text checked by the Arabic Language Editor; licence checked by the Rights Manager for any third-party element.
4. **Approve:** Creative Director (major) or category owner (fix).
5. **Release:** file added to Tier 1 and/or Tier 2 with the next version, register row updated, change announced in the creative channel, affected standards updated in the same release.

## 7. Reuse Rules

- **Build from the library, never from scratch.** If a needed template does not exist, request it (§6); one-off builds are allowed only as a recorded deviation in the film's treatment.
- **Never modify a library file inside a film project** beyond its editable fields. A change that helps more than one film goes back to the library as a new version.
- **Never use an asset whose register status is not `current`**, except a pinned version in a film already in post-production.
- **Licences travel with assets:** an asset with third-party content (font, map data, SFX) carries its licence reference; its use must stay within that licence.
- **Arabic text in templates** is always typed fresh for each film from the approved script; no copy from earlier films without the Language Editor's check.

## 8. The Asset Register

The register is the table in [`assets/README.md`](../assets/README.md): one row per asset version.

| Field | Content |
|---|---|
| ID | `LIB-<CAT>-NNN` |
| Name and version | file name |
| Tier and location | `assets/...` or `ATLAS-LIBRARY/...` |
| Status | `draft` · `current` · `deprecated` · `archived` |
| Owner | role |
| Licence | own / OFL / library licence ID (LGL-002 when written) |
| Software version | Resolve / AE version where relevant |
| Released | date and approver |
| Notes | usage, minimum size, editable fields |

## 9. Roles and KPIs

| Role | Responsibility |
|---|---|
| Creative Director | Owns the library and this standard; approves major versions |
| Lead Motion Designer | Owns motion, lower-third, archive-graphic and map templates |
| Colourist | Owns LUTs, colour presets and the Resolve colour setup |
| Sound Lead | Owns audio reference lists |
| Knowledge & Asset Manager, Media Librarian | Run the register, Tier 2 mirror, naming checks and archiving |
| Rights Manager | Checks licences of third-party elements |
| Motion Graphics Director Agent (AGT-016), Creative Director Agent (AGT-014) | Check that films use current library templates; never change a library file |

| KPI | Target |
|---|---|
| Graphics in a film built from a library template | ≥ 95 % (rest recorded as deviations) |
| Library files without a register row or licence reference | 0 |
| Films unable to reopen because of a missing pinned version | 0 |
| Time from approved request to release (fix / major) | ≤ 5 / ≤ 20 working days |

---

## Dependencies
| Document | Why |
|---|---|
| [BRD-002 Visual Direction Bible](BRD-002-visual-direction-bible.md) | Look, technical baseline, how the visual language changes |
| [BRD-004 Typography, Colour & Readability](BRD-004-typography-colour-and-readability.md) | Fonts, palette, readability |
| [BRD-005 Graphics System](BRD-005-graphics-system.md) | Graphic types each template implements |
| [BRD-006 Archive & Image Treatment](BRD-006-archive-and-image-treatment.md) | Archive graphics and LUT limits |
| [LGL-001 Copyright & Fair Use Manual](../legal/LGL-001-copyright-and-fair-use-manual.md) | Licences of third-party elements |
| [COM-003 Documentation Standard](../company/COM-003-documentation-standard.md) | File naming, Git LFS |

## Related Documents
- [Asset register](../assets/README.md)
- [TPL-016 Motion Graphics Plan](../templates/documents/TPL-016-motion-graphics-plan.md), [CHK-013 Asset Checklist](../templates/checklists/CHK-013-asset-checklist.md), [CHK-012 Visual Direction Review](../templates/checklists/CHK-012-visual-direction-review.md)
- Planned: OPS-004 Tools, Files & Asset Management (shared drive and film media), LGL-002 Licence Register, BRD-003 Sonic Identity

## Future Improvements
- Build library v1 (BRD-002 future improvements): ident, logos, fonts, grain, paper, Atlas grade LUT, Resolve project template and the motion templates for every BRD-005 type, with a reference reel.
- Automate a naming and register check on every commit to `assets/`.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version: two storage tiers, library structure, IDs and naming, versioning and pinning, category standards for 12 asset kinds, approval and release, reuse rules, register, roles and KPIs | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-018 |
