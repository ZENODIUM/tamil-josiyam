"""Build a copy-paste prompt for any external chatbot.

The prompt freezes engine numbers and cited rules. The receiving model is told
not to invent longitudes, scores, or dates, and never to fabricate a Nadi leaf.
It includes an easy-English portrait. It does not dump the full glossary.
"""

from __future__ import annotations

import json
from datetime import date, datetime
from typing import Any

from tamil_josiyam.data.rules_catalog import RULES
from tamil_josiyam.engine.characteristics import (
    dignity_rows, house_lord_says, lagna_says, nak_label, nakshatra_says,
    planet_label, rasi_label, yoga_paragraphs,
)
from tamil_josiyam.engine.explainer import DISCLAIMER_EN, DISCLAIMER_TA
from tamil_josiyam.engine.portrait import build_portrait


def _jsonable(obj: Any) -> Any:
    if isinstance(obj, dict):
        return {str(k): _jsonable(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [_jsonable(v) for v in obj]
    if isinstance(obj, (datetime, date)):
        return obj.isoformat()
    if isinstance(obj, bool) or obj is None:
        return obj
    if isinstance(obj, (int, float, str)):
        return obj
    return str(obj)


def _rule_block(rid: str) -> str:
    r = RULES.get(rid)
    if not r:
        return f"- {rid}: (not in catalog)"
    lines = [
        f"- {r.rule_id} [{r.domain} / {r.tradition} / confidence {r.confidence}]",
        f"  Conditions: {'; '.join(r.conditions)}",
        f"  Interpretation: {r.interpretation}",
        f"  Source: {r.source} — {r.source_passage}",
    ]
    if r.exceptions:
        lines.append(f"  Exceptions: {'; '.join(r.exceptions)}")
    if r.cancellation_conditions:
        lines.append(f"  Cancellation: {'; '.join(r.cancellation_conditions)}")
    if r.notes:
        lines.append(f"  Notes: {r.notes}")
    return "\n".join(lines)


def build_chat_prompt(
    report: dict,
    lang: str = "en",
    extra: dict | None = None,
) -> str:
    extra = extra or {}
    ch = report["chart"]
    person = ch["person"]
    settings = ch["settings"]
    ta = lang == "ta"
    disclaimer = DISCLAIMER_TA if ta else DISCLAIMER_EN
    portrait = build_portrait(report, lang)

    yoga_bits = yoga_paragraphs(report.get("yogas") or [], lang)
    fired = [y for y in yoga_bits if y.get("fired") and not y.get("cancelled")]
    quiet = [y for y in yoga_bits if not y.get("fired")]
    cancelled = [y for y in yoga_bits if y.get("cancelled")]

    drows = dignity_rows(ch, lang)
    lords_txt = "\n".join(f"- {house_lord_says(row, lang)}" for row in ch["lords"])
    places_txt = "\n".join(f"- {row['text']}" for row in drows)

    dasa_cur = report.get("dasa_current") or []
    dasa_lines = []
    for r in dasa_cur:
        dasa_lines.append(
            f"- {r['level']}: {planet_label(r['lord'], lang)} "
            f"{r['start']} → {r['end']} ({float(r['years']):.4f} years)"
        )
    bal = report["dasa"]["balance"]
    md_lines = []
    for p in report["dasa"]["periods"][:12]:
        md_lines.append(
            f"- {planet_label(p['lord'], lang)}: {p['start']} → {p['end']} "
            f"({p['years']:.4f} y) balance={p['is_balance']}"
        )

    che = report["doshas"]["chevvai"]
    kala = report["doshas"]["kalasarpa"]
    pit = report["doshas"].get("pitru") or {}
    goc = report["gochara"]

    sav = report["ashtakavarga"]
    shad = report["shadbala"]
    jaim = report["jaimini"]
    bird = report["panchapakshi"]["bird"]
    naming = report["namakaranam"]
    gems = report["pariharam"]["gemstones"]
    d9 = report["vargas"]["D9"]

    raw_json = json.dumps(_jsonable({
        "person": person,
        "settings": settings,
        "lagna": ch["lagna"],
        "moon_rasi": ch["moon_rasi"],
        "moon_nakshatra": ch["moon_nakshatra"],
        "moon_pada": ch["moon_pada"],
        "planets": ch["planets"],
        "lords": ch["lords"],
        "dignity": drows,
        "dasa_current": dasa_cur,
        "dasa_balance": bal,
        "yogas": yoga_bits,
        "doshas": report["doshas"],
        "gochara": goc,
        "ashtakavarga_sav_total": sav.get("sav_total"),
        "ashtakavarga_sarva": sav.get("sarva_named"),
        "shadbala": shad.get("planets"),
        "jaimini": jaim,
        "panchapakshi_bird": bird,
        "namakaranam": naming,
        "pariharam_gems": gems,
        "d9_lagna": d9.get("lagna"),
        "d9_planets": d9.get("planets"),
        "birth_panchangam": report.get("panchangam"),
        "extra": extra,
    }), ensure_ascii=False, indent=2)

    fired_ids = {y["rule_id"] for y in fired}
    cancelled_ids = {y["rule_id"] for y in cancelled}
    quiet_ids = {y["rule_id"] for y in quiet}
    cited = sorted(fired_ids | cancelled_ids | {
        che.get("rule_id") or "CHEVVAI_DOSHA_001",
        kala.get("rule_id") or "KALASARPA_001",
        "DASA_VIMSHOTTARI_001",
        "SADE_SATI_001",
    })
    catalog = "\n".join(_rule_block(rid) for rid in cited if rid in RULES or True)

    fired_txt = "\n".join(
        f"- {y['rule_id']} FIRED (confidence {y.get('confidence')}): {y['tells']}\n"
        f"  Details: {y.get('details')}\n  Source: {y.get('source')}"
        for y in fired
    ) or "- None fired."
    cancel_txt = "\n".join(
        f"- {y['rule_id']} CANCELLED — do not report as active. {y['tells']}"
        for y in cancelled
    ) or "- None cancelled."
    quiet_txt = "\n".join(f"- {y['rule_id']} did not fire." for y in quiet)

    extra_sections = []
    if extra.get("porutham"):
        pr = extra["porutham"]
        extra_sections.append(
            "## Extra: Porutham (already computed — do not recompute)\n"
            f"Schema {pr.get('schema')} profile {pr.get('profile')} "
            f"passed {pr.get('passed')}/{pr.get('total')}\n"
            f"Gates: {pr.get('gates')}\n"
            f"Factors JSON:\n{json.dumps(_jsonable(pr.get('factors')), ensure_ascii=False, indent=2)}"
        )
    if extra.get("muhurtham"):
        extra_sections.append(
            "## Extra: Muhurtham search (already computed)\n"
            + json.dumps(_jsonable(extra["muhurtham"][:15]), ensure_ascii=False, indent=2)
        )
    if extra.get("panchangam"):
        extra_sections.append(
            "## Extra: Civic panchangam (already computed)\n"
            + json.dumps(_jsonable(extra["panchangam"]), ensure_ascii=False, indent=2)
        )
    if extra.get("kp"):
        extra_sections.append(
            "## Extra: KP / Prashna (already computed — do not blend into Parashari yogas)\n"
            + json.dumps(_jsonable(extra["kp"]), ensure_ascii=False, indent=2)
        )

    header = (
        "You are a careful assistant discussing a Tamil Jyotisha chart that was "
        "ALREADY computed by a deterministic engine (Skyfield + JPL DE421 + Lahiri/selected ayanamsa). "
        "The JSON and lists below are the source of truth.\n\n"
        "HARD RULES FOR YOU:\n"
        "1. Do not invent or alter longitudes, houses, pada, dasa dates, bindus, shadbala, or scores.\n"
        "2. If you explain a yoga/dosha/porutham factor, quote the given rule_id, conditions, source, and confidence.\n"
        "3. If a rule is listed as NOT FIRED or CANCELLED, you must not present it as active.\n"
        "4. Never generate, simulate, or role-play a Nadi palm-leaf (Olai Chuvadi) reading. Nadi Jothidam is educational only.\n"
        "5. Do not blend KP, Panchapakshi, numerology, or Vastu into Parashari yoga results unless the user asks about that separate module.\n"
        "6. This is traditional interpretation, not scientific prediction, and not medical/legal/financial advice.\n"
        "7. Prefer the EASY-ENGLISH PORTRAIT when the user asks who they are, personality, likes, or life themes. "
        "Do not invent extra biography beyond those stitched sentences and the frozen numbers.\n"
        "8. If the user asks for a number that is missing, say it was not in the engine payload — do not guess.\n"
        "9. Characteristic lines are stitched from karaka + house + dignity. They are not new astronomy.\n"
        "10. A short rule catalog for THIS chart (fired, cancelled, and a few always-cited ids) is included. "
        "Do not assume unnamed rules fired.\n"
    )

    body = f"""
# EASY-ENGLISH PORTRAIT (deterministic stitch — not new astronomy)
{portrait['plain_text']}

# Frozen natal payload

Name: {person.get('name')}
Birth local: {person.get('dt_local')}  TZ: {person.get('tz')}
Place: {person.get('place')}  lat {person.get('lat')} lon {person.get('lon')}
Gender: {person.get('gender')}  time confidence: {person.get('time_confidence')}
Ayanamsa: {settings.get('ayanamsa_mode')} = {settings.get('ayanamsa_deg')}°
Nodes: {settings.get('node_type')}  backend: {settings.get('backend')}
Disclaimer: {disclaimer}

## Lagna / Moon / star
{lagna_says(ch['lagna']['rasi'], ch['lagna']['dms'], lang)}
Moon rasi: {rasi_label(ch['moon_rasi'], lang)}
{nakshatra_says(ch['moon_nakshatra'], ch['moon_pada'], lang)}
D9 lagna: {rasi_label(d9.get('lagna'), lang) if d9.get('lagna') else 'n/a'}

## Each graha — characteristic (deterministic stitch)
{places_txt}

## Twelve houses and lords
{lords_txt}

## Vimshottari — current chain
Birth balance of {planet_label(bal['lord'], lang)}: {bal['balance_years']:.4f} years
(Moon in {nak_label(bal['nakshatra'], lang)} pada {bal['pada']}, {bal['fraction_elapsed']*100:.2f}% elapsed).
{chr(10).join(dasa_lines)}

Mahadasha list (first 12):
{chr(10).join(md_lines)}

## Yogas that FIRED (only these may be discussed as present)
{fired_txt}

## Yogas CANCELLED (must not be called active)
{cancel_txt}

## Yogas that did not fire
{quiet_txt}

## Doshas (with caveats already computed)
Chevvai: present_from_lagna={che.get('present_from_lagna')} cancelled={che.get('cancelled')} active={che.get('active')} mars_house={che.get('mars_house')}
  disclaimer: {che.get('disclaimer')}
Kaal Sarpa: complete={kala.get('complete')} type={kala.get('type')} (named type only if complete)
  disclaimer: {kala.get('disclaimer')}
Pitru flags: hits={pit.get('hits')} disclaimer={pit.get('disclaimer')}
Naga note: {report['doshas'].get('naga_note')}

## Gochara from natal Moon
Sade Sati active={goc['sade_sati'].get('active')} phase={goc['sade_sati'].get('phase')}
Ashtama Sani={goc['ashtama_sani'].get('active')}
Ardha Ashtama={goc['ardha_ashtama_sani'].get('active')}
Kandaka={goc['kandaka_sani'].get('active')}
Transits JSON: {json.dumps(_jsonable(goc.get('transits')), ensure_ascii=False)}

## Ashtakavarga
SAV total = {sav.get('sav_total')} (classical 337). By sign: {sav.get('sarva_named')}
Caveat: {sav.get('caveat', '')}

## Shadbala (V1 approximation)
Caveat: {shad.get('caveat')}
{json.dumps(_jsonable(shad.get('planets')), ensure_ascii=False, indent=2)}

## Jaimini (separate school — do not mix into Chevvai)
{json.dumps(_jsonable(jaim), ensure_ascii=False, indent=2)}

## Panchapakshi (separate Tamil clock — do not mix into dasa)
Birth bird: {bird.get('ta') if ta else bird.get('en')} id={bird.get('id')}
Today caveat: {report['panchapakshi']['today'].get('caveat')}
Slots: {json.dumps(_jsonable(report['panchapakshi']['today'].get('slots')), ensure_ascii=False)}

## Namakaranam syllable (letters only — not a Nadi name)
{json.dumps(_jsonable(naming), ensure_ascii=False)}

## Pariharam gem logic (functional benefic + weak only)
{json.dumps(_jsonable(gems), ensure_ascii=False, indent=2)}
Caveat: {report['pariharam'].get('caveat')}

## Birth-time panchangam
{json.dumps(_jsonable(report.get('panchangam')), ensure_ascii=False, indent=2)}

{chr(10).join(extra_sections)}

# Rule catalog cited for THIS chart (not the engine’s unused event/muhurta list)
Fired in this chart: {', '.join(sorted(fired_ids)) or 'none'}
Cancelled in this chart: {', '.join(sorted(cancelled_ids)) or 'none'}
Did not fire: {', '.join(sorted(quiet_ids)) or 'none'}

{catalog}

# Machine-readable freeze (same facts)
{raw_json}
"""
    return header + body
