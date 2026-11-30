"""Terminology normalization (spec §2.3). Canonical ID → aliases."""

from __future__ import annotations

import re
import unicodedata

ALIASES: dict[str, list[str]] = {
    "PLANET_SUN": ["sun", "surya", "சூரியன்", "ஞாயிறு", "ravi"],
    "PLANET_MOON": ["moon", "chandra", "சந்திரன்", "திங்கள்", "நிலா", "thingal"],
    "PLANET_MARS": ["mars", "mangala", "kuja", "chevvai", "செவ்வாய்", "அங்காரகன்", "குஜன்", "sevvai"],
    "PLANET_MERCURY": ["mercury", "budha", "budhan", "புதன்"],
    "PLANET_JUPITER": ["jupiter", "guru", "brihaspati", "குரு", "வியாழன்", "vyazhan"],
    "PLANET_VENUS": ["venus", "shukra", "sukran", "சுக்கிரன்", "சுக்ரன்", "வெள்ளி", "velli"],
    "PLANET_SATURN": ["saturn", "shani", "sani", "சனி", "சனீஸ்வரன்", "saneeswaran"],
    "PLANET_RAHU": ["rahu", "ராகு", "north node"],
    "PLANET_KETU": ["ketu", "கேது", "south node"],
    "CHART_BIRTH": ["jathagam", "jathakam", "jataka", "kundali", "horoscope", "natal",
                    "ஜாதகம்", "ஜாதகம", "ஜாதகக் கணிதம்"],
    "CHART_NAVAMSA": ["navamsa", "d9", "நவாம்சம்", "navamsam"],
    "LAGNA": ["lagna", "ascendant", "லக்னம்", "lagnam", "rising"],
    "RASI": ["rasi", "rashi", "moon sign", "ராசி"],
    "NAKSHATRA": ["nakshatra", "natchathiram", "star", "நட்சத்திரம்", "நட்சத்திர"],
    "PADA": ["pada", "padam", "பாதம்", "quarter"],
    "BHAVA": ["bhava", "bhavam", "house", "பாவம்"],
    "DASA_MAHA": ["dasa", "dasha", "mahadasha", "mahadasa", "thisai", "திசை", "தசை"],
    "DASA_ANTARA": ["bhukti", "bukthi", "antardasha", "antara", "புக்தி"],
    "DASA_PRATYANTARA": ["pratyantardasha", "anthara", "ப்ரத்யந்தர"],
    "GOCHARA": ["gochara", "transit", "peyarchi", "பெயர்ச்சி"],
    "SADE_SATI": ["sade sati", "ezharai sani", "ஏழரை சனி", "ezharai"],
    "ASHTAMA_SANI": ["ashtama sani", "அஷ்டம சனி"],
    "PORUTHAM": ["porutham", "porutham matching", "thirumana porutham",
                 "பொருத்தம்", "திருமண பொருத்தம்", "star match"],
    "MUHURTHAM": ["muhurtham", "muhurta", "auspicious time", "முகூர்த்தம்", "nalla neram"],
    "PANCHANGAM": ["panchangam", "panchanga", "பஞ்சாங்கம்"],
    "TITHI": ["tithi", "thithi", "திதி"],
    "VARA": ["vara", "vaaram", "weekday", "வாரம்", "கிழமை"],
    "YOGA_PANCHANGA": ["panchanga yoga", "nitya yoga"],
    "KARANA": ["karana", "கரணம்"],
    "RAHU_KALAM": ["rahu kalam", "rahu kaal", "ராகுகாலம்"],
    "YAMAGANDAM": ["yamagandam", "yama gandam", "எமகண்டம்"],
    "GULIKA": ["gulika", "gulikai", "குளிகை", "மாந்தி"],
    "CHEVVAI_DOSHA": ["chevvai dosham", "kuja dosha", "mangal dosha", "manglik",
                      "செவ்வாய் தோஷம்", "செவ்வாய் தோஷம"],
    "KALASARPA": ["kala sarpa", "kalasarpa", "காலசர்ப்ப தோஷம்", "kaal sarp"],
    "PANCHAPAKSHI": ["panchapakshi", "pancha pakshi", "பஞ்சபட்சி", "பஞ்ச பட்சி"],
    "KP": ["kp", "krishnamurti", "krishnamurthy", "cuspal", "sub lord", "ruling planets"],
    "PRASHNA": ["prashna", "horary", "கேள்வி ஜோதிடம்", "prasna"],
    "PARIHARAM": ["pariharam", "remedy", "பரிகாரம்", "parihara"],
    "NADI_PORUTHAM": ["nadi porutham", "நாடி பொருத்தம்"],
    "NADI_JOTHIDAM": ["nadi jothidam", "nadi astrology", "olai chuvadi",
                      "ஓலைச்சுவடி", "நாடி ஜோதிடம்", "agastya nadi"],
    "NAMAKARANAM": ["namakaranam", "naming", "நாமகரணம்", "name syllable", "nakshatra peyar"],
    "MARGAZHI": ["margazhi", "மார்கழி", "dhanur month"],
    "PUTHANDU": ["puthandu", "tamil new year", "tamil puthandu", "சித்திரை திருநாள்"],
    "TARABALAM": ["tarabalam", "tara balam", "தாரபலம்", "navatara"],
    "CHANDRABALAM": ["chandrabalam", "chandra balam", "சந்திரபலம்"],
    "AMRITA_SIDDHI": ["amrita siddhi", "amrit siddhi", "அமிர்த சித்தி"],
    "SARVARTHA_SIDDHI": ["sarvartha siddhi", "sarvartha siddha", "சர்வார்த்த சித்தி"],
    "GRIHA_PRAVESAM": ["griha pravesam", "gruhapravesam", "வீட்டு புகுவிழா", "house warming"],
    "UPANAYANAM": ["upanayanam", "poonal", "பூணூல்", "sacred thread"],
    "SEEMANTHAM": ["seemantham", "seemanta", "சீமந்தம்", "valaikappu"],
    "NAVAGRAHA": ["navagraha", "நவகிரகம்", "nava graham"],
    "SURYANAR": ["suryanar", "suryanar kovil", "சூரியனார் கோவில்"],
    "THIRUNALLAR": ["thirunallar", "திருநள்ளாறு", "saneeswarar kovil"],
    "VAITHEESWARAN": ["vaitheeswaran", "வைத்தீஸ்வரன்"],
    "ALANGUDI": ["alangudi", "ஆலங்குடி", "guru sthalam"],
    "KANJANUR": ["kanjanur", "கஞ்சனூர்"],
    "THINGALUR": ["thingalur", "திங்களூர்"],
    "THIRUVENKADU": ["thiruvenkadu", "திருவெண்காடு"],
    "THIRUNAGESWARAM": ["thirunageswaram", "திருநாகேஸ்வரம்"],
    "KEEZHPERUMPALLAM": ["keezhperumpallam", "கீழ்பெரும்பள்ளம்"],
    "SAMASAPTAMA": ["sama saptama", "sama-saptama", "7th rasi", "சமசப்தமம்"],
    "SHASHTASHTAKA": ["shashtashtaka", "6/8", "ஷஷ்டாஷ்டக", "shashtashtama"],
    "LAHIRI": ["lahiri", "chitrapaksha", "nirayana", "chitra paksha ayanamsa"],
    "VIMSHOTTARI": ["vimshottari", "விம்சோத்தரி", "120 year dasa"],
    "BHAVA_CHALIT": ["bhava chalit", "chalit", "பாவ சலித்"],
    "SOUTH_INDIAN_CHART": ["south indian chart", "rasi chakra", "தென் இந்திய ஜாதகம்"],
    "NUMEROLOGY": ["numerology", "எண்ணியல்"],
    "VASTU": ["vastu", "வாஸ்து", "vaastu"],
    "ASHTAKAVARGA": ["ashtakavarga", "sarvashtakavarga", "bindu", "அஷ்டகவர்க்கம்"],
    "SHADBALA": ["shadbala", "ஷட்பலம்"],
    "JAIMINI": ["jaimini", "atmakaraka", "arudha", "upapada", "chara karaka", "ஜைமினி"],
    "TAMIL_CALENDAR": ["puthandu", "tamil new year", "samvatsara", "சித்திரை", "தமிழ் வருடம்"],
    "AADI": ["aadi", "aadi month", "ஆடி"],
}


def _fold(s: str) -> str:
    s = unicodedata.normalize("NFC", s).lower().strip()
    s = re.sub(r"[\s_\-]+", " ", s)
    return s


_INDEX: dict[str, str] = {}
for canon, aliases in ALIASES.items():
    _INDEX[_fold(canon)] = canon
    for a in aliases:
        _INDEX[_fold(a)] = canon


def normalize_query(text: str) -> list[str]:
    """Return canonical IDs mentioned in a user string."""
    folded = _fold(text)
    hits = []
    for alias, canon in sorted(_INDEX.items(), key=lambda kv: -len(kv[0])):
        if alias and alias in folded and canon not in hits:
            hits.append(canon)
    return hits


INTENT_KEYWORDS = {
    "jathagam": ["CHART_BIRTH", "LAGNA", "RASI", "NAKSHATRA", "BHAVA"],
    "dasa": ["DASA_MAHA", "DASA_ANTARA", "DASA_PRATYANTARA"],
    "porutham": ["PORUTHAM", "NADI_PORUTHAM", "CHEVVAI_DOSHA"],
    "muhurtham": ["MUHURTHAM", "RAHU_KALAM", "YAMAGANDAM", "GULIKA"],
    "panchangam": ["PANCHANGAM", "TITHI", "VARA", "KARANA", "TAMIL_CALENDAR"],
    "gochara": ["GOCHARA", "SADE_SATI", "ASHTAMA_SANI"],
    "yoga_dosha": ["CHEVVAI_DOSHA", "KALASARPA"],
    "panchapakshi": ["PANCHAPAKSHI"],
    "kp_prashna": ["KP", "PRASHNA"],
    "pariharam": ["PARIHARAM"],
    "namakaranam": ["NAMAKARANAM"],
    "nadi_education": ["NADI_JOTHIDAM"],
    "numerology": ["NUMEROLOGY"],
    "vastu": ["VASTU"],
}
