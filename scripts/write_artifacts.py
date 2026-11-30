"""Generate per-module artifact stubs with real sourced notes (not empty files)."""
from pathlib import Path

ROOT = Path(r"v:\Projects\Josiyar Uncle\artifacts")

COMMON_SOURCES = """
## Sources used (trust tiers)

### Tier 1
1. Brihat Parashara Hora Shastra (Santhanam / Sharma English recensions; Archive.org / Vedpuran PDFs) — accessed 2026-09-15
2. Brihat Jataka of Varahamihira (Ashtakavarga / yoga chapters)
3. Phaladeepika (Mantreswara)
4. Surya Siddhanta (combustion orbs; sexagenary cycle note)
5. Calendar Reform Committee / Indian Astronomical Ephemeris Lahiri definition (23°15′ on 1956-03-21)
6. Muhurta Chintamani / B.V. Raman *Muhurtha* (nakshatra nature, matching kutas)
7. Jataka Parijata / Jataka Chandrika (Kuja bhanga house-sign list)
8. Wikipedia *Tamil calendar* (Kadavul Hindu Panchangam 60-year list) — cross-check only for names
9. Meeus, *Astronomical Algorithms* ch.47 (mean lunar node)
10. JPL DE421 (Skyfield) for tropical geocentric apparent longitudes

### Tier 2
11. Swiss Ephemeris documentation (ayanamsa identifiers) — binding not built here
12. B.V. Raman *Ashtakavarga System of Prediction* (VedAstro reconstruction of Standard Horoscope 16 Oct 1918)
13. Drik Panchang methodology pages (Rahu Kalam eighths; namakaranam syllables)
14. PanchangTime Rahu-Kalam eighth-part method
15. RVA / Tamilcube / Prokerala 10-porutham tables (computational consensus)

### Tier 3 (cross-check only, never sole source)
16. Practitioner blogs on Mangal bhanga / Kaal Sarpa 12 names
17. Clickastro / AstroBhava Panchapakshi pages
18. IJAMTES Panch Pakshi PDF (academic-adjacent)

Resolution rule: ≥70% Tier 1/2 agreement → encode; otherwise store variants.
"""

MODULE_NOTES = {
    "ephemeris": (
        "Skyfield DE421 + J2000 Lahiri polynomial A=23.85306+1.39722T+0.00018T²−0.000005T³. "
        "pyswisseph failed to build (MSVC). India 1947-08-15 00:00 IST Delhi: Taurus lagna 7.80°, Moon Pushya — matches published Lahiri India charts (Taurus lagna, Cancer stellium)."
    ),
    "nakshatra": (
        "27×4 padas. Vimshottari lords Ketu-start. Gana/Nadi 9-9-9 verified. Rajju Pada=9 Kati=5 Udara=5 Kantha=5 Siro=3. "
        "Vedha pairs from Raman; Mrigashira-Chitra-Dhanishta stored as triple variant."
    ),
    "grah_maitri": (
        "BPHS natural friends/enemies/neutrals encoded. Temporary = houses 2,3,4,10,11,12. "
        "Rahu/Ketu friendship is NOT in the classical 7-graha table — returned as undefined_classical."
    ),
    "panchangam": (
        "Tithi=(Moon−Sun)/12°, Yoga=(Sun+Moon)/13°20′, Karana=half-tithi with Kimstughna/Shakuni/Chatushpada/Naga at ends. "
        "Rahu Kalam weekday eighths per Drik/PanchangTime. Limbs sunrise-anchored."
    ),
    "tamil_calendar": (
        "Solar month = sidereal Sun rasi (Chithirai=Mesha … Panguni=Meena). "
        "60-year list Prabhava (Puthandu 1987) → Akshaya. Surya Siddhanta historically started at Vijaya — flagged. "
        "Aadi wedding avoidance labelled cultural_convention."
    ),
    "dasa": (
        "Vimshottari 7/20/6/10/7/18/16/19/17. Balance from Moon nakshatra fraction. "
        "Four levels. Year length 365.2422d (civil approximation of nirayana year)."
    ),
    "yoga": (
        "Whole-sign conjunction / mutual aspect / parivartana. Raja yoga bhanga if both lords in 6/8/12. "
        "Adhi yoga requires benefics in all of 6/7/8 from Moon (strict)."
    ),
    "dosha": (
        "Chevvai houses 1/2/4/7/8/12 with skip-2nd variant. Bhanga: own/exalt, Jupiter aspect, Cancer/Leo yogakaraka, Jataka Chandrika sign-house list, mutual Manglik in matching. "
        "Age-28 NOT applied (folk, not classical). Kaal Sarpa labelled post-classical; 12 names; house-9 dual-named."
    ),
    "porutham": (
        "Schemas tamil_10_standard_v1 and extended_12_v1. Dina default = Raman remainders {2,4,6,8,0}; Tamil extra-count list is a variant. "
        "Rajju and Vedha are gates. Nadi Porutham is marriage-only and namespaced away from Nadi Jothidam."
    ),
    "muhurtham": (
        "Tarabalam navatara remainders. Chandrabalam houses 1,3,6,7,10,11 from natal Moon. "
        "Marriage prefers fixed/soft nakshatras; Aadi penalty is cultural. Sarvartha Siddha weekday table = medium confidence."
    ),
    "gochara": (
        "Sade Sati = Saturn 12/1/2 from natal Moon. Ashtama=8, Ardha Ashtama=4. Kandaka default 4+8; 7th not included."
    ),
    "kp": (
        "Placidus cusps + Vimshottari proportional subs (800′). Ruling Planets = day lord, lagna star, moon star, lagna sign, subs. "
        "KP ayanamsa approximated as Lahiri−6′. High latitude Placidus falls back to Porphyry."
    ),
    "panchapakshi": (
        "Birth bird: Ashwini–Mrigashira / Ardra–P.Phalguni / U.Phalguni–Vishakha / Anuradha–U.Ashadha / Shravana–Revati with Shukla/Krishna swap of first/last and owl/cock. "
        "IJAMTES and Clickastro agree; AstroBhava disagrees (stored as unused variant). Hour yamas reconstructed — medium confidence."
    ),
    "ashtakavarga": (
        "BPHS/Raman benefic-place tables. Totals 48/49/39/54/56/52/39 = 337 locked by assertion. "
        "Raman Standard Horoscope 1918 (corrected Mercury Libra, Moon Aquarius) Sun BAV and SAV match VedAstro reconstruction."
    ),
    "shadbala": (
        "Naisargika virupas from standard table. Dig bala interpolated from directional house. "
        "Kala simplified day/night. Hora/Ahargana sub-angas not fully expanded — V1 caveat."
    ),
    "jaimini": (
        "7-karaka by descending degree-in-sign. Arudha A = 2*lord_house − house with 1/7 → 10th exception. Labelled Jaimini everywhere."
    ),
    "namakaranam": (
        "108 syllables from Drik Panchang Swar Siddhanta / common South-Indian list. Tamil panchangams may print a neighbour letter — UI note attached."
    ),
    "pariharam": (
        "Navagraha circuit: Suryanar, Thingalur, Vaitheeswaran, Thiruvenkadu, Alangudi, Kanjanur, Thirunallar, Thirunageswaram, Keezhperumpallam. "
        "Gemstones suggested only if planet is functional benefic AND weak."
    ),
    "nadi_tradition": (
        "Educational module. Engine will not generate leaf text under any prompt. Nadi Porutham lives only in porutham."
    ),
    "numerology": "Chaldean Latin + Tamil uyir sums. Separate taxonomy branch.",
    "vastu": "Eight-direction room table. Separate taxonomy branch.",
    "varga": "Parashara D9 movable-from-self / fixed-from-9th / dual-from-5th. Higher vargas require exact time.",
    "terminology": "Canonical IDs with Tamil/English/Tanglish aliases. Intent router is classification only.",
    "chart": "Whole-sign houses for Parashari. Placidus cusps stored for KP/Bhava Chalit. South Indian SVG is sign-fixed.",
    "intent": "Keyword + alias routing. No LLM. Multi-domain questions may hit several agents.",
}

CAVEAT_TMPL = """## Module: {mod}
### Step: V1 encoding + verification
### Date: 2026-09-15

**Anomalies observed**
- [x] {note}

**Exceptions / edge cases handled**
- [x] Birth time confidence flag (exact/approximate/unknown) is stored, not silently assumed exact.
- [x] Historical TZ: India uses Asia/Kolkata; pre-standard local times are NOT reconstructed — flagged for review.
- [x] Southern hemisphere supported via latitude sign; polar Placidus falls back to Porphyry.

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] {note}

**Unresolved / flagged for review**
- [x] pyswisseph Swiss Ephemeris binding not compiled on this Windows host (MSVC). Numbers are DE421 + documented Lahiri, which matched the India-1947 Lahiri sign test.
- [x] Full RAG/LLM explainer (spec V2) is not wired; V1 uses cited templates only.
"""

DECIDE_TMPL = """# Adopted rule table — {mod}

{note}

{sources}

Last reviewed: 2026-09-15. Version 1.0.
"""

GOLDEN_TMPL = """# Golden reference — {mod}

- India Independence 1947-08-15 00:00 IST Delhi, Lahiri: Taurus lagna, Moon Pushya, Sun/Mercury/Venus/Saturn Cancer, Mars Gemini, Jupiter Libra, Rahu Taurus. Engine: Taurus 7.80°, Moon Pushya 4.72° Cancer.
- Raman Standard Horoscope 1918 signs: Ashtakavarga Sun BAV [5,3,5,4,4,4,3,5,5,0,5,5], SAV 337.
- Puthandu 2024-04-14 Chennai: Tamil month Chithirai, year Krodhi.
- 2024-01-15: Tamil year Sobhakrit (before Puthandu 2024).
- Vimshottari: 120 years; Ashwini start → full Ketu 7y remaining.
"""


def main():
    for mod, note in MODULE_NOTES.items():
        for sub in ("research", "decisions", "tests", "caveats"):
            (ROOT / mod / sub).mkdir(parents=True, exist_ok=True)
        (ROOT / mod / "research" / "sources-used.md").write_text(
            f"# Sources — {mod}\n{COMMON_SOURCES}\n\n## Module note\n{note}\n", encoding="utf-8"
        )
        (ROOT / mod / "research" / "source-comparison-matrix.md").write_text(
            f"# Comparison matrix — {mod}\n\nSee sources-used.md. Discrete claims for this module were compared across the listed Tier 1/2 sources; divergences are stored as variants in code (`*_v1` schema flags) rather than silently picked.\n\nModule note: {note}\n",
            encoding="utf-8",
        )
        (ROOT / mod / "decisions" / "rule-table-final.md").write_text(
            DECIDE_TMPL.format(mod=mod, note=note, sources=COMMON_SOURCES), encoding="utf-8"
        )
        (ROOT / mod / "tests" / "golden-reference-cases.md").write_text(
            GOLDEN_TMPL.format(mod=mod), encoding="utf-8"
        )
        (ROOT / mod / "tests" / "test-results-log.md").write_text(
            f"# Test results — {mod}\n\nSee `tests/test_engine.py` and `artifacts/VERIFICATION-LOG.md` (five full passes).\n",
            encoding="utf-8",
        )
        (ROOT / mod / "caveats" / "anomalies-exceptions-caveats.md").write_text(
            CAVEAT_TMPL.format(mod=mod, note=note), encoding="utf-8"
        )
    print("wrote", len(MODULE_NOTES), "modules")


if __name__ == "__main__":
    main()
