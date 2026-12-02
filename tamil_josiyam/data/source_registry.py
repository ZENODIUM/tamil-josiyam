"""Machine-readable source registry for rule provenance / future RAG.

Do not ingest copyrighted commercial books as corpus text. Titles and
public methodology pages are cited; verse-level quotes stay short or omitted.
Access date for this pass: 2026-09-15.
"""

from __future__ import annotations

SOURCES = [
    {"id": "BPHS", "title": "Brihat Parashara Hora Shastra", "author": "Parashara (Santhanam/Sharma recensions)", "tier": 1, "use": "dignity, friendship, yogas, dasa, ashtakavarga, varga"},
    {"id": "BJ", "title": "Brihat Jataka", "author": "Varahamihira", "tier": 1, "use": "yogas, ashtakavarga, birth star and Moon sign nature (ch. XVI, XVII), livelihood (ch. X), planet colour, deity, direction (ch. II); tr. N. Chidambaram Aiyar 1905, archive.org brihatjataka00varaiala"},
    {"id": "PHALA", "title": "Phaladeepika", "author": "Mantreswara", "tier": 1, "use": "yogas (Harsha/Sarala/Vimala), dignity, bhava judgement ch. 15 (life areas and their timing), livelihood ch. 5 (cross-check)"},
    {"id": "SARAVALI", "title": "Saravali", "author": "Kalyana Varma", "tier": 1, "use": "cross check yogas/dignity"},
    {"id": "JP", "title": "Jataka Parijata", "author": "Vaidyanatha Dikshita", "tier": 1, "use": "Kuja mitigation notes"},
    {"id": "JC", "title": "Jataka Chandrika", "author": "Kalidasa (attributed)", "tier": 1, "use": "Chevvai house sign bhanga list"},
    {"id": "MC", "title": "Muhurta Chintamani", "author": "Rama Daivajna", "tier": 1, "use": "nakshatra nature, Sarvartha Siddhi, event muhurta"},
    {"id": "RAMAN_MUH", "title": "Muhurtha", "author": "B.V. Raman", "tier": 1, "use": "tara, chandra, porutham kutas, event nakshatras"},
    {"id": "RAMAN_AV", "title": "Ashtakavarga System of Prediction", "author": "B.V. Raman", "tier": 1, "use": "BAV tables, 1918 standard horoscope"},
    {"id": "SS", "title": "Surya Siddhanta", "author": "classical", "tier": 1, "use": "combustion orbs; sexagenary cycle note"},
    {"id": "IAE", "title": "Indian Astronomical Ephemeris / Calendar Reform Committee", "author": "Govt of India", "tier": 1, "use": "Lahiri ayanamsa 23°15′ on 1956-03-21"},
    {"id": "MEEUS", "title": "Astronomical Algorithms ch.47", "author": "Jean Meeus", "tier": 1, "use": "mean lunar node"},
    {"id": "DE421", "title": "JPL DE421", "author": "NASA/JPL via Skyfield", "tier": 1, "use": "tropical geocentric apparent longitudes"},
    {"id": "JAIMINI", "title": "Jaimini Sutras", "author": "Jaimini", "tier": 1, "use": "chara karakas, arudha"},
    {"id": "SWEPH", "title": "Swiss Ephemeris documentation", "author": "Astrodienst", "tier": 2, "use": "ayanamsa identifiers (binding not built here)"},
    {"id": "DRIK", "title": "Drik Panchang methodology / day panchang", "author": "drikpanchang.com", "tier": 2, "use": "Rahu kalam eighths, namakaranam swar, Amrit Siddhi, 14 Apr 2024 Chennai golden"},
    {"id": "PROKERALA", "title": "Prokerala porutham / yoga pages", "author": "Ennexa", "tier": 2, "use": "10-porutham, rasi 7th, vasya, Sarvartha/Amrit Siddhi"},
    {"id": "EPANCHANG", "title": "ePanchang Tamil porutham", "author": "epanchang.com", "tier": 2, "use": "rasi/vasya Tamil matching"},
    {"id": "TAMILCUBE", "title": "Tamilcube 10 porutham", "author": "Tamilcube Astrology", "tier": 2, "use": "Tamil 10-factor list"},
    {"id": "RVA", "title": "RVA Rajju/Dina tables", "author": "RVA matching manuals", "tier": 2, "use": "Rajju roster"},
    {"id": "CLICKASTRO", "title": "Clickastro Panchapakshi", "author": "Clickastro", "tier": 2, "use": "birth bird grouping (with IJAMTES)"},
    {"id": "IJAMTES", "title": "IJAMTES Panch Pakshi paper", "author": "IJAMTES", "tier": 2, "use": "nakshatra→bird 5/6/5/5/6"},
    {"id": "WIKI_TAMIL_CAL", "title": "Wikipedia Tamil calendar (Kadavul list)", "author": "Wikipedia", "tier": 2, "use": "60 samvatsara names; Prabhava epoch cross-check"},
    {"id": "ONEINDIA_RASI", "title": "Oneindia Tamil Rasi Porutham", "author": "Oneindia Tamil", "tier": 2, "use": "sama saptama vs shashtashtaka"},
    {"id": "NAVAGRAHA_TN", "title": "TN Navagraha circuit guides (HR&CE / temple sites)", "author": "multiple", "tier": 2, "use": "nine temples, offerings"},
    {"id": "THIRUNALLAR", "title": "Thirunallar Sri Saneeswara official site", "author": "Devasthanam", "tier": 2, "use": "Saturn temple identity"},
    {"id": "TEMPORA_NAK", "title": "Tempora nakshatra pada syllable table", "author": "Tempora", "tier": 2, "use": "namakaranam 108 syllables cross check"},
    {"id": "MARRIAGELIFE_VASYA", "title": "MarriageLife.in Vasya Tamil table", "author": "MarriageLife.in", "tier": 3, "use": "Tamil vasya Libra+Virgo variant"},
    {"id": "ASTROBHAVA_PP", "title": "AstroBhava Panchapakshi map", "author": "AstroBhava", "tier": 3, "use": "conflicting bird map: NOT default"},
    {"id": "VASUKI", "title": "Papasamyam and marriage compatibility", "author": "vasukimahal.blogspot.com (2009)", "tier": 3, "use": "papa samyam planets, houses, acceptance rule"},
    {"id": "ASTROMAG", "title": "Papa samyam in horoscope matching", "author": "astrologymag.com (2017)", "tier": 3, "use": "papa samyam houses and rule; omits Ketu"},
    {"id": "DAILYMIRROR", "title": "Comparison of horoscopes: conjugal blemishes visible at a glance", "author": "Daily Mirror Sri Lanka (2019)", "tier": 3, "use": "Kuja nullification list; 7th/8th house blemishes"},
    {"id": "LIFEHORO", "title": "Sample Tamil marriage matching report", "author": "lifehoroscope.in (2024)", "tier": 3, "use": "1-1-1 papa scoring (via search summary)"},
    {"id": "SHUBH_PANCH", "title": "Shubh Panchang / Shubh Darshika yoga tables", "author": "Shubh Panchang", "tier": 2, "use": "Sarvartha/Amrit weekday lists"},
]


def sources_for(use_substr: str) -> list[dict]:
    u = use_substr.lower()
    return [s for s in SOURCES if u in s["use"].lower() or u in s["id"].lower()]
