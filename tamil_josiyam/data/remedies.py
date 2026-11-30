"""Pariharam knowledge graph (planet → deity → Tamil Navagraha temple).

Each edge carries a rule_id. Gemstone suggestions MUST go through functional
benefic/malefic checks in the engine — this table is association only.

Temples: traditional Kumbakonam–Thanjavur–Karaikal Navagraha circuit
(HR&CE / temple sites, accessed 2026-09-15). Distances are approximate
road km from Kumbakonam, not ritual authority.
"""

from __future__ import annotations

NAVAGRAHA_CIRCUIT = [
    "Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn", "Rahu", "Ketu",
]

# Approximate road km from Kumbakonam (Tier 2 travel guides; not a shastra fact).
KM_FROM_KUMBAKONAM = {
    "Sun": 15,       # Suryanar Kovil / Aduthurai
    "Moon": 18,      # Thingalur
    "Mars": 25,      # Vaitheeswaran Kovil
    "Mercury": 48,   # Thiruvenkadu
    "Jupiter": 16,   # Alangudi
    "Venus": 18,     # Kanjanur
    "Saturn": 55,    # Thirunallar (Karaikal)
    "Rahu": 8,       # Thirunageswaram
    "Ketu": 55,      # Keezhperumpallam
}

NAVAGRAHA_GRAPH = {
    "Sun": {
        "deity": "Surya / Shiva as Suryanar",
        "deity_ta": "சூரியன் / சூரியனார்",
        "temple": "Suryanar Kovil",
        "place": "Aduthurai, near Kumbakonam",
        "mantra": "Om Suryaya Namah",
        "charity": "Wheat, jaggery, copper",
        "offering": "Wheat, red flowers, jaggery; Sunday worship",
        "fasting": "Sunday",
        "yantra": "Surya yantra",
        "gem": "Ruby (Manikya)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Sun"],
        "rule_id": "PARIHARA_SUN_001",
    },
    "Moon": {
        "deity": "Chandra / Shiva",
        "deity_ta": "சந்திரன் / கைலாசநாதர்",
        "temple": "Kailasanathar Temple, Thingalur",
        "place": "Thingalur",
        "mantra": "Om Chandraya Namah",
        "charity": "Rice, milk, white cloth",
        "offering": "Raw rice, milk, white cloth; Monday worship",
        "fasting": "Monday",
        "yantra": "Chandra yantra",
        "gem": "Pearl (Moti)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Moon"],
        "rule_id": "PARIHARA_MOON_001",
    },
    "Mars": {
        "deity": "Angaraka / Murugan / Vaitheeswaran",
        "deity_ta": "செவ்வாய் / வைத்தியநாதர்",
        "temple": "Vaitheeswaran Kovil",
        "place": "Vaitheeswaran Kovil",
        "mantra": "Om Angarakaya Namah",
        "charity": "Red lentils, jaggery, copper",
        "offering": "Tuvarai (toor dal), red cloth; Tuesday worship",
        "fasting": "Tuesday",
        "yantra": "Mangala yantra",
        "gem": "Red Coral (Moonga)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Mars"],
        "rule_id": "PARIHARA_MARS_001",
    },
    "Mercury": {
        "deity": "Budha / Shiva as Swetaranyeswarar",
        "deity_ta": "புதன் / சுவேதாரண்யேஸ்வரர்",
        "temple": "Swetaranyeswarar Temple, Thiruvenkadu",
        "place": "Thiruvenkadu",
        "mantra": "Om Budhaya Namah",
        "charity": "Green gram, green cloth",
        "offering": "Green gram, green cloth; Wednesday worship",
        "fasting": "Wednesday",
        "yantra": "Budha yantra",
        "gem": "Emerald (Panna)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Mercury"],
        "rule_id": "PARIHARA_MERCURY_001",
    },
    "Jupiter": {
        "deity": "Guru / Dakshinamurthy / Apatsahayesvarar",
        "deity_ta": "குரு / ஆபத்சகாயேஸ்வரர்",
        "temple": "Apatsahayesvarar Temple, Alangudi",
        "place": "Alangudi (Kumbakonam area Guru sthalam)",
        "mantra": "Om Gurave Namah",
        "charity": "Chana, yellow cloth, turmeric",
        "offering": "Chana dal, yellow cloth, turmeric; Thursday worship",
        "fasting": "Thursday",
        "yantra": "Guru yantra",
        "gem": "Yellow Sapphire (Pukhraj)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Jupiter"],
        "rule_id": "PARIHARA_JUPITER_001",
    },
    "Venus": {
        "deity": "Shukra / Agneeswarar",
        "deity_ta": "சுக்கிரன் / அக்னீஸ்வரர்",
        "temple": "Agneeswarar Temple, Kanjanur",
        "place": "Kanjanur",
        "mantra": "Om Shukraya Namah",
        "charity": "White rice, curd, white cloth",
        "offering": "White rice, curd, white cloth; Friday worship",
        "fasting": "Friday",
        "yantra": "Shukra yantra",
        "gem": "Diamond (Heera)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Venus"],
        "rule_id": "PARIHARA_VENUS_001",
    },
    "Saturn": {
        "deity": "Shani / Darbharanyeswarar / Shaneeswara",
        "deity_ta": "சனி / தர்பாரண்யேஸ்வரர் / சனீஸ்வரர்",
        "temple": "Thirunallar Shaneeswarar Temple",
        "place": "Thirunallar, Karaikal",
        "mantra": "Om Shanaischaraya Namah",
        "charity": "Black sesame, iron, dark cloth",
        "offering": "Ellu (black sesame), dark cloth, oil lamp; Saturday worship",
        "fasting": "Saturday",
        "yantra": "Shani yantra",
        "gem": "Blue Sapphire (Neelam)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Saturn"],
        "rule_id": "PARIHARA_SATURN_001",
    },
    "Rahu": {
        "deity": "Rahu / Naganatha Swamy",
        "deity_ta": "ராகு / நாகநாத சுவாமி",
        "temple": "Thirunageswaram Rahu Sthalam",
        "place": "Thirunageswaram",
        "mantra": "Om Rahave Namah",
        "charity": "Urad dal, blue/black cloth",
        "offering": "Urad dal, blue/black cloth; Rahu kalam worship",
        "fasting": "Saturday / Rahu kalam worship",
        "yantra": "Rahu yantra",
        "gem": "Hessonite (Gomed)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Rahu"],
        "rule_id": "PARIHARA_RAHU_001",
    },
    "Ketu": {
        "deity": "Ketu / Naganatha / Kethu",
        "deity_ta": "கேது / நாகநாதர்",
        "temple": "Keezhperumpallam Naganatha Swamy",
        "place": "Keezhperumpallam",
        "mantra": "Om Ketave Namah",
        "charity": "Horse gram, multi-colour cloth",
        "offering": "Kollu (horse gram), multi-colour cloth",
        "fasting": "Tuesday / Ketu hora",
        "yantra": "Ketu yantra",
        "gem": "Cat's Eye (Lehsunia)",
        "km_from_kumbakonam": KM_FROM_KUMBAKONAM["Ketu"],
        "rule_id": "PARIHARA_KETU_001",
    },
}

GEMSTONE_CAVEAT = (
    "Gemstones are optional traditional practice, not a guaranteed fix. "
    "Costly purchases should be a personal choice. This engine will not "
    "recommend a gem for a planet that is a functional malefic for the Lagna."
)

assert list(NAVAGRAHA_GRAPH) == NAVAGRAHA_CIRCUIT
assert set(KM_FROM_KUMBAKONAM) == set(NAVAGRAHA_CIRCUIT)
