"""Life-area house combinations (spec §3.5 / §3.16) as first-class rules."""

from __future__ import annotations

LIFE_AREAS = {
    "career": {
        "houses": [10, 6, 2, 11],
        "karakas": ["Saturn", "Sun", "Mercury"],
        "varga": "D10",
        "rule_id": "HOUSECOMBO_WEALTH_261011_001",
        "note": "Job vs business is a composition of 10th lord + Saturn/Sun, not a single planet slogan.",
    },
    "wealth": {
        "houses": [2, 11, 5, 9],
        "karakas": ["Jupiter", "Venus"],
        "varga": "D2",
        "rule_id": "DHANA_YOGA_001",
        "note": "2-11 and 5-9 lord association is the dhana yoga engine path.",
    },
    "marriage": {
        "houses": [2, 7, 11],
        "karakas": ["Venus", "Jupiter"],
        "varga": "D9",
        "rule_id": "HOUSECOMBO_MARRIAGE_2711_001",
        "note": "2-7-11 lords jointly, plus Chevvai comparison in matching context.",
    },
    "children": {
        "houses": [5],
        "karakas": ["Jupiter"],
        "varga": "D7",
        "rule_id": "AREA_CHILDREN_001",
        "note": "Traditional technique only; not a fertility/medical claim.",
    },
    "education": {
        "houses": [4, 5, 9],
        "karakas": ["Mercury", "Jupiter"],
        "varga": "D24",
        "rule_id": "AREA_EDUCATION_001",
    },
    "foreign_travel": {
        "houses": [3, 9, 12],
        "karakas": ["Rahu", "Moon"],
        "varga": "D1",
        "rule_id": "AREA_FOREIGN_TRAVEL_001",
        "note": "Short travel vs settlement must not be collapsed.",
    },
    "foreign_settlement": {
        "houses": [7, 9, 12],
        "karakas": ["Rahu"],
        "varga": "D1",
        "rule_id": "AREA_FOREIGN_SETTLE_001",
    },
    "parents": {
        "houses": [4, 9],
        "karakas": ["Moon", "Sun"],
        "varga": "D12",
        "rule_id": "AREA_PARENTS_001",
    },
    "spirituality": {
        "houses": [5, 9, 12],
        "karakas": ["Jupiter", "Ketu"],
        "varga": "D20",
        "rule_id": "AREA_SPIRIT_001",
    },
    "health": {
        "houses": [1, 6, 8],
        "karakas": ["Sun", "Moon", "Mars", "Saturn"],
        "varga": "D1",
        "rule_id": "AREA_HEALTH_001",
        "disclaimer": "Not medical advice. Never override professional care.",
    },
}
