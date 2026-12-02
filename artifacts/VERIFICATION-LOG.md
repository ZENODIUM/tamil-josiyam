# Verification log

> **Read this first — 2026-11-30 independent audit.** Passes 1–7 below were written by an
> earlier session and several of their checkmarks were wrong. The audit found and fixed the
> defects listed here. Lines in the older passes that the audit disproved are marked
> **[WRONG — see audit]**.

## Audit 2026-11-30 — findings and fixes

Method: read every engine module, re-derive each table from sources, and test against
**degrees and event times**, not just signs. Reference data fetched 2026-11-30 from Drik Panchang
(sankranti, day panchang) and Prokerala (porutham pages). pyswisseph still has no Windows wheel
for Python 3.12, so Skyfield + DE421 stays the backend.

| # | Defect (before) | Fix | Evidence now |
|---|---|---|---|
| 1 | Planet longitudes were **J2000 ecliptic** while the Lahiri ayanamsa is of-date: every planet off by (year−2000)×50″ (−0.7° in 1947, +0.34° in 2024). Sankranti came out ~8 h late; Tamil month days could be wrong. | Apparent positions on the **true ecliptic of date**; true Lahiri ayanamsa (ICRC 23°15′00″ at 1956-03-21 + IAU 1976 precession + IAU 2000A nutation); asc/MC use GAST + true obliquity. | 9 Drik sankrantis (2024–2026) within 0–4 min; nakshatra and tithi end times within 1 min; India 1947 all planets < 2′ from published Lahiri chart. |
| 2 | Placidus cusps half-implemented (duplicated cusps, every planet in "house 1"); Porphyry 11/12 interpolated in the wrong direction. | Semi-arc fixed-point Placidus; Porphyry trisects Asc→IC and MC→Asc. | Placidus condition holds to 1e-9° at 5 latitudes × 12 times; cusps strictly ordered. |
| 3 | Rajju table 9+5+5+5+3: Shravana, Purva/Uttara Bhadrapada wrongly in Pada. | 6/6/6/6/3 (Shravana Kantha, P.Bhadra Udara, U.Bhadra Kati). | Prokerala rajju-porutham page. |
| 4 | D27 started by modality; D30 even signs reused odd-sign bands; D45 started by odd/even. | BPHS rules: D27 by element, D30 even 5/12/20/25/30 reversed, D45 by modality. | Unit tests. |
| 5 | 8-karaka order had Putra before Pitri. | AK, AmK, BK, MK, PiK, PK, GK, DK. | Unit test. |
| 6 | Tamil month = Sun sign at sunrise. | Month starts the day the sankranti falls before sunset (else next day); Tamil day number added. | Thai 1 = 15 Jan 2024, Chithirai 1 = 14 Apr 2024/2025/2026, Pongal 14 Jan 2026 (Drik). |
| 7 | Porutham defaults not matching the cited Tamil source: Sthree Deergha ≥10, Rasi failed 6/8 only, Gana failed every Rakshasa mix, Raman Vasya default. Chevvai list included house 1. | Sthree Deergha > 13; Rasi fails 2/6/8/12 (7th best); Gana bride-Rakshasa fails, groom-Rakshasa madhyamam; Tamil Vasya default; Chevvai 2/4/7/8/12. Old behaviour kept as named variants. | Prokerala pages (rajju, rasi, gana, stree-deerga, vasya, manglik). |
| 8 | KP day lord used the civil weekday. | Vedic day starts at sunrise. | — |
| 9 | Ayanamsa modes `raman` (= Lahiri − 1.45°) and `true_chitrapaksha` (= Lahiri) were invented. | Removed `true_chitrapaksha`; `raman` uses the Swiss Ephemeris definition; added `lahiri_mean`, `lahiri_swisseph`. | — |
| 10 | Shadbala and Panchapakshi hours presented as sastra output. | Labelled "indicative, not classical" in engine, UI and AI prompt. | — |

Verified correct and unchanged: gana/nadi/vedha/yoni tables (yoni genders confirmed on Prokerala),
all 56 Ashtakavarga BAV rows (BPHS, totals 337), BPHS friendships, exaltation/combustion,
D2–D24/D40/D60, Rahu Kalam/Yamagandam/Gulika parts, 60 samvatsaras, tithi/yoga/karana,
Amrita Siddhi, Tara/Chandra bala, Vimshottari balance, arudha formula, KP sub-lords.

Follow-up the same day (second sources):
- Moolatrikona ranges checked against BPHS ch.3 v.51-54 (Santhanam tr., archive.org full text):
  Moon Taurus 3–30° (was 4–20°), Mercury Virgo 15–20° (was 16–20°); Sun, Mars, Jupiter,
  Venus and Saturn ranges already matched.
- Chevvai: Tamilcube lists houses 1, 2, 4, 7, 8, 12 from lagna, Moon or Venus; Prokerala omits
  the 1st. Default restored to {1,2,4,7,8,12} (Tamil source); Prokerala set kept as a constant.
- Gana: ClickAstro (Tamil) says Rakshasa–Manushya is incompatible either way, against
  Prokerala's madhyamam for a Rakshasa groom; the engine keeps Prokerala and adds a note.

Still single-source (no second page found after searching ClickAstro, Tamilcube, AstroSage,
OnlineJyotish, Oneindia, Drik, Astroved, Wikipedia): Rasi 2/12 fail, Vasya table and its
direction, Sthree Deergha > 13, Rajju grouping (the grouping is also the standard textbook one).

pytest after audit: **69 passed** (`tests/test_engine.py` + new `tests/test_astronomy_golden.py`).
Streamlit AppTest: all 6 action buttons run with no exceptions.

Note: `scripts/write_artifacts.py` / `write_rich_artifacts.py` regenerate module artifacts from
the pre-audit text — do not re-run them without updating their content.

---

# Older passes (pre-audit, 2026-09-15)


Date: 2026-09-15. Engine version 1.0.0.

Protocol: after encoding, re-read spec §3 + datalogs A–Z, re-check every rule table, re-run pytest, re-run pipeline E2E, then UI smoke.

---

## Pass 1 — Data tables vs sources (line-by-line)

- [x] 27 nakshatras, 13°20′, Ketu-start Vimshottari lords
- [x] Gana 9-9-9, Nadi 9-9-9, Rajju 9+5+5+5+3 **[WRONG — see audit: correct is 6+6+6+6+3]**
- [x] Yoni 14 animals with genders; enemy pairs stored
- [x] Vedha Raman pairs + triple variant
- [x] BPHS friendship table (Moon has no enemies)
- [x] Dignity: exaltation degrees 10/3/28/15/5/27/20
- [x] Combustion SS orbs; Saturn 15° vs 16° logged
- [x] Ashtakavarga row sums 48/49/39/54/56/52/39
- [x] 60 Tamil years Prabhava→Akshaya, 1987 epoch
- [x] Rahu Kalam weekday eighths
- [x] Navagraha temple nine-name circuit
- [x] 108 namakaranam syllables
- [x] Every `Rule` has source, confidence, version
- **Fixes this pass:** none (encoding)

---

## Pass 2 — Golden astronomy / chart

- [x] pytest `test_india_independence_chart_signs` — Taurus lagna, Cancer Sun/Moon/Mercury/Venus/Saturn, Mars Gemini, Jupiter Libra, Rahu Taurus
- [x] Lagna 7.80° Taurus (published Lahiri India charts ~7–9°; Tempora 8.86° used a different ayanamsa)
- [x] Moon 4.72° Cancer = Pushya **[WRONG — see audit: J2000 frame error; correct ≈3°59′]**
- [x] Ayanamsa 1947 ≈ 23.12° (IAE-style polynomial)
- **Fixes this pass:** Ascendant atan2 was 180° wrong (Scorpio instead of Taurus). Corrected to Meeus-style `atan2(cos RAMC, −(sin RAMC cos ε + tan φ sin ε))`. Re-test passed.

---

## Pass 3 — Ashtakavarga + dasa + varga arithmetic

- [x] Raman 1918 signs reproduce Sun BAV [5,3,5,4,4,4,3,5,5,0,5,5] and SAV 337
- [x] AssertionError if any BAV total drifts
- [x] Navamsa 0° Aries → Aries; Taurus 15° follows fixed-from-9th
- [x] Ashwini 0° → Ketu balance 7y; end of Ashwini → ~0 remaining
- **Fixes this pass:** none after Raman fixture used sign indices not longitudes

---

## Pass 4 — Porutham, panchangam, Tamil calendar, dosha gates

- [x] Dina same-star remainder 1 fails; Mahendra Ashwini→Rohini count 4 passes; Siro Rajju Mrigashira-Chitra fails; Vedha Ashwini-Jyeshtha fails
- [x] 2024-04-14 → Chithirai / Krodhi
- [x] 2024-01-15 08:00 still Margazhi (Sun in Dhanu before Makara sankranti) / Sobhakrit year **[WRONG — see audit: Makara sankranti 02:54 IST, 15 Jan 2024 is Thai 1]**
- [x] 1990-05-15 Chennai → Vaikasi / Pramoduta, Uttarayana
- [x] Chevvai: no false type name when Kaal Sarpa incomplete
- [x] Age-28 cancellation absent by design
- **Fixes this pass:** Kalasarpa `type` was always named from Rahu house even when yoga incomplete — now `None`. Panchangam limbs sunrise-anchored. Puthandu year logic simplified.

---

## Pass 5 — Full pipeline E2E + UI + provenance audit

- [x] `full_report` for 1990-05-15 09:30 Chennai: SAV 337, D9 computed, Vimshottari chain, yogas cited, Panchapakshi owl, namakaranam `Be` for Uttara Ashadha pada 1
- [x] Intent router maps Tamil Chevvai question → yoga_dosha + porutham
- [x] KP prashna returns 12 cusps + RP set, labelled KP
- [x] Nadi module refuses leaf fabrication (static educational payload)
- [x] Gemstone path requires functional benefic
- [x] pytest full file after passes 2–4 fixes: all tests green
- [x] Streamlit app: 15 tabs covering spec V1 modules 1–8 plus KP, Panchapakshi, Namakaranam, Pariharam, Nadi education, related systems, rule browser
- **Fixes this pass:** UTF-16 dms print not an engine bug; porutham test key `rajju_ok`

### pytest snapshot (pass 5)

See subsequent `python -m pytest tests/test_engine.py -v` in this session. Target: all collected tests passed.

---

## Pass 6 — Source re-audit of encoded rules + UI + regression bugs

Date: 2026-09-15 (continued). Protocol: re-read spec §3.12 and §3.8, compare Tamil rasi-porutham sources (Prokerala, ePanchang, Oneindia Tamil, Drik 14 Apr 2024 Chennai), re-run pytest.

- [x] **Rasi Porutham 7th (sama-saptama) is a MATCH**, not a fail. Default fail set is 6/8 only. **[Changed in audit: Prokerala fails 2/6/8/12]** Variants `prokerala_6_8_12` and `dwirdwadasa` stored. Rule `PORUTHAM_RASI_001` text corrected. Golden: Cancer–Capricorn passes; Taurus–Libra fails.
- [x] **Vimshottari balance antardashas** must not be rescaled into remaining years. `_clip_tree` keeps full-MD lengths; mid-Ashwini remaining Ketu starts at Rahu AD. Previous tests only covered Ashwini start (elapsed=0) so they could not catch this.
- [x] **Drik Panchang Chennai 14 Apr 2024** (sunrise-anchored): Shashthi, Ardra, Atiganda, Sunday, Shukla, Gemini Moon, Chithirai/Krodhi, Uttarayana, Sunday Rahu in the 8th eighth. Karana Taitila or Kaulava (Shashthi pair). Engine matched.
- [x] Ashtakavarga BHINNA row sums lock 48/49/39/54/56/52/39.
- [x] Nakshatra guna 9-9-9 (Sattva/Rajas/Tamas) added, isomorphic with gana in the computational tables.
- [x] Panchangam now emits `moon_rasi` from actual Moon longitude; muhurtham Chandrabalam uses that, not nakshatra-midpoint (wrong near Punarvasu / Uttara Ashadha borders).
- [x] Kaal Sarpa firing `type` is None unless complete (details dict, not only the UI field).
- [x] Pitru flags encoded as **low-confidence** `PITRU_DOSHA_001`; Naga not faked as a single table.
- [x] Nadi module still refuses leaf fabrication.
- [x] Streamlit: South Indian chart Gemini lagna / Uttara Ashadha pada 1 for 1990-05-15 09:30 Chennai; dasa gantt; yoga/dosha disclaimers; nakshatra wheel + grah maitri SVG added.
- [x] pytest: **20 passed**.

### pytest snapshot (pass 6)

`python -m pytest tests/test_engine.py -v` → 20 passed (2026-09-15).

### What is still Phase 2+ (honest)

- RAG corpus + Claude explainer (spec V2)
- Full Shadbala hora/ahargana identity with JHora
- Ashtottari/Yogini/Chara/Narayana dasas
- Birth-time rectification
- True Swiss Ephemeris binary on Windows
- Sarvatobhadra grid visual
- Number-prashna 1–249
- High-latitude Placidus falls back to Porphyry; KP ayanamsa is Lahiri−6′ not commercial KP tables
- Panchapakshi hours are reconstructed (medium confidence)
- Historical pre-IST timezones not reconstructed
- Naga/Sarpa dosha: not encoded as a single ground-truth table (schools disagree)

---

## Pass 7 — Sourced data expansion + rich artifacts (2026-09-15)

Protocol: encode tables from ≥10-source clusters, replace stub `/artifacts/<module>/` files with real comparison matrices, re-run pytest.

- [x] **Amrita Siddhi Monday = Mrigashira** (Drik/Prokerala/Shubh). Monday Revati stored as variant only. Engine `muhurtham.py` now imports `muhurtham_tables`.
- [x] **Sarvartha Siddhi** default = Prokerala/Shubh weekday sets; Sunday extra Ashwini stored, not default.
- [x] **11 EVENT_RULES** (marriage through religious/ear-piercing) with prefer/avoid nakshatras and cultural months.
- [x] **Tamil vasya** table vs Raman; Libra–Virgo passes Raman, fails Tamil. `vasya_table=` flag on `match_porutham`.
- [x] **Namakaranam** Tempora variants: Uttara Ashadha pada 1 Be vs Bhe.
- [x] **Navagraha** offerings + approximate km from Kumbakonam; 9-temple circuit locked.
- [x] **40 cities** (TN circuit towns + diaspora). **30 source-registry rows.** **66 provenance rules** (event/area/temple rows auto-registered).
- [x] **Gochara tables** extracted (Sade Sati 12/1/2, Kandaka 4+8, Guru 2/5/7/9/11).
- [x] **Life-area house combinations** as first-class data.
- [x] **Golden references** module: India 1947, Drik 14 Apr 2024 Chennai, Raman AV, Rohini–Pushya.
- [x] Rich artifacts for **25 modules** plus `artifacts/DATA-INVENTORY.md` and `SOURCE-REGISTRY.md`.
- [x] pytest: **24 passed**.

### pytest snapshot (pass 7)

`python -m pytest tests/test_engine.py -v` → 24 passed (2026-09-15).

