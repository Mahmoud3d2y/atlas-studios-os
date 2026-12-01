---
id: BRD-004
title: Typography, Colour & Readability
department: Creative & Visual Direction
type: standard
version: 1.0
status: approved
owner: Creative Director
approver: Creative Director
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [BRD-002, LGL-001]
related: [BRD-005, BRD-006, STY-003, STY-004, DST-001, PST-002, LGL-002]
tags: [brand, typography, colour, readability, subtitles, accessibility]
---

# BRD-004 — Typography, Colour & Readability

> **Purpose.** The exact type, colour, size, timing and accessibility specifications that make every Atlas frame readable on a phone and recognisable as Atlas. Philosophy and motion are in [BRD-002 Visual Direction Bible](BRD-002-visual-direction-bible.md); graphics built with these specifications are in [BRD-005](BRD-005-graphics-system.md).
> **Applies to.** Motion designers, editors, subtitlers, thumbnail designers and the Arabic Language Editor (typesetting checks).
> **Conventions.** Values for a 1920 × 1080 reference frame; double for the UHD master. Durations at 25 fps (BRD-002 §16). Each topic follows the form of BRD-002 §3.

## Contents
1. [Principles](#1-principles)
2. [Typography](#2-typography)
3. [Colour Systems](#3-colour-systems)
4. [On-Screen Readability](#4-on-screen-readability)
5. [Subtitles and Captions](#5-subtitles-and-captions)
6. [Accessibility](#6-accessibility)

---

## 1. Principles

1. **Arabic is the design language.** Arabic type is set first and set well; Latin text is a guest.
2. **Few fonts, few colours, many rules.** Three Arabic families, one Latin family, six brand colours. Variety comes from hierarchy, not from new styles.
3. **Readable on a phone in one glance,** or it is not on screen.
4. **Colour carries meaning, never alone.** Every colour code has a shape, a label or a position that says the same thing.
5. **Licensed, registered, shared.** Every font is licensed for video and thumbnails and registered in LGL-002 before use (LGL-001 §5).

## 2. Typography

**Standard: the three voices (signature S3)**

| Voice | Family | Use | Weights |
|---|---|---|---|
| **The Atlas voice** | Noto Kufi Arabic | Film titles, chapter cards, graphic headlines, thumbnail text | Bold 700, Black 900 |
| **Information** | IBM Plex Sans Arabic | Lower thirds, labels, data, captions, subtitles, sources, credits | Regular 400, Medium 500, SemiBold 600 |
| **The words of the past** | Noto Naskh Arabic | On-screen quotations, document transcriptions, letters, historical headlines rebuilt as text | Regular 400, Bold 700 |
| **Latin (guest)** | IBM Plex Sans (and IBM Plex Serif for Latin quotations) | Original names, original-language quotes, English captions | as the Arabic pair |

All four families are published under the SIL Open Font Licence, which allows use in video and thumbnails; the licence files are kept in `assets/fonts/` and registered in LGL-002. Replacing a family is a brand change (BRD-002 §17).

**Type scale (1080 reference)**

| Role | Family / weight | Size | Line height |
|---|---|---|---|
| Film title card | Kufi Black | 120 px | 1.3 |
| Chapter title | Kufi Bold | 96 px | 1.3 |
| Graphic headline | Kufi Bold | 56 px | 1.4 |
| On-screen quotation | Naskh Regular | 48 px | 1.6 |
| Data value (hero number) | Plex SemiBold | 120 px | 1.1 |
| Subtitles | Plex SemiBold | 46 px | 1.5 |
| Lower third: name | Plex SemiBold | 40 px | 1.4 |
| Body label, data label | Plex Medium | 36 px | 1.5 |
| Lower third: role; place and date stamp | Plex Regular | 30 px | 1.5 |
| Source caption, smallest text allowed | Plex Regular | 28 px | 1.5 |
| End credits | Plex Regular | 32 px | 1.6 |

**Setting rules**
- **Direction:** Arabic right-aligned (or centred on title cards). Never left-aligned Arabic.
- **Numerals:** Western digits (0–9) for all numbers, scores, years and formations (1958, 3–2, 4-3-3), for consistency with football data and international sources. Spoken numbers follow STY-003 §5.
- **Scores** are written with an en dash and spaces in Arabic layout read right to left: home team on the right.
- **Mixed text:** Latin names inside Arabic lines are kept in their original order and checked for bidirectional errors; original spellings in Plex Sans at the same size, in grey, under the Arabic name in lower thirds.
- **Kashida (tatweel)** is not used to stretch words. No artificial letter-spacing of Arabic.
- **Diacritics (tashkeel)** only where needed to avoid misreading a name or a word (Arabic Language Editor decides); never decorative.
- **Line length:** ≤ 6 words per headline line; ≤ 2 lines per caption; ≤ 4 lines per quotation card.
- **Capitals in Latin:** sentence case; no all-caps lines except abbreviations (FIFA, AFC).
- **Never:** outline text, stroke effects, gradients on type, faux bold or italic, warped text, fonts outside this list.

| | |
|---|---|
| **Why it exists** | Type is the most repeated element of the brand. Three clearly distinct voices let the viewer know instantly whether they are hearing Atlas, receiving information, or reading the past. |
| **Use when** | All on-screen text in films, Shorts and thumbnails. |
| **Do not use when** | Text that is part of archive (a real headline, a real banner) is shown as it is, not retyped, unless rebuilt as a clearly designed document card (BRD-005 §7). |
| **Common mistakes** | Fonts with broken Arabic joining; Latin fonts with fake Arabic; left-aligned Arabic; Eastern and Western digits mixed in one film; mirrored score order; tatweel to fill space; Naskh used for modern data. |
| **Quality standard** | 0 typesetting defects at the Arabic Language Editor's check (S23); 100 % of text in the approved families and scale. |
| **Review checklist** | ☐ Only the four families, approved weights<br>☐ Scale and line heights followed<br>☐ Right-aligned Arabic, correct joining and bidirectional order<br>☐ Western digits throughout; scores in correct order<br>☐ Naskh only for the words of the past |

## 3. Colour Systems

**Standard: brand palette**

| Name | Hex | Role | Contrast on Night |
|---|---|---|---|
| **Atlas Night** | #0B0F14 | Background of all cards and graphics; the deepest tone of the grade | — |
| **Night Raised** | #161C24 | Panels, cards on Night, map land (secondary) | — |
| **Sand** | #E8DCC4 | Primary text, lines, illustration strokes | 14.2 : 1 |
| **Atlas Gold** | #C9A227 | The one focus per frame (signature S2) | 7.9 : 1 |
| **Stone Grey** | #8A939C | Context: sources, dates, inactive elements | 6.2 : 1 |
| **Slate** | #6F8FAF | The "other side" in comparisons and tactics | 5.7 : 1 |

**Functional colours** (used only for what they represent, never as brand colours)

| Name | Hex | Only for |
|---|---|---|
| Card Yellow | #F2C230 | Yellow cards |
| Card Red | #D7263D | Red cards (as a filled card shape, never as text) |
| Pitch Night | #0E1A14 | Pitch background in tactical graphics |

**Rules**
- **Gold is scarce:** one gold element per frame (BRD-002 §6). Gold is never used for large backgrounds or body text.
- **Two-sides rule:** in comparisons and tactics, the protagonist's side is Gold and the other side Slate. Club colours replace them only when both teams' colours are distinct for colour-blind viewers and against Pitch Night, and the treatment records it.
- **No national meaning:** no colour is used to mean "good" or "bad" for a nation, club or group. Red and green, which carry national meaning in our markets, are not used as "loss" or "win" colours.
- **Flags and crests** are shown in their true colours, accurately, and never recoloured (RES-001 §5; LGL-001 §6).
- **Backgrounds** are Night or a darkened image; never pure white, never pure black (#000000), never gradients except the Night vignette (centre #161C24 to edge #0B0F14).
- **Archive colour** is not part of the palette system and is never tinted to match it (BRD-006).

| | |
|---|---|
| **Why it exists** | A small, disciplined palette is the fastest route to recognition and keeps attention on the one thing that matters. Avoiding national colour meanings protects respect across six markets. |
| **Use when** | Every designed element: graphics, cards, maps, titles, lower thirds, thumbnails (DST-001 may add packaging-specific rules). |
| **Do not use when** | Not applied to archive, photos or footage (they keep their own colour). |
| **Common mistakes** | Gold on several elements; club colours that clash or vanish for colour-blind viewers; red and green for loss and win; white backgrounds from templates; flags recoloured to "fit the palette". |
| **Quality standard** | 100 % of designed colours from the palette; text contrast ≥ 4.5 : 1 everywhere, ≥ 7 : 1 for body text; CVD simulation passed (§6). |
| **Review checklist** | ☐ Palette only<br>☐ One gold point<br>☐ Gold vs Slate (or approved club colours)<br>☐ No national good/bad colour coding<br>☐ Flags and crests true |

## 4. On-Screen Readability

**Standard**
- **Minimum size:** 28 px (1080) for any text that must be read; 36 px for anything that carries the point of the frame.
- **Words per frame:** ≤ 12 on a graphic frame; ≤ 7 on a frame over live picture; ≤ 40 on a quotation card (read aloud by the narrator or quote voice).
- **Reading time (hold):** 1.5 s + 0.3 s per word, minimum 2.5 s (63 frames). Quotation cards: the full read plus 1 s. A number on its own: 2.5 s minimum.
- **Contrast:** ≥ 4.5 : 1 for all text; ≥ 7 : 1 for body text and subtitles. Over images, a Night scrim (40–70 % opacity) or the darkened-background rule (BRD-002 §11).
- **Safe areas (16:9):** title-safe 90 % (96 px left and right, 54 px top and bottom). Essential text stays out of the bottom 120 px during the first 5 seconds of a chapter (YouTube player controls). The last 20 s of the film are designed as the end screen area: the end card leaves space for YouTube end-screen elements.
- **Safe areas (Shorts 9:16, 1080 × 1920):** essential content inside x 60–940 px and y 220–1500 px (clear of the platform's title, caption and button areas).
- **The phone test:** every graphic is viewed on a 6-inch phone at arm's length before S23 sign-off. If any word needs effort to read, it is too small, too short or too busy.

| | |
|---|---|
| **Why it exists** | Most of our audience watches on phones, often in bright light. Text that cannot be read in time is worse than no text: it breaks attention and trust. |
| **Use when** | Every frame with text, including Shorts and thumbnails. |
| **Do not use when** | Archive text (real banners, headlines) is not resized; if it matters and is unreadable, it is shown with a designed transcription (BRD-005 §7). |
| **Common mistakes** | Sources at 18 px; text held one second; long sentences on screen; white text over bright sky; text under the YouTube controls or end-screen elements; Shorts text hidden by platform buttons. |
| **Quality standard** | 100 % of text frames pass size, contrast, hold and safe-area rules; phone test recorded in the graphics QC record (S23). |
| **Review checklist** | ☐ Sizes ≥ minimum<br>☐ Word counts within limits<br>☐ Holds ≥ reading time<br>☐ Contrast met<br>☐ Safe areas (16:9 and 9:16)<br>☐ Phone test done |

## 5. Subtitles and Captions

**Standard**

There are two kinds, both required:

| Kind | What | Format |
|---|---|---|
| **Open translation subtitles** | Arabic translation of any non-Arabic speech in the film (interviews, archive commentary, quotes heard in another language). Part of the picture. | Burned in |
| **Closed captions** | Full Arabic captions of the whole film (narration, speech, essential sound cues) and full English captions | SRT or WebVTT files uploaded with the film |

**Open subtitle style**
- Plex Sans Arabic SemiBold 46 px, Sand #E8DCC4, centred, bottom margin 80 px, soft shadow (Night 80 %, 4 px blur, 2 px offset). A Night box at 60 % only when the background is bright or busy.
- **Lines:** maximum 2; maximum 42 characters per line; break at natural phrase boundaries; the top line not much longer than the bottom.
- **Timing:** reading speed ≤ 15 characters per second; minimum 1.2 s (30 frames), maximum 6 s; at least 2 frames between subtitles; avoid crossing shot changes; in sync with speech within 3 frames.
- **Language:** MSA, faithful to the meaning and register of the speaker, never improved (STY-003 §6; RES-002 §10). Names in glossary spelling.
- **Speakers:** a new speaker in the same subtitle starts with a dash. An off-screen speaker is identified once by the lower third or the narration, not in the subtitle.
- **Original audio** stays audible under the subtitle unless a quote voice reads the translation (then the original is lowered, not removed).
- **Never** subtitle Arabic narration in the picture; never place subtitles over lower thirds or on-screen text (move them up to the next safe line if needed).

**Closed captions:** 100 % proofread against the final mix (CHK-007); Arabic and English; essential sound described in brackets («[هتاف الجماهير]»); speaker labels where needed.

| | |
|---|---|
| **Why it exists** | Many voices in football history speak other languages; accurate, comfortable subtitles keep them in their own voice. Closed captions serve viewers who are deaf or hard of hearing, watch without sound, or read better than they listen, and help search. |
| **Use when** | Open subtitles for every non-Arabic speech; closed captions on every film and Short. |
| **Do not use when** | Do not use open subtitles for decoration or emphasis ("kinetic" subtitles), and not for words that are also on a quotation card at the same time. |
| **Common mistakes** | Three-line subtitles; subtitles that flash too fast; auto-generated captions published without proofreading; translations that "improve" the speaker; subtitles colliding with lower thirds. |
| **Quality standard** | 0 subtitle errors at QC; reading speed within limit for 100 % of subtitles; captions in both languages at publish. |
| **Review checklist** | ☐ Every non-Arabic speech subtitled<br>☐ Style, lines and timing within spec<br>☐ Translation faithful and glossary-correct<br>☐ No collisions<br>☐ Arabic and English caption files proofread |

## 6. Accessibility

**Standard**
- **Colour vision:** every graphic type is checked with a colour-vision-deficiency simulator (protanopia, deuteranopia, tritanopia) at S23. Meaning is always also carried by shape, label, line style or position. Gold and Slate differ strongly in hue but little in brightness, so they are always labelled or shaped differently.
- **Photosensitivity:** no more than three flashes in any one-second period and no saturated red flashes. The final master is checked with a photosensitive-epilepsy analyser following ITU-R BT.1702 before G5. Archive with photographers' flash bursts or flickering floodlights is softened (flash frames reduced in brightness) when it fails the test; the change is logged as an accessibility correction, not a content change (BRD-006 §1).
- **Motion comfort:** no rapid zooms, spins or shakes (BRD-002 §8, §12); parallax within limits.
- **Text:** sizes, contrast and holds per §4; no information given only in small text.
- **Captions:** Arabic and English closed captions on every film (§5).
- **Sound and picture:** information spoken only by the narrator also appears visually when it is a key number or name; information shown only as text is short enough to read in time.
- **Distressing content warnings** are both spoken and on screen (RES-001 §7).

| | |
|---|---|
| **Why it exists** | Around one in twelve men has a colour-vision deficiency, many viewers watch without sound, and flashing images can cause seizures. An accessible film is a better film for everyone, and a premium studio is judged by how it treats every viewer. |
| **Use when** | Every film, Short and trailer. |
| **Do not use when** | No exceptions. |
| **Common mistakes** | Gold vs Slate with no labels; red-green coding; goal celebrations with strobing camera flashes left unchecked; captions missing on Shorts. |
| **Quality standard** | CVD check recorded for every graphic type; photosensitivity analyser passed on the final master; captions present at publish. |
| **Review checklist** | ☐ CVD simulation passed, meaning not colour-only<br>☐ Photosensitivity test passed<br>☐ No uncomfortable motion<br>☐ Captions in Arabic and English<br>☐ Warnings spoken and shown |

---

## Dependencies
| Document | Why |
|---|---|
| [BRD-002 Visual Direction Bible](BRD-002-visual-direction-bible.md) | Signatures, hierarchy, motion and technical baseline |
| [LGL-001 Copyright & Fair Use Manual](../legal/LGL-001-copyright-and-fair-use-manual.md) | Font licensing and registration |

## Related Documents
- [BRD-005 Graphics System](BRD-005-graphics-system.md), [BRD-006 Archive & Image Treatment](BRD-006-archive-and-image-treatment.md)
- [STY-003 Scriptwriting Manual](../storytelling/STY-003-scriptwriting-manual.md), §5–§6
- [CHK-007 G6 QC, Packaging & Release Approval](../templates/checklists/CHK-007-g6-release-approval.md)
- Planned: STY-004 Arabic Language & Style Guide, DST-001 Title & Thumbnail Standards, PST-002 Motion Graphics Manual, LGL-002 Licence Register

## Future Improvements
- Test the type scale on five phone models and adjust sizes if any role fails the phone test.
- Confirm the numeral choice (Western digits) with audience research in the first quarter.
- Evaluate a commercial Arabic display family for titles once budget allows; until then the OFL families are the standard.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version: typography (three voices, scale, setting rules), colour palette and rules, readability (sizes, words, holds, contrast, safe areas, phone test), subtitles and captions, accessibility | Founder brief "Visual Direction Bible" (2026-12-01); DEC-013 |
