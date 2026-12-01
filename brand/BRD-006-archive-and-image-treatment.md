---
id: BRD-006
title: Archive & Image Treatment
department: Creative & Visual Direction
type: standard
version: 1.0
status: approved
owner: Creative Director
approver: Creative Director
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [BRD-002, RES-001, PRD-008, LGL-001]
related: [BRD-004, BRD-005, PST-004, PRD-005, RES-005]
tags: [brand, archive, restoration, image-enhancement, honesty]
---

# BRD-006 — Archive & Image Treatment

> **Purpose.** How Atlas Studios presents, cleans, enhances and restores archive footage and historical photographs so that they look their best **without becoming something they were not**. This is signature S6, "honest archive" ([BRD-002 §1](BRD-002-visual-direction-bible.md#1-the-atlas-look-in-one-page)).
> **Applies to.** Editors, colourists, assistant editors, motion designers, the Archive Producer, and anyone using restoration or AI enhancement tools.
> **Authority.** Truth first: [RES-001 §9](../research/RES-001-editorial-standards-and-ethics.md#9-honest-pictures-and-sound) and the red lines of [PRD-008 §3](../production/PRD-008-ai-and-automation-in-production.md#3-red-lines) apply to every operation here. Any process applied to a licensed asset must be allowed by its licence ([LGL-001 §7, §11](../legal/LGL-001-copyright-and-fair-use-manual.md#11-licence-terms-we-require)).
> **The golden rule.** *Restore what was there; never add what was not.*

## Contents
1. [Archive Footage Treatment](#1-archive-footage-treatment)
2. [Image Enhancement](#2-image-enhancement)
3. [Historical Photograph Restoration](#3-historical-photograph-restoration)
4. [Records and Disclosure](#4-records-and-disclosure)

---

## 1. Archive Footage Treatment

**Standard**
- **Aspect ratio:** archive is shown in its original aspect ratio. 4:3 material is pillarboxed on Atlas Night with the film grain preset across the whole frame (BRD-002 §10); never stretched, never with blurred copies of itself in the side bars. Cropping 4:3 to 16:9 is allowed only when nothing that matters is lost and the source resolution holds (≤ 120 % scale, BRD-002 §7); it is never used to remove context.
- **Frame rate:** conform to 25 fps. Interlaced sources are de-interlaced with a quality de-interlacer. 30 or 29.97 fps material is converted with motion-compensated conversion only when free of artefacts; otherwise frame blending is preferred over warping. Speed is never changed to fake drama; slow motion only from sources that recorded it, or clearly marked as slowed («بالتصوير البطيء») when the speed change matters to the meaning.
- **Colour and exposure:** normalise only: levels, white balance drift, flicker, exposure jumps between reels. Black-and-white stays black-and-white; colour stays its own colour. No "vintage" grades, no tints, no matching archive to the Atlas grade.
- **Broadcast graphics:** original score bugs, clocks and channel logos are kept when they are part of the evidence; removed or covered only when the licence requires it or they distract, and never in a way that changes a time or a score the viewer relies on.
- **Sound:** original sound is cleaned (hum, clicks, hiss) but never replaced with different crowd or commentary audio as if it were original (RES-001 §9).
- **Source tag:** the first time a significant archive source appears in a film, a small source line may appear bottom right in Plex 28 px Stone Grey («أرشيف: … · 1974») when the source matters to the story or the licence requires it.
- **Identification:** archive is shown as a specific event only when its identification is confirmed (RES-002 §7, item 13); otherwise it is labelled «صورة توضيحية» (RES-001 §9).
- **Photosensitivity:** flash bursts that fail the BRD-004 §6 test are softened and logged (§4).

| | |
|---|---|
| **Why it exists** | Archive is the evidence and the star of our films (BRD-002 V7). Showing it in its own character, cleaned but not disguised, is what makes viewers trust what they see, and it looks more premium than any fake "old film" effect. |
| **Use when** | Every archive clip in every film. |
| **Do not use when** | Restoration effort is not spent on material that only appears for a second in a montage beyond basic normalisation. |
| **Common mistakes** | Stretching 4:3; blurred side bars; tinting black-and-white sepia; frame-rate conversion with warping artefacts; replacing crowd audio; cropping out the score bug that dates the clip; using unidentified clips as a specific match. |
| **Quality standard** | 0 stretched or wrongly identified clips; conversion artefacts invisible on a 65-inch screen; every operation beyond normalisation logged. |
| **Review checklist** | ☐ Original aspect ratio, Night pillarbox with grain<br>☐ Clean 25 fps conversion<br>☐ Normalised only, no "look"<br>☐ Original sound kept, only cleaned<br>☐ Identification confirmed or labelled |

## 2. Image Enhancement

Enhancement means making a low-quality image easier to see: upscaling, sharpening, noise reduction, de-blocking, stabilisation and colourisation. Many tools now use AI and can invent detail.

**Standard: what is allowed**

| Operation | Allowed? | Limits |
|---|---|---|
| Noise and grain reduction | Yes | Keep some grain; faces must not become waxy |
| De-blocking, compression clean-up | Yes | — |
| Sharpening | Yes | No halos at 100 % view |
| Stabilisation | Yes | No warping of people or the pitch; crop ≤ 10 % |
| Upscaling (classic or AI) | Yes, with checks | No invented features on faces, numbers, text, crests or kits; compare side by side with the source at 100 %; reject any output that changes identity, expression or readable detail |
| Frame interpolation (creating in-between frames) | Only for frame-rate conversion (§1) | Never to create slow motion presented as real |
| Colourisation | Rarely, by Creative Director and EIC approval | Only from documented colours (kits, flags, stadium) where known; labelled on screen the first time («صورة ملوّنة») and disclosed in the description (RES-001 §9); never on images of death or disaster |
| Face enhancement or face restoration tools | **No** | They generate a new face |
| Adding missing parts (out-painting, generative fill) | **No** | — |
| Text and number "recovery" by AI | **No** | Unreadable text is transcribed from a verified source on a designed card (BRD-005 §7) |

- **The 100 % test:** before an enhanced shot is approved, the Editor views source and result side by side at 100 % and confirms that no person, number, word, crest or object has changed or appeared.
- **Tools:** only tools approved under PRD-008 §8, with the licence of the asset allowing processing (LGL-001 §7).

| | |
|---|---|
| **Why it exists** | Viewers on large screens deserve watchable images, but modern enhancement can fabricate faces and details. These limits give us the benefit without crossing into synthetic depiction (PRD-008 red line 2). |
| **Use when** | Low-quality archive that is important to the story and would distract or tire the viewer as it is. |
| **Do not use when** | When the original quality is part of the story's texture and is watchable; on any image where enhancement would change identity or detail; when the licence forbids processing. |
| **Common mistakes** | Plastic-looking faces after AI upscaling; invented shirt numbers or sponsor logos; hallucinated crowd faces; colourising for drama; enhancing without logging. |
| **Quality standard** | 100 % of enhanced shots pass the 100 % test and are logged; 0 face-restoration or generative-fill operations. |
| **Review checklist** | ☐ Operation allowed and within limits<br>☐ 100 % test passed and recorded<br>☐ Colourisation approved, labelled and disclosed<br>☐ Tool approved, licence allows processing<br>☐ Logged in the treatment log and AI use log |

## 3. Historical Photograph Restoration

**Standard: allowed**
- Dust, spot and scratch removal.
- Repair of tears, folds and missing corners **only where the missing content is unambiguous** (plain background, a continued line); never across faces, hands, text, numbers or crests.
- Exposure, contrast and tonal correction; correction of fading and colour shift in colour photographs back to their likely original balance.
- Straightening and cropping that keep the meaning (no cropping that removes a person or a context that matters, RES-001 §9).
- Separation into layers for a 2.5D move, within BRD-002 §8 limits, filling the hidden background only with neutral texture, never with invented objects or people.

**Not allowed**
- Adding, removing or moving people, objects, signs, logos or text.
- Changing expressions, poses, gaze or body shape; "beautifying" faces or skin.
- Replacing skies, crowds or backgrounds.
- Combining two photographs into one image presented as a single moment.
- Retouching that hides damage which is itself part of the story (a photograph that survived a fire, a letter that was torn).

**Process**
1. Keep the **original scan** unaltered (master file, highest resolution available, 16-bit TIFF where possible).
2. Restore on a copy; save the **restored master** with a version number.
3. Record every operation in the treatment log (§4).
4. The Visual Director compares original and restored versions before approval.

| | |
|---|---|
| **Why it exists** | Historic photographs are often the only image of a moment. Careful restoration lets them be seen as they were; manipulation would turn evidence into fiction and break the trust Atlas is built on. |
| **Use when** | Every historical photograph used full-frame or with a move. |
| **Do not use when** | Not for photographs whose damage is part of their meaning; not when the licence forbids alteration (some agencies forbid any retouching); not as a reason to delay a film for images that appear only briefly. |
| **Common mistakes** | "Cleaning" a crowd by deleting people; filling a torn face; over-smoothing skin; parallax fills that invent objects; losing the original scan. |
| **Quality standard** | Original and restored masters kept for 100 % of restored photos; every operation logged; Visual Director comparison recorded. |
| **Review checklist** | ☐ Only allowed operations<br>☐ Original scan kept unaltered<br>☐ Repairs only where unambiguous<br>☐ Visual Director compared versions<br>☐ Licence allows retouching |

## 4. Records and Disclosure

- **Treatment log** in `05-edit/AS-NNNN-treatment-log.md`: asset ID (from the clearance log, TPL-011), operations applied, tool and version, operator, date, 100 % test result, approval.
- **AI use log:** every AI-assisted operation is also logged in the project README AI use log (PRD-008 §7).
- **On screen:** colourisation and any reconstruction are labelled (§2; RES-001 §9). Normalisation, cleaning, upscaling and restoration that change nothing visible in content are not labelled on screen.
- **Description:** a line names colourised, upscaled or restored archive («تم ترميم بعض المواد الأرشيفية وتحسين جودتها دون تغيير محتواها»; colourised material named separately).
- **Retention:** original scans and source files are kept with the film's archive for the life of the film plus six years (LGL-001 §14).

---

## Dependencies
| Document | Why |
|---|---|
| [BRD-002 Visual Direction Bible](BRD-002-visual-direction-bible.md) | Signature S6, composition and movement limits |
| [RES-001 Editorial Standards & Ethics](../research/RES-001-editorial-standards-and-ethics.md) | Honest pictures and sound |
| [PRD-008 AI & Automation in Production](../production/PRD-008-ai-and-automation-in-production.md) | AI red lines, approved tools, AI use log |
| [LGL-001 Copyright & Fair Use Manual](../legal/LGL-001-copyright-and-fair-use-manual.md) | Licence permission to process material |

## Related Documents
- [BRD-004 Typography, Colour & Readability](BRD-004-typography-colour-and-readability.md), §6 (photosensitivity)
- [BRD-005 Graphics System](BRD-005-graphics-system.md), §7 (documents)
- [RES-005 Source Hierarchy & Evidence Standard](../research/RES-005-source-hierarchy-and-evidence-standard.md) (digital and visual evidence)
- Planned: PRD-005 Archive & Footage Sourcing, PST-004 Colour & Delivery Specs

## Future Improvements
- List approved restoration, upscaling and conversion tools with their settings once tested (with OPS-004).
- Build a before/after reference set from the first films for training.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version: archive footage treatment, image enhancement limits, photograph restoration, records and disclosure | Founder brief "Visual Direction Bible" (2026-12-01); DEC-013 |
