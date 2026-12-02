"""Provenance backed rule catalog. Every detector looks up these IDs."""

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
    exceptions=["Does not apply if either lord is combust and simultaneously debilitated without neecha bhanga"],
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
    source_passage="Moon Jupiter kendra yoga",
    confidence="high",
))
_add(Rule(
    rule_id="BUDHA_ADITYA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["Sun and Mercury conjunct in the same rasi"],
    exceptions=["Mercury combust may weaken the intellectual results even if the yoga is technically present"],
    interpretation="Budha Aditya (Nipuna) yoga: intelligence, skill with words, administrative capacity",
    source="Brihat Parashara Hora Shastra / Phaladeepika",
    source_passage="Sun Mercury conjunction",
    confidence="high",
))
_add(Rule(
    rule_id="CHANDRA_MANGALA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=["Moon and Mars conjunct in the same rasi"],
    interpretation="Chandra-Mangala yoga: financial enterprise, property, and drive; also a Kuja contact on the mind",
    source="Phaladeepika / later Parashari compilations",
    source_passage="Moon Mars conjunction",
    confidence="high",
))
_add(Rule(
    rule_id="NEECHA_BHANGA_001",
    domain="yoga",
    tradition="Parashara",
    conditions=[
        "A planet is in its debilitation rasi AND one of: (a) lord of that rasi is in a kendra from Lagna or Moon, (b) the debilitated planet's exaltation lord is in a kendra from Lagna or Moon, (c) the debilitated planet is conjunct or aspected by its sign lord",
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
    interpretation="Viparita Raja Yoga: lords of the hard houses (6, 8, 12) sit in hard houses; rise after struggle",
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
    source_passage="Dusthana placement of yoga forming lords",
    confidence="medium",
))

# --- Doshas ---
_add(Rule(
    rule_id="CHEVVAI_DOSHA_001",
    domain="dosha",
    tradition="South Indian / Tamil Chevvai Dosham (Parashari houses)",
    conditions=["Mars occupies house 1, 2, 4, 7, 8 or 12 from Lagna (whole-sign; Tamil list per Tamilcube). Prokerala omits the 1st; North-Indian lists omit the 2nd."],
    exceptions=["2nd house Mars is omitted by some Tamil schools"],
    cancellation_conditions=[
        "BHANGA_KUJA_OWN_EXALT: Mars in own sign (Aries/Scorpio) or exaltation (Capricorn)",
        "BHANGA_KUJA_JUPITER: Jupiter conjuncts or aspects Mars (Parashari drishti)",
        "BHANGA_KUJA_YOGakaraka: Cancer or Leo Lagna (Mars yogakaraka)",
        "BHANGA_KUJA_MUTUAL: both partners have Chevvai dosha (matching context only)",
    ],
    interpretation="Chevvai / Kuja / Mangal dosha as used in Tamil marriage screening. Schools disagree; cancellation MUST be checked. Not a universal fact.",
    source="Jataka Chandrika; Jataka Parijata; BPHS marriage chapters as cited in later matching manuals",
    source_passage="Mars in 1/2/4/7/8/12; bhanga lists vary, engine stores multiple traditions",
    confidence="medium",
    variants=["tamil_include_2nd_v1", "skip_2nd_v1", "from_moon_and_venus_v1"],
))
_add(Rule(
    rule_id="CHEVVAI_FROM_MOON_001",
    domain="dosha",
    tradition="Matching manuals (Moon Mangal)",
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
    conditions=["All seven true planets lie on one side of the Rahu Ketu axis (whole sign)"],
    interpretation="Kaal Sarpa yoga/dosha: hemmed by the nodes. Sub typed by Rahu's house. Classical status is contested. UI must say so.",
    source="Modern Jyotish practice; 12 naga names from later lists",
    source_passage="Rahu-Ketu axis hemming all grahas; 12 types by Rahu house",
    confidence="low",
    notes="Not found as a named dosha in BPHS/Brihat Jataka. Detected because Tamil users request it; labelled post-classical.",
))
_add(Rule(
    rule_id="PITRU_DOSHA_001",
    domain="dosha",
    tradition="Later matching / remedial practice (not a BPHS named dosha)",
    conditions=["Rahu or Ketu in the 9th whole sign house, OR Sun conjunct Rahu/Ketu"],
    interpretation="Conservative Pitru-affliction flags only. Traditions disagree; not a diagnosis.",
    source="Later South-Indian matching/remedy manuals; not a single BPHS verse",
    source_passage="9th house nodes / Sun node conjunction as commonly screened flags",
    confidence="low",
    notes="Naga/Sarpa dosha is not encoded as a single table, see naga_note on dosha output.",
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
    tradition="Tamil 10-porutham / Raman Dina kuta",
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
    conditions=["Same gana matches; Deva-Manushya matches (madhyamam); groom Rakshasa with Deva/Manushya bride matches (madhyamam); bride Rakshasa with Deva/Manushya groom fails"],
    interpretation="Gana: temperament compatibility",
    source="prokerala.com/astrology/porutham/gana-porutham.htm (verified 2026-11-30); Raman",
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
    conditions=["Groom nakshatra count from bride exceeds 13 (default); 'beyond 9th' kept as variant"],
    interpretation="Sthree Deergha: bride's longevity/prosperity in the marriage",
    source="prokerala.com/astrology/porutham/stree deerga porutham.htm (verified 2026-11-30): 'exceeds 13'",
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
    conditions=["Groom rasi 1,3,4,5,7,9,10,11 from bride matches; 2/12 and 6/8 fail. 7th (sama-saptama) is the best pairing. Variant shashtashtama_only fails 6/8 only."],
    interpretation="Rasi porutham: family growth. Shashtashtaka is the Tamil gate; sama-saptama is favourable.",
    source="prokerala.com/astrology/porutham/rasi-porutham.htm (verified 2026-11-30); Raman rasi kuta (6/8 avoidance)",
    source_passage="Sama-saptama favourable; shashtashtaka dosha",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_RASI_ADHIPATHI_001",
    domain="porutham",
    tradition="Tamil / Graha Maitri",
    conditions=["Moon sign lords are friends or the same planet"],
    interpretation="Rasi Adhipathi: friendship of the two rasi lords (BPHS natural friendship)",
    source="BPHS graha maitri + Tamil rasi adhipathi porutham",
    source_passage="Natural friendship table",
    confidence="high",
))
_add(Rule(
    rule_id="PORUTHAM_VASYA_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["One rasi is in the Vasya list of the other (Tamil/Prokerala vasya table is the default; Raman table is a variant)"],
    interpretation="Vasya: mutual attraction/influence",
    source="prokerala.com/astrology/porutham/vasya-porutham.htm (verified 2026-11-30); Raman Vasya kuta as variant",
    source_passage="Vasya rasi pairs",
    confidence="medium",
))
_add(Rule(
    rule_id="PORUTHAM_RAJJU_001",
    domain="porutham",
    tradition="Tamil 10-porutham",
    conditions=["Bride and groom nakshatras must NOT share the same Rajju group"],
    interpretation="Rajju: treated as the most critical Tamil longevity/mangalya gate",
    source="prokerala.com/astrology/porutham/rajju porutham.htm (verified 2026-11-30): 6/6/6/6/3 zig zag grouping",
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
    interpretation="Nadi Porutham is a marriage matching factor. It is unrelated to Nadi Jothidam palm leaf tradition.",
    source="Ashtakoota nadi kuta / Tamil nadi porutham",
    source_passage="Same nadi = nadi dosha",
    confidence="high",
    taxonomy="jyotisha",
))

# --- Day hours ---
_add(Rule(
    rule_id="MUHURTHA_RAHUKALAM_001",
    domain="muhurtham",
    tradition="Tamil panchangam",
    conditions=["Avoid Rahu Kalam (weekday indexed eighth of sunrise to sunset) for starting auspicious work"],
    interpretation="Rahu Kalam is a time division rule, not the sky position of Rahu",
    source="Tamil/Hindu panchangam; Drik Panchang eighth-part method",
    source_passage="Weekday → eighth of daytime",
    confidence="high",
))

# --- More about you (engine/about_you.py), Brihat Jataka ---
_add(Rule(
    rule_id="BJ_STAR_NATURE_001",
    domain="personality",
    tradition="Brihat Jataka nakshatra phala",
    conditions=["The Moon's nakshatra at birth gives a list of traits (ch. XVI st. 1 to 14)",
                "The results come fully only if the Moon is strong (translator's note to ch. XVI)"],
    exceptions=["Lines about caste, sex, crime or body defects are not shown; strict lines are shown as things to watch"],
    interpretation="Nature traditionally linked to the birth star, in plain words.",
    source="Brihat Jataka (Varahamihira), tr. N. Chidambaram Aiyar, 2nd ed. Madras 1905 (archive.org brihatjataka00varaiala), ch. XVI",
    source_passage="Aswini: fond of ornaments, fine appearance, popular, skilled in work, intelligent (st. 1)",
    confidence="medium",
    last_reviewed="2026-12-01",
))
_add(Rule(
    rule_id="BJ_MOON_SIGN_001",
    domain="personality",
    tradition="Brihat Jataka chandra rasi phala",
    conditions=["The Moon's sign at birth gives a list of traits (ch. XVII st. 1 to 12)",
                "Strength (st. 13): Moon, its sign and the sign's lord all strong, the effects come fully; fewer, more imperfectly; none, they fail",
                "Engine: Moon strong = not debilitated, combust or in an enemy's sign, and waxing; lord strong = not debilitated, combust or in an enemy's sign; the sign's own strength is not scored"],
    exceptions=["Lines about caste, sex, crime or body defects are not shown"],
    interpretation="Nature traditionally linked to the Moon sign, with how fully it shows.",
    source="Brihat Jataka (Varahamihira), tr. N. Chidambaram Aiyar, 2nd ed. Madras 1905 (archive.org brihatjataka00varaiala), ch. XVII",
    source_passage="If the Moon, its sign and the lord of the sign be all powerful, the effects will fully come to pass (st. 13)",
    confidence="medium",
    last_reviewed="2026-12-01",
    variants=["sign_strength_not_scored"],
))
_add(Rule(
    rule_id="BJ_LIVELIHOOD_001",
    domain="career",
    tradition="Brihat Jataka karmajiva",
    conditions=["Take the 10th sign from the Lagna, the Moon and the Sun; the lord of the navamsa occupied by each 10th lord shows the avocation (ch. X st. 1); all three apply",
                "Avocations per planet: ch. X st. 2 (Sun to Mercury) and st. 3 (Jupiter to Saturn)",
                "A planet in the 10th from the Lagna or the Moon: wealth through father, mother, enemy, friend, brother, wife or servant for Sun to Saturn (st. 1)"],
    interpretation="The kinds of work the chart points to, with a modern reading marked as ours.",
    source="Brihat Jataka (Varahamihira), tr. N. Chidambaram Aiyar, 2nd ed. Madras 1905 (archive.org brihatjataka00varaiala), ch. X; same rule in Phaladeepika ch. 5",
    source_passage="the lords of the navamsas occupied by the lords of the 10th houses from Lagna, the Moon and the Sun (st. 1)",
    confidence="medium",
    last_reviewed="2026-12-01",
    variants=["phaladeepika_strongest_of_lagna_or_moon"],
))
_add(Rule(
    rule_id="BJ_PLANET_THINGS_001",
    domain="associations",
    tradition="Brihat Jataka graha svarupa",
    conditions=["Colour, deity and direction: ch. II st. 5; metal and season: st. 12; taste: st. 14",
                "Shown for the Lagna lord and the Moon sign lord; the weekday is the usual vara order"],
    exceptions=["No gemstone advice or lucky numbers: not in Brihat Jataka"],
    interpretation="Traditional colour, day, direction and deity of the planets that rule the chart.",
    source="Brihat Jataka (Varahamihira), tr. N. Chidambaram Aiyar, 2nd ed. Madras 1905 (archive.org brihatjataka00varaiala), ch. II",
    source_passage="Agni, Varuna, Subrahmanya, Vishnu, Indra, Indrani and Brahma are the presiding deities (st. 5)",
    confidence="high",
    last_reviewed="2026-12-01",
))

# --- Life areas, read house by house (engine/life_reading.py) ---
_add(Rule(
    rule_id="BHAVA_JUDGEMENT_001",
    domain="life_area",
    tradition="Parashari bhava phala",
    conditions=[
        "House helped: occupied or aspected by benefics or by its own lord (Phaladeepika 15.1); lord in a kendra or trikona (15.2); Lagna lord in the house (15.9)",
        "House harmed: lord in 6, 8 or 12 (15.5); lord debilitated, combust or in an enemy's sign (15.1, 15.3); malefics in or aspecting it (15.18, 15.1)",
        "Karaka strong helps, karaka weak harms (15.25, 15.6)",
        "Aspects by BPHS graha drishti: all planets the 7th; Mars 4th and 8th; Jupiter 5th and 9th; Saturn 3rd and 10th",
    ],
    exceptions=[
        "A benefic aspect on the house rescues a lord placed in 6, 8 or 12 (15.5)",
        "For houses 6, 8 and 12 the benefic and malefic occupant rule is reversed (15.18) and worded two ways (15.19): shown, not scored",
        "House 8 (length of life) is not read",
    ],
    interpretation="Each life area is judged by its house, the house lord and the natural signifier; the tally gives strong, good, mixed or needs patience.",
    source="Phaladeepika (Mantreswara), ch. 15, tr. V. Subrahmanya Sastri 1950 (wisdomlib); BPHS graha drishti",
    source_passage="All Bhavas will produce completely their good results if they are occupied or aspected by benefics or their own lords (15.1)",
    confidence="medium",
    last_reviewed="2026-12-01",
    variants=["equal_weights_engine_choice"],
))
_add(Rule(
    rule_id="BHAVA_TIMING_001",
    domain="life_area",
    tradition="Parashari dasa phala",
    conditions=[
        "A planet gives the results of the houses it owns in its own dasa (Phaladeepika 15.11)",
        "Planets in the house and the house's karaka are included as triggers (common dasa practice)",
        "Main periods and sub periods in the next 15 years are listed",
    ],
    interpretation="When a life area comes alive: the periods of its lord, its occupants and its signifier.",
    source="Phaladeepika ch. 15 verse 11; dasa trigger lists in Parashari practice",
    source_passage="The effects of both the Bhavas will come to pass in the Dasa of the planet (15.11)",
    confidence="medium",
    last_reviewed="2026-12-01",
))

# --- Full horoscope marriage matching (engine/marriage.py) ---
# Read 2026-11-30: Tamilcube porutham page and FAQ; vasukimahal (2009) papasamyam;
# astrologymag (2017) papa samyam; Daily Mirror (2019) conjugal blemishes part 1.
_add(Rule(
    rule_id="MATCH_CHEVVAI_SAMYAM_001",
    domain="matching",
    tradition="Tamil jathaga porutham",
    conditions=[
        "Mars in house 1, 2, 4, 7, 8 or 12 counted from Lagna, Moon or Venus (Tamilcube; Daily Mirror omits the 2nd)",
        "Counted cancellations: Mars in own or exalted sign; Jupiter with Mars or aspecting Mars",
        "Shown but not counted (single source or unconfirmed): Jupiter aspecting the 7th; Saturn with or aspecting Mars; Cancer or Leo lagna; Jataka Chandrika sign and house list",
        "Match is balanced when both or neither have an active dosham",
    ],
    cancellation_conditions=[
        "Partner's Rahu in the house or sign of Mars (Daily Mirror)",
        "Mars in the same sign in both charts (Daily Mirror)",
        "Partner has Saturn, Rahu or Ketu in the same house as Mars (astrologymag, papa samyam)",
    ],
    interpretation="Chevvai dosham compared across both charts. One sided dosham is a point for discussion, not an automatic rejection.",
    source="Tamilcube porutham page and FAQ; Daily Mirror 2019 'Comparison of horoscopes'; astrologymag 2017",
    source_passage="Sevvai houses from Lagna, Moon, Venus; nullification list; dosha samyam",
    confidence="medium",
    last_reviewed="2026-11-30",
    variants=["without_2nd_house"],
))
_add(Rule(
    rule_id="MATCH_NAGA_001",
    domain="matching",
    tradition="Tamil matching practice (post classical)",
    conditions=["Rahu or Ketu in house 7 or 8 counted from Lagna or Moon", "Balanced when both or neither have it"],
    interpretation="Rahu Ketu (naga) dosham compared across both charts. Thin sourcing: never decides a match alone.",
    source="Tamil matching sites (secondary); not in BPHS or Brihat Jataka",
    source_passage="Rahu/Ketu in 7th or 8th from Lagna or Moon",
    confidence="low",
    last_reviewed="2026-11-30",
    variants=["houses_1_2_7_8"],
))
_add(Rule(
    rule_id="MATCH_PAPA_SAMYAM_001",
    domain="matching",
    tradition="Tamil jathaga porutham",
    conditions=[
        "Hard planets: Sun, Mars, Saturn, Rahu, Ketu (astrologymag leaves out Ketu)",
        "1 point for each hard planet in house 1, 2, 4, 7, 8 or 12 counted from Lagna, from Moon and from Venus (1-1-1 method)",
        "Acceptable when the bride's total is not more than the groom's",
    ],
    interpretation="Papa samyam: the hard planet load of the two charts should be balanced, the groom's equal or higher.",
    source="vasukimahal 2009 'Papasamyam and marriage compatibility'; astrologymag 2017; Tamilcube FAQ; lifehoroscope sample report (1-1-1)",
    source_passage="If the dosha index is more for the girl than the boy marriage will not be recommended",
    confidence="medium",
    last_reviewed="2026-11-30",
    variants=["without_ketu", "weighted_by_dignity_not_implemented"],
))
_add(Rule(
    rule_id="MATCH_DASA_SANDHI_001",
    domain="matching",
    tradition="Tamil and Kerala matching practice",
    conditions=["Both partners' mahadasha changes in the next 12 years (Tamilcube)", "Flag when two changes fall within one year of each other (engine choice; no source gave a window)"],
    interpretation="Dasa sandhi: both partners changing life periods at about the same time is traditionally avoided.",
    source="Tamilcube porutham FAQ",
    source_passage="whether the couple's dasa changes fall too close together in the next 12 years",
    confidence="low",
    last_reviewed="2026-11-30",
    notes="Disputed: some astrologers call it a regional custom with no classical basis.",
))
_add(Rule(
    rule_id="MATCH_MARRIAGE_HOUSES_001",
    domain="matching",
    tradition="Kuta comparison blemishes",
    conditions=[
        "7th lord in the 8th house; 8th lord in the 7th house; 7th and 8th lords exchanging signs",
        "Venus with the 7th lord in house 6, 8 or 12",
    ],
    cancellation_conditions=["A 7th and 8th exchange is cancelled when the partner has the same exchange"],
    interpretation="Blemishes in the marriage houses. Single source: points to ask an astrologer about.",
    source="Daily Mirror 2019 'Comparison of horoscopes: conjugal blemishes visible at a glance' part 1",
    source_passage="list of conjugal blemishes",
    confidence="low",
    last_reviewed="2026-11-30",
))

# --- House combinations ---
_add(Rule(
    rule_id="HOUSECOMBO_MARRIAGE_2711_001",
    domain="bhava",
    tradition="Parashara house combination reasoning",
    conditions=["Examine 2nd, 7th and 11th lords jointly: conjunction, mutual aspect, exchange, or placement in each other's houses"],
    interpretation="Marriage combination: the lords of houses 2, 7 and 11 linking up is read as a marriage signature",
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
    notes="DASA_VIMSHOTTARI_001 is the engine's dasa provenance id. Clip not rescale is the V1 choice.",
))
_add(Rule(
    rule_id="PANCHANGA_TITHI_001",
    domain="panchangam",
    tradition="Sunrise anchored Tamil/civil panchanga",
    conditions=[
        "Five limbs (vara, tithi, nakshatra, yoga, karana) are taken at local sunrise unless a query time override is requested",
        "Tithi from Sun to Moon elongation / 12°",
    ],
    interpretation="Civil panchanga for the sunrise that begins the local date",
    source="Drik Panchang methodology; Tamil panchangam sunrise day; Surya Siddhanta tithi arithmetic",
    source_passage="Sunrise anchored five limbs",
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

from tamil_josiyam.data.life_areas import LIFE_AREAS

for key, rec in LIFE_AREAS.items():
    if rec["rule_id"] in RULES:
        continue
    _add(Rule(
        rule_id=rec["rule_id"],
        domain="bhava",
        tradition="Parashara house combination",
        conditions=[f"Houses {rec['houses']}; karakas {rec['karakas']}; varga {rec['varga']}"],
        interpretation=rec.get("note") or rec.get("disclaimer") or key,
        source="Platform spec §3.5 / §3.16 life area house combinations",
        source_passage=key,
        confidence="medium",
    ))
