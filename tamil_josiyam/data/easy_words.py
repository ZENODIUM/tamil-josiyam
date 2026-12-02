"""Very-plain one-line explanations for glossary terms (English, Tamil).

Written for someone who has never read a horoscope. No new astrology here:
every line restates the technical entry in glossary.py in everyday words.
Shown first in every "What does this mean?" box; the technical text follows.
"""

from __future__ import annotations

from tamil_josiyam.data.nakshatras import NAKSHATRAS
from tamil_josiyam.data.planets import HOUSE_SIGNIFICATIONS
from tamil_josiyam.data.rasis import RASIS

EASY_MORE: dict[str, tuple[str, str]] = {
    "MATCH_CHEVVAI_SAMYAM_001": ("Compares where Mars sits in both charts. Fine when both or neither have the Mars dosham.",
                                 "இருவரின் ஜாதகத்திலும் செவ்வாய் இருக்கும் இடத்தை ஒப்பிடுகிறது. இருவருக்கும் இருந்தாலோ இல்லாவிட்டாலோ சரி."),
    "MATCH_NAGA_001": ("Compares Rahu and Ketu in the marriage houses of both charts. A later custom with thin sources.",
                       "இருவரின் திருமண பாவங்களில் ராகு, கேது நிலையை ஒப்பிடுகிறது. பிற்கால வழக்கம்; ஆதாரம் குறைவு."),
    "BJ_STAR_NATURE_001": ("Each birth star has a set of qualities in the old texts. They show fully only when your Moon is strong.", "ஒவ்வொரு நட்சத்திரத்துக்கும் பழைய நூல்களில் சில குணங்கள் உண்டு. சந்திரன் வலுவாக இருந்தால் அவை முழுமையாக வெளிப்படும்."),
    "BJ_MOON_SIGN_001": ("Each Moon sign has a set of qualities. How fully they show depends on the Moon and the ruler of its sign.", "ஒவ்வொரு சந்திர ராசிக்கும் சில குணங்கள் உண்டு. அவை எவ்வளவு வெளிப்படும் என்பது சந்திரன், ராசி அதிபதியின் வலிமையைப் பொறுத்தது."),
    "BJ_LIVELIHOOD_001": ("The ruler of your 10th house, looked at in the D9 chart, points to the kind of work that suits you.", "உங்கள் 10ஆம் அதிபதியை நவாம்சத்தில் பார்த்தால் உங்களுக்குப் பொருந்தும் வேலை வகை தெரியும்."),
    "BJ_PLANET_THINGS_001": ("Every planet has a traditional colour, direction, deity and day.", "ஒவ்வொரு கிரகத்துக்கும் பாரம்பரிய நிறம், திசை, தெய்வம், கிழமை உண்டு."),
    "BHAVA_JUDGEMENT_001": ("Each part of life is read from its house, the ruler of that house and its natural planet. Good placements help, hard ones slow things down.", "வாழ்க்கையின் ஒவ்வொரு பகுதியும் அதன் பாவம், அதன் அதிபதி, அதன் இயற்கைக் காரகன் மூலம் படிக்கப்படுகிறது. நல்ல நிலை உதவும், கடின நிலை தாமதிக்கும்."),
    "BHAVA_TIMING_001": ("A part of life comes alive in the periods of its ruling planet, the planets in its house and its natural planet.", "ஒரு பகுதி அதன் அதிபதி, அதில் உள்ள கிரகங்கள், அதன் காரகன் ஆகியவற்றின் திசை புக்தியில் செயல்படும்."),
    "MATCH_PAPA_SAMYAM_001": ("Counts the hard planets in key houses of each chart. The bride's count should not be more than the groom's.",
                              "முக்கிய பாவங்களில் உள்ள பாப கிரகங்களை எண்ணுகிறது. மணமகளின் எண்ணிக்கை மணமகனுடையதை விட அதிகமாக இருக்கக் கூடாது."),
    "MATCH_DASA_SANDHI_001": ("Checks that both partners do not start a new life period at about the same time.",
                              "இருவருக்கும் ஒரே நேரத்தில் புதிய திசை தொடங்குகிறதா என்று பார்க்கிறது."),
    "MATCH_MARRIAGE_HOUSES_001": ("Looks for known weak spots in the 7th (marriage) and 8th houses of each chart.",
                                  "ஒவ்வொரு ஜாதகத்திலும் 7, 8 பாவங்களில் உள்ள அறியப்பட்ட குறைகளைப் பார்க்கிறது."),
    # --- chart basics and settings
    "BHAVA_CHALIT": ("The same twelve life areas, but with borders drawn a different (KP) way. A planet can land in a neighbouring house.", "அதே பன்னிரண்டு பாவங்கள், வேறு (KP) முறையில் எல்லை வரைந்தவை."),
    "AYANAMSA": ("A small correction (about 24°) between the Western zodiac and the Indian one. It makes the signs line up with the stars.", "மேற்கத்திய ராசிக்கும் இந்திய ராசிக்கும் இடையிலான சுமார் 24° திருத்தம்."),
    "NAVAGRAHA": ("The nine ‘planets’ of Indian astrology: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu and Ketu.", "ஒன்பது கிரகங்கள்: சூரியன், சந்திரன், செவ்வாய், புதன், குரு, சுக்கிரன், சனி, ராகு, கேது."),
    "DIGNITY_EXALTED": ("The planet is in its best sign: like a person at their strongest.", "கிரகம் தன் சிறந்த ராசியில்: மிக வலுவான நிலை."),
    "DIGNITY_DEBILITATED": ("The planet is in its weakest sign. It finds it hard to give its good results.", "கிரகம் தன் பலவீனமான ராசியில்: நல்ல பலன் தர சிரமம்."),
    "DIGNITY_OWN": ("The planet is in a sign it owns: comfortable, like being at home.", "கிரகம் தன் சொந்த ராசியில்: வீட்டில் இருப்பது போல."),
    "DIGNITY_MOOLATRIKONA": ("A special strong zone inside the planet’s own sign, like its office desk.", "சொந்த ராசிக்குள் ஒரு சிறப்பு வலுவான பகுதி."),
    "COMBUST": ("The planet is very close to the Sun, so the Sun’s glare is said to weaken it.", "கிரகம் சூரியனுக்கு மிக அருகில்: சூரிய ஒளியில் மங்குகிறது."),
    "RETROGRADE": ("Seen from Earth, the planet looks like it is moving backwards for a while. Astrologers read it as ‘inward’ or ‘delayed’.", "பூமியிலிருந்து பார்க்கும்போது கிரகம் பின்னோக்கிச் செல்வது போலத் தெரிகிறது (வக்ரம்)."),
    "GRAH_MAITRI": ("Which planets are friends, neutral or enemies with each other, a traditional friendship table.", "கிரகங்களுக்கிடையிலான நட்பு / பகை அட்டவணை."),
    "ATMAKARAKA": ("The planet with the highest degree in your chart. Jaimini astrology calls it the ‘soul’ planet.", "ஜாதகத்தில் அதிக பாகை கொண்ட கிரகம்: ‘ஆன்மா’ கிரகம்."),
    "AMATYAKARAKA": ("The planet with the second highest degree, read as your ‘career advisor’ planet.", "இரண்டாவது அதிக பாகை கொண்ட கிரகம்: தொழில் ஆலோசகர்."),
    "UPAPADA": ("A calculated point Jaimini astrologers read for marriage.", "திருமணத்துக்காகப் படிக்கப்படும் ஜைமினி புள்ளி."),
    "ARUDHA_LAGNA": ("A calculated point for how the world sees you, your image, not your true self.", "உலகம் உங்களை எப்படிப் பார்க்கிறது என்பதற்கான புள்ளி."),
    # --- panchangam (daily calendar)
    "PANCHANGAM": ("The Hindu daily calendar. It lists five things for each day: lunar day, star, yoga, half day and weekday.", "இந்து தினசரி நாட்காட்டி: திதி, நட்சத்திரம், யோகம், கரணம், வாரம்."),
    "TITHI": ("The lunar day, counted by how far the Moon has moved from the Sun. There are 30 in a lunar month.", "சந்திர நாள், சூரியனிலிருந்து சந்திரன் விலகும் தூரம். மாதத்துக்கு 30."),
    "VARA": ("Simply the weekday (Sunday, Monday …). Each day is ruled by one planet.", "வாரநாள் (ஞாயிறு, திங்கள் …). ஒவ்வொன்றுக்கும் ஒரு கிரகம்."),
    "YOGA_PANCHANGA": ("One of 27 daily ‘moods’ worked out from the Sun and Moon positions added together.", "சூரியன் + சந்திரன் நிலையிலிருந்து வரும் 27 தினசரி யோகங்களில் ஒன்று."),
    "KARANA": ("Half of a lunar day. Some halves are thought better for starting things than others.", "திதியின் பாதி. சில கரணங்கள் தொடங்க நல்லவை."),
    "RAHU_KALAM": ("A 90-minute slot each day that people avoid for starting new things.", "புதிய காரியம் தொடங்கத் தவிர்க்கும் தினசரி 90 நிமிட நேரம்."),
    "YAMAGANDAM": ("Another daily slot (about 90 minutes) that is traditionally avoided for new starts.", "தவிர்க்கப்படும் இன்னொரு தினசரி நேரம் (சுமார் 90 நிமிடம்)."),
    "GULIKA": ("A daily slot linked to Saturn. Good to avoid for big beginnings; some use it for repeat tasks.", "சனியுடன் தொடர்புடைய தினசரி நேரம். பெரிய தொடக்கங்களுக்குத் தவிர்க்கவும்."),
    "TAMIL_CALENDAR": ("The Tamil solar calendar. A new month begins when the Sun moves into the next sign.", "தமிழ் சூரிய நாட்காட்டி. சூரியன் அடுத்த ராசிக்குச் செல்லும்போது மாதம் தொடங்கும்."),
    "PUTHANDU": ("Tamil New Year: the day the Sun enters Aries, usually 14 April.", "தமிழ்ப் புத்தாண்டு, சூரியன் மேஷத்தில் நுழையும் நாள், பொதுவாக ஏப்ரல் 14."),
    "MARGAZHI": ("The Tamil month from mid-December to mid-January, kept for prayer; weddings are usually avoided.", "மார்கழி: வழிபாட்டு மாதம்; திருமணம் பொதுவாகத் தவிர்க்கப்படும்."),
    "AADI": ("The Tamil month from mid July to mid August. Many families avoid weddings and house warmings in it.", "ஆடி: பலர் திருமணம், கிரகப்பிரவேசம் தவிர்க்கும் மாதம்."),
    # --- matching (porutham)
    "NADI_PORUTHAM": ("A health and children check: both partners should not share the same ‘nadi’ group.", "உடல்நலம், சந்ததி சோதனை: இருவரும் ஒரே நாடியில் இருக்கக் கூடாது."),
    "SAMASAPTAMA": ("The two Moon signs face each other (7th from each other). Traditionally a very good pairing.", "இரு ராசிகளும் 7ஆம் இடத்தில் எதிரெதிர்: நல்ல இணைவு."),
    "SHASHTASHTAKA": ("The two Moon signs are 6th and 8th from each other. Traditionally avoided in matching.", "இரு ராசிகளும் 6/8 நிலையில்: பொருத்தத்தில் தவிர்க்கப்படும்."),
    "PORUTHAM_DINA": ("Day to day harmony and good health together.", "அன்றாட இணக்கம், ஆரோக்கியம்."),
    "PORUTHAM_GANA": ("Temperament match, are the two natures (gentle, human, fiery) compatible?", "குணப் பொருத்தம்: இருவரின் இயல்பு ஒத்துப்போகுமா?"),
    "PORUTHAM_MAHENDRA": ("Family growth and children’s welfare.", "குடும்ப வளர்ச்சி, பிள்ளைகள் நலம்."),
    "PORUTHAM_STHREE_DEERGHA": ("The bride’s long term wellbeing and prosperity.", "மணமகளின் நீண்டகால நலம், செழிப்பு."),
    "PORUTHAM_YONI": ("Physical and intimate compatibility, using animal symbols for each birth star.", "உடல் / அந்தரங்கப் பொருத்தம்: நட்சத்திர விலங்கு குறியீடு."),
    "PORUTHAM_RASI": ("How the two Moon signs sit with each other: family harmony.", "இரு ராசிகளின் நிலை: குடும்ப இணக்கம்."),
    "PORUTHAM_RASI_ADHIPATHI": ("Whether the planets ruling the two Moon signs are friends.", "இரு ராசி அதிபதிகளும் நண்பர்களா என்பது."),
    "PORUTHAM_VASYA": ("Mutual attraction and the ability to influence each other kindly.", "பரஸ்பர ஈர்ப்பு, அன்பான செல்வாக்கு."),
    "PORUTHAM_RAJJU": ("The most important Tamil check, said to protect the husband’s long life. Many families will not go ahead if it fails.", "மிக முக்கியமான பொருத்தம், கணவரின் ஆயுளுக்காக. தோல்வியானால் பலர் தொடர்வதில்லை."),
    "PORUTHAM_VEDHA": ("Checks that the two birth stars do not ‘block’ each other.", "இரு நட்சத்திரங்களும் ஒன்றையொன்று தடுக்கின்றனவா என்பது."),
    "PORUTHAM_NADI_FACTOR": ("A health and children check: both partners should not share the same ‘nadi’ group.", "உடல்நலம், சந்ததி சோதனை: ஒரே நாடி கூடாது."),
    # --- Saturn transits
    "ASHTAMA_SANI": ("Saturn passing through the 8th sign from your Moon sign, traditionally a testing time.", "சனி உங்கள் ராசியிலிருந்து 8ஆம் இடத்தில்: சோதனைக் காலம்."),
    "ARDHA_ASHTAMA_SANI": ("Saturn in the 4th sign from your Moon sign, ‘half’ of the 8th house test, often about home.", "சனி 4ஆம் இடத்தில்: அர்த்தாஷ்டம சனி, வீடு தொடர்பானது."),
    # --- other
    "NUMEROLOGY": ("Turning the letters of a name into numbers and reading the total.", "பெயரின் எழுத்துகளை எண்களாக மாற்றிப் படிப்பது."),
    "VASTU": ("Traditional guidance on which direction rooms and doors should face.", "அறைகள், கதவுகள் எந்தத் திசையில் இருக்க வேண்டும் என்ற பாரம்பரிய வழிகாட்டல்."),
    # --- yogas (planet combinations)
    "RAJA_YOGA_001": ("A ‘royal’ combination: planets ruling luck houses and action houses link up. Read as rise in status.", "ராஜ யோகம்: அதிர்ஷ்ட, செயல் பாவ அதிபதிகள் இணைவு: உயர்வு."),
    "DHARMA_KARMADHIPATI_001": ("The rulers of the 9th (luck) and 10th (career) houses join, work that matches your purpose.", "9, 10 பாவ அதிபதிகள் இணைவு: நோக்கத்துக்கேற்ற தொழில்."),
    "DHANA_YOGA_001": ("A wealth combination between the money houses.", "செல்வ பாவங்களுக்கிடையிலான தன யோகம்."),
    "GAJA_KESARI_001": ("Jupiter in a strong angle from the Moon, read as respect and good judgement.", "சந்திரனிலிருந்து கேந்திரத்தில் குரு: மதிப்பு, நல்ல அறிவு."),
    "BUDHA_ADITYA_001": ("Sun and Mercury together: read as a sharp, practical mind.", "சூரியன் + புதன் இணைவு: கூர்மையான அறிவு."),
    "CHANDRA_MANGALA_001": ("Moon and Mars together: read as drive to earn money.", "சந்திரன் + செவ்வாய்: சம்பாதிக்கும் ஆர்வம்."),
    "NEECHA_BHANGA_001": ("A weak planet gets ‘rescued’ by another factor, so the weakness is cancelled.", "பலவீனமான கிரகத்தின் நீசம் ரத்து ஆகிறது."),
    "VIPARITA_RAJA_001": ("Rulers of difficult houses sit in difficult houses, trouble cancels trouble, gains after hardship.", "கடின பாவ அதிபதிகள் கடின பாவத்தில்: கஷ்டத்துக்குப் பின் லாபம்."),
    "LAKSHMI_YOGA_001": ("A combination named after the goddess of wealth, comfort and fortune.", "லட்சுமி யோகம்: வசதி, அதிர்ஷ்டம்."),
    "ADHI_YOGA_001": ("Good planets around the Moon, read as leadership and a supported life.", "சந்திரனைச் சுற்றி சுப கிரகங்கள்: தலைமைப் பண்பு."),
    "PARIVARTANA_001": ("Two planets sit in each other’s signs. They ‘swap houses’ and support each other.", "இரு கிரகங்கள் ஒன்றின் வீட்டில் மற்றொன்று: பரிவர்த்தனை."),
    "RAJAYOGA_BHANGA_001": ("Something in the chart weakens a royal combination.", "ராஜ யோகத்தை பலவீனப்படுத்தும் காரணி."),
    # --- doshas
    "CHEVVAI_DOSHA_001": ("Mars in certain houses, checked before marriage. It is often cancelled by other factors.", "குறிப்பிட்ட பாவங்களில் செவ்வாய், திருமணத்துக்கு முன் பார்க்கப்படும். பல நேரம் ரத்தாகும்."),
    "CHEVVAI_FROM_MOON_001": ("The same Mars check, counted from the Moon instead of the rising sign.", "அதே செவ்வாய் சோதனை, சந்திரனிலிருந்து எண்ணி."),
    "KALASARPA_001": ("All planets fall on one side of the Rahu to Ketu line. Opinions on it differ a lot.", "எல்லா கிரகங்களும் ராகு, கேது கோட்டின் ஒரு பக்கம். கருத்து வேறுபாடு அதிகம்."),
    "PITRU_DOSHA_001": ("A pattern linked to ancestors; families usually answer it with prayers for forefathers.", "முன்னோர் தொடர்பான தோஷம்; முன்னோர் வழிபாடு பரிகாரம்."),
    # --- timing
    "DASA_VIMSHOTTARI_001": ("Life is split into planet-periods (6 to 20 years each); the period running tells which planet ‘leads’ now.", "வாழ்க்கை கிரக காலங்களாகப் பிரிக்கப்படுகிறது; இப்போது எந்த கிரகம் வழிநடத்துகிறது."),
    "PANCHANGA_TITHI_001": ("How the lunar day is counted from the Sun to Moon gap.", "சூரியன்: சந்திரன் இடைவெளியிலிருந்து திதி எண்ணப்படும் முறை."),
    "SADE_SATI_001": ("Seven and a half years when Saturn passes over your Moon sign and the signs either side.", "ஏழரை சனி: உங்கள் ராசி மற்றும் இருபுறமும் சனி கடக்கும் 7½ ஆண்டுகள்."),
    "ASHTAMA_SANI_001": ("Saturn in the 8th sign from your Moon sign, traditionally a testing time.", "சனி உங்கள் ராசியிலிருந்து 8ஆம் இடத்தில்."),
    "ARDHA_ASHTAMA_SANI_001": ("Saturn in the 4th sign from your Moon sign.", "சனி உங்கள் ராசியிலிருந்து 4ஆம் இடத்தில்."),
    "MUHURTHA_RAHUKALAM_001": ("Avoid starting things in Rahu Kalam.", "ராகு காலத்தில் தொடங்க வேண்டாம்."),
    "HOUSECOMBO_MARRIAGE_2711_001": ("Houses 2 (family), 7 (spouse) and 11 (wishes) working together, read for marriage.", "2, 7, 11 பாவங்கள் இணைந்து: திருமணத்துக்காகப் படிக்கப்படும்."),
    "HOUSECOMBO_WEALTH_261011_001": ("Houses 2, 6, 10 and 11 together: read for income and job.", "2, 6, 10, 11 பாவங்கள்: வருமானம், வேலை."),
}

_PLANET_WORDS = {
    "SUN": ("the Sun", "சூரியன்"), "MOON": ("the Moon", "சந்திரன்"), "MARS": ("Mars", "செவ்வாய்"),
    "MERCURY": ("Mercury", "புதன்"), "JUPITER": ("Jupiter", "குரு"), "VENUS": ("Venus", "சுக்கிரன்"),
    "SATURN": ("Saturn", "சனி"), "RAHU": ("Rahu", "ராகு"), "KETU": ("Ketu", "கேது"),
}


_AREA_WORDS = {
    "CHILDREN": ("children", "பிள்ளைகள்"), "EDUCATION": ("education", "கல்வி"),
    "FOREIGN_TRAVEL": ("travel abroad", "வெளிநாட்டுப் பயணம்"), "FOREIGN_SETTLE": ("settling abroad", "வெளிநாட்டில் குடியேற்றம்"),
    "PARENTS": ("parents", "பெற்றோர்"), "SPIRIT": ("spiritual life", "ஆன்மிக வாழ்க்கை"), "HEALTH": ("health", "உடல்நலம்"),
}
for _k, (_en, _ta) in _AREA_WORDS.items():
    EASY_MORE[f"AREA_{_k}_001"] = (
        f"Which houses and planets astrologers look at to talk about {_en}.",
        f"{_ta} பற்றிப் பேச ஜோதிடர்கள் பார்க்கும் பாவங்கள், கிரகங்கள்.",
    )

# Porutham rule IDs repeat the factor wording.
for _f in ("DINA", "GANA", "MAHENDRA", "STHREE_DEERGHA", "YONI", "RASI", "RASI_ADHIPATHI", "VASYA", "RAJJU", "VEDHA"):
    EASY_MORE[f"PORUTHAM_{_f}_001"] = EASY_MORE[f"PORUTHAM_{_f}"]
EASY_MORE["PORUTHAM_NADI_001"] = EASY_MORE["NADI_PORUTHAM"]

_TEMPLES = {
    "SURYANAR": ("the Sun", "சூரியன்"), "THINGALUR": ("the Moon", "சந்திரன்"),
    "VAITHEESWARAN": ("Mars", "செவ்வாய்"), "ALANGUDI": ("Jupiter", "குரு"),
    "KANJANUR": ("Venus", "சுக்கிரன்"), "THIRUNALLAR": ("Saturn", "சனி"),
    "THIRUVENKADU": ("Mercury", "புதன்"), "THIRUNAGESWARAM": ("Rahu", "ராகு"),
    "KEEZHPERUMPALLAM": ("Ketu", "கேது"),
}
for _k, (_en, _ta) in _TEMPLES.items():
    EASY_MORE[_k] = (
        f"One of the nine Navagraha temples near Kumbakonam, the one people visit to pray to {_en}.",
        f"கும்பகோணம் அருகிலுள்ள நவக்கிரகத் தலங்களில் ஒன்று: {_ta} வழிபாட்டுக்கு.",
    )

_ELEMENT = {"fire": ("fire", "நெருப்பு"), "earth": ("earth", "நிலம்"), "air": ("air", "காற்று"), "water": ("water", "நீர்")}
_PLANET_TA = {"Sun": "சூரியன்", "Moon": "சந்திரன்", "Mars": "செவ்வாய்", "Mercury": "புதன்",
              "Jupiter": "குரு", "Venus": "சுக்கிரன்", "Saturn": "சனி", "Rahu": "ராகு", "Ketu": "கேது"}
_ORD = ["1st", "2nd", "3rd", "4th", "5th", "6th", "7th", "8th", "9th", "10th", "11th", "12th"]
for _r in RASIS:
    _el_en, _el_ta = _ELEMENT[_r["element"]]
    EASY_MORE[f"RASI_{_r['en'].upper()}"] = (
        f"{_r['en']} ({_r['sanskrit']}) is the {_ORD[_r['index']]} of the 12 sky signs. "
        f"It is a {_el_en} sign, ruled by {_r['lord']}.",
        f"{_r['tamil']}, 12 ராசிகளில் {_r['index'] + 1}ஆவது. {_el_ta} ராசி; அதிபதி {_PLANET_TA[_r['lord']]}.",
    )
for _n in NAKSHATRAS:
    EASY_MORE[f"NAK_{_n['en'].upper().replace(' ', '_')}"] = (
        f"{_n['en']} is birth star number {_n['index'] + 1} of 27. Its symbol is {_n['symbol'].lower()} "
        f"and its ruling planet is {_n['lord']}.",
        f"{_n['tamil']}, 27 நட்சத்திரங்களில் {_n['index'] + 1}ஆவது. அதிபதி {_PLANET_TA[_n['lord']]}.",
    )
for _i in range(1, 13):
    _sig = HOUSE_SIGNIFICATIONS[_i]
    EASY_MORE[f"HOUSE_{_i}"] = (
        f"The {_ORD[_i - 1]} house is the part of the chart about: {_sig['en'].lower()}.",
        f"{_i}ஆம் பாவம்: {_sig['ta']}.",
    )
