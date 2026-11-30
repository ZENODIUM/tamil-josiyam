"""Muhurtham rule tables — event filters, Tara, Chandra, daily yogas.

Sources compared 2026-09-15 (see artifacts/muhurtham/research/):
1. Muhurta Chintamani (Rama Daivajna) — nakshatra natures; Sarvartha Siddhi
2. B.V. Raman, *Muhurtha* — tara, chandra, marriage nakshatras
3. Brihat Samhita (Varahamihira) — muhurta chapters (nature classes)
4. Kalaprakasika / later South-Indian muhurta compilations
5. Drik Panchang Amrit Siddhi + Sarvartha Siddhi methodology
6. Prokerala Amrit/Sarvartha Siddhi weekday tables
7. Shubh Panchang / Shubh Darshika weekday-nakshatra lists
8. Tamil panchangam practice (Tarabalam/Chandrabalam household use)
9. PanchangTime Rahu/Yama/Gulika eighths (inauspicious windows)
10. Tamil cultural month notes (Aadi/Margazhi) — community convention, not shastra

Where tables diverge, variants are stored. Default = Prokerala/Drik cluster.
"""

from __future__ import annotations

# remainder of (count from janma to day nak inclusive) % 9
# 0 is treated as 9th = Paramitra
TARA_NAMES = {
    1: ("Janma", False),
    2: ("Sampat", True),
    3: ("Vipat", False),
    4: ("Kshema", True),
    5: ("Pratyak", False),
    6: ("Sadhaka", True),
    7: ("Naidhana", False),
    8: ("Mitra", True),
    0: ("Paramitra", True),
}

# Houses from natal Moon considered strong for Chandrabalam (Raman majority).
CHANDRA_STRONG = {1, 3, 6, 7, 10, 11}
# Variant: some Tamil lists also allow 4 and 11 only; 8/12 never.

# Raman / Muhurta Chintamani nakshatra natures
FIXED_NAK = {"Rohini", "Uttara Phalguni", "Uttara Ashadha", "Uttara Bhadrapada"}
SOFT_NAK = {"Mrigashira", "Chitra", "Anuradha", "Revati"}
LIGHT_NAK = {"Ashwini", "Pushya", "Hasta"}
MOVABLE_NAK = {"Punarvasu", "Swati", "Shravana", "Dhanishta", "Shatabhisha"}
SHARP_NAK = {"Ardra", "Ashlesha", "Jyeshtha", "Mula"}
DREADFUL_NAK = {"Bharani", "Magha", "Purva Phalguni", "Purva Ashadha", "Purva Bhadrapada"}
MIXED_NAK = {"Krittika", "Vishakha"}

MARRIAGE_NAK = FIXED_NAK | SOFT_NAK
EDUCATION_NAK = LIGHT_NAK | {"Revati", "Punarvasu", "Rohini"}
TRAVEL_NAK = MOVABLE_NAK | LIGHT_NAK
GRIHA_PRAVESAM_NAK = FIXED_NAK | {"Rohini", "Uttara Phalguni", "Uttara Ashadha", "Uttara Bhadrapada", "Anuradha"}

# Amrita / Amrit Siddhi Yoga — Drik/Prokerala/Shubh Darshika agree.
# Monday is Mrigashira (NOT Revati — Revati is Friday).
AMRITA_SIDDHI = {
    6: "Hasta",        # Sunday
    0: "Mrigashira",   # Monday
    1: "Ashwini",      # Tuesday
    2: "Anuradha",     # Wednesday
    3: "Pushya",       # Thursday
    4: "Revati",       # Friday
    5: "Rohini",       # Saturday
}
AMRITA_SIDDHI_VARIANT_MONDAY_REVATI = "Revati"  # minority list; not default

# Sarvartha Siddhi — Prokerala + Shubh Panchang cluster (medium-high).
# Muhurta Chintamani recensions add Ashwini on Sunday (variant below).
SARVARTHA_SIDDHA = {
    6: {"Hasta", "Mula", "Uttara Phalguni", "Uttara Ashadha", "Uttara Bhadrapada", "Pushya", "Ashlesha"},
    0: {"Shravana", "Rohini", "Mrigashira", "Pushya", "Anuradha"},
    1: {"Ashwini", "Uttara Bhadrapada", "Krittika", "Ashlesha"},
    2: {"Rohini", "Anuradha", "Hasta", "Krittika", "Mrigashira"},
    3: {"Revati", "Anuradha", "Ashwini", "Punarvasu", "Pushya"},
    4: {"Revati", "Anuradha", "Ashwini", "Punarvasu", "Shravana"},
    5: {"Shravana", "Rohini", "Swati"},
}
SARVARTHA_SUNDAY_EXTRA_ASHWINI = {"Ashwini"}  # Muhurta Chintamani extra; not default

# Event-type rule sets (spec §3.11). Each is scored, not auto-forbidden except notes.
EVENT_RULES = {
    "marriage": {
        "prefer_nakshatra": sorted(MARRIAGE_NAK),
        "avoid_nakshatra": sorted(SHARP_NAK | DREADFUL_NAK),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": ["Aadi"],
        "prefer_months": ["Panguni", "Thai", "Vaikasi", "Avani"],
        "rule_id": "MUHURTHA_MARRIAGE_001",
        "source": "Raman Muhurtha; Tamil wedding-muhurtham practice",
        "confidence": "high",
        "notes": "Aadi avoidance is cultural convention in Tamil Nadu, not a single shastra verse.",
    },
    "griha_pravesam": {
        "prefer_nakshatra": sorted(GRIHA_PRAVESAM_NAK),
        "avoid_nakshatra": sorted(SHARP_NAK | {"Bharani", "Magha"}),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": ["Aadi", "Margazhi"],
        "prefer_months": ["Chithirai", "Vaikasi", "Thai"],
        "rule_id": "MUHURTHA_GRIHA_001",
        "source": "Raman Muhurtha house-entry; Tamil griha-pravesam lists",
        "confidence": "medium",
    },
    "namakaranam": {
        "prefer_nakshatra": sorted(LIGHT_NAK | SOFT_NAK | {"Punarvasu", "Shravana"}),
        "avoid_nakshatra": sorted(SHARP_NAK),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": [],
        "prefer_months": ["Chithirai", "Vaikasi", "Panguni"],
        "rule_id": "MUHURTHA_NAMAKARANAM_001",
        "source": "Namakarana muhurta chapters; Drik naming practice",
        "confidence": "medium",
    },
    "upanayanam": {
        "prefer_nakshatra": sorted(FIXED_NAK | LIGHT_NAK | {"Punarvasu", "Shravana"}),
        "avoid_nakshatra": sorted(SHARP_NAK | DREADFUL_NAK),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": ["Aadi"],
        "prefer_months": ["Thai", "Chithirai", "Vaikasi"],
        "rule_id": "MUHURTHA_UPANAYANA_001",
        "source": "Raman Muhurtha upanayana",
        "confidence": "medium",
    },
    "education": {
        "prefer_nakshatra": sorted(EDUCATION_NAK),
        "avoid_nakshatra": sorted(DREADFUL_NAK),
        "avoid_rikta": False,
        "avoid_vishti": True,
        "cultural_avoid_months": [],
        "prefer_months": ["Avani", "Thai", "Chithirai"],
        "rule_id": "MUHURTHA_EDUCATION_001",
        "source": "Vidyarambha muhurta lists",
        "confidence": "medium",
    },
    "travel": {
        "prefer_nakshatra": sorted(TRAVEL_NAK),
        "avoid_nakshatra": sorted({"Bharani"}),
        "avoid_rikta": False,
        "avoid_vishti": True,
        "cultural_avoid_months": [],
        "prefer_months": [],
        "rule_id": "MUHURTHA_TRAVEL_001",
        "source": "Raman Muhurtha journeys; Tarabalam personal overlay",
        "confidence": "medium",
    },
    "business": {
        "prefer_nakshatra": sorted(FIXED_NAK | LIGHT_NAK | {"Dhanishta", "Shravana"}),
        "avoid_nakshatra": sorted(SHARP_NAK),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": [],
        "prefer_months": ["Thai", "Chithirai"],
        "rule_id": "MUHURTHA_BUSINESS_001",
        "source": "Raman Muhurtha trade/shop opening",
        "confidence": "medium",
    },
    "vehicle": {
        "prefer_nakshatra": sorted(FIXED_NAK | {"Ashwini", "Hasta", "Pushya", "Revati", "Shravana"}),
        "avoid_nakshatra": sorted(SHARP_NAK),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": [],
        "prefer_months": [],
        "rule_id": "MUHURTHA_VEHICLE_001",
        "source": "Later muhurta lists for vahana; Ashwini favoured (horse/healers)",
        "confidence": "medium",
    },
    "seemantham": {
        "prefer_nakshatra": sorted(SOFT_NAK | FIXED_NAK | LIGHT_NAK),
        "avoid_nakshatra": sorted(SHARP_NAK | DREADFUL_NAK),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": ["Aadi"],
        "prefer_months": [],
        "rule_id": "MUHURTHA_SEEMANTHAM_001",
        "source": "Raman Muhurtha seemanta; Tamil seemantham practice",
        "confidence": "medium",
    },
    "ear_piercing": {
        "prefer_nakshatra": sorted(LIGHT_NAK | SOFT_NAK),
        "avoid_nakshatra": sorted(SHARP_NAK),
        "avoid_rikta": True,
        "avoid_vishti": True,
        "cultural_avoid_months": [],
        "prefer_months": [],
        "rule_id": "MUHURTHA_KARNAVEDHA_001",
        "source": "Karnavedha muhurta lists",
        "confidence": "low",
    },
    "religious": {
        "prefer_nakshatra": sorted(FIXED_NAK | LIGHT_NAK | {"Shravana", "Punarvasu", "Revati"}),
        "avoid_nakshatra": sorted(SHARP_NAK),
        "avoid_rikta": False,
        "avoid_vishti": True,
        "cultural_avoid_months": [],
        "prefer_months": ["Margazhi", "Karthigai", "Panguni"],
        "rule_id": "MUHURTHA_RELIGIOUS_001",
        "source": "Temple/vrata muhurta practice; Margazhi labelled cultural devotion month",
        "confidence": "medium",
    },
}

assert set(AMRITA_SIDDHI) == {0, 1, 2, 3, 4, 5, 6}
assert set(SARVARTHA_SIDDHA) == {0, 1, 2, 3, 4, 5, 6}
