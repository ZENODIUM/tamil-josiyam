"""Humanized terminology: what each Jyotisha word is, and what it is used to talk about.

Numbers never live here. This is vocabulary + traditional meaning only.
Tamil and English are both stored so the UI language switch does not invent sense.
"""

from __future__ import annotations

from tamil_josiyam.data.nakshatras import NAKSHATRAS
from tamil_josiyam.data.planets import HOUSE_SIGNIFICATIONS, KARAKAS, PLANETS
from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.data.rules_catalog import RULES
from tamil_josiyam.data.terminology import ALIASES

# category, term_en, term_ta, what_en, tells_en, what_ta, tells_ta
TERMS: dict[str, dict] = {}


def _t(id_: str, cat: str, en: str, ta: str, what_en: str, tells_en: str, what_ta: str, tells_ta: str) -> None:
    TERMS[id_] = {
        "id": id_,
        "category": cat,
        "en": en,
        "ta": ta,
        "what_en": what_en,
        "tells_en": tells_en,
        "what_ta": what_ta,
        "tells_ta": tells_ta,
    }


# --- Core chart ---
_t("CHART_BIRTH", "chart", "Jathagam / natal chart", "ஜாதகம்",
   "A map of the sky for one birth moment: the twelve signs, the rising sign, and the nine grahas. In this engine it is computed from JPL DE421 plus a chosen ayanamsa — not guessed.",
   "It is the base document everything else reads. It does not by itself predict events; yogas, dasa, and transits are later readings of this same map.",
   "ஒரு பிறப்பு நேரத்துக்கான வான வரைபடம்: பன்னிரண்டு ராசிகள், லக்னம், ஒன்பது கிரகங்கள். இங்கே இது JPL DE421 மற்றும் தேர்ந்த அயனாம்சத்தால் கணிக்கப்படுகிறது; ஊகம் அல்ல.",
   "மற்ற அனைத்துக் கணிப்புகளும் இதையே படிக்கின்றன. இது தனியே நிகழ்வுகளைச் சொல்வதில்லை; யோகம், திசை, பெயர்ச்சி இதன்மேல் பின்னர் படிக்கப்படுகின்றன.")
_t("LAGNA", "chart", "Lagna (ascendant)", "லக்னம்",
   "The zodiac sign that was rising on the eastern horizon at the birth time. It is time-sensitive: a few minutes can change it.",
   "Tamil jathaka practice treats Lagna as the ‘body and life-path’ starting point. Houses are counted from here. An uncertain birth time makes Lagna the first thing to doubt.",
   "பிறப்பு நேரத்தில் கிழக்கு அடிவானத்தில் உதித்த ராசி. சில நிமிடங்களிலேயே மாறலாம்.",
   "தமிழ் ஜாதக வழக்கில் இது உடலும் வாழ்க்கைப் பாதையும் தொடங்கும் புள்ளி. பாவங்கள் இங்கிருந்து எண்ணப்படுகின்றன. நேரம் தெளிவற்றால் முதலில் சந்தேகிப்பது லக்னமே.")
_t("RASI", "chart", "Rasi (Moon sign)", "ராசி",
   "The sign the Moon occupies. In Tamil speech ‘rasi’ often means this Moon sign, not the whole chart.",
   "It is used for matching, Sade Sati, Chandrabalam, and everyday ‘what is your rasi’ talk. It describes the mind’s weather more than the body.",
   "சந்திரன் இருக்கும் ராசி. தமிழில் ‘ராசி’ என்றால் பெரும்பாலும் இதுவே — முழு ஜாதகம் அல்ல.",
   "பொருத்தம், ஏழரை சனி, சந்திரபலம், அன்றாட ‘உன் ராசி என்ன’ பேச்சு இதையே பயன்படுத்துகின்றன. உடலைவிட மனநிலையைப் பேசுகிறது.")
_t("NAKSHATRA", "chart", "Nakshatra (birth star)", "நட்சத்திரம்",
   "One of 27 lunar mansions (each 13°20′). The Moon’s nakshatra is the ‘birth star’ used in Tamil naming, matching, and Vimshottari dasa.",
   "It names the dasa lord at birth, the naming syllable, yoni/gana/nadi/rajju for matching, and Panchapakshi’s bird. It is a clock position, not a personality quiz.",
   "27 நிலா மாளிகைகளில் ஒன்று (ஒவ்வொன்றும் 13°20′). சந்திர நட்சத்திரம் தமிழில் பெயர், பொருத்தம், விம்சோத்தரி திசைக்குப் பயன்படும் ‘ஜன்ம நட்சத்திரம்’.",
   "பிறப்புத் திசை அதிபதி, நாம அக்ஷரம், யோனி/கணம்/நாடி/ரஜ்ஜு, பஞ்சபட்சிப் பறவை இதிலிருந்து வருகின்றன. இது வானக் கடிகார நிலை; குணத் தேர்வு அல்ல.")
_t("PADA", "chart", "Pada (quarter)", "பாதம்",
   "Each nakshatra is split into four padas of 3°20′. Pada 1–4 also map onto Aries–Pisces in the navamsa scheme.",
   "It refines the birth star: naming syllable, navamsa flavour, and the exact leftover of Vimshottari balance all depend on pada.",
   "ஒவ்வொரு நட்சத்திரமும் 3°20′ கொண்ட நான்கு பாதங்களாகப் பிரிகிறது.",
   "அக்ஷரம், நவாம்ச நிறம், விம்சோத்தரி மீதி அனைத்தும் பாதத்தைச் சார்ந்தவை.")
_t("BHAVA", "chart", "Bhava (house)", "பாவம்",
   "One of twelve life-areas counted from Lagna (whole-sign in Parashari modules). House 1 is the lagna sign itself.",
   "A planet ‘in the 7th’ is talking about partnership; the 10th about work. Whole-sign and Placidus (KP) can disagree on the house number — this app shows both and does not blend them.",
   "லக்னத்திலிருந்து எண்ணப்படும் பன்னிரண்டு வாழ்க்கைப் பகுதிகள் (பராசரில் முழு-ராசி).",
   "7ஆம் பாவம் துணையைப் பேசுகிறது; 10ஆம் தொழில். முழு-ராசியும் பிளசிடஸும் (KP) மாறுபடலாம் — இங்கே இரண்டும் காட்டப்படும், கலக்கப்படாது.")
_t("CHART_NAVAMSA", "chart", "Navamsa (D9)", "நவாம்சம்",
   "Each sign is cut into nine 3°20′ slices. The resulting nine-fold chart is D9, used for marriage, inner strength, and the ‘fruit’ of D1 yogas.",
   "Classical practice reads D9 together with D1: a yoga in D1 is taken more seriously if the same planets are well placed in D9. It is not a second birth time.",
   "ஒவ்வொரு ராசியும் ஒன்பது 3°20′ துண்டுகளாக வெட்டப்படும் ஒன்பதில்-ஒன்று வரைபடம். திருமணம், உள்ளார்ந்த பலம், D1 யோகத்தின் ‘பழம்’.",
   "D1-உடன் சேர்த்தே படிக்கப்படும். D9-இல் அதே கிரகங்கள் நன்றாக இருந்தால் D1 யோகம் அதிக எடை பெறும். இது இரண்டாம் பிறப்பு நேரம் அல்ல.")
_t("SOUTH_INDIAN_CHART", "chart", "South Indian chart", "தென் இந்திய ஜாதகம்",
   "A square chart where signs stay fixed (Pisces top-left) and planets move through cells. Standard Tamil print style.",
   "You read it by finding Lagna’s sign and counting houses clockwise or by the labelled cells. It is a drawing convention, not a different astronomy.",
   "ராசிகள் நிலையாக இருக்கும் சதுர ஜாதகம் (மீனம் மேல்-இடது). தமிழ் அச்சு வழக்கு.",
   "லக்ன ராசியைக் கண்டு பாவங்களை எண்ணுகிறீர்கள். இது வரைவு முறை மட்டும்; வேறு வானியல் அல்ல.")
_t("BHAVA_CHALIT", "chart", "Bhava Chalit", "பாவ சலித்",
   "Houses drawn from Placidus (or similar) cusps instead of whole signs. Used in KP; shown here as a labelled extra, not mixed into Parashari yogas.",
   "A planet can be in Taurus (sign) but the 3rd Placidus house. KP reads the cusp house; Parashara V1 in this app reads whole sign.",
   "முழு-ராசிக்குப் பதில் பிளசிடஸ் கூஸ்புகளிலிருந்து வரையப்படும் பாவங்கள். KP-க்கு. பராசரி யோகங்களில் கலக்கப்படாது.",
   "ஒரு கிரகம் ரிஷபத்தில் இருந்தாலும் பிளசிடஸ் 3ஆம் பாவத்தில் இருக்கலாம். KP கூஸ்பைப் படிக்கும்; இப்பயன்பாட்டின் பராசரி முழு-ராசியைப் படிக்கும்.")
_t("LAHIRI", "settings", "Lahiri / Chitrapaksha ayanamsa", "லாஹிரி அயனாம்சம்",
   "The offset subtracted from tropical longitude to get sidereal (nirayana) longitude. Default here is the Lahiri polynomial used by the Indian Astronomical Ephemeris.",
   "Changing ayanamsa slides every planet by a fraction of a degree and can move a cusp-sensitive pada. It never invents a new planet; it only slides the zodiac ruler.",
   "சாயன தீர்க்கத்திலிருந்து கழித்து நிராயன தீர்க்கம் பெறும் இடைவெளி. இங்கே இயல்பு இந்திய வானியல் நாட்காட்டி லாஹிரி பல்லுறுப்பு.",
   "அயனாம்சம் மாறினால் எல்லாக் கிரகங்களும் சிறு அளவு நகரும்; பாதம் மாறலாம். புதிய கிரகம் பிறக்காது; ராசி அளவுகோல் மட்டும் நகரும்.")
_t("AYANAMSA", "settings", "Ayanamsa", "அயனாம்சம்",
   "The difference between the tropical (seasonal) zodiac and the sidereal (star) zodiac. Modes in this app: Lahiri, Lahiri CRC1956, KP (~Lahiri minus 6′), Raman.",
   "It is a settings choice with provenance, not a personality. KP charts should use the KP ayanamsa; Parashari in India usually uses Lahiri.",
   "சாயன ராசிக்கும் நிராயன ராசிக்கும் உள்ள வேறுபாடு. இங்கே: லாஹிரி, CRC1956, KP, ராமன்.",
   "இது அமைப்புத் தேர்வு; குணம் அல்ல. KP-க்கு KP அயனாம்சம்; இந்திய பராசரிக்கு பொதுவாக லாஹிரி.")

# --- Time lords ---
_t("VIMSHOTTARI", "dasa", "Vimshottari dasa", "விம்சோத்தரி திசை",
   "A 120-year cycle of planetary periods whose order is fixed by the Moon’s nakshatra at birth (Ketu starts Ashwini). This engine uses 365.2422-day years and clips antardashas so they cannot overrun the parent.",
   "It is a clock for ‘when’ a natal yoga is allowed to speak. The current mahadasha lord does not mean that planet ‘rules your life’ in the newspaper sense; it means that planet’s file is open.",
   "பிறப்புச் சந்திர நட்சத்திரத்தால் வரிசை ஆகும் 120 ஆண்டு கிரகக் காலங்கள் (அசுவினி கேது). இங்கே ஆண்டு 365.2422 நாள்; அந்தரங்கள் பெற்றோரைத் தாண்டாமல் வெட்டப்படும்.",
   "ஜாதக யோகம் ‘எப்போது பேசலாம்’ என்பதற்கான கடிகாரம். நடப்பு மகாதசை அதிபதி உங்கள் வாழ்க்கையை ஆள்வதாக அர்த்தமல்ல; அந்தக் கிரகத்தின் கோப்பு திறந்திருக்கிறது என்பதே.")
_t("DASA_MAHA", "dasa", "Mahadasha (Thisai)", "மகாதசை / திசை",
   "The long planetary period (Sun 6 years … Mercury 17, summing to 120). Tamil ‘திசை’ usually means this level.",
   "Life chapters. A raja yoga involving Jupiter is classically timed in Jupiter mahadasha (and its bhuktis), not in a random year.",
   "நீண்ட கிரகக் காலம் (சூரியன் 6 … புதன் 17; கூட்டு 120). தமிழில் ‘திசை’ பெரும்பாலும் இது.",
   "வாழ்க்கை அத்தியாயங்கள். குரு சம்பந்தப்பட்ட ராஜயோகம் குரு திசையிலும் புக்திகளிலும் நேரமிடப்படும்; ஏதோ ஒரு வருடத்தில் அல்ல.")
_t("DASA_ANTARA", "dasa", "Antardasha / Bhukti", "அந்தர திசை / புக்தி",
   "The sub-period inside a mahadasha, same 9-planet order, scaled to the parent length.",
   "It names who is ‘speaking with’ the mahadasha lord. A hard Saturn bhukti inside an otherwise friendly Jupiter dasha is a mixed chapter, not a new birth chart.",
   "மகாதசைக்குள் அதே ஒன்பது கிரக வரிசையில் சுருக்கிய உட்பிரிவு.",
   "மகாதசை அதிபதியுடன் யார் பேசுகிறார் என்பதைச் சொல்கிறது. நல்ல குரு திசையில் கடினமான சனி புக்தி கலப்பு அத்தியாயம்; புதிய ஜாதகம் அல்ல.")
_t("DASA_PRATYANTARA", "dasa", "Pratyantardasha", "ப்ரத்யந்தர திசை",
   "The sub-sub-period inside a bhukti. This engine can nest four levels (MD / AD / PD / SD) and always clips children to the parent window.",
   "Finer timing only. Tiny periods should not be read as loud predictions; they are the leftover arithmetic of the 120-year scheme.",
   "புக்திக்குள் மேலும் ஒரு அடுக்கு. இயந்திரம் நான்கு அடுக்குவரை வெட்டிப் பொருத்தும்.",
   "நுண் நேரம் மட்டும். சிறிய காலங்களைப் பெரும் கணிப்பாக வாசிக்கக்கூடாது; 120 ஆண்டுக் கணக்கின் மீதி.")

# --- Panchangam ---
_t("PANCHANGAM", "panchangam", "Panchangam", "பஞ்சாங்கம்",
   "Five limbs of the civil-religious day: vara (weekday), tithi, nakshatra, yoga, karana — anchored at sunrise in this engine, plus Tamil month/year.",
   "It answers ‘what kind of day is it’ for ritual and muhurtham, not ‘what kind of person you are’. Birth panchangam is stored on the natal chart; today’s panchangam is a separate compute.",
   "நாளின் ஐந்து உறுப்புகள்: வாரம், திதி, நட்சத்திரம், யோகம், கரணம் — இங்கே சூரியோதயத்தில் நங்கூரமிடப்படும்; தமிழ் மாதம்/வருடமும் சேரும்.",
   "‘இந்த நாள் எப்படி’ என்பதற்கு; ‘நீ எப்படிப்பட்டவர்’ என்பதற்கு அல்ல. பிறப்புப் பஞ்சாங்கம் ஜாதகத்தில்; இன்றையது தனிக் கணக்கு.")
_t("TITHI", "panchangam", "Tithi", "திதி",
   "Lunar day: the 12° elongation of Moon minus Sun, 1–15 in each paksha (waxing Shukla / waning Krishna), 30 in a lunation.",
   "Used for fasting, festivals, and muhurtham filters (e.g. some tithis are skipped for marriage). It is an angle, not a mood score.",
   "நிலா நாள்: சந்திரன்−சூரியன் 12° இடைவெளி. ஒவ்வொரு பக்ஷத்திலும் 1–15.",
   "நோன்பு, திருவிழா, முகூர்த்த வடிகட்டி. இது கோணம்; மனநிலை மதிப்பெண் அல்ல.")
_t("VARA", "panchangam", "Vara (weekday)", "வாரம் / கிழமை",
   "The civil weekday, sunrise to sunrise in panchangam reckoning.",
   "Each weekday is linked to a graha (Sunday Sun, Saturday Saturn). Rahu kalam, Yamagandam, and Gulika slots are weekday-indexed eighths of daylight.",
   "சூரியோதயம் முதல் சூரியோதயம் வரையிலான கிழமை.",
   "ஒவ்வொரு கிழமையும் ஒரு கிரகத்துடன் (ஞாயிறு சூரியன், சனிக்கிழமை சனி). ராகுகாலம் முதலியன பகலின் எட்டாம் பங்குகள்.")
_t("YOGA_PANCHANGA", "panchangam", "Nitya yoga", "நித்ய யோகம்",
   "One of 27 named combinations from (Sun + Moon) longitude / 13°20′. Not the same thing as a chart yoga such as Gaja Kesari.",
   "A panchanga quality of the day. Do not confuse it with raja yoga in the birth chart.",
   "(சூரியன்+சந்திரன்) / 13°20′ இலிருந்து 27 பெயருள்ள யோகங்கள். கஜகேசரி போன்ற ஜாதக யோகம் அல்ல.",
   "நாளின் பஞ்சாங்கக் குணம். ஜாதக ராஜயோகத்துடன் குழப்ப வேண்டாம்.")
_t("KARANA", "panchangam", "Karana", "கரணம்",
   "Half a tithi (6° of Moon–Sun). There are 11 named karanas cycling through the month.",
   "A finer panchanga limb used in some muhurtham screens. Vishti/Bhadra is the commonly avoided one.",
   "திதியின் பாதி (6°). மாதத்தில் சுழலும் 11 கரணங்கள்.",
   "சில முகூர்த்தங்களில் நுண் வடிகட்டி. விஷ்டி/பத்ரா தவிர்க்கப்படுவது.")
_t("RAHU_KALAM", "panchangam", "Rahu kalam", "ராகுகாலம்",
   "An inauspicious eighth of daylight, weekday-indexed (Monday = 2nd eighth … Sunday = 8th). Computed from sunrise–sunset, not clock noon.",
   "Tamil practice avoids starting journeys, contracts, or rites in this window. It does not ‘curse’ the whole day.",
   "பகலின் ஒரு எட்டாம் பங்கு; கிழமை அட்டவணை (திங்கள் 2 … ஞாயிறு 8). உதயம்–அஸ்தமனத்திலிருந்து.",
   "பயணம், ஒப்பந்தம், சடங்கு தொடங்கத் தவிர்க்கப்படும். நாள் முழுவதையும் ‘சாபமிடாது’.")
_t("YAMAGANDAM", "panchangam", "Yamagandam", "எமகண்டம்",
   "Another weekday-indexed eighth of daylight, associated with Yama.",
   "Traditionally avoided for auspicious beginnings, similar in spirit to Rahu kalam but a different slot.",
   "யமனுடன் தொடர்புபடுத்தப்படும் மற்றொரு எட்டாம் பங்கு.",
   "சுப தொடக்கங்களுக்குத் தவிர்க்கப்படும்; ராகுகாலத்தைப் போலவே வேறு நேரம்.")
_t("GULIKA", "panchangam", "Gulika / Maandi", "குளிகை / மாந்தி",
   "A weekday-indexed daylight eighth used as a sensitive point in some Tamil and Kerala systems.",
   "Muhurtham screens often avoid it. It is not a ninth planet in this engine’s ephemeris.",
   "சில தமிழ்/கேரள முறைகளில் உணர்வுப்புள்ளி எட்டாம் பங்கு.",
   "முகூர்த்தத்தில் தவிர்க்கப்படலாம். இவ்வியந்திரத்தின் கோள்கணக்கில் ஒன்பதாம் கிரகம் அல்ல.")
_t("TAMIL_CALENDAR", "panchangam", "Tamil calendar", "தமிழ் நாட்காட்டி",
   "Solar months (Chithirai…Panguni) and 60-year samvatsara names, with Puthandu at Chithirai solar ingress. Not the same as the amanta lunar month used in some other Indian calendars.",
   "It names the cultural year and month on the panchangam tab. Festival notes (Aadi, Margazhi) are cultural flags, not extra grahas.",
   "சூரிய மாதங்கள் (சித்திரை…பங்குனி) மற்றும் 60 ஆண்டு சம்வத்சரம்; சித்திரைப் புத்தாண்டு. அமாந்த சந்திர மாதமல்ல.",
   "பஞ்சாங்கத்தில் பண்பாட்டு வருடம்/மாதம். ஆடி, மார்கழி குறிப்புகள் பண்டிகைக் கொடிகள்; கூடுதல் கிரகங்கள் அல்ல.")
_t("PUTHANDU", "panchangam", "Tamil Puthandu", "தமிழ் புத்தாண்டு",
   "The Tamil new year at the Sun’s ingress into sidereal Aries (Chithirai).",
   "It is a calendar event. The engine’s year label changes at that ingress, not at 1 January.",
   "நிராயன மேஷப் பிரவேசத்தில் (சித்திரை) தமிழ்ப் புத்தாண்டு.",
   "நாட்காட்டி நிகழ்வு. வருடப் பெயர் இங்கே மாறும்; ஜனவரி 1 அல்ல.")
_t("MARGAZHI", "panchangam", "Margazhi", "மார்கழி",
   "The Tamil solar month overlapping December–January, ritually marked (Tiruppavai, early temple hours).",
   "A cultural-month flag on the panchangam, not a yoga.",
   "மார்கழிச் சூரிய மாதம் (திருப்பாவை, காலைக் கோயில்).",
   "பஞ்சாங்கத்தின் பண்பாட்டுக் கொடி; யோகம் அல்ல.")
_t("AADI", "panchangam", "Aadi", "ஆடி",
   "The Tamil solar month overlapping mid-July to mid-August, with Aadi Perukku and other observances.",
   "A cultural-month flag. Some families avoid new beginnings in Aadi; that is custom, not a chart yoga.",
   "ஆடிச் சூரிய மாதம் (ஆடிப்பெருக்கு).",
   "பண்பாட்டுக் கொடி. சில குடும்பங்கள் ஆடியில் புதுத் தொடக்கம் தவிர்க்கும் — வழக்கம்; ஜாதக யோகம் அல்ல.")

# --- Matching / time ---
_t("PORUTHAM", "porutham", "Porutham (star matching)", "பொருத்தம்",
   "A versioned checklist of nakshatra/rasi factors for marriage screening. This app’s default is tamil_10_standard_v1; extended_12_v1 adds Nadi and 6/8 rasi flag. It is not a full two-chart synastry.",
   "It answers ‘do these two birth stars/moon signs pass the traditional gates?’ — especially Rajju. It does not equal Nadi Jothidam, and it does not replace talking to both families.",
   "திருமணத்திற்கான நட்சத்திர/ராசி சரிபார்ப்பு. இயல்பு tamil_10_standard_v1; 12 காரணி நாடி + 6/8 கொடியைச் சேர்க்கும். முழு இரு-ஜாதக ஒப்பீடு அல்ல.",
   "‘இந்த இரண்டு ஜன்ம நட்சத்திரங்கள்/ராசிகள் வாயில்களைக் கடக்குமா?’ — குறிப்பாக ரஜ்ஜு. நாடி ஜோதிடம் அல்ல; குடும்ப உரையாடலுக்குப் பதிதியல்ல.")
_t("NADI_PORUTHAM", "porutham", "Nadi porutham", "நாடி பொருத்தம்",
   "One matching factor: the two moons should not share the same nadi (Adi/Madhya/Antya). Same nadi is the dosha.",
   "It is a checkbox inside porutham. It is not palm-leaf Nadi Jothidam. The names collide; the traditions do not.",
   "ஒரு பொருத்தக் காரணி: இரு சந்திரர்களும் ஒரே நாடியில் இருக்கக்கூடாது.",
   "பொருத்தத்துக்குள் ஒரு சரிபார்ப்பு. ஓலை நாடி ஜோதிடம் அல்ல. பெயர் மோதும்; மரபு மோதாது.")
_t("SAMASAPTAMA", "porutham", "Sama-saptama", "சமசப்தமம்",
   "The 7th sign from one Moon sign to the other. In this engine’s default, 7th is a rasi-porutham match.",
   "It is the classical ‘opposite signs’ friendship of the two minds, not a dosha.",
   "ஒரு ராசியிலிருந்து 7ஆம் ராசி. இங்கே இயல்பாக இது பொருத்தம்.",
   "இரு மனங்களின் எதிர்-ராசி நட்பு; தோஷம் அல்ல.")
_t("SHASHTASHTAKA", "porutham", "Shashtashtaka (6/8)", "ஷஷ்டாஷ்டகம்",
   "When one Moon sign is 6th or 8th from the other. Default rasi-porutham fails only on this 6/8, not on the 7th.",
   "A friction flag between the two Chandra lagnas. It is a matching screen, not a medical diagnosis.",
   "ஒரு ராசி மற்றதிலிருந்து 6 அல்லது 8. இயல்பு ராசிப் பொருத்தம் 6/8-இல் மட்டுமே தோல்வி; 7-இல் அல்ல.",
   "இரு சந்திர லக்னங்களுக்கு இடையிலான உராய்வுக் கொடி. மருத்துவக் கணிப்பு அல்ல.")
_t("MUHURTHAM", "muhurtham", "Muhurtham", "முகூர்த்தம்",
   "Electional astrology: picking a window using panchangam + Tarabalam + Chandrabalam + event-specific filters, then scoring days.",
   "It suggests ‘better / worse days to begin X from this natal star’, not a guarantee the event succeeds.",
   "பஞ்சாங்கம் + தாரபலம் + சந்திரபலம் + நிகழ்வு வடிகட்டிகளால் நேரம் தேர்வு.",
   "‘இந்த ஜன்ம நட்சத்திரத்திலிருந்து X தொடங்க நல்ல/கெட்ட நாட்கள்’ — வெற்றி உத்தரவாதம் அல்ல.")
_t("TARABALAM", "muhurtham", "Tarabalam", "தாரபலம்",
   "Count from birth nakshatra to today’s nakshatra; the remainder maps onto nine taras (Janma, Sampat, Vipat, …). Some are favourable.",
   "A daily compatibility of the sky’s star with your birth star. Vipat/Pratyak/Naidhana are the usually avoided taras.",
   "ஜன்ம நட்சத்திரத்திலிருந்து இன்றைய நட்சத்திரம் வரை எண்ணி ஒன்பது தாரைகளில் ஒன்று.",
   "உங்கள் ஜன்ம நட்சத்திரத்துடன் இன்றைய நட்சத்திரத்தின் பொருத்தம். விபத்/பிரத்யக்/நைதனம் தவிர்க்கப்படுபவை.")
_t("CHANDRABALAM", "muhurtham", "Chandrabalam", "சந்திரபலம்",
   "Today’s Moon sign counted as a house from the natal Moon. Houses 1, 3, 6, 7, 10, 11 are treated as strong in this table.",
   "A second daily filter beside Tarabalam. Weak Chandrabalam means the Moon is in a traditionally awkward place from your birth Moon.",
   "ஜன்ம சந்திர ராசியிலிருந்து இன்றைய சந்திர ராசி எந்த பாவம். 1,3,6,7,10,11 இங்கே வலிவு.",
   "தாரபலத்துடன் இரண்டாம் வடிகட்டி. பலம் குறைவு என்றால் இன்றைய சந்திரன் ஜன்ம சந்திரனுக்கு பாரம்பரியமாகக் கடினமான இடம்.")
_t("AMRITA_SIDDHI", "muhurtham", "Amrita Siddhi yoga", "அமிர்த சித்தி யோகம்",
   "A weekday + nakshatra pair listed as highly supportive (this engine: Monday + Mrigashira, among the adopted table).",
   "A plus on the muhurtham score when the pair matches. It is a named panchanga yoga, not a natal raja yoga.",
   "கிழமை+நட்சத்திர இணை (இங்கே: திங்கள் + மிருகசீரிடம் உட்பட அட்டவணை).",
   "பொருந்தினால் முகூர்த்த மதிப்பில் கூட்டல். பஞ்சாங்க யோகம்; ஜாதக ராஜயோகம் அல்ல.")
_t("SARVARTHA_SIDDHI", "muhurtham", "Sarvartha Siddhi yoga", "சர்வார்த்த சித்தி யோகம்",
   "Another weekday + nakshatra auspicious pairing from the muhurtham table.",
   "A scoring bonus for general beginnings when the pair is present.",
   "முகூர்த்த அட்டவணையின் மற்றொரு கிழமை+நட்சத்திர இணை.",
   "பொதுத் தொடக்கங்களுக்கு மதிப்பூட்டம்.")

# --- Transits ---
_t("GOCHARA", "gochara", "Gochara / Peyarchi", "கோசாரம் / பெயர்ச்சி",
   "Where the planets are now, counted as whole-sign houses from the natal Moon (and shown in signs).",
   "It layers ‘this year/month’ weather on the natal map. It does not rewrite Lagna. Saturn’s famous chapters (Sade Sati, Ashtama) live here.",
   "இப்போதைய கிரகங்கள்; ஜன்ம சந்திரனிலிருந்து முழு-ராசி பாவம்.",
   "ஜாதகத்தின்மேல் ‘இந்த ஆண்டு/மாதம்’ வானிலை. லக்னத்தை மாற்றாது. ஏழரை/அஷ்டம சனி இங்கே.")
_t("SADE_SATI", "gochara", "Sade Sati (Ezharai Sani)", "ஏழரை சனி",
   "Saturn transiting the 12th, 1st, and 2nd whole-sign houses from natal Moon — about 7½ years. Phases: rising, peak, setting.",
   "Tamil talk treats it as a long pressure chapter on mind, duty, and family load. It is a transit geometry, not a moral verdict. Many people live ordinary lives through it.",
   "ஜன்ம சந்திரனுக்கு 12, 1, 2 பாவங்களில் சனி — சுமார் 7½ ஆண்டு. ஏறு/உச்சி/இறங்கு.",
   "மனம், கடமை, குடும்ப சுமை பற்றிய நீண்ட அழுத்த அத்தியாயம் எனப் பேசப்படும். வடிவியல்; ஒழுக்கத் தீர்ப்பு அல்ல.")
_t("ASHTAMA_SANI", "gochara", "Ashtama Sani", "அஷ்டம சனி",
   "Saturn transiting the 8th house from natal Moon.",
   "Traditionally a heavier, more inward Saturn chapter (longevity, hidden strain). Again: geometry plus custom, not a diagnosis.",
   "ஜன்ம சந்திரனுக்கு 8ஆம் பாவத்தில் சனி.",
   "உள்முக, கனமான சனி அத்தியாயம் என வழக்கு. வடிவியல்; நோய் கணிப்பு அல்ல.")
_t("ARDHA_ASHTAMA_SANI", "gochara", "Ardha Ashtama Sani", "அர்த்த அஷ்டம சனி",
   "Saturn transiting the 4th from natal Moon (some Tamil lists).",
   "A named Saturn chapter around home/mother/foundations. Lower classical weight than Sade Sati; labelled so the UI does not hide it.",
   "ஜன்ம சந்திரனுக்கு 4ஆம் பாவச் சனி (சில தமிழ் பட்டியல்கள்).",
   "வீடு/தாய்/அடித்தளம் பற்றிய சனி அத்தியாயம். ஏழரையைவிடக் குறைந்த செவ்வியல் எடை.")

# --- Yogas / doshas ---
_t("CHEVVAI_DOSHA", "dosha", "Chevvai / Kuja / Mangal dosha", "செவ்வாய் தோஷம்",
   "Mars in whole-sign houses 1, 2, 4, 7, 8 or 12 from Lagna (variant tables exist). This engine also stores Moon-counted Chevvai and several bhanga (cancellation) clauses.",
   "Used in Tamil marriage screening. Schools disagree; cancellation must be checked. It is not a character stain and not a medical fact.",
   "லக்னத்திலிருந்து 1,2,4,7,8,12-இல் செவ்வாய் (மாற்று அட்டவணைகள் உண்டு). சந்திர எண்ணும் பங்கங்களும் இங்கே.",
   "திருமணச் சரிபார்ப்பில். மரபுகள் மாறுபடும்; பங்கம் பார்க்க வேண்டும். குணக்கறை அல்ல; மருத்துவ உண்மை அல்ல.")
_t("KALASARPA", "dosha", "Kaal Sarpa", "காலசர்ப்பம்",
   "All seven true planets on one side of the Rahu–Ketu axis. Typed by Rahu’s house (12 naga names). Not found as a named dosha in BPHS — labelled post-classical, confidence low.",
   "Modern request, so it is detected and clearly caveated. Incomplete axis (a planet on the other side) is not named as a type.",
   "ராகு-கேது அச்சுக்கு ஒரு பக்கத்தில் ஏழு கிரகங்கள். ராகு பாவத்தால் 12 நாகப் பெயர். BPHS-இல் பெயரிட்ட தோஷம் அல்ல — பின்செவ்வியல், தன்னம்பிக்கை குறைவு.",
   "நவீன கேள்வி என்பதால் கண்டுபிடித்து அடைவு காட்டப்படும். அச்சு முழுமை இல்லை என்றால் வகை பெயரிடப்படாது.")
_t("PITRU_DOSHA", "dosha", "Pitru flags", "பித்ரு கொடிகள்",
   "Conservative flags only: node in the 9th, or Sun conjunct a node. Not a BPHS named dosha.",
   "A caution to look at father/guru/dharma houses — not a diagnosis of ancestors, and not a reason to skip medical or family care.",
   "குறைந்த அளவு கொடிகள் மட்டும்: 9-இல் கிரகணம், அல்லது சூரியன் கிரகணத்துடன். BPHS பெயரிட்ட தோஷம் அல்ல.",
   "தந்தை/குரு/தர்மப் பாவத்தைப் பார்க்கச் சொல்லும் எச்சரிக்கை — முன்னோர் நோய் கணிப்பு அல்ல.")

# --- Other systems ---
_t("PANCHAPAKSHI", "panchapakshi", "Panchapakshi", "பஞ்சபட்சி",
   "A Tamil timing system assigning one of five birds from birth nakshatra + paksha, then scoring the day’s yamas. Separate from Parashara.",
   "It is a day’s activity clock (eat / walk / rule / sleep / die as bird states), not a natal personality. Do not blend into dasa/yoga results.",
   "ஜன்ம நட்சத்திரம்+பக்ஷத்திலிருந்து ஐந்து பறவைகளில் ஒன்று; நாள் யாமங்கள். பராசரி அல்ல.",
   "நாளைய செயல் கடிகாரம்; ஜாதகக் குணம் அல்ல. திசை/யோகத்துடன் கலக்க வேண்டாம்.")
_t("KP", "kp", "Krishnamurti Paddhati", "KP",
   "A 20th-century system: Placidus cusps, nakshatra lord, sub-lord, ruling planets, KP ayanamsa. Kept in its own tab.",
   "It answers horary-style ‘will this happen’ with RP and sub-lords. It is not merged into Parashari yogas in this app.",
   "20ஆம் நூற்றாண்டு: பிளசிடஸ், நட்சத்திர அதிபதி, சப் லார்ட், ரூலிங் ப்ளானெட்ஸ், KP அயனாம்சம்.",
   "‘இது நடக்குமா’ என்ற கேள்வி ஜோதிடம். பராசரி யோகங்களில் இங்கே கலக்கப்படாது.")
_t("PRASHNA", "kp", "Prashna (horary)", "பிரச்னம்",
   "A chart cast for the moment a question is judged, not for birth.",
   "Use it for a timed question. It does not replace the natal jathagam and must not be sold as a Nadi leaf.",
   "கேள்வி தீர்க்கப்படும் நேரத்துக்கான ஜாதகம்; பிறப்பு அல்ல.",
   "நேரமிட்ட கேள்விக்கு. ஜன்ம ஜாதகத்துக்குப் பதிதியல்ல; நாடி ஓலையாக விற்கக்கூடாது.")
_t("PARIHARAM", "related", "Pariharam", "பரிகாரம்",
   "Traditional remedies: Navagraha temples, optional gemstones only if the planet is a functional benefic and weak. Never medical advice.",
   "A cultural map of temples and a cautious gem rule. Buying a stone is a personal choice; this engine will not push gems for functional malefics.",
   "நவகிரகக் கோயில்கள்; செயல்படும் சுப கிரகம் பலவீனமாக இருந்தால் மட்டும் ரத்னம். மருத்துவ ஆலோசனை அல்ல.",
   "கோயில் வரைபடம் மற்றும் எச்சரிக்கையான ரத்ன விதி. வாங்குவது தனிப்பட்ட தேர்வு.")
_t("NAMAKARANAM", "related", "Namakaranam", "நாமகரணம்",
   "The naming syllable from nakshatra × pada tables (Swar Siddhanta style). Deterministic letters, not a generated ‘Nadi name’.",
   "It suggests starting sounds. It does not invent a biography or a secret name from a leaf.",
   "நட்சத்திரம் × பாத அட்டவணையின் அக்ஷரம். நாடிப் பெயர் உருவாக்கம் அல்ல.",
   "தொடக்க ஒலிகள். வாழ்க்கைக் கதை அல்ல; ஓலை இரகசியப் பெயர் அல்ல.")
_t("NADI_JOTHIDAM", "nadi", "Nadi Jothidam / Olai Chuvadi", "நாடி ஜோதிடம் / ஓலைச்சுவடி",
   "A manuscript tradition: a bundle is physically matched (often via thumb impression) at a Nadi centre. Agastya, Siva, Bhrigu and other named nadis.",
   "This software will never generate or fabricate a leaf reading. Education only: how it differs from computed jathagam.",
   "ஓலைக் கட்டுகளை நேரில் பொருத்தும் மரபு (பெரும்பாலும் கைரேகை). அகத்தியர், சிவ, பிருகு முதலிய நாடிகள்.",
   "இந்த மென்பொருள் ஓலை வாசிப்பை ஒருபோதும் உருவாக்காது. கல்வி மட்டும்: கணிக்கப்பட்ட ஜாதகத்திலிருந்து எப்படி வேறு.")
_t("NUMEROLOGY", "related", "Numerology", "எண்ணியல்",
   "A separate number tradition (Chaldean Latin root, Tamil uyir sums, calendar birth day). Not Jyotisha.",
   "Do not blend into dasa or yoga. It is shown in its own namespace so a vastu/numerology answer never steals a jathagam rule.",
   "தனி எண் மரபு (லத்தீன், தமிழ் உயிர், பிறந்த நாள்). ஜோதிடம் அல்ல.",
   "திசை/யோகத்துடன் கலக்க வேண்டாம். தனி பெயர்வெளி.")
_t("VASTU", "related", "Vastu", "வாஸ்து",
   "A separate spatial tradition about rooms and directions. Not a birth-chart yoga.",
   "Use it for house layout talk only. Never retrieve these rows to answer a dasa question.",
   "அறைகள்/திசைகள் பற்றிய தனி வெளி மரபு. ஜாதக யோகம் அல்ல.",
   "வீட்டு அமைப்புக்கு மட்டும். திசைக் கேள்விக்கு இந்த வரிகளை எடுக்க வேண்டாம்.")
_t("ASHTAKAVARGA", "strength", "Ashtakavarga / SAV", "அஷ்டகவர்க்கம்",
   "Bindu (point) tables: each planet contributes 0/1 in each sign; Sarvashtakavarga sums them (classical total 337).",
   "Signs with more bindus are treated as more supportive when a planet transits or dasa runs. It is a scoring grid, not a story.",
   "ஒவ்வொரு கிரகமும் ஒவ்வொரு ராசியில் 0/1 புள்ளி; சர்வாஷ்டகவர்க்கம் கூட்டு (செவ்வியல் 337).",
   "அதிக புள்ளி ராசிகள் பெயர்ச்சி/திசையில் ஆதரவாகக் கருதப்படும். கட்டம்; கதை அல்ல.")
_t("SHADBALA", "strength", "Shadbala", "ஷட்பலம்",
   "Six-fold planetary strength (sthana, dig, kala, cheshta, naisargika, drik) in virupas. V1 here is a documented approximation, not a full JHora clone.",
   "Higher total → the planet has more ‘voice’ when its dasa runs. Compare planets against each other in the same chart, not against a magazine cutoff.",
   "ஆறு வகைப் பலம் (விருபா). V1 தோராயம்; முழு JHora நகல் அல்ல.",
   "கூட்டு அதிகம் → அந்தக் கிரகத் திசையில் குரல் அதிகம். அதே ஜாதகத்துக்குள் ஒப்பிடுக; இதழ் வெட்டுப்புள்ளியுடன் அல்ல.")
_t("JAIMINI", "jaimini", "Jaimini karakas / Arudha", "ஜைமினி",
   "A parallel school: chara karakas from degree ranks (Atmakaraka = highest degree), Arudha pada of houses. Labelled separately.",
   "AK is the ‘soul planet’ of this school; Upapada (A12) is used for marriage topics in Jaimini — not mixed into Parashari Chevvai rules here.",
   "வேறு பள்ளி: பாகை அணிவரிசைக் காரகர்கள் (ஆத்மகாரகன் உயர் பாகை), ஆரூடம். தனியாகப் பெயரிடப்படும்.",
   "AK இந்தப் பள்ளியின் ‘ஆன்மக் கிரகம்’; உபபதம் திருமணத்துக்கு. பராசரி செவ்வாய் விதிகளில் கலக்கப்படாது.")
_t("NAVAGRAHA", "related", "Navagraha", "நவகிரகம்",
   "The nine grahas of this system: Sun, Moon, Mars, Mercury, Jupiter, Venus, Saturn, Rahu, Ketu. Rahu/Ketu are the lunar nodes, not physical planets.",
   "Each has a weekday, a temple in the Tamil Navagraha circuit, and karaka topics (Sun–father, Venus–marriage, …).",
   "ஒன்பது கிரகங்கள். ராகு/கேது நிலா முடிச்சுகள்; பொதிகக் கோள்கள் அல்ல.",
   "கிழமை, நவகிரகத் தலங்கள், காரக விஷயங்கள்.")

# Event names
_t("GRIHA_PRAVESAM", "event", "Griha pravesam", "வீட்டுப் புகுவிழா", "House-warming muhurtham event type.", "Uses the griha-pravesam filter table (avoid certain tithis/stars).", "வீடு புகும் முகூர்த்த வகை.", "அந்த நிகழ்வு அட்டவணையின் வடிகட்டி.")
_t("UPANAYANAM", "event", "Upanayanam", "உபநயனம் / பூணூல்", "Sacred-thread ceremony as a muhurtham event type.", "Uses the upanayana filter table.", "பூணூல் முகூர்த்த வகை.", "உபநயன அட்டவணை.")
_t("SEEMANTHAM", "event", "Seemantham", "சீமந்தம்", "Prenatal rite as a muhurtham event type.", "Uses the seemantham filter table.", "கர்ப்ப சடங்கு முகூர்த்த வகை.", "சீமந்த அட்டவணை.")

# Strength / dignity words
_t("DIGNITY_EXALTED", "dignity", "Exaltation (uchcha)", "உச்சம்",
   "The sign where a planet is classically at peak dignity (Sun in Aries, Moon in Taurus, …).",
   "The planet’s topics are traditionally easier to express. It is a dignity label, not a guarantee of fame.",
   "கிரகம் உச்ச உரிமை பெறும் ராசி.",
   "அந்தக் கிரக விஷயங்கள் வெளிப்பட எளிது என வழக்கு. புகழ் உத்தரவாதம் அல்ல.")
_t("DIGNITY_DEBILITATED", "dignity", "Debilitation (neecha)", "நீசம்",
   "The sign opposite exaltation, classically weakest (Sun in Libra, …). May be cancelled by Neecha Bhanga rules.",
   "The planet’s topics may need more effort. Cancellation (Neecha Bhanga) must be checked before calling it a fall.",
   "உச்சத்துக்கு எதிர் ராசி. நீசபங்க விதிகளால் ரத்து ஆகலாம்.",
   "அதிக முயற்சி தேவைப்படலாம். பங்கம் பார்க்காமல் ‘வீழ்ச்சி’ என்று சொல்ல வேண்டாம்.")
_t("DIGNITY_OWN", "dignity", "Own sign (swakshetra)", "ஸ்வக்ஷேத்திரம்",
   "A planet in a sign it rules (Mars in Aries or Scorpio, …).",
   "Comfortable dignity — the planet is ‘at home’.",
   "தான் ஆளும் ராசியில் கிரகம்.",
   "வீட்டில் இருப்பது போல வசதியான உரிமை.")
_t("DIGNITY_MOOLATRIKONA", "dignity", "Moolatrikona", "மூலத்திரிகோணம்",
   "A specified degree-span in one of the planet’s signs, ranked between own sign and exaltation in many texts.",
   "A strong dignity band. Example: Sun moolatrikona is 0–20° Leo.",
   "கிரகத்தின் ஒரு ராசியில் குறிப்பிட்ட பாகை வரம்பு.",
   "வலிமையான உரிமைப் பட்டை. எ.கா. சூரியன் சிம்மம் 0–20°.")
_t("COMBUST", "dignity", "Combustion", "அஸ்தம் / சூரிய அருகில்",
   "A planet too close to the Sun, using classical orbs (Mercury and Venus have retro-specific orbs). Nodes and the Sun itself are not combust.",
   "The planet’s independent ‘voice’ is traditionally muffled. Mercury can still form Budha-Aditya yoga while combust — the yoga is present, the intellect may be strained.",
   "சூரியனுக்கு மிக அருகில் (செவ்வியல் ஆரங்கள்). ராகு/கேது/சூரியன் அஸ்தம் ஆகாது.",
   "தனிக் குரல் மங்கும் என வழக்கு. புதன் அஸ்தத்திலும் புதாதித்ய யோகம் உருவாகலாம் — யோகம் உண்டு; புத்தி சிரமப்படலாம்.")
_t("RETROGRADE", "dignity", "Retrograde", "வக்ரம்",
   "Apparent backward motion in geocentric longitude. Rahu/Ketu are always retrograde in mean-node convention; this engine still flags true-node speed.",
   "Classically mixed: some authors give extra cheshta bala; others treat it as inward or review-themed. It is an astronomy flag first.",
   "புவி மையத் தீர்க்கத்தில் பின்னோக்கு. சராசரி ராகு/கேது எப்போதும் வக்ரம்.",
   "சிலர் கூடுதல் சேஷ்ட பலம்; சிலர் உள்முகம். முதலில் வானியல் கொடி.")
_t("GRAH_MAITRI", "dignity", "Grah maitri (friendship)", "கிரக நட்பு",
   "Natural friendship (BPHS table) plus temporary friendship (from house positions) combined into compound friendship.",
   "Used in matching (rasi adhipathi) and in judging whether two yoga-forming planets cooperate.",
   "இயற்கை நட்பு + தற்காலிக நட்பு = கூட்டு நட்பு.",
   "ராசி அதிபதி பொருத்தம் மற்றும் யோகக் கிரகங்கள் ஒத்துழைக்குமா என்பதில்.")

# Houses 1-12
_HOUSE_TELL = {
    1: ("This is the native as a whole — body, vitality, how life ‘starts’.", "இதுவே ஜாதகன் — உடல், உயிர்ப்பு, வாழ்க்கைத் தொடக்கம்."),
    2: ("Money in the bank, speech, food, and the immediate family voice.", "சேமிப்பு, பேச்சு, உணவு, அருகு குடும்பக் குரல்."),
    3: ("Effort, younger siblings, short skills, courage to try.", "முயற்சி, இளைய உடன்பிறப்பு, சிறு திறன், முயற்சித் துணிவு."),
    4: ("Home ground: mother, property, inner peace, schooling roots.", "வீட்டு நிலம்: தாய், சொத்து, உள்ளமைதி, கல்வி வேர்."),
    5: ("Intelligence on display, children, romance, creative merit.", "தெரியும் புத்தி, பிள்ளைகள், காதல், படைப்புப் புண்ணியம்."),
    6: ("The grind: illness, debts, enemies, service, daily fights you can win.", "உழைப்பு: நோய், கடன், எதிரி, சேவை, வெல்லக்கூடிய அன்றாடப் போர்."),
    7: ("The other: spouse, business partner, open contracts.", "மறுவர்: துணை, வணிகக் கூட்டாளி, திறந்த ஒப்பந்தம்."),
    8: ("What is hidden: longevity, joint money, shocks, research, endings.", "மறைவு: ஆயுள், கூட்டுப் பணம், அதிர்ச்சி, ஆய்வு, முடிவுகள்."),
    9: ("Dharma and luck: father/guru, higher study, long travel, grace.", "தர்மம் மற்றும் அதிர்ஷ்டம்: தந்தை/குரு, உயர் கல்வி, நீண்ட பயணம்."),
    10: ("What you do in public: career, status, the work of your hands.", "பொதுவெளிச் செயல்: தொழில், பதவி, கைகளின் வேலை."),
    11: ("What comes in: income, friends, fulfilment of aims.", "வருவது: வருமானம், நண்பர், இலக்கு நிறைவு."),
    12: ("What goes out: sleep, foreign land, loss, retreat, moksha.", "போவது: உறக்கம், வெளிநாடு, இழப்பு, பின்வாங்கல், மோட்சம்."),
}
for n, sig in HOUSE_SIGNIFICATIONS.items():
    we, wt = _HOUSE_TELL[n]
    _t(f"HOUSE_{n}", "house", f"House {n}", f"{n}ஆம் பாவம்",
       f"The {n}th whole-sign house from Lagna. Classical topics: {sig['en']}.",
       we,
       f"லக்னத்திலிருந்து {n}ஆம் முழு-ராசிப் பாவம். செவ்வியல்: {sig['ta']}.",
       wt)

# Planets
_PLANET_WHAT = {
    "Sun": ("The graha of the solar fire — soul, father, government, bones, authority.",
            "சூரிய நெருப்பு — ஆன்மா, தந்தை, அரசு, எலும்பு, அதிகாரம்."),
    "Moon": ("The graha of mind and mother — fluids, public mood, night, nourishment.",
             "மனமும் தாயும் — நீர், பொது மனநிலை, இரவு, போஷணை."),
    "Mars": ("The graha of heat and initiative — siblings, land, surgery, conflict, drive.",
             "வெப்பமும் முயற்சியும் — உடன்பிறப்பு, நிலம், அறுவை, மோதல்."),
    "Mercury": ("The graha of link and language — trade, wit, writing, youth, calculation.",
                "தொடர்பும் மொழியும் — வணிகம், நுண்ணறிவு, எழுத்து, இளமை, கணக்கு."),
    "Jupiter": ("The graha of expansion and dharma — wisdom, children, teachers, wealth-with-ethics.",
                "விரிவும் தர்மமும் — ஞானம், பிள்ளைகள், ஆசிரியர், நெறிச் செல்வம்."),
    "Venus": ("The graha of bond and beauty — marriage, arts, vehicles, comforts, rasa.",
              "பிணைப்பும் அழகும் — திருமணம், கலை, வாகனம், சுகம்."),
    "Saturn": ("The graha of time and weight — work, delay, old age, service, structure.",
               "காலமும் பாரமும் — உழைப்பு, தாமதம், முதுமை, சேவை, அமைப்பு."),
    "Rahu": ("The north lunar node — hunger for the unusual, foreign, smoke, obsession. Not a physical planet.",
             "வட நிலா முடிச்சு — அசாதாரணம், வெளிநாடு, புகை, பற்று. பொதிகக் கோள் அல்ல."),
    "Ketu": ("The south lunar node — release, occult, cuts, moksha, past-skill. Not a physical planet.",
             "தென் நிலா முடிச்சு — விடுதலை, மறை, வெட்டு, மோட்சம். பொதிகக் கோள் அல்ல."),
}
_PLANET_TELL = {
    "Sun": ("Where the Sun sits shows where you are asked to stand in the light — pride, duty, and the father-principle of that house.",
            "சூரியன் இருக்கும் பாவம் வெளிச்சத்தில் நிற்கச் சொல்லும் இடம் — பெருமை, கடமை, அந்தப் பாவத்தின் தந்தைத் தத்துவம்."),
    "Moon": ("Where the Moon sits is the mind’s home and the mother’s weather in that life-area.",
             "சந்திரன் இருக்கும் இடம் மனத்தின் வீடு; அந்தப் பாவத்தில் தாயின் வானிலை."),
    "Mars": ("Mars in a house heats that topic: courage if well placed, quarrel or surgery if afflicted — always check Chevvai houses separately for matching.",
             "செவ்வாய் அந்த விஷயத்தைச் சூடாக்கும்: நன்றாக இருந்தால் துணிவு; பீடித்தால் சண்டை/அறுவை. பொருத்தத்துக்கு செவ்வாய் பாவங்களைத் தனியே பார்."),
    "Mercury": ("Mercury colours speech, study, and commerce of that house; combust Mercury still counts as Budha-Aditya if conjunct Sun.",
                "புதன் அந்தப் பாவத்தின் பேச்சு, படிப்பு, வணிகத்தை நிறமடிக்கும்; அஸ்தத்திலும் சூரியனுடன் சேர்ந்தால் புதாதித்யம்."),
    "Jupiter": ("Jupiter blesses the house with room to grow — children, ethics, teaching, or money with meaning, depending on the bhava.",
                "குரு அந்தப் பாவத்துக்கு வளர்ச்சி இடம் தரும் — பிள்ளை, நெறி, போதனை, அல்லது பொருளுள்ள பணம்."),
    "Venus": ("Venus asks whether that house can be enjoyed and shared — marriage if 7th, art if 5th, vehicle/comfort if 4th, and so on.",
              "சுக்கிரன் அந்தப் பாவத்தை அனுபவிக்க/பகிர முடியுமா என்று கேட்கும் — 7 திருமணம், 5 கலை, 4 வாகனம்/சுகம்."),
    "Saturn": ("Saturn slows and structures that house. In dasa it often feels like extra duty; in gochara (Sade Sati etc.) it is a weather system, not a verdict.",
               "சனி அந்தப் பாவத்தை மெதுவாக்கி அமைக்கும். திசையில் கூடுதல் கடமை; பெயர்ச்சியில் (ஏழரை) வானிலை, தீர்ப்பு அல்ல."),
    "Rahu": ("Rahu amplifies and foreignises that house — desire, smoke, and unconventional paths. Read with Ketu always as an axis.",
             "ராகு அந்தப் பாவத்தைப் பெருக்கி அந்நியப்படுத்தும். கேதுவுடன் அச்சாகவே படிக்கவும்."),
    "Ketu": ("Ketu detaches or spiritualises that house — cuts, expertise from ‘before’, less worldly hunger. Always the other end of Rahu.",
             "கேது அந்தப் பாவத்தை விடுவிக்கும்/ஆன்மீகப்படுத்தும். ராகுவின் மறுமுனை."),
}
_PLANET_ID = {
    "Sun": "PLANET_SUN", "Moon": "PLANET_MOON", "Mars": "PLANET_MARS",
    "Mercury": "PLANET_MERCURY", "Jupiter": "PLANET_JUPITER", "Venus": "PLANET_VENUS",
    "Saturn": "PLANET_SATURN", "Rahu": "PLANET_RAHU", "Ketu": "PLANET_KETU",
}
for pname, rec in PLANETS.items():
    we, wt = _PLANET_WHAT[pname]
    te, tt = _PLANET_TELL[pname]
    kar = ", ".join(KARAKAS.get(pname, []))
    _t(_PLANET_ID[pname], "planet", f"{pname} ({rec['sanskrit']} / {rec['tamil']})", rec["tamil"],
       we + f" Karaka topics stored here: {kar}.",
       te,
       wt + f" இங்கே காரக விஷயங்கள்: {kar}.",
       tt)

# Rasis
_RASI_TELL = {
    "Aries": ("Cardinal fire ruled by Mars — starting, heat, head.", "செவ்வாய் ஆளும் சர நெருப்பு — தொடக்கம், வெப்பம், தலை."),
    "Taurus": ("Fixed earth ruled by Venus — holding, food, throat, values.", "சுக்கிரன் ஆளும் நிலையான நிலம் — பிடிப்பு, உணவு, தொண்டை, மதிப்பு."),
    "Gemini": ("Dual air ruled by Mercury — linking, hands, siblings of the mind.", "புதன் ஆளும் இரும காற்று — இணைப்பு, கைகள், மனத்து உடன்பிறப்பு."),
    "Cancer": ("Cardinal water ruled by Moon — home, chest, mothering.", "சந்திரன் ஆளும் சர நீர் — வீடு, மார்பு, தாய்மை."),
    "Leo": ("Fixed fire ruled by Sun — display, heart, authority.", "சூரியன் ஆளும் நிலையான நெருப்பு — காட்சி, இதயம், அதிகாரம்."),
    "Virgo": ("Dual earth ruled by Mercury — sorting, gut, service to detail.", "புதன் ஆளும் இரும நிலம் — வகைப்படுத்துதல், வயிறு, நுண் சேவை."),
    "Libra": ("Cardinal air ruled by Venus — balancing, other people, the open market.", "சுக்கிரன் ஆளும் சர காற்று — சமன், பிறர், திறந்த சந்தை."),
    "Scorpio": ("Fixed water ruled by Mars — intensity, hidden stores, the reproductive/occult house of water.", "செவ்வாய் ஆளும் நிலையான நீர் — தீவிரம், மறைந்த சேமிப்பு."),
    "Sagittarius": ("Dual fire ruled by Jupiter — aiming, thighs, teaching, far roads.", "குரு ஆளும் இரும நெருப்பு — குறி பார்த்தல், தொடை, போதனை, தூரப் பாதை."),
    "Capricorn": ("Cardinal earth ruled by Saturn — climbing, knees, institution, time.", "சனி ஆளும் சர நிலம் — ஏற்றம், முட்டி, நிறுவனம், நேரம்."),
    "Aquarius": ("Fixed air ruled by Saturn — networks, ankles, the uncommon crowd.", "சனி ஆளும் நிலையான காற்று — வலைப்பின்னல், கணுக்கால், அசாதாரணக் கூட்டம்."),
    "Pisces": ("Dual water ruled by Jupiter — dissolving, feet, rest, the sea of meaning.", "குரு ஆளும் இரும நீர் — கரைதல், பாதங்கள், ஓய்வு, பொருளின் கடல்."),
}
for r in RASIS:
    te, tt = _RASI_TELL[r["en"]]
    _t(f"RASI_{r['en'].upper()}", "rasi", f"{r['en']} ({r['sanskrit']} / {r['tamil']})", r["tamil"],
       f"The {r['index']+1}th sign. Lord {r['lord']}; {r['element']} / {r['modality']} / {r['gender']}.",
       te,
       f"{r['index']+1}ஆம் ராசி. அதிபதி {r['lord']}; {r['element']} / {r['modality']}.",
       tt)

# Nakshatras — short humanized lines
_NAK_TELL = {
    "Ashwini": ("Healers’ horses — quick start, medicine, the twins who mend.", "அசுவினி குமாரர் — விரைவுத் தொடக்கம், மருந்து."),
    "Bharani": ("Yama’s womb-star — carrying, limits, the labour of bringing through.", "யமனின் கரு நட்சத்திரம் — சுமத்தல், எல்லை."),
    "Krittika": ("Agni’s razor — cutting away, cooking, sharp clarity.", "அக்னியின் கத்தி — வெட்டி எடுத்தல், சமைத்தல்."),
    "Rohini": ("Brahma’s growth-star — fertility, beauty, stubborn bloom.", "பிரம்மனின் வளர்ச்சி — கருக்கொள்ளல், அழகு."),
    "Mrigashira": ("Soma’s deer — searching, wandering curiosity.", "சோமனின் மான் — தேடல், அலைந்து திரியும் ஆர்வம்."),
    "Ardra": ("Rudra’s tear — storm, grief that clears, fierce learning.", "ருத்திரனின் கண்ணீர் — புயல், தெளியும் துயர்."),
    "Punarvasu": ("Aditi’s return — second chances, the quiver refilled.", "அதிதியின் திரும்புதல் — இரண்டாம் வாய்ப்பு."),
    "Pushya": ("Brihaspati’s milk-star — nourishing, the best muhurtham star in many lists.", "குருவின் பால் நட்சத்திரம் — போஷணை; பல அட்டவணையில் சிறந்த முகூர்த்த நட்சத்திரம்."),
    "Ashlesha": ("Naga coils — insight with a bite, hypnotic intelligence.", "நாகச் சுருள் — கடியுடன் கூடிய நுண்ணறிவு."),
    "Magha": ("Pitris’ throne — ancestors, pomp, the palanquin of lineage.", "பித்ருக்களின் சிங்காசனம் — முன்னோர், அமர்வு."),
    "Purva Phalguni": ("Bhaga’s cot — pleasure, party, the front of rest.", "பகனின் கட்டில் — இன்பம், விருந்து."),
    "Uttara Phalguni": ("Aryaman’s patronage — contracts, patronage, the back of the cot (stability).", "அர்யமனின் ஆதரவு — ஒப்பந்தம், நிலை."),
    "Hasta": ("Savitar’s hand — craft, gripping skill, the fist that makes.", "சவிதாவின் கை — கைவினை, பிடிப்பு."),
    "Chitra": ("Tvashtar’s jewel — design, glitter, the engineer-artist.", "த்வஷ்டாவின் ரத்னம் — வடிவமைப்பு, மின்னல்."),
    "Swati": ("Vayu’s young plant — independence, sway, moving air.", "வாயுவின் இளம் செடி — சுதந்திரம், அசைவு."),
    "Vishakha": ("Indra-Agni’s arch — ambition forked, triumph after split effort.", "இந்திர-அக்னி வளைவு — பிரிந்த முயற்சிக்குப் பின் வெற்றி."),
    "Anuradha": ("Mitra’s lotus — friendship, devotion, showing up with others.", "மித்திரனின் தாமரை — நட்பு, பக்தி."),
    "Jyeshtha": ("Indra’s senior-star — elder authority, protection with a sharp edge.", "இந்திரனின் மூத்த நட்சத்திரம் — பாதுகாப்புடன் கூர்மை."),
    "Mula": ("Nirriti’s roots — uprooting, research to the bottom.", "நிர்ருதியின் வேர் — பிடுங்குதல், அடி ஆய்வு."),
    "Purva Ashadha": ("Waters’ fan — invincible opinion, the winnowing basket.", "அப்பசின் விசிறி — தோற்காத கருத்து."),
    "Uttara Ashadha": ("Vishvedevas’ tusk — lasting victory, the second half of the fight.", "விசுவேதவரின் தந்தம் — நீடிக்கும் வெற்றி."),
    "Shravana": ("Vishnu’s ear — listening, learning paths, fame by being heard.", "விஷ்ணுவின் செவி — கேட்டல், பாதை கற்றல்."),
    "Dhanishta": ("Vasus’ drum — rhythm, wealth-in-motion, ensemble.", "வசுக்களின் மேளம் — தாளம், இயங்கும் செல்வம்."),
    "Shatabhisha": ("Varuna’s empty circle — healing at a distance, a hundred veils.", "வருணனின் வெற்று வட்டம் — தூர சிகிச்சை, நூறு திரைகள்."),
    "Purva Bhadrapada": ("Aja Ekapada’s sword — two faces, heat before the leap.", "அஜ ஏகபாதனின் வாள் — இரு முகம்."),
    "Uttara Bhadrapada": ("Ahirbudhnya’s deep — the serpent of the deep, last stability.", "அஹிர்புத்னியின் ஆழம் — கடைசி நிலை."),
    "Revati": ("Pushan’s fish — shepherding the last stretch, safe crossing.", "பூஷனின் மீன் — கடைசித் தூரம், பாதுகாப்பான கடத்தல்."),
}
for n in NAKSHATRAS:
    te, tt = _NAK_TELL[n["en"]]
    _t(f"NAK_{n['en'].upper().replace(' ', '_')}", "nakshatra",
       f"{n['en']} ({n['tamil']})", n["tamil"],
       f"Nakshatra {n['index']+1}/27. Lord {n['lord']}; deity {n['deity']}; gana {n['gana']}; nadi {n['nadi']}; "
       f"rajju {n['rajju']}; yoni {n['yoni']} ({n['yoni_gender']}); nature {n['nature']}; symbol {n['symbol']}.",
       te,
       f"நட்சத்திரம் {n['index']+1}/27. அதிபதி {n['lord']}; தெய்வம் {n['deity']}; கணம் {n['gana']}; நாடி {n['nadi']}; "
       f"ரஜ்ஜு {n['rajju']}; யோனி {n['yoni']}; இயல்பு {n['nature']}.",
       tt)

# Porutham factors
_t("PORUTHAM_DINA", "porutham", "Dina / Tara porutham", "தினப் பொருத்தம்",
   "Count from bride star to groom; remainder classed as helpful or not (Raman 2,4,6,8,0 plus Tamil extras).",
   "About daily wellbeing of the pair — health-of-the-match, not a hospital test.",
   "மணமகள் நட்சத்திரத்திலிருந்து மணமகன் வரை எண்ணல்.",
   "இணையின் அன்றாட நலம் — மருத்துவப் பரிசோதனை அல்ல.")
_t("PORUTHAM_GANA", "porutham", "Gana porutham", "கணப் பொருத்தம்",
   "Deva / Manushya / Rakshasa temperament groups of the two stars.",
   "Temperament mix. Same gana is easy; Deva–Rakshasa is the usual fail in the Tamil table used here.",
   "தேவ / மனுஷ்ய / ராக்ஷசக் குழுக்கள்.",
   "குணக் கலவை. ஒரே கணம் எளிது; தேவ–ராக்ஷசம் இங்கு தோல்வி.")
_t("PORUTHAM_MAHENDRA", "porutham", "Mahendra porutham", "மகேந்திரப் பொருத்தம்",
   "Groom star is the 4th, 7th, 10th, 13th, 16th, 19th, 22nd or 25th from bride.",
   "Talked about as progeny and long-run welfare of the match.",
   "மணமகன் நட்சத்திரம் மணமகளுக்கு 4,7,10,13,16,19,22,25.",
   "சந்ததி மற்றும் நீண்ட நலம் எனப் பேசப்படும்.")
_t("PORUTHAM_STHREE_DEERGHA", "porutham", "Sthree Deergha", "ஸ்த்ரீ தீர்க்கம்",
   "Groom star sufficiently far from bride (classically 13+ in many Tamil lists).",
   "Bride’s longevity/comfort in the match according to the old screen — not a medical lifespan.",
   "மணமகன் நட்சத்திரம் போதிய தூரம் (பல பட்டியலில் 13+).",
   "மணமகளின் நலம் பற்றிய பழைய சல்லடை — மருத்துவ ஆயுள் அல்ல.")
_t("PORUTHAM_YONI", "porutham", "Yoni porutham", "யோனிப் பொருத்தம்",
   "Animal-symbol pairs (horse, elephant, …) with male/female yoni. Same animal opposite gender is best; enemy animals fail.",
   "Instinctive pull vs clash. It is a symbol table, not biology.",
   "விலங்குக் குறியீடு + ஆண்/பெண் யோனி.",
   "இயல்பான இழுப்பு எதிர் மோதல். உயிரியல் அல்ல; அட்டவணை.")
_t("PORUTHAM_RASI", "porutham", "Rasi porutham", "ராசிப் பொருத்தம்",
   "Moon-sign relationship. In this engine 7th (sama-saptama) matches; 6/8 (shashtashtaka) fails by default.",
   "How the two minds sit in the zodiac relative to each other.",
   "சந்திர ராசி உறவு. இங்கே 7 பொருந்தும்; 6/8 தோல்வி.",
   "இரு மனங்கள் ராசி வட்டத்தில் எப்படி அமர்கின்றன.")
_t("PORUTHAM_RASI_ADHIPATHI", "porutham", "Rasi adhipathi", "ராசி அதிபதிப் பொருத்தம்",
   "Friendship of the two Moon-sign lords (BPHS natural friendship).",
   "Do the two ‘rulers of mind’ get along as planets?",
   "இரு சந்திர ராசி அதிபதிகளின் நட்பு.",
   "இரு ‘மன ஆட்சியாளர்கள்’ கிரக நட்பில் ஒத்துப்போகிறார்களா?")
_t("PORUTHAM_VASYA", "porutham", "Vasya porutham", "வசியப் பொருத்தம்",
   "Sign-to-sign ‘who can influence whom’ table (Tamil vs Raman variants stored).",
   "Mutual influence / attraction of the two rasis.",
   "ராசி-ராசி செல்வாக்கு அட்டவணை (தமிழ் vs ராமன் மாற்று).",
   "இரு ராசிகளின் இழுப்பு.")
_t("PORUTHAM_RAJJU", "porutham", "Rajju porutham", "ரஜ்ஜுப் பொருத்தம்",
   "Five body-part groups (head/neck/belly/hip/foot). Same rajju is the serious Tamil gate — a fail.",
   "The most heavily weighted Tamil matching gate in this schema. Same rajju is treated as a structural clash.",
   "ஐந்து உடல் பகுதிகள். ஒரே ரஜ்ஜு தோல்வி — தமிழின் கடுமையான வாயில்.",
   "இந்தத் திட்டத்தில் அதிக எடை. ஒரே ரஜ்ஜு அமைப்பு மோதல்.")
_t("PORUTHAM_VEDHA", "porutham", "Vedha porutham", "வேதப் பொருத்தம்",
   "Fixed enemy-star pairs that ‘pierce’ each other.",
   "If the pair is a vedha couple, the screen fails that factor.",
   "ஒன்றையொன்று ‘குத்தும்’ எதிர் நட்சத்திர இணைகள்.",
   "வேத இணை என்றால் அந்தக் காரணி தோல்வி.")
_t("PORUTHAM_NADI_FACTOR", "porutham", "Nadi factor", "நாடிக் காரணி",
   "Adi / Madhya / Antya. Same nadi fails. This is still porutham, not palm-leaf Nadi.",
   "Classically about physiology/lineage mix of the match. Same nadi is the dosha.",
   "ஆதி / மத்ய / அந்திய. ஒரே நாடி தோல்வி. இன்னும் பொருத்தம்; ஓலை அல்ல.",
   "இணையின் உடல்/வம்சக் கலவை எனச் செவ்வியல். ஒரே நாடி தோஷம்.")

# Jaimini roles
_t("ATMAKARAKA", "jaimini", "Atmakaraka (AK)", "ஆத்மகாரகன்",
   "The planet with the highest degree in its sign among the chara-karaka set.",
   "Jaimini’s ‘soul planet’ — the flavour of the native’s drive. Separate school from Parashara.",
   "ராசிக்குள் அதிக பாகை கொண்ட கிரகம்.",
   "ஜைமினியின் ‘ஆன்மக் கிரகம்’. பராசரியிலிருந்து தனி பள்ளி.")
_t("AMATYAKARAKA", "jaimini", "Amatyakaraka (AmK)", "அமாத்யகாரகன்",
   "Second-highest degree planet — career/counsel in Jaimini.",
   "Who stands beside the AK for vocation and advisors.",
   "இரண்டாம் பாகை — தொழில்/ஆலோசனை.",
   "தொழிலுக்கும் ஆலோசகருக்கும் AK-அருகில் நிற்பவர்.")
_t("UPAPADA", "jaimini", "Upapada (UL / A12)", "உபபதம்",
   "Arudha of the 12th house, used in Jaimini marriage/partner talks.",
   "A Jaimini marriage pointer. Not a substitute for Chevvai or D9 in this app.",
   "12ஆம் பாவ ஆரூடம் — ஜைமினி திருமணப் பேச்சு.",
   "ஜைமினி சுட்டி. இங்கே செவ்வாய்/D9-க்குப் பதிதியல்ல.")
_t("ARUDHA_LAGNA", "jaimini", "Arudha Lagna (AL)", "ஆரூட லக்னம்",
   "The reflected image of the 1st house (how the native is ‘seen’).",
   "Public image in Jaimini, distinct from Lagna itself.",
   "1ஆம் பாவத்தின் பிரதிபிம்பம் — ‘எப்படித் தெரிகிறார்’.",
   "ஜைமினி பொது உருவம்; லக்னமே அல்ல.")

# Yoga names from catalog
for rid, rule in RULES.items():
    if rid in TERMS:
        continue
    _t(rid, rule.domain, rid.replace("_", " "), rid,
       f"Rule {rid} ({rule.tradition}). Conditions: {'; '.join(rule.conditions)}. Source: {rule.source} ({rule.source_passage}). Confidence: {rule.confidence}.",
       rule.interpretation + ((" Cancellation: " + "; ".join(rule.cancellation_conditions)) if rule.cancellation_conditions else ""),
       f"விதி {rid} ({rule.tradition}). நிபந்தனை: {'; '.join(rule.conditions)}. ஆதாரம்: {rule.source}. தன்னம்பிக்கை: {rule.confidence}.",
       rule.interpretation)

# Temple aliases as short location notes
_t("SURYANAR", "temple", "Suryanar Kovil", "சூரியனார் கோவில்", "Navagraha temple for the Sun in Tamil Nadu.", "A traditional pilgrimage pointer for solar pariharam — not a medical clinic.", "சூரிய நவகிரகத் தலம்.", "சூரிய பரிகார யாத்திரை சுட்டி; மருத்துவமனை அல்ல.")
_t("THINGALUR", "temple", "Thingalur", "திங்களூர்", "Moon’s Navagraha sthalam.", "Traditional lunar pariharam place.", "சந்திர தலம்.", "சந்திர பரிகார இடம்.")
_t("VAITHEESWARAN", "temple", "Vaitheeswaran Kovil", "வைத்தீஸ்வரன் கோவில்", "Mars Navagraha sthalam (the ‘physician’ Siva).", "Traditional Chevvai pariharam place — not a substitute for a doctor.", "செவ்வாய் தலம்.", "செவ்வாய் பரிகாரம் — மருத்துவருக்குப் பதிதியல்ல.")
_t("ALANGUDI", "temple", "Alangudi", "ஆலங்குடி", "Jupiter Navagraha sthalam.", "Traditional Guru pariharam place.", "குரு தலம்.", "குரு பரிகாரம்.")
_t("KANJANUR", "temple", "Kanjanur", "கஞ்சனூர்", "Venus Navagraha sthalam.", "Traditional Sukra pariharam place.", "சுக்கிர தலம்.", "சுக்கிர பரிகாரம்.")
_t("THIRUNALLAR", "temple", "Thirunallar", "திருநள்ளாறு", "Saturn Navagraha sthalam (Saneeswarar).", "The best-known Tamil Sani pilgrimage. Not a sentence from a court.", "சனி தலம் (சனீஸ்வரர்).", "புகழ்பெற்ற சனி யாத்திரை. நீதிமன்றத் தீர்ப்பு அல்ல.")
_t("THIRUVENKADU", "temple", "Thiruvenkadu", "திருவெண்காடு", "Budha Navagraha sthalam.", "Traditional Mercury pariharam place.", "புதன் தலம்.", "புதன் பரிகாரம்.")
_t("THIRUNAGESWARAM", "temple", "Thirunageswaram", "திருநாகேஸ்வரம்", "Rahu Navagraha sthalam.", "Traditional Rahu pariharam place.", "ராகு தலம்.", "ராகு பரிகாரம்.")
_t("KEEZHPERUMPALLAM", "temple", "Keezhperumpallam", "கீழ்பெரும்பள்ளம்", "Ketu Navagraha sthalam.", "Traditional Ketu pariharam place.", "கேது தலம்.", "கேது பரிகாரம்.")

# Everyday one-liners shown first in dropdowns. Technical what/tells still follow.
EASY: dict[str, tuple[str, str]] = {
    "CHART_BIRTH": ("A sky-map for your birth moment. Everything else in this app reads this same map.", "உங்கள் பிறப்பு நேரத்துக்கான வான வரைபடம். மற்றவை இதையே படிக்கின்றன."),
    "LAGNA": ("The sign that was rising in the east when you were born — how you come across.", "பிறந்தபோது கிழக்கில் உதித்த ராசி — நீங்கள் எப்படித் தெரிகிறீர்கள்."),
    "RASI": ("The sign the Moon was in. In Tamil this is often what people mean by ‘your rasi’.", "சந்திரன் இருந்த ராசி. தமிழில் ‘உன் ராசி’ என்றால் பெரும்பாலும் இது."),
    "NAKSHATRA": ("Your birth star — the Moon’s lunar mansion. Used for naming, matching, and life-period timing.", "பிறப்பு நட்சத்திரம். பெயர், பொருத்தம், திசை இதையே பயன்படுத்துகின்றன."),
    "PADA": ("A quarter of the birth star. It just slices the star into four smaller pieces.", "நட்சத்திரத்தின் நான்கில் ஒரு கால்."),
    "BHAVA": ("A life-area (self, money, home, marriage, work…). Counted from the rising sign.", "வாழ்க்கைப் பகுதி (தன்மை, பணம், வீடு, திருமணம், வேலை). லக்னத்திலிருந்து எண்ணப்படும்."),
    "CHART_NAVAMSA": ("A zoomed-in chart used with marriage and inner strength. Not a second birth time.", "திருமணம்/உள்ளார்ந்த பலனுக்கான நெருங்கிய வரைபடம். இரண்டாம் பிறப்பு நேரம் அல்ல."),
    "SOUTH_INDIAN_CHART": ("The square Tamil chart: signs stay put, planets move through the boxes.", "தமிழ் சதுர ஜாதகம்: ராசிகள் நிலை, கிரகங்கள் நகரும்."),
    "LAHIRI": ("The usual Indian ruler that turns tropical sky positions into the sidereal zodiac used here.", "வெப்பமண்டல நிலைகளை இங்கு பயன்படும் நிராயன ராசிக்கு மாற்றும் வழமையான அளவுகோல்."),
    "VIMSHOTTARI": ("A 120-year clock of life chapters, started from your birth star.", "பிறப்பு நட்சத்திரத்திலிருந்து தொடங்கும் 120 ஆண்டு வாழ்க்கைக் கால அட்டவணை."),
    "DASA_MAHA": ("The long chapter of life you are in now (years, not days).", "நீங்கள் இப்போது இருக்கும் பெரிய வாழ்க்கைக் காலம்."),
    "DASA_ANTARA": ("A shorter chapter inside the long one.", "பெரிய காலத்துக்குள் இருக்கும் சிறிய காலம்."),
    "DASA_PRATYANTARA": ("An even shorter slice inside the shorter chapter.", "சிறிய காலத்துக்குள் இன்னும் சிறிய துண்டு."),
    "CHEVVAI_DOSHA": ("A marriage-matching screen about where Mars sits. Schools disagree; cancellation must be checked.", "செவ்வாய் எங்கே இருக்கிறது என்ற திருமணச் சல்லடை. பள்ளிகள் மாறுபடும்; ரத்து பார்க்க வேண்டும்."),
    "KALASARPA": ("A later-practice pattern: all planets hemmed between Rahu and Ketu. Not in the oldest books as a named dosha.", "கிரகங்கள் ராகு-கேது இடையே அடைபடும் பிற்காலப் பழக்கம். பழைய நூலில் பெயரிடப்பட்ட தோஷம் அல்ல."),
    "PITRU_DOSHA": ("A conservative flag list some families use. Not a diagnosis.", "சில குடும்பங்கள் பார்க்கும் கொடிகள். நோய் கண்டறிதல் அல்ல."),
    "PORUTHAM": ("Star-to-star matching for marriage. Separate from a Nadi palm leaf.", "திருமண நட்சத்திரப் பொருத்தம். நாடி ஓலை அல்ல."),
    "GOCHARA": ("Where the planets are today, counted from your Moon.", "இன்று கிரகங்கள் எங்கே — உங்கள் சந்திரனிலிருந்து."),
    "SADE_SATI": ("Saturn moving through the signs next to your Moon. A heavy traditional chapter, not a punishment.", "சனி உங்கள் சந்திர ராசிக்கு அருகில் செல்வது. கனமான காலம்; தண்டனை அல்ல."),
    "ASHTAKAVARGA": ("A bindu (point) grid used as a traditional strength sketch of signs.", "ராசிகளின் பாரம்பரியப் பலக் குறி — புள்ளி அட்டவணை."),
    "SHADBALA": ("A six-part strength score. This app’s version is an approximation — read the caveat.", "ஆறு பகுதிப் பல மதிப்பெண். இங்கு தோராயம் — குறிப்பைப் படியுங்கள்."),
    "JAIMINI": ("A different school of reading. Do not mix it into Chevvai or Parashari yogas.", "வேறு பாடசாலை. செவ்வாய்/பராசரி யோகத்தில் கலக்க வேண்டாம்."),
    "PANCHAPAKSHI": ("A Tamil day-clock of five birds. Separate from dasa.", "ஐந்து பறவைகளின் தமிழ் நாள் கடிகாரம். திசையிலிருந்து தனி."),
    "NAMAKARANAM": ("Suggested first-letter sounds from the birth star. Not a Nadi name.", "நட்சத்திர அடிப்படையிலான முதல் எழுத்து. நாடிப் பெயர் அல்ல."),
    "PARIHARAM": ("Traditional remedies. Optional culture, not medicine or law.", "பாரம்பரிய பரிகாரம். மருத்துவம்/சட்டம் அல்ல."),
    "NADI_JOTHIDAM": ("Palm-leaf tradition. This engine never writes a fake leaf.", "ஓலைச் சுவடி மரபு. இந்த இயந்திரம் போலி ஓலை எழுதாது."),
    "MUHURTHAM": ("Picking a clock-time for an event. Different from matching two charts.", "ஒரு நிகழ்வுக்கு நேரம் தேர்வு. இரண்டு ஜாதகப் பொருத்தம் அல்ல."),
    "KP": ("Krishnamurti Paddhati — a different house-cusp method. Keep it labelled.", "வேறு கூஸ்ப் முறை. தனியாகக் குறிக்கவும்."),
    "PRASHNA": ("A question chart for a moment you ask. Not your birth chart.", "கேட்ட நேரத்துக்கான ஜாதகம். பிறப்பு ஜாதகம் அல்ல."),
    "PLANET_SUN": ("Talks about being seen, duty, and father-figures.", "காட்சி, கடமை, தந்தைப் பாத்திரம்."),
    "PLANET_MOON": ("Talks about feelings, home, and mother-figures.", "உணர்வு, வீடு, தாய் பாத்திரம்."),
    "PLANET_MARS": ("Talks about courage, drive, land, getting things done.", "தைரியம், உந்துதல், நிலம்."),
    "PLANET_MERCURY": ("Talks about talk, study, trade, clever work.", "பேச்சு, படிப்பு, வியாபாரம்."),
    "PLANET_JUPITER": ("Talks about teachers, faith, children, good counsel.", "குரு, நம்பிக்கை, பிள்ளைகள்."),
    "PLANET_VENUS": ("Talks about love, art, beauty, comfort.", "காதல், கலை, அழகு, வசதி."),
    "PLANET_SATURN": ("Talks about patience, duty, delay, long effort.", "பொறுமை, கடமை, தாமதம்."),
    "PLANET_RAHU": ("Talks about the unusual, foreign, or mould-breaking ambition.", "அசாதாரணம், வெளிநாடு, புதிய ஆசை."),
    "PLANET_KETU": ("Talks about letting go, research, inner or technical focus.", "விடுதல், ஆய்வு, உள்ளார்ந்த கவனம்."),
}

_ALIAS_TO_ID: dict[str, str] = {}
for canon, aliases in ALIASES.items():
    _ALIAS_TO_ID[canon.lower()] = canon
    for a in aliases:
        _ALIAS_TO_ID[a.lower()] = canon
for pid, name in _PLANET_ID.items():
    _ALIAS_TO_ID[pid.lower()] = name
    _ALIAS_TO_ID[name.lower()] = name
for r in RASIS:
    _ALIAS_TO_ID[r["en"].lower()] = f"RASI_{r['en'].upper()}"
    _ALIAS_TO_ID[r["tamil"]] = f"RASI_{r['en'].upper()}"
for n in NAKSHATRAS:
    kid = f"NAK_{n['en'].upper().replace(' ', '_')}"
    _ALIAS_TO_ID[n["en"].lower()] = kid
    _ALIAS_TO_ID[n["tamil"]] = kid
for i in range(1, 13):
    _ALIAS_TO_ID[f"house {i}"] = f"HOUSE_{i}"
    _ALIAS_TO_ID[str(i)] = f"HOUSE_{i}"


def lookup(key: str | None) -> dict | None:
    if not key:
        return None
    if key in TERMS:
        return TERMS[key]
    folded = key.strip().lower().replace("-", " ")
    canon = _ALIAS_TO_ID.get(folded)
    if canon and canon in TERMS:
        return TERMS[canon]
    alt = folded.upper().replace(" ", "_")
    for candidate in (alt, f"NAK_{alt}", f"RASI_{alt}", f"PLANET_{alt}", f"HOUSE_{alt}"):
        if candidate in TERMS:
            return TERMS[candidate]
    return None


def localize(rec: dict, lang: str) -> dict:
    ta = lang == "ta"
    easy = EASY.get(rec["id"])
    return {
        "id": rec["id"],
        "category": rec["category"],
        "label": rec["ta"] if ta else rec["en"],
        "label_other": rec["en"] if ta else rec["ta"],
        "what": rec["what_ta"] if ta else rec["what_en"],
        "tells": rec["tells_ta"] if ta else rec["tells_en"],
        "easy": (easy[1] if ta else easy[0]) if easy else None,
        "aliases": ALIASES.get(rec["id"], []),
    }


def all_in_category(cat: str) -> list[dict]:
    return [v for v in TERMS.values() if v["category"] == cat]


def categories() -> list[str]:
    seen = []
    for v in TERMS.values():
        if v["category"] not in seen:
            seen.append(v["category"])
    return seen
