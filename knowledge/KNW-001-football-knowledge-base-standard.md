---
id: KNW-001
title: Football Knowledge Base Standard
department: Research & Verification
type: standard
version: 1.0
status: approved
owner: Lead Researcher
approver: Editor-in-Chief
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [RES-002, RES-003, RES-005, RES-006, RES-007, AIS-001]
related: [TPL-013, PRD-006, DST-006, AGT-025, CHK-002, CHK-009]
tags: [knowledge-base, football, entities, verification, continuous-learning]
---

# KNW-001 — Football Knowledge Base Standard

> **Purpose.** How Atlas builds a lasting, verified memory of football: which things we record (players, clubs, stadiums, competitions, managers, national teams, tactics, eras, rivalries, transfers, records, matches, culture, controversies, rules), how each entry is structured, what evidence a fact needs to enter, and how every film enriches the base. Each film should start from everything earlier films proved.
> **Applies to.** Researchers, Fact-Checkers, writers, the Knowledge & Asset Manager and the research, story and visual agents (AIS-001 §11).
> **Authority.** Level 5 standard under [RES-002 Research & Verification Bible](../research/RES-002-research-and-verification-bible.md) (step R12) and [RES-006](../research/RES-006-fact-verification-and-confidence-framework.md). The knowledge base is a **source of leads and verified history, never a substitute for a film's own claims register**.

## Contents
1. [Principles](#1-principles)
2. [Structure and IDs](#2-structure-and-ids)
3. [The Entry Frame](#3-the-entry-frame)
4. [Entity Schemas](#4-entity-schemas)
5. [Evidence Rules](#5-evidence-rules)
6. [Using the Knowledge Base in a Film](#6-using-the-knowledge-base-in-a-film)
7. [Enrichment Loop: After Every Film](#7-enrichment-loop-after-every-film)
8. [Conflicts and Corrections](#8-conflicts-and-corrections)
9. [Roles](#9-roles)
10. [Quality and KPIs](#10-quality-and-kpis)
11. [Portability](#11-portability)

---

## 1. Principles

| # | Principle | In practice |
|---|---|---|
| K1 | **Only verified facts are stated as facts.** | A fact enters as A or B confidence (RES-006 §5) with sources; disputed (C) facts enter as disputes with each account; unconfirmed (D) and false (X) items enter only as myths or open questions. |
| K2 | **Every fact remembers where it came from.** | Source (REG-NNNN with location), the film and claim ID that verified it (AS-NNNN C-NNN), who verified it and when. |
| K3 | **Atomic facts, linked entities.** | One fact per line; people, clubs, matches and competitions link to each other by ID, so a fact is written once. |
| K4 | **Grow from films, not from browsing.** | Entries are created and enriched from locked research (G1) and post-mortems (S36), not filled from general reading. A stub is fine. |
| K5 | **Arabic first, multilingual always.** | Every entity has its MSA name as used on screen, its original-language name and common variants, so searches and scripts agree. |
| K6 | **History changes with evidence only.** | A fact is never changed without new evidence and a history line (§8). |

## 2. Structure and IDs

```text
knowledge/
  README.md                       index and search tips
  KNW-001-football-knowledge-base-standard.md
  players/  clubs/  stadiums/  competitions/  managers/
  national-teams/  tactics/  eras/  rivalries/  transfers/
  records/  matches/  culture/  controversies/  rules/
```

| Entity | Folder | Entry ID | Example file |
|---|---|---|---|
| Player | `players/` | `KB-PLY-NNNN` | `KB-PLY-0001-pablo-aimar.md` |
| Club | `clubs/` | `KB-CLB-NNNN` | `KB-CLB-0001-river-plate.md` |
| Stadium | `stadiums/` | `KB-STD-NNNN` | `KB-STD-0001-el-monumental.md` |
| Competition | `competitions/` | `KB-CMP-NNNN` | `KB-CMP-0001-copa-libertadores.md` |
| Manager | `managers/` | `KB-MGR-NNNN` | |
| National team | `national-teams/` | `KB-NAT-NNNN` | |
| Tactic or system | `tactics/` | `KB-TAC-NNNN` | |
| Era | `eras/` | `KB-ERA-NNNN` | |
| Rivalry | `rivalries/` | `KB-RIV-NNNN` | |
| Transfer | `transfers/` | `KB-TRF-NNNN` | |
| Record | `records/` | `KB-REC-NNNN` | |
| Match | `matches/` | `KB-MAT-NNNN` | |
| Culture (fans, chants, media, rituals) | `culture/` | `KB-CUL-NNNN` | |
| Controversy | `controversies/` | `KB-CTV-NNNN` | |
| Rule and its history | `rules/` | `KB-RUL-NNNN` | |

- IDs are permanent, issued in sequence by the Knowledge & Asset Manager in the folder README. File names: ID plus a lowercase English slug of the common name (COM-003 §4 character rules).
- Entries are **records, not documents**: they use the entry frame (§3), are listed in their folder README, and are not listed in the Document Register.
- One entity, one entry. Name changes (a club renamed, a stadium rebuilt) stay in the same entry with dated names; a genuinely new entity (a new stadium on another site) gets a new entry linked to the old one.

## 3. The Entry Frame

Every entry is made from [TPL-013 Knowledge Base Entry](../templates/documents/TPL-013-knowledge-base-entry.md) and has:

1. **Frontmatter:** `id`, `entity`, `name_ar`, `name_original`, `variants`, `status` (`stub` · `partial` · `core-verified`), `created`, `last_updated`, `films` (AS-NNNN list), `links` (related entry IDs).
2. **Identity:** names (MSA as used on screen, original, variants and transliterations agreed in the glossary), dates, places.
3. **Facts table:** the schema fields of §4, one fact per row:

| Field | Fact | Conf. | Sources | Verified in | By / date |
|---|---|---|---|---|---|
| Born | `<date>`, `<place>` | A | REG-NNNN p.N; REG-NNNN | AS-NNNN C-NNN | `<initials>` / `<date>` |

4. **Disputes:** every C-level question with each account, its sources and the RES-007 §5 wording to use.
5. **Myths:** stories told about the entity, with verdict and the myth file reference (RES-007 §6).
6. **Story notes:** what earlier films found useful: turns, images, witnesses, archive that exists (asset IDs), and what did not work. Marked as notes, not facts.
7. **Open questions:** what we do not know yet, and where the evidence might be.
8. **Change history:** date, change, evidence, approver.

**Status:** `stub` (identity only), `partial` (some schema fields verified), `core-verified` (every *core* field of §4 at A or B).

## 4. Entity Schemas

Core fields (**bold**) are needed for `core-verified`. Every field is a fact row with confidence and source.

| Entity | Fields |
|---|---|
| **Player** | **Full name, known-as names, birth date and place, nationality(ies), position(s), career clubs with dates (link CLB), national team caps and goals with dates (link NAT)**; death date; height and foot (with source, they vary); honours (link CMP); key matches (link MAT); transfers (link TRF); records (link REC); managers played under (link MGR); quotes (exact, sourced); family and private life only where public and relevant (RES-001 §7) |
| **Club** | **Official name and former names with dates, founding date and founders, city and country, stadiums with dates (link STD), colours and crest history, major honours (link CMP)**; ownership history; supporters' identity and groups (link CUL); rivalries (link RIV); eras (link ERA); notable players and managers; financial and legal events |
| **Stadium** | **Name(s) with dates, location, opening date, capacity history with counting basis**, owner, architect, record attendance (link REC) with source and counting rule, renovations, closures, disasters (handled under RES-001 §7), notable matches (link MAT) |
| **Competition** | **Official name and former names, organiser, first edition, format by period (teams, rounds, points, tie-breaks), winners by edition**; scope (club, national, continental), prize structure where documented, records (link REC), rule changes (link RUL) |
| **Manager** | **Full name, birth date and place, nationality, clubs and national teams managed with dates, honours**; playing career (link PLY), tactical identity (link TAC), assistants, quotes |
| **National team** | **Federation, FIFA and confederation membership dates, major tournament appearances and results by edition, managers with dates**; kits and nicknames, records, rivalries, political context handled under RES-001 §5 |
| **Tactic or system** | **Name(s), definition, period of use, origin as evidenced (with dispute where origin is contested), key teams and managers using it**; diagrams (BRD-005 tactical rules), evolution, counter-tactics, rule changes that affected it |
| **Era** | **Name, dates and the reason for the boundaries, defining rules and formats, dominant teams and styles**; economic and media context, key events, what a viewer must know to understand matches of the period |
| **Rivalry** | **Parties, origin as evidenced, head-to-head record by competition with source and cut-off date**; key matches, cultural and political dimensions (neighbour test, RES-001 §5), incidents |
| **Transfer** | **Player, from, to, date, type (permanent, loan, free), fee as reported with currency, source and confidence (fees are often disputed)**; context, clauses only where documented, aftermath |
| **Record** | **What is measured, exact definition and counting rule, holder, value, date set, competitions included, source and cut-off date**; previous holders; disputes about counting (RES-006 superlatives need the highest bar) |
| **Match** | **Date, competition and round, venue, teams, score (full time, extra time, penalties), scorers with minutes, line-ups, referee, attendance with counting basis**; context, key moments with archive availability, broadcast and archive sources, controversies (link CTV) |
| **Culture** | **Subject (chant, ritual, fan group, media programme, song, nickname), community, period, origin as evidenced**; meaning, variants, sensitivities |
| **Controversy** | **What happened, when, parties, the accounts and their sources, official outcomes (rulings, sanctions), current confidence per element**; legal sensitivity notes (RES-001 §6, §13), how Atlas has presented it before |
| **Rule** | **Law and wording, date introduced and by whom (IFAB, FIFA, competition), what it replaced**; reasons given at the time, effects on play and on records, later amendments |

## 5. Evidence Rules

- **Entry bar:** a fact enters the knowledge base only after it reached A or B in a film's claims register and the film passed G1 (or, for facts first checked later, G2), or after an equivalent check by the Lead Researcher with RES-006 §3 minimum evidence. C facts enter only in the Disputes section.
- **Sources** are cited by Source Registry ID (RES-003 `REG-NNNN`) with location; a source not yet in the registry is added first.
- **Numbers** carry their counting rule and cut-off date (e.g. "goals in official competitions only, to 30 June 2026").
- **Quotes** are exact, in the original language, with an Arabic translation marked as translation.
- **Dates** use the format of RES-002 §9; uncertain dates are marked ("c. 1934", "between March and May 1950").
- **Pictures and archive:** the base records that an asset exists and where (clearance log asset ID), never the asset itself; rights stay with the clearance process (LGL-001).
- **Never** enters: anything from AI output without a verified source; anonymous claims; private information beyond RES-001 §7; allegations not cleared under RES-001 §6.

## 6. Using the Knowledge Base in a Film

| Stage | Use |
|---|---|
| S01–S04 Development | Search the base for what Atlas already knows and has filmed; avoid repeating a story without a new angle; read open questions and story notes |
| S05 Research | Start the research plan from the entries (the Knowledge Curator Agent builds a read pack, AGT-025); go to the cited sources, not to the entry |
| S07, S13 Fact-checking | **Carry-over rule:** a KB fact used in a film becomes a claim in that film's register. A non-critical fact at A with T1 sources may be carried over after the Fact-Checker re-reads the cited source at the cited location; a **story-critical** claim is always re-verified in full (RES-006 §5). Confidence is never inherited without that check |
| S14 Visual research | Use the archive notes to find known assets faster |
| S28–S30 Packaging | Check superlatives and records in titles and descriptions against record entries |

## 7. Enrichment Loop: After Every Film

| When | Who | What enters the base |
|---|---|---|
| Within 5 working days of G1 (RES-002 R12) | Knowledge Curator Agent drafts; Researcher completes; Lead Researcher approves | New entities as stubs or partials; verified facts (A/B) with sources and claim IDs; disputes (C) with accounts; myths with verdicts; open questions the film could not answer |
| At G2 | Fact-Checker | Facts first verified during the script fact-check (S13) |
| At S27 (G5) | Archive Producer | Archive notes: what exists, where, its identification status and asset IDs |
| At S35–S36 (G8) | Lead Researcher with the post-mortem | Corrections from the audience (after EIC ruling), story notes (what worked on screen), new open questions, viewer-supplied leads (as leads only) |

**Definition of done for a film:** every A/B claim about a recurring entity (anyone or anything likely to appear again) is in the base, every new entity has at least a stub, and the research package item "Knowledge base updates" (RES-002 §7, item 20) lists the entry IDs. G8 checks it (CHK-009).

## 8. Conflicts and Corrections

- New evidence that contradicts an entry: the Researcher opens a conflict note in the entry (E2 to the Lead Researcher, AIS-001 §9); the fact is marked "under review" until resolved; resolution follows RES-006 (stronger evidence wins; C if unsettled).
- If a published film used the old fact, the conflict goes to the Editor-in-Chief for a corrections decision (RES-001 §12).
- Every change keeps the old value in the change history with date, evidence and approver. Facts are never silently overwritten.
- Conflicts unresolved for more than 30 days are listed in the monthly knowledge report.

## 9. Roles

| Role | Responsibility |
|---|---|
| Editor-in-Chief | Folder owner; final word on disputes, sensitive entries and corrections |
| Lead Researcher | Owns this standard; approves every fact that enters or changes |
| Researchers and Fact-Checkers | Complete and verify entries from their films |
| Knowledge & Asset Manager | Runs the system: IDs, indexes, structure, links, monthly report |
| Archive Producer | Archive notes |
| Knowledge Curator Agent (AGT-025) | Drafts entries and read packs; never approves (AIS-001 §11) |

## 10. Quality and KPIs

| KPI | Target |
|---|---|
| Facts with source, confidence and origin claim ID | 100 % |
| Facts entered below B (outside Disputes or Myths) | 0 |
| Days from G1 to base update | ≤ 5 working days |
| Research hours saved on films reusing entries (Lead Researcher estimate) | Rising per quarter |
| Carry-over facts found wrong later | 0 |
| Conflicts open > 30 days | 0 |

**Monthly knowledge report** (Knowledge & Asset Manager): entries added and changed, status mix, open conflicts, most-used entries.

## 11. Portability

The base is built to move intact into its own repository (`atlas-football-knowledge`) when the long-term architecture is adopted (after about 20–30 films). Therefore: entries link to each other with relative links inside `knowledge/` only; company documents are cited by ID in plain text; project material is cited by `AS-NNNN` and claim ID, never by path.

---

## Dependencies
| Document | Why |
|---|---|
| [RES-002 Research & Verification Bible](../research/RES-002-research-and-verification-bible.md) | Step R12 and the research package |
| [RES-003 Source Registry](../research/RES-003-source-registry.md) | Source IDs |
| [RES-005 Source Hierarchy & Evidence Standard](../research/RES-005-source-hierarchy-and-evidence-standard.md) | Source tiers |
| [RES-006 Fact Verification & Confidence Framework](../research/RES-006-fact-verification-and-confidence-framework.md) | Confidence levels and minimum evidence |
| [RES-007 Myths & Disputed Events](../research/RES-007-myths-and-disputed-events.md) | Myths and disputes |
| [AIS-001 AI Workforce Operating Model](../ai/AIS-001-ai-workforce-operating-model.md) | Agent read and write rules |

## Related Documents
- [TPL-013 Knowledge Base Entry](../templates/documents/TPL-013-knowledge-base-entry.md)
- [AGT-025 Knowledge Curator Agent](../ai/agents/AGT-025-knowledge-curator-agent.md)
- [PRD-006 Stage Manual](../production/PRD-006-stage-manual.md), S36; [CHK-002 G1](../templates/checklists/CHK-002-g1-research-locked.md); [CHK-009 G8](../templates/checklists/CHK-009-g8-closed.md)
- [DST-006 Post-Mortem Process](../distribution/DST-006-post-mortem-process.md)

## Future Improvements
- Add a search index (names in Arabic and Latin script) once the base holds 100 entries.
- Generate entity relationship views (player–club–match) at scaling stage 2 (AIS-001 §13).

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version: principles, structure and IDs, entry frame, schemas for 15 entity types, evidence rules, use in films with carry-over rule, enrichment loop, conflicts, roles, KPIs, portability | Founder brief "Execution System & Long-Term Architecture" (2026-12-01); DEC-016 |
