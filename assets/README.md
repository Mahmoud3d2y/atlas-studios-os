# Assets

> **Purpose.** The Atlas brand asset library (Tier 1) and its register: approved, reusable files so every film uses the same logo, fonts, icons, maps, templates, textures, LUTs and presets.
> **Owner.** Creative Director · Standard: [BRD-007 Asset Library Standard](../brand/BRD-007-asset-library-standard.md) · Naming: [COM-003 §4.5](../company/COM-003-documentation-standard.md#4-document-ids--file-naming)

## Folders
Each folder is mirrored by the same folder in `ATLAS-LIBRARY/` on the shared drive (Tier 2) for heavy and source files (BRD-007 §1–§2).

| Folder | Category (ID code) | Contents |
|---|---|---|
| `logos/` | Logos and ident (LOG) | SVG and PNG, light/dark, Arabic and Latin lockups; ident in Tier 2 |
| `fonts/` | Fonts (FNT) | BRD-004 families with their OFL licence files |
| `icons/` | Icons (ICN) | Icon set used in graphics and thumbnails |
| `maps/` | Maps (MAP) | Base maps and era layers with data source and licence |
| `motion/` | Motion templates (MOT) | Titles, chapter cards, lower thirds, timelines, infographics, tactical boards; `.mogrt` and Fusion `.setting`; AE masters in Tier 2 |
| `archive-graphics/` | Archive graphics (ARC) | Night pillarbox frame, document cards, source tags, on-screen labels |
| `overlays/` | Textures (OVL) | Atlas grain, Sand paper |
| `luts/` | LUTs (LUT) | The Atlas grade and technical LUTs |
| `colour-presets/` | Colour presets (COL) | Resolve power grades and colour-space presets |
| `resolve/` | DaVinci Resolve (RSV) | Project template, render presets, Fusion macros (project files in Tier 2) |
| `design-templates/` | Design templates (DSN) | Thumbnail and end-screen templates (Git LFS; sources in Tier 2) |
| `audio/` | Audio references (AUD) | **References only**: sonic logo spec, approved SFX list, music reference lists, library licence IDs |

## Rules
- **Allowed:** small, final, approved, licensed brand files. Files over 10 MB use Git LFS (`.gitattributes`).
- **Never here:** footage, archive material, voice recordings, music or SFX libraries, edit projects of a film, exports.
- File names `<category>-<name>[-<variant>]-v<N>.<ext>`, e.g. `lower-third-name-role-v2.mogrt`; a released file is never overwritten (BRD-007 §3–§4).
- Adding or changing an asset follows BRD-007 §6 and needs a register row below.

## Asset Register
| ID | File and version | Tier / location | Status | Owner | Licence | Software | Released (date, approver) | Notes |
|---|---|---|---|---|---|---|---|---|

No assets released yet. Library v1 is the first build task in BRD-007 (Future Improvements). **Next IDs:** `LIB-<CAT>-001` in each category.

*Update the register in the same commit as any asset added, versioned or deprecated.*
