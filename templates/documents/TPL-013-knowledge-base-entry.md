---
id: TPL-013
title: Knowledge Base Entry
department: Research & Verification
type: template
version: 1.0
status: approved
owner: Lead Researcher
approver: Lead Researcher
created: 2026-12-01
last_reviewed: 2026-12-01
next_review: 2027-03-01
depends_on: [KNW-001, RES-003, RES-006]
related: [RES-002, RES-007, AGT-025]
tags: [template, knowledge-base, football]
---

# TPL-013 — Knowledge Base Entry

> **Purpose.** The frame for every entry in the football knowledge base ([KNW-001](../../knowledge/KNW-001-football-knowledge-base-standard.md)): one entity (player, club, stadium, competition, manager, national team, tactic, era, rivalry, transfer, record, match, culture, controversy or rule), its names, its verified facts with sources and origin, disputes, myths, story notes and open questions.
> **Used at.** Created or enriched within 5 working days of G1 (RES-002 R12), at G2, at G5 (archive notes) and at S36; drafted by the Knowledge Curator Agent or a Researcher; approved by the Lead Researcher.
> **Save as.** `knowledge/<entity-folder>/KB-XXX-NNNN-slug.md` (KNW-001 §2). Fill the facts table with the schema fields for the entity type (KNW-001 §4), core fields first.

---

<!-- COPY FROM HERE -->

```yaml
---
id: KB-XXX-NNNN
entity: player | club | stadium | competition | manager | national-team | tactic | era | rivalry | transfer | record | match | culture | controversy | rule
name_ar:
name_original:
variants: []
status: stub            # stub | partial | core-verified
created: YYYY-MM-DD
last_updated: YYYY-MM-DD
films: []               # AS-NNNN
links: []               # KB-XXX-NNNN of related entries
---
```

# KB-XXX-NNNN — Name in MSA (Original name)

## 1. Identity
| Item | Value |
|---|---|
| Name on screen (MSA, glossary) | |
| Original name | |
| Variants and transliterations | |
| Dates | |
| Places | |

## 2. Facts
One fact per row; core fields of KNW-001 §4 first. Only A or B confidence here (KNW-001 §5).

| Field | Fact | Conf. | Sources (REG-NNNN + location) | Verified in (AS-NNNN C-NNN) | By / date |
|---|---|---|---|---|---|
| | | | | | |

## 3. Disputes (confidence C)
| Question | Account 1 + sources | Account 2 + sources | Wording to use (RES-007 §5) |
|---|---|---|---|

## 4. Myths
| Story told | Verdict (true / false / unproven) | Myth file ref (RES-007 §6) | Film |
|---|---|---|---|

## 5. Story Notes
Notes, not facts: turns, images, witnesses and archive (asset IDs) earlier films found useful, and what did not work.

## 6. Open Questions
| Question | Where evidence might be | Raised in (film) |
|---|---|---|

## 7. Change History
| Date | Change | Evidence | Approved by |
|---|---|---|---|
| | Created | | Lead Researcher |

<!-- COPY TO HERE -->

---

## Dependencies
| Document | Why |
|---|---|
| [KNW-001 Football Knowledge Base Standard](../../knowledge/KNW-001-football-knowledge-base-standard.md) | Structure, schemas, evidence rules |
| [RES-003 Source Registry](../../research/RES-003-source-registry.md) | Source IDs |
| [RES-006 Fact Verification & Confidence Framework](../../research/RES-006-fact-verification-and-confidence-framework.md) | Confidence levels |

## Related Documents
- [RES-007 Myths & Disputed Events](../../research/RES-007-myths-and-disputed-events.md)
- [AGT-025 Knowledge Curator Agent](../../ai/agents/AGT-025-knowledge-curator-agent.md)

## Future Improvements
- Add one filled example per entity type from the first films.

## Revision History
| Date | Version | Author | Change | Reason |
|---|---|---|---|---|
| 2026-12-01 | 1.0 | CEO | Initial version | Football knowledge base (DEC-016) |
