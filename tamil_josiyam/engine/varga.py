"""Parashara varga (divisional) charts. D1 is the natal rasi chart."""

from __future__ import annotations

from tamil_josiyam.data.rasis import RASIS, rasi_from_longitude
from tamil_josiyam.data.nakshatras import nakshatra_from_longitude
from tamil_josiyam.engine.chart import planet_map


def _sign(lon: float) -> int:
    return int((lon % 360.0) // 30)


def _deg(lon: float) -> float:
    return (lon % 360.0) % 30.0


def varga_sign_index(lon: float, d: int) -> int:
    s = _sign(lon)
    x = _deg(lon)
    odd = s % 2 == 0  # Aries=0 odd in Jyotish (odd signs)

    if d == 1:
        return s
    if d == 2:  # Hora
        first = x < 15
        if odd:
            return 4 if first else 3  # Leo / Cancer
        return 3 if first else 4
    if d == 3:  # Drekkana
        part = int(x // 10)
        return (s + 4 * part) % 12
    if d == 4:  # Chaturthamsa
        part = int(x // 7.5)
        return (s + 3 * part) % 12
    if d == 7:  # Saptamsa
        part = int(x / (30.0 / 7.0))
        start = s if odd else (s + 6) % 12
        return (start + part) % 12
    if d == 9:  # Navamsa — Parashara: movable from self, fixed from 9th, dual from 5th
        part = int(x / (30.0 / 9.0))
        modality = s % 3
        if modality == 0:
            start = s
        elif modality == 1:
            start = (s + 8) % 12
        else:
            start = (s + 4) % 12
        return (start + part) % 12
    if d == 10:  # Dasamsa
        part = int(x / 3.0)
        start = s if odd else (s + 8) % 12
        return (start + part) % 12
    if d == 12:  # Dwadasamsa
        part = int(x / 2.5)
        return (s + part) % 12
    if d == 16:  # Shodasamsa
        part = int(x / (30.0 / 16.0))
        modality = s % 3
        start = 0 if modality == 0 else (4 if modality == 1 else 8)
        return (start + part) % 12
    if d == 20:
        part = int(x / 1.5)
        modality = s % 3
        start = 0 if modality == 0 else (8 if modality == 1 else 4)
        return (start + part) % 12
    if d == 24:
        part = int(x / 1.25)
        start = 4 if odd else 3
        return (start + part) % 12
    if d == 27:  # Bhamsa — fiery from Aries, earthy from Cancer, airy from Libra, watery from Capricorn
        part = int(x / (30.0 / 27.0))
        start = (s % 4) * 3  # element of sign: Aries fire, Taurus earth, Gemini air, Cancer water
        return (start + part) % 12
    if d == 30:  # Trimsamsa — planet lords mapped to signs
        # Odd: 0-5 Mars(Aries), 5-10 Sat(Aq), 10-18 Jup(Sag), 18-25 Merc(Gem), 25-30 Ven(Lib)
        # Even (reversed): 0-5 Ven(Taurus), 5-12 Merc(Virgo), 12-20 Jup(Pisces), 20-25 Sat(Cap), 25-30 Mars(Sco)
        table_odd = [(5, 0), (10, 10), (18, 8), (25, 2), (30, 6)]
        table_even = [(5, 1), (12, 5), (20, 11), (25, 9), (30, 7)]
        table = table_odd if odd else table_even
        for lim, idx in table:
            if x < lim:
                return idx
        return table[-1][1]
    if d == 40:
        part = int(x / 0.75)
        start = 0 if odd else 6
        return (start + part) % 12
    if d == 45:  # Akshavedamsa — movable from Aries, fixed from Leo, dual from Sagittarius
        part = int(x / (30.0 / 45.0))
        start = (s % 3) * 4
        return (start + part) % 12
    if d == 60:
        part = int(x / 0.5)
        return (s + part) % 12
    raise ValueError(d)


VARGA_SET = [1, 2, 3, 4, 7, 9, 10, 12, 16, 20, 24, 27, 30, 40, 45, 60]


def build_vargas(chart: dict) -> dict:
    out = {}
    lagna_lon = chart["lagna"]["lon"]
    for d in VARGA_SET:
        lagna_s = varga_sign_index(lagna_lon, d)
        planets = []
        for p in chart["planets"]:
            s = varga_sign_index(p["sidereal_lon"], d)
            house = (s - lagna_s) % 12 + 1
            planets.append({
                "planet": p["planet"],
                "rasi": RASIS[s]["en"],
                "rasi_tamil": RASIS[s]["tamil"],
                "house": house,
                "retrograde": p["retrograde"],
            })
        out[f"D{d}"] = {
            "lagna": RASIS[lagna_s]["en"],
            "lagna_tamil": RASIS[lagna_s]["tamil"],
            "planets": planets,
        }
    return out
