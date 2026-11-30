"""Replace thin artifact stubs with sourced comparison matrices (spec §7)."""
from __future__ import annotations

from pathlib import Path

ROOT = Path(r"v:\Projects\Josiyar Uncle\artifacts")
DATE = "2026-09-15"

T1 = """### Tier 1
1. Brihat Parashara Hora Shastra (Santhanam / Sharma recensions)
2. Brihat Jataka (Varahamihira)
3. Phaladeepika (Mantreswara)
4. Saravali (Kalyana Varma)
5. Jataka Parijata (Vaidyanatha)
6. Jataka Chandrika (attributed Kalidasa)
7. Muhurta Chintamani (Rama Daivajna)
8. B.V. Raman, *Muhurtha* and *Ashtakavarga System of Prediction*
9. Surya Siddhanta (combustion; sexagenary note)
10. Calendar Reform Committee / Indian Astronomical Ephemeris (Lahiri 23°15′ on 1956-03-21)
11. Meeus, *Astronomical Algorithms* ch.47 (mean lunar node)
12. JPL DE421 via Skyfield
"""

T2 = """### Tier 2
13. Swiss Ephemeris documentation (ayanamsa IDs; binding not built here)
14. Drik Panchang methodology + day panchang (Chennai 14 Apr 2024 golden)
15. Prokerala porutham / Amrit / Sarvartha pages
16. ePanchang Tamil porutham / vasya
17. Tamilcube 10-porutham
18. Oneindia Tamil Rasi Porutham (sama-saptama)
19. RVA Rajju/Dina tables
20. PanchangTime Rahu-Kalam eighths
21. Wikipedia *Tamil calendar* Kadavul 60-year list (names only)
22. Clickastro + IJAMTES Panchapakshi
23. Tempora namakaranam syllable table
24. TN Navagraha circuit / Thirunallar Devasthanam
25. Shubh Panchang / Shubh Darshika weekday-nakshatra lists
"""

T3 = """### Tier 3 (cross-check only)
26. MarriageLife.in Tamil vasya (Libra+Virgo extra)
27. AstroBhava Panchapakshi (conflicting bird map — unused)
28. Practitioner blogs on Mangal bhanga age-28 (rejected)
"""

COMMON = f"""## Sources used (trust tiers) — access {DATE}

{T1}
{T2}
{T3}

Resolution rule: ≥70% Tier 1/2 agreement → encode; otherwise store variants rather than silently picking.
"""

# Each module: (matrix markdown, decisions extra, golden extra, caveats extra)
MODULES: dict[str, dict[str, str]] = {}


def M(mod: str, note: str, matrix: str, decide: str, golden: str, caveats: str, tests: str) -> None:
    MODULES[mod] = {
        "note": note,
        "matrix": matrix,
        "decide": decide,
        "golden": golden,
        "caveats": caveats,
        "tests": tests,
    }


M(
    "ephemeris",
    "Skyfield DE421 + J2000 Lahiri polynomial. pyswisseph failed on Windows/MSVC.",
    """Claim columns compared across: IAE/Lahiri, Swiss Eph docs, Skyfield DE421, Meeus node, Tempora public charts, published India-1947 Lahiri charts, Drik (panchanga, not natal), JHora docs (method), KP commercial ayanamsa (not used), Raman textbooks (sidereal practice).

| Claim | IAE/Lahiri | Swiss docs | Skyfield DE421 | Meeus | Tempora 1947 | Published India-1947 | Adopted |
|---|---|---|---|---|---|---|---|
| Tropical positions from JPL | — | DE431/441 typical | **DE421** | — | unknown | unknown | **DE421** |
| Lahiri 23°15′ 1956-03-21 | yes | yes (ayanamsa 1) | applied via polynomial | — | different | yes | **IAE polynomial A=23.85306+1.39722T+0.00018T²−0.000005T³** |
| Mean lunar node | — | mean or true | mean default | ch.47 | often true | mixed | **mean default**; true stored as flag |
| KP New ayanamsa | no | KP ID exists | — | — | — | — | **Lahiri−6′ approximation only**; not commercial KP tables |
| Geocentric apparent lon | standard | yes | yes | — | — | yes | **adopt** |
| Topocentric natal | rare in Tamil jathagam | optional | available | — | — | rare | **geocentric natal** |
| True vs mean ayanamsa precession | IAE mean | both | polynomial mean | — | — | — | **mean Chitrapaksha** |
| pyswisseph on this host | — | needs MSVC | n/a | — | — | — | **not built**; caveat in UI |

India 1947-08-15 00:00 IST Delhi: Taurus lagna ~7.80°, Moon Pushya, Cancer stellium — matches published Lahiri national charts (Tempora ~8.86° used a different ayanamsa).
""",
    "Adopt DE421 + documented Lahiri polynomial. Do not claim Swiss-binary identity. Store KP ayanamsa as labelled approximation.",
    """- India Independence 1947-08-15 00:00 IST Delhi, Lahiri: Taurus lagna 7.80°, Moon Pushya 4.72° Cancer, Sun/Mercury/Venus/Saturn Cancer, Mars Gemini, Jupiter Libra, Rahu Taurus.
- Engine fixture 1990-05-15 09:30 Chennai: Gemini lagna, Moon Uttara Ashadha pada 1.
- Ayanamsa 1947 ≈ 23.12°.
""",
    """- pyswisseph not compiled (MSVC). Arcminute drift vs Swiss/JHora is an open item.
- Pre-IST local mean time not reconstructed.
- Polar / high-latitude houses: Placidus → Porphyry fallback (KP module).
""",
    "tests/test_engine.py::test_india_independence_chart_signs; golden_references.GOLDEN_CHARTS",
)

M(
    "nakshatra",
    "27×4 padas; Vimshottari lords Ketu-start; Gana/Nadi/Guna 9-9-9; Rajju Tamil gate.",
    """| Claim | BPHS/Raman | Tamilcube | RVA | Drik | Prokerala | Tamil panchangam | Adopted |
|---|---|---|---|---|---|---|---|
| 27 nakshatras × 13°20′ | yes | yes | yes | yes | yes | yes | **adopt** |
| 4 padas of 3°20′ | yes | yes | yes | yes | yes | yes | **adopt** |
| Vimshottari lords Ketu→Venus→Sun… | yes | yes | yes | yes | yes | yes | **adopt** |
| Gana 9-9-9 Deva/Manushya/Rakshasa | yes | yes | — | yes | yes | yes | **adopt** |
| Nadi 9-9-9 Adi/Madhya/Antya | Ashtakoota | optional 11th | — | yes | yes | yes | **adopt table**; scored only in extended_12 |
| Guna Sattva/Rajas/Tamas 9-9-9 | isomorphic with gana in many tables | — | — | — | — | — | **encoded as isomorphic computational table** |
| Rajju Siro 3 / others 5 or 9 | Raman | Tamil gate | identical roster | yes | yes | **critical gate** | **RVA roster** |
| Vedha Raman pairs | yes | yes | — | yes | yes | yes | **pairs** |
| Mrigashira–Chitra–Dhanishta triple | variant | sometimes | — | sometimes | — | variant | **stored as VEDHA_TRIPLE** |
| Abhijit as 28th | some muhurta | no natal | — | optional muhurta | — | optional | **not in natal 27**; muhurta later |
""",
    "Natal engine is 27-star. Rajju and Vedha are gates in porutham. Abhijit is not a natal slot.",
    "- Pada boundaries every 3°20′ from 0° Aries sidereal.\n- Ashwini 0° = pada 1; just under 13°20′ = Ashwini pada 4.",
    "Regional namakaranam letters vary independently of pada math. Abhijit not inserted into Vimshottari.",
    "test_nakshatra_count_and_lords; test_gana_nadi_partition",
)

M(
    "grah_maitri",
    "BPHS natural friends/enemies/neutrals; temporary houses 2,3,4,10,11,12; compound five-fold.",
    """| Claim | BPHS | Phaladeepika | Saravali | Raman | JHora default | Adopted |
|---|---|---|---|---|---|---|
| Sun friends Moon,Mars,Jupiter | yes | yes | yes | yes | yes | **adopt** |
| Sun enemies Venus,Saturn | yes | yes | yes | yes | yes | **adopt** |
| Moon has no enemies | yes | yes | yes | yes | yes | **adopt** |
| Mercury friends Sun,Venus | yes | yes | yes | yes | yes | **adopt** |
| Temporary friends = 2,3,4,10,11,12 from each other | BPHS | yes | yes | yes | yes | **adopt** |
| Compound 5-fold (great friend … great enemy) | BPHS | yes | yes | yes | yes | **adopt** |
| Rahu/Ketu in natural 7-graha table | **absent** | later | later | mixed | optional | **undefined_classical** |
| Same-planet rasi lords = friend for porutham | Tamil adhipathi | — | — | yes | — | **same lord = match** |
""",
    "Natural table is BPHS 7-graha. Nodes never silently filled from blogs.",
    "Sun–Venus natural enemy; Saturn–Sun enemy; compound friend+friend = great_friend.",
    "Node friendship is post-classical; engine returns undefined_classical rather than inventing a row.",
    "test_grah_maitri_bphs",
)

M(
    "panchangam",
    "Five limbs sunrise-anchored. Tithi=(Moon−Sun)/12°. Yoga=(Sun+Moon)/13°20′. Karana=half-tithi.",
    """| Claim | Surya Siddhanta / classical | Drik | PanchangTime | Vakya panchangam | Tirukanitha | Adopted |
|---|---|---|---|---|---|---|
| Tithi 12° of elongation | yes | yes | yes | yes | yes | **adopt** |
| Yoga 27 names from Sun+Moon | yes | yes | yes | yes | yes | **adopt** |
| Karana 11 names; Kimstughna at Shukla 1 start | yes | yes | yes | yes | yes | **adopt** |
| Vishti = Bhadra | yes | yes | yes | yes | yes | **adopt** |
| Rikta tithis 4,9,14 | muhurta | yes | yes | yes | yes | **adopt** |
| Sunrise-anchored day's limbs | Tamil practice | Drik day page | yes | mixed | mixed | **sunrise-anchored** |
| Rahu Kalam weekday eighth of sunrise–sunset | later panchanga | Drik table | identical eighths | yes | yes | **Drik/PanchangTime eighths** |
| Sunday Rahu = 8th eighth | Drik | yes | yes | yes | yes | **adopt** |
| Moon rasi from actual Moon lon | astronomy | yes | yes | yes | yes | **adopt** (not nakshatra midpoint) |
| Vakya vs Tirukanitha clock | diverge minutes | Tirukanitha-like | — | Vakya | Tirukanitha | **modern ephemeris**; Vakya not simulated |

Golden: Drik Chennai 14 Apr 2024 → Shashthi, Ardra, Atiganda, Sunday, Shukla, Gemini Moon, Chithirai/Krodhi, Uttarayana.
""",
    "Modern DE421 limbs. Do not emulate Vakya. Karana pair at Shashthi may be Kaulava then Taitila across the day — both accepted in golden.",
    "See GOLDEN_PANCHANGAM puthandu_2024_chennai_drik.",
    "Vakya panchangam still used in some Tamil households; numbers will differ by minutes. Not a bug in this engine.",
    "test_puthandu_2024_chennai_matches_drik_limbs; test_rahu_kalam_weekday_parts",
)

M(
    "tamil_calendar",
    "Solar month = sidereal Sun rasi. 60-year cycle Prabhava (Puthandu 1987) → Akshaya.",
    """| Claim | Kadavul/Wikipedia names | Surya Siddhanta epoch | Tamil Puthandu practice | Drik 2024 | Adopted |
|---|---|---|---|---|---|
| 12 months Chithirai=Mesha … Panguni=Meena | yes | solar | yes | yes | **adopt** |
| 60 names Prabhava…Akshaya | Kadavul list | names overlap | yes | yes | **Kadavul/Wikipedia names** |
| Modern cycle start Prabhava 1987 Puthandu | civil TN | SS historically Vijaya | civil | Drik year Krodhi 2024 | **Prabhava 1987** |
| 2024 Puthandu year = Krodhi | table | — | yes | yes | **adopt** |
| 2024-01-15 still previous year Sobhakrit | civil | — | Sun still Dhanu at 08:00 | — | **Puthandu-year, not Gregorian** |
| Aadi wedding avoid | cultural | not a verse | **convention** | — | **labelled cultural_convention** |
| Margazhi devotion month | cultural | — | yes | — | **cultural note**, not a ban |
| Uttarayana at Makara sankranti | Tamil/Vedic civil | tropical vs sidereal debate | sidereal Makara | Drik sidereal | **sidereal Sun into Capricorn** |
""",
    "Civil Tamil year uses Prabhava 1987 epoch. SS Vijaya-start is flagged, not used.",
    "2024-04-14 Chennai = Chithirai / Krodhi. 2024-01-15 08:00 = Sobhakrit.",
    "Surya Siddhanta historically started the 60-year list at Vijaya — do not mix epochs.",
    "test_samvatsara_prabhava_1987; test_panchangam_tamil_year_puthandu_2024",
)

M(
    "dasa",
    "Vimshottari 120y. Balance from Moon nakshatra fraction. Clip ADs in remaining MD; never rescale.",
    """| Claim | BPHS | Raman | JHora | Tamil thisai practice | Adopted |
|---|---|---|---|---|---|
| 120 years Ketu 7 … Mercury 17 | yes | yes | yes | yes | **adopt** |
| Start from Moon nakshatra lord | yes | yes | yes | yes | **adopt** |
| Balance = unelapsed fraction × MD years | yes | yes | yes | yes | **adopt** |
| AD lengths = MD × (AD_years/120) of **full** MD | yes | yes | yes | yes | **adopt; clip remaining tree** |
| Rescale remaining ADs into leftover years | **incorrect** | — | JHora does not | some apps do | **rejected** (regression 2026-09-15) |
| Year length 365.2422d | civil approx of nirayana | mixed 360/365.25 | 365.2425-ish | civil | **365.2422d** labelled approximation |
| Four levels MD/AD/PD/Sookshma | BPHS levels | yes | yes | thisai/bukthi | **four levels** |
| Ashtottari / Yogini / Chara | other chapters | optional | yes | less common TN | **Phase 2+** |
""",
    "Clip, do not rescale. Year length is a civil approximation of the nirayana year.",
    "Ashwini start → Ketu 7y remaining. Mid-Ashwini 3.5y remaining starts inside Ketu-Rahu AD (1.05y full).",
    "Other dasa systems not encoded. 360-day year not used.",
    "test_dasa_balance_ashwini_start; test_vimshottari_balance_does_not_rescale_antardashas",
)

M(
    "yoga",
    "Whole-sign conjunction / mutual aspect / parivartana. Raja yoga bhanga if both lords in 6/8/12.",
    """| Claim | BPHS | BJ | Phaladeepika | Adopted |
|---|---|---|---|---|
| Kendra-trikona lords conjunct/aspect = Raja | yes | yes | yes | **RAJA_YOGA_001** |
| Dharma-karmadhipati 9+10 | yes | yes | yes | **adopt** |
| Gaja Kesari Jupiter in kendra from Moon | yes | yes | yes | **adopt** |
| Adhi yoga benefics in 6 AND 7 AND 8 from Moon | strict | some relax | some relax | **strict all three** |
| Viparita raja from 6/8/12 lords | Phaladeepika Harsha/Sarala/Vimala | — | yes | **adopt Phaladeepika names** |
| Raja yoga bhanga both in dusthana | commentaries | — | yes | **RAJAYOGA_BHANGA_001** |
| Whole-sign vs degree orb | Parashari whole-sign common | mixed | mixed | **whole-sign V1** |
""",
    "Detect with provenance; do not narrate strength without dignity/shadbala caveats.",
    "Pipeline 1990-05-15 Chennai fires cited yogas from engine, not LLM.",
    "Neecha-bhanga clause lists vary by recension — medium confidence.",
    "Yoga detectors in engine/yoga.py; every firing carries rule_id.",
)

M(
    "dosha",
    "Chevvai 1/2/4/7/8/12 with skip-2nd variant. Bhanga encoded. Kaal Sarpa post-classical 12 names.",
    """| Claim | JC / JP | Tamil Chevvai | North Manglik blogs | Adopted |
|---|---|---|---|---|
| Houses 1,2,4,7,8,12 from Lagna | majority | majority | majority | **default** |
| Skip 2nd house | Tamil variant | some TN | rare | **stored skip-2nd** |
| Also from Moon / Venus | later | often Moon | often | **CHEVVAI_FROM_MOON_001 separate flag** |
| Bhanga: own/exalt, Jupiter aspect | JC/JP | yes | mixed | **adopt** |
| Cancer/Leo Mars yogakaraka | Tamil/JC | yes | mixed | **adopt** |
| Mutual Manglik in matching | matching practice | yes | yes | **adopt in matching context** |
| Age-28 automatic cancel | **folk** | some sites | common blogs | **NOT applied** |
| Kaal Sarpa all planets between Rahu-Ketu | post-classical | popular | popular | **labelled post-classical** |
| 12 types by Rahu house | later naming | yes | yes | **12 names; type None unless complete** |
| House-9 dual-named | lists disagree | — | — | **dual-name stored** |
| Pitru dosha single table | schools disagree | mixed | mixed | **low-confidence flag only** |
""",
    "Cancellation is part of the rule. Age-28 is rejected. Incomplete Kaal Sarpa must not print a type name.",
    "1990-05-15 Chennai: kalasarpa complete=False, type=None.",
    "Naga/Sarpa dosha not encoded as one ground-truth table.",
    "test_pipeline_sav_and_namakaranam (type is None); dosha module caveats",
)

M(
    "porutham",
    "Versioned tamil_10_standard_v1 vs extended_12_v1. 7th rasi is a match. Vasya Raman default + Tamil table.",
    """| Claim | Raman | Tamilcube/Prokerala | ePanchang | Oneindia Tamil | RVA | Telugu 10 | Adopted |
|---|---|---|---|---|---|---|---|
| 10 Tamil factors (no Nadi in count) | kutas | yes | yes | yes | yes | often 10 | **tamil_10_standard_v1** |
| Dina remainders 2,4,6,8,0 | yes | extra counts 11,13… | mixed | mixed | remainder | extra | **Raman remainder default**; tamil_extra variant |
| Mahendra 4,7,10,13,16,19,22,25 | yes | yes | yes | — | — | yes | **adopt** |
| Sthree Deergha ≥10 | yes | >9 | >9 | — | — | some 7 | **default ≥10** |
| Gana Deva-Rakshasa fail | yes | yes | yes | yes | — | yes | **adopt** |
| Rajju 5 groups | yes | **gate** | gate | gate | roster | yes | **RVA roster as gate** |
| Vedha pairs | Raman | yes | yes | — | — | +triple | **pairs + triple variant** |
| Vasya Raman Libra→Cap+Virgo; Scorpio→Cancer | Raman | Tamil: Libra→Cap only; Scorpio→Cancer+Virgo | Tamil cluster | — | — | Raman | **Raman default**; `vasya_table=tamil` |
| Rasi 7th sama-saptama | favourable | **match / best** | **match** | **match** | — | 7th best | **PASS** (engine once failed — locked) |
| Rasi 6/8 shashtashtaka | dosha | dosha | dosha | dosha | — | dosha | **fail** |
| Rasi 12th / 2-12 | variant | Prokerala 6/8/12; Tamil dwirdwadasa | variant | — | — | variant | **default does not fail 12th** |
| Nadi same = dosha | Ashtakoota | 11th optional | optional | — | — | often 11th | **extended_12_v1 only** |
| Score 6/10 auto-accept | popular | popular | popular | popular | — | popular | **UI shows count+gates; no auto reject** |
""",
    "Nadi Porutham ≠ Nadi Jothidam. 7th is match. Tamil vasya is a flag, not a silent swap.",
    "Rohini–Pushya Taurus–Cancer: 7/10 in UI. Cancer–Capricorn rasi: sama_saptama pass.",
    "MarriageLife.in adds Virgo under Libra (closer to Raman) — stored as TAMIL_VASYA_LIBRA_INCLUDES_VIRGO, not default Tamil table.",
    "test_porutham_known_rules; test_rasi_porutham_sama_saptama_is_a_match; test_tamil_vasya_diverges_on_libra_virgo",
)

M(
    "muhurtham",
    "Tarabalam navatara; Chandrabalam 1,3,6,7,10,11; event filters; Amrita Mon=Mrigashira; Sarvartha Prokerala cluster.",
    """| Claim | Muhurta Chintamani | Raman Muhurtha | Drik | Prokerala | Shubh Panchang | Tamil household | Adopted |
|---|---|---|---|---|---|---|---|
| Tara remainders 1 Janma … 0 Paramitra; odd=bad even=good except 9th good | yes | yes | yes | yes | yes | yes | **adopt** |
| Chandra strong 1,3,6,7,10,11 | majority | yes | yes | yes | — | yes | **adopt**; 4/11-only variant logged |
| Marriage fixed+soft nakshatras | yes | yes | yes | yes | — | yes | **EVENT_RULES.marriage** |
| Aadi wedding avoid | not a verse | cultural | — | — | — | **TN convention** | **cultural penalty** |
| Amrita Sun Hasta | yes | — | yes | yes | yes | yes | **adopt** |
| Amrita Mon **Mrigashira** | yes | — | **yes** | **yes** | **yes** | yes | **default** |
| Amrita Mon Revati | minority lists | older engine stub | no (Fri=Revati) | no | no | rare | **variant only** |
| Amrita Tue Ashwini … Sat Rohini | cluster | — | yes | yes | yes | yes | **adopt** |
| Sarvartha weekday sets | recensions add Sun Ashwini | — | — | **cluster** | **cluster** | mixed | **Prokerala/Shubh default**; Sun Ashwini extra stored |
| Event types beyond marriage | MC chapters | Raman chapters | — | — | — | yes | **11 event keys in EVENT_RULES** |
""",
    "Replace the reconstructed Sarvartha stub and Monday-Revati Amrita with the Drik/Prokerala cluster. Event scoring uses EVENT_RULES.",
    "Monday+Mrigashira travel score must include Amrita reason (unit test).",
    "Sarvartha lists still medium-high: Muhurta Chintamani recensions are not identical to web clusters.",
    "test_amrita_siddhi_monday_is_mrigashira_not_revati",
)

M(
    "gochara",
    "Sade Sati 12/1/2 from natal Moon. Kandaka 4+8 default. Guru favourable 2,5,7,9,11.",
    """| Claim | Tamil peyarchi | North Sade Sati | Raman gochara | Adopted |
|---|---|---|---|---|
| Saturn 12/1/2 from natal Moon = Ezharai/Sade Sati | yes | yes | yes | **SADE_SATI_HOUSES** |
| Peak = janma rasi | yes | yes | yes | **peak_janma_rasi** |
| Ashtama = 8th | yes | yes | yes | **adopt** |
| Ardha ashtama = 4th | yes | sometimes | — | **adopt** |
| Kandaka = 4 and 8 | common TN | — | — | **default** |
| Kandaka includes 7th | variant | — | — | **stored, not default** |
| From Lagna instead of Moon | minority | some | mixed | **Moon default**; Lagna also computed |
| Guru good 2,5,7,9,11 from Moon | common | common | yes | **GURU_FAVOURABLE_FROM_MOON** (flag, not slogan) |
""",
    "Tables live in gochara_tables.py. 7th-in-Kandaka is a variant.",
    "Phases named first_leg_12th / peak_janma_rasi / third_leg_2nd.",
    "Do not treat Guru-in-good-house as a guaranteed event.",
    "gochara_tables imported by engine/gochara.py",
)

M(
    "kp",
    "Placidus cusps + Vimshottari proportional subs (800′). RP set. KP ayanamsa ≈ Lahiri−6′.",
    """| Claim | KP Reader methodology | Commercial KP ayanamsa | Swiss KP ID | Adopted |
|---|---|---|---|---|
| Placidus house cusps | yes | yes | yes | **adopt**; high lat → Porphyry |
| Subs in Vimshottari year proportions | yes | yes | yes | **800′ nakshatra split** |
| RP = day lord, lagna star, moon star, lagna sign | yes | yes | — | **KP_RP_001** |
| Do not blend KP sentences into Parashari yogas | spec | — | — | **labelled KP** |
| New KP ayanamsa tables | commercial | **closed** | Swiss ID | **Lahiri−6′ approx**; flagged |
| Number prashna 1–249 | KP | yes | — | **Phase 2+** |
""",
    "V1 is methodological KP, not a clone of commercial ayanamsa files.",
    "Prashna returns 12 cusps + RP set.",
    "High-latitude Placidus fallback. Number-prashna not built.",
    "engine/kp.py; UI KP tab",
)

M(
    "panchapakshi",
    "Birth bird IJAMTES/Clickastro 5/6/5/5/6. AstroBhava unused. Hours reconstructed.",
    """| Claim | IJAMTES | Clickastro | AstroBhava | Palm-leaf recensions | Adopted |
|---|---|---|---|---|---|
| Five birds Vulture Owl Crow Cock Peacock | yes | yes | yes | yes | **adopt** |
| Shukla groups 5/6/5/5/6 | **yes** | **yes** | different map | vary | **panchapakshi_nakshatra_paksha_v1** |
| Krishna reverses first/last + owl/cock | yes | yes | different | vary | **adopt** |
| AstroBhava nakshatra→bird | conflict | conflict | own | — | **stored unused variant** |
| Hour yamas 5 per day/night | yes | yes | yes | vary | **deterministic rotation; medium confidence** |
""",
    "Never treat hour yamas as high-confidence shastra. Separate tradition from Parashari.",
    "1990-05-15 Chennai pipeline: birth bird owl (Uttara Ashadha, paksha from tithi).",
    "Hour sequence is reconstructed, not a palm-leaf transcription.",
    "data/panchapakshi.py assertions on 27-length maps",
)

M(
    "ashtakavarga",
    "BPHS/Raman BAV tables. Totals 48/49/39/54/56/52/39 = 337. Raman 1918 golden.",
    """| Claim | BPHS | Raman AV book | VedAstro reconstruction | Patel/Aiyar | Adopted |
|---|---|---|---|---|---|
| Bindus from 7 contributors (no nodes) | yes | yes | yes | mixed | **adopt** |
| Totals 48 49 39 54 56 52 39 | Raman/BPHS | yes | yes | recension differs | **locked by assertion** |
| SAV 337 | yes | yes | yes | — | **adopt** |
| 1918 Standard Horoscope Sun BAV [5,3,5,4,4,4,3,5,5,0,5,5] | — | **yes** | **yes** | — | **golden** |
| Kaksha / Sodhya / Trikona reduction | BPHS later | yes | yes | yes | **Phase 2+** |
""",
    "Do not use Patel/Aiyar as silent default. Reductions not in V1.",
    "Raman 1918 signs fixture in tests.",
    "Kaksha/Sodhya not implemented.",
    "test_ashtakavarga_raman_1918; test_ashtakavarga_table_row_sums",
)

M(
    "shadbala",
    "Six components V1. Hora/Ahargana incomplete. Not JHora-identical.",
    """| Claim | BPHS Shadbala | JHora | Adopted |
|---|---|---|---|
| Sthana, Dig, Kala, Cheshta, Naisargika, Drik | yes | yes | **six named** |
| Naisargika virupas standard table | yes | yes | **adopt** |
| Dig bala by directional house | yes | yes | **interpolated** |
| Hora / Ahargana sub-angas full | yes | yes | **simplified V1** |
| Identity with JHora virupas | — | reference | **not claimed** |
""",
    "Surface as traditional strength numbers with caveat, not as JHora clones.",
    "Naisargika table locked in data.",
    "Full hora/ahargana is unresolved.",
    "engine/shadbala.py V1",
)

M(
    "jaimini",
    "7-karaka by descending degree-in-sign. Arudha 1/7 → 10th exception. Labelled Jaimini.",
    """| Claim | Jaimini Sutras | Sanjay Rath school | 8-karaka incl Rahu | Adopted |
|---|---|---|---|---|
| Chara karakas by degree in sign | yes | yes | optional Rahu | **7-karaka default** |
| Arudha = 2×lord−house | yes | yes | yes | **adopt** |
| If Arudha in 1 or 7, take 10th from it | common exception | yes | yes | **applied** |
| Blend into Parashari sentence | no | no | no | **label Jaimini** |
""",
    "8-karaka Rahu exception optional, not default.",
    "Degree-in-sign sort, not absolute longitude.",
    "Do not mix karaka claims into Parashari yoga text.",
    "engine/jaimini.py",
)

M(
    "namakaranam",
    "108 syllables Drik Swar Siddhanta default. Tempora neighbour letters stored as variants.",
    """| Claim | Drik Swar | Tempora | Tamil printed panchangam | Adopted |
|---|---|---|---|---|
| 27×4 akshara | yes | yes | yes | **108** |
| Uttara Ashadha pada 1 **Be/பே** | **Be** | **Bhe** | mixed | **Drik Be default**; Tempora Bhe as variant |
| Krittika vowels A/I/U/E vs A/Ee/U/Ea | Drik | Tempora | mixed | **Drik default**; Tempora stored |
| Hasta 4th Tha vs Dha | Drik Tha | Tempora Dha | mixed | **variant stored** |
| Engine invents baby names from Nadi | never | never | never | **syllable only** |
""",
    "Deterministic lookup. Variants visible, never silent.",
    "1990-05-15 Chennai Moon Uttara Ashadha pada 1 → Be; variant Bhe.",
    "Do not generate a full name as if it were Nadi Jothidam.",
    "test_namakaranam_uttara_ashadha_be_vs_bhe_variant; test_pipeline_sav_and_namakaranam",
)

M(
    "pariharam",
    "Nine-temple Navagraha circuit + offerings + approx km. Gems only if functional benefic.",
    """| Planet | Temple | Place | Offering cluster | ~km from Kumbakonam | Sources |
|---|---|---|---|---|---|
| Sun | Suryanar Kovil | Aduthurai | wheat, jaggery, Sunday | 15 | TN circuit guides |
| Moon | Kailasanathar | Thingalur | rice, milk, Monday | 18 | TN circuit |
| Mars | Vaitheeswaran Kovil | Vaitheeswaran | tuvarai, Tuesday | 25 | TN circuit |
| Mercury | Swetaranyeswarar | Thiruvenkadu | green gram, Wednesday | 48 | TN circuit |
| Jupiter | Apatsahayesvarar | Alangudi | chana, Thursday | 16 | TN circuit |
| Venus | Agneeswarar | Kanjanur | white rice/curd, Friday | 18 | TN circuit |
| Saturn | Shaneeswarar | Thirunallar, Karaikal | ellu, Saturday | 55 | **Thirunallar official** |
| Rahu | Naganatha | Thirunageswaram | urad, Rahu kalam | 8 | TN circuit |
| Ketu | Naganatha | Keezhperumpallam | kollu | 55 | TN circuit |

Km are travel-guide approximations, not ritual authority. Gems require functional-benefic check.
""",
    "Association graph only. Costly-remedy caveat is mandatory in UI.",
    "Nine names match NAVAGRAHA_CIRCUIT order.",
    "Do not imply a temple visit guarantees a result. Not medical/legal advice.",
    "test_expanded_tables_inventory (9 temples, Saturn 55 km)",
)

M(
    "nadi_tradition",
    "Educational module only. Engine never fabricates leaf text.",
    """| Claim | Agastya/Nadi centres | Spec | Adopted |
|---|---|---|---|
| Palm-leaf matching is a human/institutional process | yes | yes | **cannot compute** |
| Nadi Porutham is the same thing | **no** | **no** | **namespaced apart** |
| LLM can simulate a leaf | unethical/fake | forbidden | **hard refuse** |
""",
    "Static educational payload. Distinction string required in tests.",
    "NADI_EDUCATION['never'] contains 'never generate or fabricate'.",
    "Any prompt asking to 'read my nadi' must stay on the educational page.",
    "test_nadi_module_never_fabricates_a_leaf",
)

M(
    "numerology",
    "Chaldean Latin + Tamil uyir sums. Separate taxonomy branch.",
    """| Claim | Chaldean | Tamil letter-number folk | Jyotisha | Adopted |
|---|---|---|---|---|
| Same as dasa/nakshatra | no | no | no | **related namespace** |
| Do not retrieve for jathagam RAG | spec | — | — | **partition** |
""",
    "Never blend a name-number into a Vimshottari sentence.",
    "UI Related systems tab.",
    "Not a substitute for jathagam.",
    "related/numerology functions",
)

M(
    "vastu",
    "Eight-direction room table. Separate taxonomy.",
    """| Claim | Vastu texts | Jyotisha | Adopted |
|---|---|---|---|
| Same as jathagam | no | no | **related namespace** |
""",
    "Do not retrieve vastu chunks for a dasa question.",
    "UI Related systems tab.",
    "Partition from jyotisha taxonomy.",
    "related/vastu_guidance",
)

M(
    "varga",
    "Parashara D9 movable-from-self / fixed-from-9th / dual-from-5th.",
    """| Claim | BPHS varga | JHora | Adopted |
|---|---|---|---|
| D9 formula 3-class | yes | yes | **adopt** |
| Higher vargas need exact time | yes | yes | **flag birth-time confidence** |
| Use D60 with unknown time | no | no | **refuse silent precision** |
""",
    "Navamsa examples locked in unit tests.",
    "0° Aries → D9 Aries; Taurus 15° follows fixed-from-9th.",
    "Higher vargas without exact time are labelled low confidence.",
    "test_navamsa_formula_examples",
)

M(
    "terminology",
    "Canonical IDs + Tamil/English/Tanglish aliases. Intent router is classification only.",
    """| Surface form | Canonical |
|---|---|
| சனி / Sani / Shani / சனீஸ்வரன் | PLANET_SATURN |
| ஜாதகம் / Jathagam / Kundali | CHART_BIRTH |
| திசை / thisai / dasa | DASA_MAHA |
| ஏழரை சனி | SADE_SATI |
| சமசப்தமம் | SAMASAPTAMA |
| தாரபலம் | TARABALAM |
""",
    "Extend aliases as new phrasings appear. Do not use LLM for V1 routing.",
    "Query 'எனக்கு சனி திசை மற்றும் ஏழரை சனி' → PLANET_SATURN + DASA_MAHA + SADE_SATI.",
    "Substring folding can over-match short tokens — review if false positives appear.",
    "test_terminology_aliases",
)

M(
    "chart",
    "Whole-sign Parashari. Placidus stored for KP/Bhava Chalit. South Indian SVG sign-fixed.",
    """| Claim | Tamil South-Indian chart | North diamond | KP | Adopted |
|---|---|---|---|---|
| Whole-sign houses for Parashari | common TN | mixed | no | **Parashari whole-sign** |
| Bhava Chalit / Placidus | KP/modern | some | **yes** | **stored separately** |
| South Indian: signs fixed, lagna marked | yes | — | — | **SVG from engine numbers** |
| SVG must not contradict engine | spec | — | — | **programmatic from same dict** |
""",
    "Never hand-draw a chart that disagrees with build_chart().",
    "1990-05-15 09:30 Chennai Gemini lagna (UI-verified).",
    "Birth-time unknown: still compute but flag.",
    "test_india_independence_chart_signs; UI South Indian SVG",
)

M(
    "intent",
    "Keyword + alias routing. No LLM in V1. Multi-domain questions may hit several agents.",
    """| Query | Domains |
|---|---|
| Will I get this job? KP prashna | kp_prashna |
| ஏழரை சனி | gochara |
| When should we marry | porutham + muhurtham |
""",
    "Router never computes. Domain agents only choose engine functions.",
    "KP prashna string hits kp_prashna.",
    "No LLM parser in V1 — alias gaps are unresolved, not guessed by a model.",
    "test_terminology_aliases (route KP); engine/intent.py",
)


def write_module(mod: str, payload: dict) -> None:
    note = payload["note"]
    for sub in ("research", "decisions", "tests", "caveats"):
        (ROOT / mod / sub).mkdir(parents=True, exist_ok=True)
    (ROOT / mod / "research" / "sources-used.md").write_text(
        f"# Sources — {mod}\n\nLast reviewed: {DATE}.\n\n## Module note\n{note}\n\n{COMMON}\n",
        encoding="utf-8",
    )
    (ROOT / mod / "research" / "source-comparison-matrix.md").write_text(
        f"# Comparison matrix — {mod}\n\nLast reviewed: {DATE}.\n\n{payload['matrix']}\n",
        encoding="utf-8",
    )
    (ROOT / mod / "decisions" / "rule-table-final.md").write_text(
        f"# Adopted rule table — {mod}\n\nLast reviewed: {DATE}. Version 1.1 (data expansion).\n\n{note}\n\n{payload['decide']}\n\n{COMMON}\n",
        encoding="utf-8",
    )
    (ROOT / mod / "tests" / "golden-reference-cases.md").write_text(
        f"# Golden reference — {mod}\n\n{payload['golden']}\n\nShared goldens also in `tamil_josiyam/data/golden_references.py`.\n",
        encoding="utf-8",
    )
    (ROOT / mod / "tests" / "test-results-log.md").write_text(
        f"# Test results — {mod}\n\nHooks: `{payload['tests']}`\n\nSee `tests/test_engine.py` and `artifacts/VERIFICATION-LOG.md`.\n",
        encoding="utf-8",
    )
    (ROOT / mod / "caveats" / "anomalies-exceptions-caveats.md").write_text(
        f"""## Module: {mod}
### Step: V1.1 sourced-table expansion
### Date: {DATE}

**Anomalies observed**
- [x] {note}

**Exceptions / edge cases handled**
- [x] Variants stored rather than silently picked.
- [x] Birth time confidence flag is stored, not assumed exact.
- [x] {payload['caveats']}

**Caveats to surface to end users**
- [x] Traditional interpretation, not scientific prediction; not medical/legal/financial advice.
- [x] {payload['caveats']}

**Unresolved / flagged for review**
- [x] RAG/LLM explainer (spec V2) not wired.
- [x] Swiss Ephemeris binary not compiled on this Windows host.
""",
        encoding="utf-8",
    )


def write_inventory() -> None:
    text = f"""# Data inventory — {DATE}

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
"""
    (ROOT / "DATA-INVENTORY.md").write_text(text, encoding="utf-8")
    (ROOT / "SOURCE-REGISTRY.md").write_text(
        f"# Source registry snapshot — {DATE}\n\nSee `tamil_josiyam/data/source_registry.py` (canonical).\n\n{COMMON}\n",
        encoding="utf-8",
    )


def main() -> None:
    for mod, payload in MODULES.items():
        write_module(mod, payload)
    write_inventory()
    print("wrote", len(MODULES), "rich modules + DATA-INVENTORY + SOURCE-REGISTRY")


if __name__ == "__main__":
    main()
