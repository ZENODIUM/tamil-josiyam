"""Namakaranam syllables — 27 × 4 padas.

Default table: Drik Panchang Swar Siddhanta / common South-Indian panchangam
akshara list. Tamil panchangams sometimes print slightly different letters
(especially Krittika, Ardra, Hasta). Variants are surfaced in the UI.

This module lives in the Related Tamil systems branch for naming practice,
but the syllable table is a deterministic lookup from janma nakshatra+pada.
"""

from __future__ import annotations

# English IAST-ish keys plus Tamil letters
PADA_SYLLABLES = [
    [("Chu", "சு"), ("Che", "சே"), ("Cho", "சோ"), ("La", "ல")],           # Ashwini
    [("Li", "லி"), ("Lu", "லு"), ("Le", "லே"), ("Lo", "லோ")],             # Bharani
    [("A", "அ"), ("I", "இ"), ("U", "உ"), ("E", "எ")],                     # Krittika
    [("O", "ஒ"), ("Va", "வா"), ("Vi", "வி"), ("Vu", "வு")],               # Rohini
    [("Ve", "வே"), ("Vo", "வோ"), ("Ka", "க"), ("Ki", "கி")],             # Mrigashira
    [("Ku", "கு"), ("Gha", "க"), ("Nga", "ங"), ("Chha", "ச")],            # Ardra
    [("Ke", "கே"), ("Ko", "கோ"), ("Ha", "ஹ"), ("Hi", "ஹி")],             # Punarvasu
    [("Hu", "ஹு"), ("He", "ஹே"), ("Ho", "ஹோ"), ("Da", "ட")],             # Pushya
    [("Di", "டி"), ("Du", "டு"), ("De", "டே"), ("Do", "டோ")],             # Ashlesha
    [("Ma", "ம"), ("Mi", "மி"), ("Mu", "மு"), ("Me", "மே")],             # Magha
    [("Mo", "மோ"), ("Ta", "ட"), ("Ti", "டி"), ("Tu", "டு")],             # Purva Phalguni
    [("Te", "தே"), ("To", "தோ"), ("Pa", "ப"), ("Pi", "பி")],             # Uttara Phalguni
    [("Pu", "பு"), ("Sha", "ஷ"), ("Na", "ந"), ("Tha", "த")],             # Hasta
    [("Pe", "பே"), ("Po", "போ"), ("Ra", "ர"), ("Ri", "ரி")],             # Chitra
    [("Ru", "ரு"), ("Re", "ரே"), ("Ro", "ரோ"), ("Ta", "த")],             # Swati
    [("Ti", "தி"), ("Tu", "து"), ("Te", "தே"), ("To", "தோ")],             # Vishakha
    [("Na", "ந"), ("Ni", "நி"), ("Nu", "நு"), ("Ne", "நே")],             # Anuradha
    [("No", "நோ"), ("Ya", "ய"), ("Yi", "யி"), ("Yu", "யு")],             # Jyeshtha
    [("Ye", "யே"), ("Yo", "யோ"), ("Bha", "ப"), ("Bhi", "பி")],           # Mula
    [("Bhu", "பு"), ("Dha", "த"), ("Pha", "ப"), ("Dha2", "த")],          # Purva Ashadha
    [("Be", "பே"), ("Bo", "போ"), ("Ja", "ஜ"), ("Ji", "ஜி")],             # Uttara Ashadha
    [("Ju", "ஜு"), ("Je", "ஜே"), ("Jo", "ஜோ"), ("Gha", "க")],            # Shravana
    [("Ga", "க"), ("Gi", "கி"), ("Gu", "கு"), ("Ge", "கே")],             # Dhanishta
    [("Go", "கோ"), ("Sa", "ச"), ("Si", "சி"), ("Su", "சு")],             # Shatabhisha
    [("Se", "சே"), ("So", "சோ"), ("Da", "த"), ("Di", "தி")],             # Purva Bhadrapada
    [("Du", "து"), ("Tha", "த"), ("Jha", "ஜ"), ("Nya", "ஞ")],            # Uttara Bhadrapada
    [("De", "தே"), ("Do", "தோ"), ("Cha", "ச"), ("Chi", "சி")],           # Revati
]


# Tempora / some Tamil panchangams print neighbouring akshara for the same pada.
# Stored as variants, never silently substituted for the Drik default.
TEMPORA_PADA_VARIANTS = {
    20: [("Bhe", "பே"), ("Bo", "போ"), ("Ja", "ஜ"), ("Ji", "ஜி")],  # Uttara Ashadha: Be vs Bhe
    2: [("A", "அ"), ("Ee", "ஈ"), ("U", "உ"), ("Ea", "ஏ")],     # Krittika vowel spellings
    12: [("Pu", "பு"), ("Sha", "ஷ"), ("Na", "ந"), ("Dha", "த")],  # Hasta 4th Tha/Dha
}


def syllables_for(nakshatra_index: int, pada: int) -> dict:
    row = PADA_SYLLABLES[nakshatra_index]
    en, ta = row[pada - 1]
    variant_row = TEMPORA_PADA_VARIANTS.get(nakshatra_index)
    variant = None
    if variant_row:
        ven, vta = variant_row[pada - 1]
        if (ven, vta) != (en, ta):
            variant = {"latin": ven, "tamil": vta, "table": "tempora_neighbour"}
    return {
        "pada": pada,
        "latin": en,
        "tamil": ta,
        "all_padas": [{"pada": i + 1, "latin": r[0], "tamil": r[1]} for i, r in enumerate(row)],
        "variant": variant,
        "table": "drik_swar_siddhanta_v1",
        "variant_note": "Tamil publishers sometimes list a neighbouring letter for the same pada; treat this as the common Drik/Sanskrit-panchangam table, not the only regional table. Uttara Ashadha pada 1 is Be (Drik) vs Bhe (Tempora).",
    }
