"""Versioned Tamil porutham engine (nakshatra matching + full-jathaga extras)."""

from __future__ import annotations

from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN, VEDHA_PAIRS, VEDHA_TRIPLE, yoni_relation
from tamil_josiyam.data.planets import NATURAL_FRIENDS, NATURAL_ENEMIES, SIGN_LORDS
from tamil_josiyam.data.porutham_tables import (
    PORUTHAM_SCHEMAS, DINA_REMAINDERS_GOOD, DINA_COUNTS_TAMIL_EXTRA,
    MAHENDRA_COUNTS, STHREE_DEERGHA_MIN_DEFAULT, RAMAN_VASYA, TAMIL_VASYA, WEIGHT_PROFILES,
    count_nakshatras, count_rasis,
)
from tamil_josiyam.data.rasis import RASI_BY_EN
from tamil_josiyam.engine.dosha import detect_chevvai
from tamil_josiyam.schema import RuleFiring


def _dina(bride: str, groom: str, mode: str = "raman_remainder") -> dict:
    c = count_nakshatras(bride, groom)
    rem = c % 9
    if mode == "raman_remainder":
        ok = rem in DINA_REMAINDERS_GOOD
        return {"count": c, "remainder": rem, "match": ok, "mode": mode}
    ok = c in DINA_COUNTS_TAMIL_EXTRA
    return {"count": c, "remainder": rem, "match": ok, "mode": mode}


def _gana(b: str, g: str) -> dict:
    gb, gg = NAKSHATRA_BY_EN[b]["gana"], NAKSHATRA_BY_EN[g]["gana"]
    if gb == gg:
        return {"bride": gb, "groom": gg, "match": True, "grade": "same"}
    if {gb, gg} == {"Deva", "Manushya"}:
        return {"bride": gb, "groom": gg, "match": True, "grade": "deva_manushya"}
    return {"bride": gb, "groom": gg, "match": False, "grade": "rakshasa_mix"}


def _mahendra(b: str, g: str) -> dict:
    c = count_nakshatras(b, g)
    return {"count": c, "match": c in MAHENDRA_COUNTS}


def _sthree(b: str, g: str, minimum: int = STHREE_DEERGHA_MIN_DEFAULT) -> dict:
    c = count_nakshatras(b, g)
    return {"count": c, "minimum": minimum, "match": c >= minimum}


def _yoni(b: str, g: str) -> dict:
    yb, yg = NAKSHATRA_BY_EN[b]["yoni"], NAKSHATRA_BY_EN[g]["yoni"]
    rel = yoni_relation(yb, yg)
    match = rel in {"same", "neutral"}
    if rel == "enemy":
        match = False
    return {"bride": yb, "groom": yg, "relation": rel, "match": match}


def _rajju(b: str, g: str) -> dict:
    rb, rg = NAKSHATRA_BY_EN[b]["rajju"], NAKSHATRA_BY_EN[g]["rajju"]
    return {"bride": rb, "groom": rg, "match": rb != rg, "gate": True}


def _vedha(b: str, g: str, include_triple: bool = True) -> dict:
    pair = tuple(sorted((b, g)))
    pairs = {tuple(sorted(p)) for p in VEDHA_PAIRS}
    hit = pair in pairs
    if include_triple and b in VEDHA_TRIPLE and g in VEDHA_TRIPLE and b != g:
        hit = True
    return {"match": not hit, "vedha_pair": hit, "gate": True}


def _nadi(b: str, g: str) -> dict:
    nb, ng = NAKSHATRA_BY_EN[b]["nadi"], NAKSHATRA_BY_EN[g]["nadi"]
    return {"bride": nb, "groom": ng, "match": nb != ng,
            "note": "Nadi Porutham is a marriage factor, not Nadi Jothidam."}


def _rasi(br: str, gr: str, mode: str = "shashtashtama_only") -> dict:
    """Tamil Rasi Porutham.

    Default: only 6/8 (shashtashtaka) fails. Sama-saptama (7th) is a *match*
    and is widely called the best rasi pairing (Prokerala, ePanchang, Oneindia Tamil).
    Variants: `prokerala_6_8_12` also fails 12th; `dwirdwadasa` also fails 2/12.
    """
    c = count_rasis(br, gr)
    c_rev = count_rasis(gr, br)
    shashtashtama = c in {6, 8}
    seventh = c == 7
    dwirdwadasa = c in {2, 12}
    if mode == "prokerala_6_8_12":
        fail = c in {6, 8, 12}
    elif mode == "dwirdwadasa":
        fail = shashtashtama or dwirdwadasa
    else:
        fail = shashtashtama
    grade = "sama_saptama" if seventh else ("dosha" if fail else "ok")
    return {
        "count_from_bride": c,
        "count_from_groom": c_rev,
        "shashtashtama": shashtashtama,
        "seventh": seventh,
        "sama_saptama": seventh,
        "dwirdwadasa": dwirdwadasa,
        "match": not fail,
        "grade": grade,
        "mode": mode,
        "gate": shashtashtama,
        "note": "7th (sama-saptama) is a match; 6/8 is the dosha. 12th and 2/12 are variants, not the default fail set.",
    }


def _adhipathi(br: str, gr: str) -> dict:
    lb, lg = SIGN_LORDS[br], SIGN_LORDS[gr]
    if lb == lg:
        return {"lords": [lb, lg], "match": True, "relation": "same"}
    if lg in NATURAL_FRIENDS.get(lb, []) or lb in NATURAL_FRIENDS.get(lg, []):
        return {"lords": [lb, lg], "match": True, "relation": "friends"}
    if lg in NATURAL_ENEMIES.get(lb, []) and lb in NATURAL_ENEMIES.get(lg, []):
        return {"lords": [lb, lg], "match": False, "relation": "enemies"}
    return {"lords": [lb, lg], "match": True, "relation": "neutral_or_mixed"}


def _vasya(br: str, gr: str, table: str = "raman") -> dict:
    src = TAMIL_VASYA if table == "tamil" else RAMAN_VASYA
    ok = gr in src.get(br, []) or br in src.get(gr, []) or br == gr
    return {
        "match": ok,
        "table": "tamil_vasya" if table == "tamil" else "raman_vasya",
        "variant_note": "Tamil/Prokerala vasya differs on Libra (Virgo) and Scorpio (Virgo). Default is Raman.",
    }


def match_porutham(
    bride_nak: str,
    groom_nak: str,
    bride_rasi: str | None = None,
    groom_rasi: str | None = None,
    schema: str = "tamil_10_standard_v1",
    dina_mode: str = "raman_remainder",
    rasi_mode: str = "shashtashtama_only",
    vasya_table: str = "raman",
    profile: str = "marriage",
    bride_chart: dict | None = None,
    groom_chart: dict | None = None,
) -> dict:
    if bride_rasi is None:
        # Nakshatra spans rasis; Moon rasi should be supplied. Infer from nak start if needed.
        from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN as N
        from tamil_josiyam.data.rasis import rasi_from_longitude
        bride_rasi = rasi_from_longitude(N[bride_nak]["start_deg"] + 6.6)["en"]
        groom_rasi = rasi_from_longitude(N[groom_nak]["start_deg"] + 6.6)["en"]

    factors = {
        "dina": {**_dina(bride_nak, groom_nak, dina_mode), "rule_id": "PORUTHAM_DINA_001"},
        "gana": {**_gana(bride_nak, groom_nak), "rule_id": "PORUTHAM_GANA_001"},
        "mahendra": {**_mahendra(bride_nak, groom_nak), "rule_id": "PORUTHAM_MAHENDRA_001"},
        "sthree_deergha": {**_sthree(bride_nak, groom_nak), "rule_id": "PORUTHAM_STHREE_DEERGHA_001"},
        "yoni": {**_yoni(bride_nak, groom_nak), "rule_id": "PORUTHAM_YONI_001"},
        "rasi": {**_rasi(bride_rasi, groom_rasi, rasi_mode), "rule_id": "PORUTHAM_RASI_001"},
        "rasi_adhipathi": {**_adhipathi(bride_rasi, groom_rasi), "rule_id": "PORUTHAM_RASI_ADHIPATHI_001"},
        "vasya": {**_vasya(bride_rasi, groom_rasi, vasya_table), "rule_id": "PORUTHAM_VASYA_001"},
        "rajju": {**_rajju(bride_nak, groom_nak), "rule_id": "PORUTHAM_RAJJU_001"},
        "vedha": {**_vedha(bride_nak, groom_nak), "rule_id": "PORUTHAM_VEDHA_001"},
        "nadi": {**_nadi(bride_nak, groom_nak), "rule_id": "PORUTHAM_NADI_001"},
        "shashtashtama_flag": {
            "match": not _rasi(bride_rasi, groom_rasi)["shashtashtama"],
            "shashtashtama": _rasi(bride_rasi, groom_rasi)["shashtashtama"],
        },
    }
    keys = PORUTHAM_SCHEMAS[schema]
    passed = sum(1 for k in keys if factors[k]["match"])
    weights = WEIGHT_PROFILES.get(profile, WEIGHT_PROFILES["marriage"])
    score = 0.0
    wsum = 0.0
    for k in keys:
        w = weights.get(k, 1.0)
        wsum += w
        score += w * (1.0 if factors[k]["match"] else 0.0)
    weighted = score / wsum if wsum else 0.0

    extras = {}
    if bride_chart and groom_chart:
        cb = detect_chevvai(bride_chart)
        cg = detect_chevvai(groom_chart)
        extras["chevvai"] = {
            "bride_active": cb["active"],
            "groom_active": cg["active"],
            "mutual_cancel": cb["present_from_lagna"] and cg["present_from_lagna"],
            "note": "Mutual Manglik is a traditional cancellation in matching context.",
        }
        extras["lagna_pair"] = {
            "bride": bride_chart["lagna"]["rasi"],
            "groom": groom_chart["lagna"]["rasi"],
        }
        extras["navamsa_note"] = "Compare D9 in the Jathaga-matching tier; not folded into the 10-point score."

    gates = {
        "rajju_ok": factors["rajju"]["match"],
        "vedha_ok": factors["vedha"]["match"],
        "shashtashtama": factors["rasi"]["shashtashtama"],
    }
    return {
        "schema": schema,
        "profile": profile,
        "bride": {"nakshatra": bride_nak, "rasi": bride_rasi},
        "groom": {"nakshatra": groom_nak, "rasi": groom_rasi},
        "factors": factors,
        "passed": passed,
        "total": len(keys),
        "weighted_ratio": weighted,
        "gates": gates,
        "tier_note": "This is nakshatra/porutham matching. Full Jathaga matching is a separate deeper tier.",
        "nadi_vs_nadi_jothidam": "Nadi Porutham ≠ Nadi Jothidam / Olai Chuvadi.",
        "extras": extras,
        "firings": [
            RuleFiring(factors[k]["rule_id"], factors[k]["match"], factors[k]).__dict__
            for k in keys if "rule_id" in factors[k]
        ],
    }
