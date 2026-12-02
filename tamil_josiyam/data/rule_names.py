"""Display names for rule ids, so the UI never shows ids like RAJA_YOGA_001.

The ids stay in the engine and in the copy for AI text, where they work as
citations. Everything a person reads uses these names instead.
"""

from __future__ import annotations

RULE_NAMES: dict[str, tuple[str, str]] = {
    # yogas
    "RAJA_YOGA_001": ("Raja yoga", "ராஜ யோகம்"),
    "DHARMA_KARMADHIPATI_001": ("Dharma Karmadhipati yoga", "தர்ம கர்மாதிபதி யோகம்"),
    "DHANA_YOGA_001": ("Dhana yoga (wealth)", "தன யோகம்"),
    "GAJA_KESARI_001": ("Gaja Kesari yoga", "கஜ கேசரி யோகம்"),
    "BUDHA_ADITYA_001": ("Budha Aditya yoga", "புத ஆதித்ய யோகம்"),
    "CHANDRA_MANGALA_001": ("Chandra Mangala yoga", "சந்திர மங்கள யோகம்"),
    "NEECHA_BHANGA_001": ("Neecha Bhanga (weakness cancelled)", "நீச பங்கம்"),
    "VIPARITA_RAJA_001": ("Viparita Raja yoga", "விபரீத ராஜ யோகம்"),
    "LAKSHMI_YOGA_001": ("Lakshmi yoga", "லட்சுமி யோகம்"),
    "ADHI_YOGA_001": ("Adhi yoga", "அதி யோகம்"),
    "PARIVARTANA_001": ("Parivartana (sign exchange)", "பரிவர்த்தனை யோகம்"),
    "RAJAYOGA_BHANGA_001": ("Raja yoga weakened", "ராஜ யோக பங்கம்"),
    # doshas
    "CHEVVAI_DOSHA_001": ("Chevvai dosham", "செவ்வாய் தோஷம்"),
    "CHEVVAI_FROM_MOON_001": ("Chevvai dosham from the Moon", "சந்திரனிலிருந்து செவ்வாய் தோஷம்"),
    "KALASARPA_001": ("Kala Sarpa dosham", "கால சர்ப்ப தோஷம்"),
    "PITRU_DOSHA_001": ("Pitru dosham", "பித்ரு தோஷம்"),
    # ten star checks
    "PORUTHAM_DINA_001": ("Dina porutham", "தினப் பொருத்தம்"),
    "PORUTHAM_GANA_001": ("Gana porutham", "கணப் பொருத்தம்"),
    "PORUTHAM_MAHENDRA_001": ("Mahendra porutham", "மகேந்திரப் பொருத்தம்"),
    "PORUTHAM_STHREE_DEERGHA_001": ("Sthree Deergha porutham", "ஸ்திரீ தீர்க்கப் பொருத்தம்"),
    "PORUTHAM_YONI_001": ("Yoni porutham", "யோனிப் பொருத்தம்"),
    "PORUTHAM_RASI_001": ("Rasi porutham", "ராசிப் பொருத்தம்"),
    "PORUTHAM_RASI_ADHIPATHI_001": ("Rasi Adhipathi porutham", "ராசி அதிபதிப் பொருத்தம்"),
    "PORUTHAM_VASYA_001": ("Vasya porutham", "வசியப் பொருத்தம்"),
    "PORUTHAM_RAJJU_001": ("Rajju porutham", "ரஜ்ஜுப் பொருத்தம்"),
    "PORUTHAM_VEDHA_001": ("Vedha porutham", "வேதைப் பொருத்தம்"),
    "PORUTHAM_NADI_001": ("Nadi porutham", "நாடிப் பொருத்தம்"),
    # full chart marriage checks
    "MATCH_CHEVVAI_SAMYAM_001": ("Chevvai dosham in both charts", "இருவரின் செவ்வாய் தோஷம்"),
    "MATCH_NAGA_001": ("Rahu Ketu dosham in both charts", "இருவரின் ராகு கேது தோஷம்"),
    "BJ_STAR_NATURE_001": ("Nature from the birth star", "நட்சத்திர இயல்பு"),
    "BJ_MOON_SIGN_001": ("Nature from the Moon sign", "சந்திர ராசி இயல்பு"),
    "BJ_LIVELIHOOD_001": ("Kinds of work from the chart", "ஜாதகம் காட்டும் தொழில் வகை"),
    "BJ_PLANET_THINGS_001": ("Your planets' colour, day and direction", "கிரகங்களின் நிறம், கிழமை, திசை"),
    "BHAVA_JUDGEMENT_001": ("Reading a life area (house)", "பாவ பலன் கணிப்பு"),
    "BHAVA_TIMING_001": ("When a life area comes alive", "பாவ பலன் வரும் காலம்"),
    "MATCH_PAPA_SAMYAM_001": ("Papa samyam (balance of hard planets)", "பாப சாம்யம்"),
    "MATCH_DASA_SANDHI_001": ("Dasa sandhi (periods changing together)", "தசா சந்தி"),
    "MATCH_MARRIAGE_HOUSES_001": ("Marriage house blemishes", "திருமண பாவக் குறைகள்"),
    # good dates
    "MUHURTHA_RAHUKALAM_001": ("Rahu Kalam", "ராகு காலம்"),
    # houses, periods, transits
    "HOUSECOMBO_MARRIAGE_2711_001": ("Marriage houses 2, 7 and 11", "திருமண பாவங்கள் 2, 7, 11"),
    "HOUSECOMBO_WEALTH_261011_001": ("Income houses 2, 6, 10 and 11", "வருமான பாவங்கள் 2, 6, 10, 11"),
    "AREA_CHILDREN_001": ("Children", "பிள்ளைகள்"),
    "AREA_EDUCATION_001": ("Education", "கல்வி"),
    "AREA_FOREIGN_TRAVEL_001": ("Travel abroad", "வெளிநாட்டுப் பயணம்"),
    "AREA_FOREIGN_SETTLE_001": ("Settling abroad", "வெளிநாட்டில் குடியேற்றம்"),
    "AREA_PARENTS_001": ("Parents", "பெற்றோர்"),
    "AREA_SPIRIT_001": ("Spiritual life", "ஆன்மிக வாழ்க்கை"),
    "AREA_HEALTH_001": ("Health", "உடல்நலம்"),
    "DASA_VIMSHOTTARI_001": ("Vimshottari dasa", "விம்சோத்தரி திசை"),
    "PANCHANGA_TITHI_001": ("Tithi (lunar day)", "திதி"),
    "SADE_SATI_001": ("Sade Sati (Ezharai Sani)", "ஏழரை சனி"),
    "ASHTAMA_SANI_001": ("Ashtama Sani", "அஷ்டம சனி"),
    "ARDHA_ASHTAMA_SANI_001": ("Ardha Ashtama Sani", "அர்த்தாஷ்டம சனி"),
}


def rule_name(rule_id: str, lang: str = "en") -> str:
    """Readable name; falls back to a tidied id (never the raw '_001' form)."""
    pair = RULE_NAMES.get(rule_id)
    if pair:
        return pair[1] if lang == "ta" else pair[0]
    base = rule_id.rsplit("_", 1)[0] if rule_id[-3:].isdigit() else rule_id
    return base.replace("_", " ").title()
