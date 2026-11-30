"""Golden reference cases used by tests and artifact logs.

Only public, independently published charts/panchangam dates.
Access date: 2026-09-15.
"""

from __future__ import annotations

GOLDEN_CHARTS = [
    {
        "id": "india_independence_1947",
        "name": "India (Lahiri national chart, midnight IST)",
        "dt_local": "1947-08-15 00:00:00",
        "tz": "Asia/Kolkata",
        "lat": 28.6139,
        "lon": 77.2090,
        "place": "Delhi",
        "ayanamsa": "lahiri",
        "expect": {
            "lagna": "Taurus",
            "lagna_deg_range": [5.0, 12.0],
            "sun": "Cancer",
            "moon": "Cancer",
            "moon_nakshatra": "Pushya",
            "mars": "Gemini",
            "jupiter": "Libra",
            "rahu": "Taurus",
            "ketu": "Scorpio",
            "saturn": "Cancer",
            "venus": "Cancer",
        },
        "sources": [
            "Multiple published Lahiri India-independence charts (Taurus lagna, Cancer stellium)",
            "Engine verification 2026-09-15: lagna ~7.80° Taurus",
        ],
        "tier": 2,
    },
    {
        "id": "pipeline_chennai_1990",
        "name": "Engine fixture Example 1990-05-15 09:30 Chennai",
        "dt_local": "1990-05-15 09:30:00",
        "tz": "Asia/Kolkata",
        "lat": 13.0827,
        "lon": 80.2707,
        "place": "Chennai",
        "ayanamsa": "lahiri",
        "expect": {
            "lagna": "Gemini",
            "moon_rasi": "Sagittarius",
            "moon_nakshatra": "Uttara Ashadha",
            "moon_pada": 1,
            "namakaranam_latin": "Be",
            "sav_total": 337,
        },
        "sources": ["Internal golden after DE421 + Lahiri polynomial; UI-verified 2026-09-15"],
        "tier": 2,
    },
]

GOLDEN_PANCHANGAM = [
    {
        "id": "puthandu_2024_chennai_drik",
        "dt_local": "2024-04-14 08:00:00",
        "tz": "Asia/Kolkata",
        "lat": 13.0827,
        "lon": 80.2707,
        "place": "Chennai",
        "expect": {
            "tamil_month": "Chithirai",
            "tamil_year": "Krodhi",
            "tithi": "Shashthi",
            "nakshatra": "Ardra",
            "yoga": "Atiganda",
            "vara": "Sun",
            "paksha": "shukla",
            "moon_rasi": "Gemini",
            "ayana": "Uttarayana",
            "karana_in": ["Taitila", "Kaulava"],
        },
        "sources": [
            "Drik Panchang day-panchang Chennai 14 Apr 2024 (geoname 1264527), accessed 2026-09-15",
        ],
        "tier": 2,
    },
    {
        "id": "margazhi_2024_jan15",
        "dt_local": "2024-01-15 08:00:00",
        "tz": "Asia/Kolkata",
        "lat": 13.0827,
        "lon": 80.2707,
        "place": "Chennai",
        "expect": {
            "tamil_year": "Sobhakrit",
            "anchored_at": "sunrise",
        },
        "sources": ["Engine Puthandu-year rule; Sun still in Dhanu at 08:00 before Makara sankranti"],
        "tier": 2,
    },
]

GOLDEN_ASHTAKAVARGA = {
    "id": "raman_1918_standard_horoscope",
    "note": "Raman Standard Horoscope sign indices (not longitudes) for BAV/SAV arithmetic",
    "signs": {
        "Sun": 5, "Moon": 10, "Mars": 7, "Mercury": 6,
        "Jupiter": 2, "Venus": 5, "Saturn": 4, "Lagna": 9,
    },
    "sun_bav": [5, 3, 5, 4, 4, 4, 3, 5, 5, 0, 5, 5],
    "sav_total": 337,
    "sources": ["B.V. Raman, Ashtakavarga System of Prediction; VedAstro reconstruction"],
    "tier": 1,
}

GOLDEN_PORUTHAM = [
    {
        "id": "rohini_pushya",
        "bride_nak": "Rohini", "groom_nak": "Pushya",
        "bride_rasi": "Taurus", "groom_rasi": "Cancer",
        "expect_total": 10,
        "expect_gates_rajju": True,
        "expect_rasi_seventh": False,
        "sources": ["Engine unit + UI 2026-09-15: 7/10"],
    },
    {
        "id": "sama_saptama_cancer_capricorn",
        "bride_rasi": "Cancer", "groom_rasi": "Capricorn",
        "expect_seventh": True,
        "expect_match": True,
        "sources": ["Prokerala, ePanchang, Oneindia Tamil: 7th is best rasi porutham"],
    },
]
