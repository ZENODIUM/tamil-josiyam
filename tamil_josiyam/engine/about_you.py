"""More about you: birth star nature, Moon sign nature, work and income, and your planets' traditional things.

All four follow the Brihat Jataka (tr. N. Chidambaram Aiyar, 1905); tables and stanza numbers are in
data/brihat_jataka.py.

  Work (ch. X st. 1): take the 10th sign from the Lagna, from the Moon and from the Sun; find the navamsa
  occupied by each 10th lord; the lords of those navamsas show the means of livelihood (st. 2, 3). The
  translator's note says all three apply, so all are shown. Planets in the 10th from the Lagna or the
  Moon show who the wealth comes through.
  Strength (ch. XVI note, ch. XVII st. 13): the traits come through fully only when the Moon, its sign and
  the sign's lord are strong. Moon and lord are scored here (not debilitated, not combust, not in an
  enemy's sign; the Moon also waxing); the sign's own strength is not scored.
  Your planets: the Lagna lord and the Moon sign lord, the two rulers Tamil practice calls "yours".
"""

from __future__ import annotations

from tamil_josiyam.data.brihat_jataka import MOON_SIGN_TRAITS, PLANET_THINGS, STAR_TRAITS
from tamil_josiyam.data.planets import SIGN_LORDS
from tamil_josiyam.data.rasis import RASIS
from tamil_josiyam.engine.life_reading import _strength, _waxing

RULES = {"star": "BJ_STAR_NATURE_001", "moon": "BJ_MOON_SIGN_001", "work": "BJ_LIVELIHOOD_001",
         "things": "BJ_PLANET_THINGS_001"}
_SIGNS = [r["en"] for r in RASIS]
SEVEN = {"Sun", "Moon", "Mars", "Mercury", "Jupiter", "Venus", "Saturn"}


def _nth(sign: str, n: int) -> str:
    return _SIGNS[(_SIGNS.index(sign) + n - 1) % 12]


def trait_strength(report: dict) -> dict:
    ch = report["chart"]
    digs = {d["planet"]: d for d in report["dignity"]["dignities"]}
    lord = SIGN_LORDS[ch["moon_rasi"]]
    moon_ok = _strength("Moon", ch, digs)[0] >= 0 and _waxing(ch)
    lord_ok = _strength(lord, ch, digs)[0] >= 0
    n = int(moon_ok) + int(lord_ok)
    return {"level": ("faint", "partly", "fully")[n], "moon_ok": moon_ok, "lord": lord, "lord_ok": lord_ok,
            "waxing": _waxing(ch)}


def livelihood(report: dict) -> dict:
    ch = report["chart"]
    pos = {p["planet"]: p for p in ch["planets"]}
    d9 = {p["planet"]: p["rasi"] for p in report["vargas"]["D9"]["planets"]}
    refs = [("lagna", ch["lagna"]["rasi"]), ("moon", ch["moon_rasi"]), ("sun", pos["Sun"]["rasi"])]
    chains = []
    for ref, sign in refs:
        tenth = _nth(sign, 10)
        lord = SIGN_LORDS[tenth]
        nav = d9[lord]
        chains.append({"from": ref, "from_sign": sign, "tenth": tenth, "lord": lord, "navamsa": nav,
                       "giver": SIGN_LORDS[nav]})
    givers = list(dict.fromkeys(c["giver"] for c in chains))
    through = []
    for ref, sign in refs[:2]:
        tenth = _nth(sign, 10)
        for p, v in pos.items():
            if p in SEVEN and v["rasi"] == tenth:
                through.append({"from": ref, "planet": p})
    return {"chains": chains, "givers": givers, "through": through, "rule_id": RULES["work"]}


def about_you(report: dict) -> dict:
    ch = report["chart"]
    star = ch["moon_nakshatra"]
    lagna_lord = SIGN_LORDS[ch["lagna"]["rasi"]]
    moon_lord = SIGN_LORDS[ch["moon_rasi"]]
    return {
        "star": {"name": star, "traits": STAR_TRAITS[star], "rule_id": RULES["star"]},
        "moon": {"sign": ch["moon_rasi"], "traits": MOON_SIGN_TRAITS[ch["moon_rasi"]], "rule_id": RULES["moon"]},
        "strength": trait_strength(report),
        "work": livelihood(report),
        "planets": _your_planets(lagna_lord, moon_lord),
        "rule_things": RULES["things"],
    }


def _your_planets(lagna_lord: str, moon_lord: str) -> list[dict]:
    """The Lagna lord and the Moon sign lord; one entry with both roles when they are the same planet."""
    out: dict[str, dict] = {}
    for p, role in ((lagna_lord, "lagna"), (moon_lord, "moon")):
        out.setdefault(p, {"planet": p, "roles": [], "things": PLANET_THINGS[p]})["roles"].append(role)
    return list(out.values())
