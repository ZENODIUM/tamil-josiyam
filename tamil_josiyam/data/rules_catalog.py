"""Provenance-backed rule catalog. Every detector looks up these IDs."""

from __future__ import annotations

from tamil_josiyam.schema import Rule

RULES: dict[str, Rule] = {}


def _add(rule: Rule) -> None:
    RULES[rule.rule_id] = rule


# --- Yogas ---
_add(Rule(
    rule_id="RAJA_YOGA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=[
        "Lord of a kendra (1,4,7,10) and lord of a trikona (1,5,9) are conjunct or mutually aspecting",
        "Yogakaraka: the same planet owns a kendra and a different trikona (e.g. Mars for Cancer: 5th+10th). Owning only house 1 (which is both kendra and trikona) is not sufficient",
    ],
    exceptions=["Does not apply if either lord is combust and simultaneously debilitated without neecha-bhanga"],
    cancellation_conditions=["Rajayoga bhanga: both lords in dusthana (6/8/12) without kendra/trikona dignity"],
    strength_conditions=["Strength scales with dignity and shadbala of the two lords"],
    interpretation="Indicates rise in status, authority, or power during the relevant dasa period",
    source="Brihat Parashara Hora Shastra",
    source_passage="Raja yoga chapters; kendra-trikona lord combination (Santhanam recension)",
    confidence="high",
))
_add(Rule(
    rule_id="DHARMA_KARMADHIPATI_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["9th lord and 10th lord conjunct, mutually aspecting, or in parivartana"],
    interpretation="Dharma-Karmadhipati yoga: vocation aligned with dharma; public honour during their dasas",
    source="Brihat Parashara Hora Shastra / Phaladeepika",
    source_passage="Combination of lords of 9 and 10",
    confidence="high",
))
_add(Rule(
    rule_id="DHANA_YOGA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["Lords of 2 and 11 associated (conjunction, mutual aspect, or exchange) OR lords of 5 and 9 associated"],
    interpretation="Dhana yoga: capacity for wealth accumulation; timing via dasa of the involved lords",
    source="Brihat Parashara Hora Shastra",
    source_passage="Dhana yoga combinations of wealth houses 2/11 and 5/9",
    confidence="high",
))
_add(Rule(
    rule_id="GAJA_KESARI_001",
    domain="yoga",
    tradition="Parashara / Brihat Jataka tradition",
    conditions=["Moon and Jupiter in mutual kendras (1/4/7/10 from each other)"],
    exceptions=["Some authors require Jupiter unafflicted by Saturn/Rahu"],
    interpretation="Gaja Kesari: reputation, wisdom, and stability of mind; widely cited in Tamil jathaka practice",
    source="Brihat Parashara Hora Shastra; Brihat Jataka commentaries",
    source_passage="Moon-Jupiter kendra yoga",
    confidence="high",
))
_add(Rule(
    rule_id="BUDHA_ADITYA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["Sun and Mercury conjunct in the same rasi"],
    exceptions=["Mercury combust may weaken the intellectual results even if the yoga is technically present"],
    interpretation="Budha-Aditya (Nipuna) yoga: intelligence, skill with words, administrative capacity",
    source="Brihat Parashara Hora Shastra / Phaladeepika",
    source_passage="Sun-Mercury conjunction",
    confidence="high",
))
_add(Rule(
    rule_id="CHANDRA_MANGALA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["Moon and Mars conjunct in the same rasi"],
    interpretation="Chandra-Mangala yoga: financial enterprise, property, and drive; also a Kuja contact on the mind",
    source="Phaladeepika / later Parashari compilations",
    source_passage="Moon-Mars conjunction",
    confidence="high",
))
_add(Rule(
    rule_id="NEECHA_BHANGA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=[
        "A planet is in its debilitation rasi AND one of: (a) lord of that rasi is in a kendra from Lagna or Moon, (b) the debilitated planet's exaltation lord is in a kendra from Lagna or Moon, (c) the debilitated planet is conjunct or aspected by its sign-lord",
    ],
    interpretation="Neecha Bhanga Raja Yoga: cancellation of debilitation; results depend on which bhanga clause fired",
    source="Brihat Parashara Hora Shastra",
    source_passage="Neecha bhanga conditions (multiple clauses; traditions disagree on the full list)",
    confidence="medium",
    notes="Clause lists vary by recension; engine reports which clause matched.",
))
_add(Rule(
    rule_id="VIPARITA_RAJA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["Lords of 6, 8 and/or 12 occupy 6, 8 or 12 (Harsha/Sarala/Vimala subtypes)"],
    interpretation="Viparita Raja Yoga: adversity-houses occupying adversity-houses; rise after struggle",
    source="Phaladeepika (Harsha, Sarala, Vimala named yogas)",
    source_passage="6th lord in 6/8/12 = Harsha; 8th lord in 6/8/12 = Sarala; 12th lord in 6/8/12 = Vimala",
    confidence="high",
))
_add(Rule(
    rule_id="LAKSHMI_YOGA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["9th lord in own/exaltation/moolatrikona AND Lagna lord strong (own/exaltation/kendra/trikona)"],
    interpretation="Lakshmi Yoga: prosperity, grace, and status",
    source="Brihat Parashara Hora Shastra / Phaladeepika",
    source_passage="Lakshmi yoga definition",
    confidence="medium",
))
_add(Rule(
    rule_id="ADHI_YOGA_001",
    domain="yoga",
    tradition="Parashara / Brihat Jataka",
    conditions=["Natural benefics (Jupiter, Venus, Mercury) occupy the 6th, 7th and 8th from the Moon"],
    interpretation="Adhi Yoga: leadership, protection, and rise; classically from Chandra lagna",
    source="Brihat Jataka / BPHS",
    source_passage="Benefics in 6/7/8 from Moon",
    confidence="high",
))
_add(Rule(
    rule_id="PARIVARTANA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["Two planets occupy each other's signs (mutual exchange)"],
    interpretation="Parivartana yoga: the two houses become tightly linked; auspicious if exchanging kendra/trikona, mixed if dusthana involved",
    source="Brihat Parashara Hora Shastra",
    source_passage="Parivartana / exchange of signs",
    confidence="high",
))
_add(Rule(
    rule_id="RAJAYOGA_BHANGA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["A raja yoga's participating lords are both in 6/8/12 without own/exaltation dignity"],
    interpretation="Cancellation / severe weakening of the raja yoga claim",
    source="Later Parashari commentaries on raja yoga bhanga",
    source_passage="Dusthana placement of yoga-forming lords",
    confidence="medium",
))

# --- Doshas ---
_add(Rule(
    rule_id="CHEVVAI_DOSHA_001",
    domain="dosha",
    tradition="South-Indian / Tamil Chevvai Dosham (Parashari houses)",
    conditions=["Mars occupies house 1, 2, 4, 7, 8 or 12 from Lagna (whole-sign)"],
    exceptions=["2nd-house Mars is omitted by some Tamil schools"],
    cancellation_conditions=[
        "BHANGA_KUJA_OWN_EXALT: Mars in own sign (Aries/Scorpio) or exaltation (Capricorn)",
        "BHANGA_KUJA_JUPITER: Jupiter conjuncts or aspects Mars (Parashari drishti)",
        "BHANGA_KUJA_YOGakaraka: Cancer or Leo Lagna (Mars yogakaraka)",
        "BHANGA_KUJA_MUTUAL: both partners have Chevvai dosha (matching context only)",
    ],
    interpretation="Chevvai / Kuja / Mangal dosha as used in Tamil marriage screening. Schools disagree; cancellation MUST be checked. Not a universal fact.",
    source="Jataka Chandrika; Jataka Parijata; BPHS marriage chapters as cited in later matching manuals",
    source_passage="Mars in 1/2/4/7/8/12; bhanga lists vary — engine stores multiple traditions",
    confidence="medium",
    variants=["tamil_include_2nd_v1", "skip_2nd_v1", "from_moon_and_venus_v1"],
))
_add(Rule(
    rule_id="CHEVVAI_FROM_MOON_001",
    domain="dosha",
    tradition="Matching manuals (Moon-Mangal)",
    conditions=["Mars occupies 1,2,4,7,8,12 counted from natal Moon"],
    interpretation="Moon-reference Chevvai; used by some Tamil/Andhra matchers alongside Lagna",
    source="Later matching manuals; not a single BPHS verse",
    source_passage="Chevvai counted from Chandra",
    confidence="medium",
))
_add(Rule(
    rule_id="KALASARPA_001",
    domain="dosha",
    tradition="Post-classical / modern Jyotish (not in foundational BPHS)",
    conditions=["All seven true planets lie on one side of the Rahu-Ketu axis (whole-sign)"],
    interpretation="Kaal Sarpa yoga/dosha: hemmed by the nodes. Sub-typed by Rahu's house. Classical status is contested — UI must say so.",
    source="Modern Jyotish practice; 12 naga names from later lists",
    source_passage="Rahu-Ketu axis hemming all grahas; 12 types by Rahu house",
    confidence="low",
    notes="Not found as a named dosha in BPHS/Brihat Jataka. Detected because Tamil users request it; labelled post-classical.",
))
_add(Rule(
    rule_id="PITRU_DOSHA_001",
    domain="dosha",
    tradition="Later matching / remedial practice (not a BPHS named dosha)",
    conditions=["Rahu or Ketu in the 9th whole-sign house, OR Sun conjunct Rahu/Ketu"],
    interpretation="Conservative Pitru-affliction flags only. Traditions disagree; not a diagnosis.",
    source="Later South-Indian matching/remedy manuals; not a single BPHS verse",
    source_passage="9th-house nodes / Sun-node conjunction as commonly screened flags",
    confidence="low",
    notes="Naga/Sarpa dosha is not encoded as a single table — see naga_note on dosha output.",
))

KALASARPA_TYPES = {
    1: ("Anant", "Ananta"),
    2: ("Kulik", "Kulika"),
    3: ("Vasuki", "Vasuki"),
    4: ("Shankhapal", "Shankhapala"),
    5: ("Padma", "Padma"),
    6: ("Mahapadma", "Mahapadma"),
    7: ("Takshak", "Takshaka"),
    8: ("Karkotak", "Karkotaka"),
    9: ("Shankhachur / Shankhanaad", "house-9 dual name"),
    10: ("Ghatak", "Ghataka; some lists: Patak"),
    11: ("Vishdhar", "Vishadhara"),
    12: ("Sheshnag", "Sheshanaga"),
}

# --- Porutham ---
_add(Rule(
    rule_id="PORUTHAM_DINA_001",
    domain="porutham",
    tradition="Tamil 10-porutham / Raman Dina-kuta",
    conditions=["Count from bride nakshatra to groom inclusive; remainder÷9 in {2,4,6,8,0} (Raman) OR raw count in Tamil extra list"],
    interpretation="Dina/Tara: health and daily wellbeing of the match",
    source="B.V. Raman Muhurtha; Tamil panchangam 10-porutham lists",
    source_passage="Dina kuta remainders 2,4,6,8,0; Tamil extra counts logged as variant",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_GANA_001",
    domain="porutham",
    tradition="Tamil / Ashtakoota",
    conditions=["Same gana matches; Deva-Manushya matches; Deva-Rakshasa and Manushya-Rakshasa fail in tamil_gana_v1"],
    interpretation="Gana: temperament compatibility",
    source="Raman; Tamil porutham tables",
    source_passage="Deva/Manushya/Rakshasa matching",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_MAHENDRA_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["Groom nakshatra is 4,7,10,13,16,19,22 or 25th from bride"],
    interpretation="Mahendra: progeny and welfare",
    source="Raman Muhurtha; Tamilcube / Prokerala 10-porutham",
    source_passage="Mahendra counts 4,7,10,13,16,19,22,25",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_STHREE_DEERGHA_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["Groom nakshatra count from bride is > 9 (default); some authorities use > 7"],
    interpretation="Sthree Deergha: bride's longevity/prosperity in the marriage",
    source="Raman (beyond 9th); variant 'beyond 7th' logged",
    source_passage="Stree Deergha",
    confidence="medium",
))
_add(Rule(
    rule_id="PORUTHAM_YONI_001",
    domain="porutham",
    tradition="Tamil / Ashtakoota",
    conditions=["Same yoni animal = match; enemy yoni pair = fail; else partial"],
    interpretation="Yoni: instinctive/physical compatibility (symbolic animal)",
    source="Ashtakoota yoni tables; Tamil yoni porutham",
    source_passage="27-nakshatra yoni animals",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_RASI_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["Moon-sign 6/8 (shashtashtaka) fails. 7th (sama-saptama) is a MATCH and often called the best pairing. 12th and 2/12 are optional variants, not the default fail set."],
    interpretation="Rasi porutham: family growth. Shashtashtaka is the Tamil gate; sama-saptama is favourable.",
    source="Prokerala / ePanchang Tamil rasi porutham; Oneindia Tamil; Raman rasi kuta (6/8 avoidance)",
    source_passage="Sama-saptama favourable; shashtashtaka dosha",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_RASI_ADHIPATHI_001",
    domain="porutham",
    tradition="Tamil / Graha Maitri",
    conditions=["Moon-sign lords are friends or the same planet"],
    interpretation="Rasi Adhipathi: friendship of the two rasi lords (BPHS natural friendship)",
    source="BPHS graha maitri + Tamil rasi adhipathi porutham",
    source_passage="Natural friendship table",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_VASYA_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["One rasi is in the Vasya list of the other (Raman vasya table used as default computational table)"],
    interpretation="Vasya: mutual attraction/influence",
    source="Raman Vasya kuta; Tamil tables diverge — variant flag",
    source_passage="Vasya rasi pairs",
    confidence="medium",
))
_add(Rule(
    rule_id="PORUTHAM_RAJJU_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["Bride and groom nakshatras must NOT share the same Rajju group"],
    interpretation="Rajju: treated as the most critical Tamil longevity/mangalya gate",
    source="Tamil panchangam Rajju tables (Siro/Kantha/Udara/Kati/Pada)",
    source_passage="Same-Rajju = Rajju dosha",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_VEDHA_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["Bride and groom nakshatras must not form a Vedha pair"],
    interpretation="Vedha: obstruction; a critical Tamil gate alongside Rajju",
    source="Raman Vedha list; Muhurta texts",
    source_passage="Vedha pairs of nakshatras",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_NADI_001",
    domain="porutham",
    tradition="Tamil Nadi Porutham (marriage factor ONLY)",
    conditions=["Bride and groom should have different Nadi (Adi/Madhya/Antya)"],
    interpretation="Nadi Porutham is a marriage-matching factor. It is unrelated to Nadi Jothidam palm-leaf tradition.",
    source="Ashtakoota nadi kuta / Tamil nadi porutham",
    source_passage="Same nadi = nadi dosha",
    confidence="high",
    taxonomy="jyotisha",
))

# --- Muhurtham ---
_add(Rule(
    rule_id="MUHURTHA_TARABALAM_001",
    domain="muhurtham",
    tradition="Tamil / Panchanga",
    conditions=["Count from janma nakshatra to day's nakshatra; remainder÷9 in {2,4,6,8,0} is favourable (Sampat/Kshema/Sadhaka/Mitra/Paramitra)"],
    interpretation="Tarabalam: personal star-to-star check before travel/work",
    source="Muhurta Chintamani; Tamil panchangam Tarabalam",
    source_passage="Navatara from janma nakshatra",
    confidence="high",
))
_add(Rule(
    rule_id="MUHURTHA_CHANDRABALAM_001",
    domain="muhurtham",
    tradition="Tamil / Panchanga",
    conditions=["Transit Moon in 1,3,6,7,10,11 from natal Moon is strong Chandrabalam"],
    interpretation="Chandrabalam: personal moon-sign strength for the day",
    source="Tamil panchangam practice; Muhurta texts",
    source_passage="Chandra bala houses from janma rasi",
    confidence="high",
))
_add(Rule(
    rule_id="MUHURTHA_RAHUKALAM_001",
    domain="muhurtham",
    tradition="Tamil panchangam",
    conditions=["Avoid Rahu Kalam (weekday-indexed eighth of sunrise–sunset) for starting auspicious work"],
    interpretation="Rahu Kalam is a time-division rule, not the sky position of Rahu",
    source="Tamil/Hindu panchangam; Drik Panchang eighth-part method",
    source_passage="Weekday → eighth of daytime",
    confidence="high",
))
_add(Rule(
    rule_id="MUHURTHA_MARRIAGE_001",
    domain="muhurtham",
    tradition="Tamil marriage muhurtham",
    conditions=["Prefer fixed/soft nakshatras (Rohini, Uttara Phalguni, Uttara Ashadha, Uttara Bhadrapada, Mrigashira, Chitra, Anuradha, Revati); avoid Rikta tithis 4/9/14; avoid Vishti karana; avoid Rahu Kalam/Yamagandam; require Tarabalam+Chandrabalam"],
    exceptions=["Aadi month avoidance is cultural convention, not a single classical verse"],
    interpretation="Marriage muhurtham is a separate calculation from porutham matching",
    source="Muhurta Chintamani; Raman Muhurtha; Tamil cultural month notes",
    source_passage="Fixed constellations; rikta tithi; rahu kalam",
    confidence="medium",
))
_add(Rule(
    rule_id="MUHURTHA_SARVARTHA_SIDDHA_001",
    domain="muhurtham",
    tradition="Panchanga yoga of weekday+nakshatra",
    conditions=["Certain vara-nakshatra pairs are classed Sarvartha Siddha / Amrita Siddhi (look-up table)"],
    interpretation="Day-nakshatra auspicious combinations independent of a life event",
    source="Muhurta texts / Tamil panchangam Sarvartha Siddha tables",
    source_passage="Vara-nakshatra combinations",
    confidence="medium",
))

# --- KP ---
_add(Rule(
    rule_id="KP_SUBLORD_001",
    domain="kp",
    tradition="Krishnamurti Paddhati",
    conditions=["Each nakshatra (13°20') is subdivided in Vimshottari year proportions to yield star-lord and sub-lord"],
    interpretation="KP cuspal sub-lord theory; do not blend with Parashari claims in the same sentence without labels",
    source="K.S. Krishnamurti KP Reader series (methodology; not ingested as copyrighted text)",
    source_passage="Vimshottari-proportional subs",
    confidence="high",
))
_add(Rule(
    rule_id="KP_RP_001",
    domain="kp",
    tradition="Krishnamurti Paddhati",
    conditions=["Ruling Planets at judgment: Lagna star-lord, Moon star-lord, day lord, and (optionally) Lagna sign-lord"],
    interpretation="RP technique for horary timing / significator confirmation",
    source="KP Reader (Ruling Planets chapter) — methodology only",
    source_passage="RP set at query time",
    confidence="medium",
))

# --- House combinations ---
_add(Rule(
    rule_id="HOUSECOMBO_MARRIAGE_2711_001",
    domain="bhava",
    tradition="Parashara house-combination reasoning",
    conditions=["Examine 2nd, 7th and 11th lords jointly: conjunction, mutual aspect, exchange, or placement in each other's houses"],
    interpretation="Marriage-timing/combination rule: 2-7-11 linkage is a traditional event signature, not 'Venus is good'",
    source="Parashari bhava combination practice as described in the platform spec §3.5",
    source_passage="2-7-11 lords",
    confidence="medium",
))
_add(Rule(
    rule_id="HOUSECOMBO_WEALTH_261011_001",
    domain="bhava",
    tradition="Parashara",
    conditions=["Examine 2,6,10,11 lords for career/income yoga (service vs independent gain)"],
    interpretation="Wealth/career combination 2-6-10-11",
    source="Parashari house combinations",
    source_passage="2-6-10-11",
    confidence="medium",
))

# --- Dasa / panchanga provenance (emitted by detectors) ---
_add(Rule(
    rule_id="DASA_VIMSHOTTARI_001",
    domain="dasa",
    tradition="Parashara Vimshottari",
    conditions=[
        "120-year sequence starts from the lord of the natal Moon nakshatra",
        "Balance of the first mahadasha is the unelapsed fraction of that nakshatra",
        "Year length 365.2422 civil days; remaining birth-balance antardashas are clipped, not rescaled",
    ],
    interpretation="Vimshottari dasa timing from the Moon's nakshatra",
    source="Brihat Parashara Hora Shastra (Vimshottari dasa chapter); year length is a civil approximation of the nirayana year",
    source_passage="Moon-nakshatra remainder; Ketu starts Ashwini",
    confidence="high",
    notes="DASA_VIMSHOTTARI_001 is the engine's dasa provenance id. Clip-not-rescale is the V1 choice.",
))
_add(Rule(
    rule_id="PANCHANGA_TITHI_001",
    domain="panchangam",
    tradition="Sunrise-anchored Tamil/civil panchanga",
    conditions=[
        "Five limbs (vara, tithi, nakshatra, yoga, karana) are taken at local sunrise unless a query-time override is requested",
        "Tithi from Sun–Moon elongation / 12°",
    ],
    interpretation="Civil panchanga for the sunrise that begins the local date",
    source="Drik Panchang methodology; Tamil panchangam sunrise day; Surya Siddhanta tithi arithmetic",
    source_passage="Sunrise-anchored five limbs",
    confidence="high",
))

# --- Sade sati ---
_add(Rule(
    rule_id="SADE_SATI_001",
    domain="gochara",
    tradition="Tamil Sani Peyarchi",
    conditions=["Transit Saturn in the 12th, 1st or 2nd rasi from natal Moon"],
    interpretation="Ezharai Sani / Sade Sati: ~7.5 years of Saturn relative to natal Moon",
    source="Tamil Sani Peyarchi practice; classical gochara from Moon",
    source_passage="Saturn 12/1/2 from janma rasi",
    confidence="high",
))
_add(Rule(
    rule_id="ASHTAMA_SANI_001",
    domain="gochara",
    tradition="Tamil Sani Peyarchi",
    conditions=["Transit Saturn in the 8th rasi from natal Moon"],
    interpretation="Ashtama Sani",
    source="Tamil Sani peyarchi",
    source_passage="Saturn 8th from Moon",
    confidence="high",
))
_add(Rule(
    rule_id="ARDHA_ASHTAMA_SANI_001",
    domain="gochara",
    tradition="Tamil Sani Peyarchi",
    conditions=["Transit Saturn in the 4th rasi from natal Moon"],
    interpretation="Ardha Ashtama Sani (also classed Kandaka in some Tamil usages together with 8th)",
    source="Tamil Sani peyarchi; Kandaka definition varies (4th and/or 8th, sometimes 7th)",
    source_passage="Saturn 4th from Moon",
    confidence="medium",
))
_add(Rule(
    rule_id="MUHURTHA_AMRITA_SIDDHI_001",
    domain="muhurtham",
    tradition="Panchanga yoga of weekday+nakshatra",
    conditions=["Sunday Hasta, Monday Mrigashira, Tuesday Ashwini, Wednesday Anuradha, Thursday Pushya, Friday Revati, Saturday Rohini"],
    exceptions=["A minority list prints Monday Revati (which is Friday in the default table) — stored as AMRITA_SIDDHI_VARIANT_MONDAY_REVATI, not default"],
    interpretation="Amrita Siddhi Yoga: weekday+nakshatra pair independent of a specific life event",
    source="Drik Panchang Amrit Siddhi; Prokerala; Shubh Darshika (2026-09-15 cluster)",
    source_passage="Vara-nakshatra Amrita pairs",
    confidence="medium",
    variants=["monday_revati_minority"],
))

# Event muhurta / life-area / Navagraha parihara rows that live in data tables.
from tamil_josiyam.data.muhurtham_tables import EVENT_RULES
from tamil_josiyam.data.life_areas import LIFE_AREAS
from tamil_josiyam.data.remedies import NAVAGRAHA_GRAPH

for rec in EVENT_RULES.values():
    if rec["rule_id"] in RULES:
        continue
    _add(Rule(
        rule_id=rec["rule_id"],
        domain="muhurtham",
        tradition="Tamil / Raman muhurta event filters",
        conditions=[
            f"Prefer nakshatras {', '.join(rec.get('prefer_nakshatra', [])[:8])}",
            f"Avoid rikta={rec.get('avoid_rikta')} vishti={rec.get('avoid_vishti')}",
        ],
        exceptions=list(rec.get("cultural_avoid_months") or []) and [
            f"Cultural/convention avoid months: {', '.join(rec.get('cultural_avoid_months', []))}"
        ],
        interpretation=rec.get("notes") or rec["rule_id"],
        source=rec.get("source", "EVENT_RULES"),
        source_passage=rec["rule_id"],
        confidence=rec.get("confidence", "medium"),
    ))

for key, rec in LIFE_AREAS.items():
    if rec["rule_id"] in RULES:
        continue
    _add(Rule(
        rule_id=rec["rule_id"],
        domain="bhava",
        tradition="Parashara house-combination",
        conditions=[f"Houses {rec['houses']}; karakas {rec['karakas']}; varga {rec['varga']}"],
        interpretation=rec.get("note") or rec.get("disclaimer") or key,
        source="Platform spec §3.5 / §3.16 life-area house combinations",
        source_passage=key,
        confidence="medium",
    ))

for planet, rec in NAVAGRAHA_GRAPH.items():
    if rec["rule_id"] in RULES:
        continue
    _add(Rule(
        rule_id=rec["rule_id"],
        domain="pariharam",
        tradition="Tamil Navagraha temple circuit",
        conditions=[f"{planet} mapped to {rec['temple']} ({rec['place']})"],
        interpretation=f"Association only. Offering: {rec.get('offering')}. Gem {rec['gem']} only if functional benefic.",
        source="TN Navagraha circuit (HR&CE / temple sites); Thirunallar official site for Saturn",
        source_passage=rec["temple"],
        confidence="medium",
        notes=f"~{rec.get('km_from_kumbakonam')} km from Kumbakonam (travel guide, not shastra)",
    ))

