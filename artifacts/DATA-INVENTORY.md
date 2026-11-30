# Data inventory — 2026-09-15

Machine-readable tables added or expanded in the V1.1 data pass. Nothing here is LLM-recalled at runtime.

| File | What it holds |
|---|---|
| `data/nakshatras.py` | 27 stars, padas, gana/nadi/guna, yoni, rajju, vedha |
| `data/rasis.py` | 12 rasis, lords, dignity helpers |
| `data/planets.py` | friendship, vimshottari, combustion, exaltation |
| `data/porutham_tables.py` | 10/12 schemas, Raman vs **Tamil vasya** |
| `data/muhurtham_tables.py` | Tara, Chandra, **Amrita (Mon=Mrigashira)**, Sarvartha, **11 EVENT_RULES** |
| `data/gochara_tables.py` | Sade Sati / Ashtama / Kandaka / Guru houses |
| `data/tamil_calendar.py` | months, 60 years, Rahu kalam eighths |
| `data/namakaranam.py` | 108 syllables + **Tempora variants** (Be vs Bhe) |
| `data/remedies.py` | Navagraha circuit, offerings, **km from Kumbakonam** |
| `data/panchapakshi.py` | birth-bird 5/6/5/5/6 |
| `data/ashtakavarga.py` | BAV tables + Raman 1918 golden |
| `data/cities.py` | **35+** TN / diaspora places with tz |
| `data/terminology.py` | aliases including temples, tarabalam, sama-saptama |
| `data/source_registry.py` | **20+** cited works with trust tier |
| `data/golden_references.py` | India 1947, Puthandu 2024 Drik, Raman AV, porutham |
| `data/life_areas.py` | house-combination life areas |
| `data/rules_catalog.py` | provenance rows auto-extended from event/temple/area tables |

Engine wiring: `engine/muhurtham.py` imports Amrita/Sarvartha/EVENT_RULES; `engine/porutham.py` has `vasya_table`; `engine/gochara.py` imports house sets.
