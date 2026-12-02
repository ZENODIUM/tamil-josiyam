"""Precision golden tests against published references (added in the 2026-11-30 audit).

The earlier suite only checked which sign a planet was in, which let a 0.3–1.4°
reference-frame error through. These tests pin degrees and event times.

References:
- Drik Panchang (drikpanchang.com) sankranti pages, New Delhi, IST, fetched 2026-11-30.
- Drik Panchang day panchang, Chennai (geoname 1264527), fetched 2026-11-30.
- Prokerala porutham pages (rajju, rasi, gana, stree-deerga), fetched 2026-11-30.
- India independence chart, 15 Aug 1947 00:00 IST Delhi, Lahiri: commonly published as
  Lagna 7°46′ Taurus, Sun 27°59′ Cancer, Moon 3°58′ Cancer, Mars 7°27′ Gemini,
  Mercury 13°40′ Cancer, Jupiter 25°52′ Libra, Venus 22°33′ Cancer, Saturn 20°28′ Cancer.
  (No web page with this table could be fetched during the audit; values are the
  widely reprinted ones and agree with the Drik-calibrated engine to under 2′.)
"""

from __future__ import annotations

import math
from collections import Counter
from datetime import date, datetime, timedelta, timezone

import pytest

from tamil_josiyam.engine.chart import build_chart
from tamil_josiyam.engine.ephemeris import (
    placidus_cusps_tropical, porphyry_cusps_tropical, ramc_deg, sidereal_sun_moon,
)
from tamil_josiyam.engine.panchangam import sankranti_moment, tamil_solar_date

IST = timezone(timedelta(hours=5, minutes=30))
CHENNAI = ("Asia/Kolkata", 13.0827, 80.2707)


def _signed(x: float) -> float:
    return ((x + 180.0) % 360.0) - 180.0


INDIA_1947 = {  # sidereal longitude in degrees (sign start + deg + min/60)
    "Lagna": 30 + 7 + 46 / 60,
    "Sun": 90 + 27 + 59 / 60,
    "Moon": 90 + 3 + 58 / 60,
    "Mars": 60 + 7 + 27 / 60,
    "Mercury": 90 + 13 + 40 / 60,
    "Jupiter": 180 + 25 + 52 / 60,
    "Venus": 90 + 22 + 33 / 60,
    "Saturn": 90 + 20 + 28 / 60,
}


def test_india_1947_degrees_within_two_arcminutes():
    ch = build_chart("India", datetime(1947, 8, 15, 0, 0), "Asia/Kolkata", 28.6139, 77.2090)
    got = {p["planet"]: p["sidereal_lon"] for p in ch["planets"]}
    got["Lagna"] = ch["lagna"]["lon"]
    for body, ref in INDIA_1947.items():
        err_arcmin = abs(_signed(got[body] - ref)) * 60
        assert err_arcmin < 2.0, (body, got[body], ref, err_arcmin)


# (rasi index, Drik sankranti moment IST)
DRIK_SANKRANTI = [
    (0, datetime(2024, 4, 13, 21, 15)),
    (9, datetime(2024, 1, 15, 2, 54)),
    (0, datetime(2025, 4, 14, 3, 30)),
    (9, datetime(2025, 1, 14, 9, 3)),
    (9, datetime(2026, 1, 14, 15, 13)),
    (0, datetime(2026, 4, 14, 9, 38)),
    (3, datetime(2026, 7, 16, 23, 45)),
    (6, datetime(2026, 10, 17, 19, 57)),
    (8, datetime(2026, 12, 16, 10, 29)),
]


@pytest.mark.parametrize("rasi,ref", DRIK_SANKRANTI)
def test_sankranti_matches_drik_within_five_minutes(rasi, ref):
    ref_utc = ref.replace(tzinfo=IST).astimezone(timezone.utc)
    got = sankranti_moment(rasi, ref_utc + timedelta(days=2))
    assert abs((got - ref_utc).total_seconds()) < 300, (rasi, got.astimezone(IST), ref)


def _crossing(f, start_utc: datetime, end_utc: datetime) -> datetime:
    lo, hi = start_utc, end_utc
    for _ in range(40):
        mid = lo + (hi - lo) / 2
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    return hi


SPAN = 360.0 / 27.0
# (nakshatra boundary index the Moon reaches, Drik end time IST)
DRIK_NAKSHATRA_ENDS = [
    (6, datetime(2024, 4, 15, 1, 35)),    # Ardra ends
    (24, datetime(2024, 1, 15, 8, 7)),    # Shatabhisha ends
    (17, datetime(2026, 3, 10, 19, 5)),   # Anuradha ends
]


@pytest.mark.parametrize("boundary,ref", DRIK_NAKSHATRA_ENDS)
def test_nakshatra_end_times_match_drik_within_two_minutes(boundary, ref):
    ref_utc = ref.replace(tzinfo=IST).astimezone(timezone.utc)
    got = _crossing(lambda t: _signed(sidereal_sun_moon(t)[1] - boundary * SPAN),
                    ref_utc - timedelta(hours=6), ref_utc + timedelta(hours=6))
    assert abs((got - ref_utc).total_seconds()) < 120, (got.astimezone(IST), ref)


# (tithi boundary k: elongation reaches 12·k degrees, Drik end time IST)
DRIK_TITHI_ENDS = [
    (6, datetime(2024, 4, 14, 11, 43)),   # Shukla Shashthi ends
    (5, datetime(2024, 1, 16, 2, 16)),    # Shukla Panchami ends
    (22, datetime(2026, 3, 11, 1, 54)),   # Krishna Saptami ends
]


@pytest.mark.parametrize("k,ref", DRIK_TITHI_ENDS)
def test_tithi_end_times_match_drik_within_two_minutes(k, ref):
    ref_utc = ref.replace(tzinfo=IST).astimezone(timezone.utc)

    def f(t):
        sun, moon = sidereal_sun_moon(t)
        return _signed(moon - sun - 12.0 * k)

    got = _crossing(f, ref_utc - timedelta(hours=6), ref_utc + timedelta(hours=6))
    assert abs((got - ref_utc).total_seconds()) < 120, (got.astimezone(IST), ref)


@pytest.mark.parametrize("d,month,day", [
    (date(2024, 1, 14), "Margazhi", 30),
    (date(2024, 1, 15), "Thai", 1),        # Drik: Thai Pongal 15 Jan 2024
    (date(2024, 4, 13), "Panguni", 31),
    (date(2024, 4, 14), "Chithirai", 1),   # Drik: Puthandu 14 Apr 2024 (sankranti 21:15 on 13 Apr)
    (date(2025, 4, 14), "Chithirai", 1),
    (date(2026, 1, 14), "Thai", 1),        # Drik: Pongal 14 Jan 2026
    (date(2026, 4, 14), "Chithirai", 1),   # Drik: Puthandu 14 Apr 2026
])
def test_tamil_month_start_rule(d, month, day):
    r = tamil_solar_date(d, *CHENNAI)
    assert r["month"]["en"] == month and r["day"] == day, r


def _ra(lam: float, eps: float) -> float:
    l, e = math.radians(lam), math.radians(eps)
    return math.degrees(math.atan2(math.sin(l) * math.cos(e), math.cos(l))) % 360.0


def _dsa(lam: float, eps: float, lat: float) -> float:
    d = math.asin(math.sin(math.radians(eps)) * math.sin(math.radians(lam)))
    return 90.0 + math.degrees(math.asin(math.tan(d) * math.tan(math.radians(lat))))


@pytest.mark.parametrize("lat", [13.08, 28.61, 51.5, -33.9, 60.0])
def test_placidus_satisfies_semi_arc_condition_and_order(lat):
    eps = 23.44
    for hour in range(0, 24, 2):
        ramc = ramc_deg(datetime(2000, 1, 1, hour, tzinfo=timezone.utc), 80.27)
        c = placidus_cusps_tropical(ramc, lat, eps)
        gaps = [(c[(i + 1) % 12] - c[i]) % 360.0 for i in range(12)]
        assert all(0 < g < 180 for g in gaps) and abs(sum(gaps) - 360) < 1e-6, c
        # Cusp 11/12: hour angle = −(1/3, 2/3)·DSA. Cusp 3/2: hour angle = −(180 − (1/3, 2/3)·NSA).
        for idx, f in ((10, 1 / 3), (11, 2 / 3)):
            ha = _signed(ramc - _ra(c[idx], eps))
            assert abs(ha + f * _dsa(c[idx], eps, lat)) < 1e-6
        for idx, f in ((2, 1 / 3), (1, 2 / 3)):
            ha = _signed(ramc - _ra(c[idx], eps))
            nsa = 180.0 - _dsa(c[idx], eps, lat)
            assert abs(_signed(ha + 180.0 - f * nsa)) < 1e-6


def test_porphyry_quadrants_in_order():
    c = porphyry_cusps_tropical(270.49, 13.08, 23.44)
    gaps = [(c[(i + 1) % 12] - c[i]) % 360.0 for i in range(12)]
    assert all(0 < g < 180 for g in gaps) and abs(sum(gaps) - 360) < 1e-6


def test_india_1947_placidus_houses_are_spread():
    ch = build_chart("India", datetime(1947, 8, 15, 0, 0), "Asia/Kolkata", 28.6139, 77.2090)
    houses = Counter(p["house_placidus"] for p in ch["planets"])
    assert houses[1] == 0  # baseline bug put every Cancer planet in "house 1"
    assert len(set(round(c, 6) for c in ch["cusps_placidus"])) == 12


def test_rajju_groups_are_6_6_6_6_3():
    from tamil_josiyam.data.nakshatras import NAKSHATRA_BY_EN, NAKSHATRAS
    counts = Counter(n["rajju"] for n in NAKSHATRAS)
    assert counts == {"Pada": 6, "Kati": 6, "Udara": 6, "Kantha": 6, "Siro": 3}
    assert NAKSHATRA_BY_EN["Shravana"]["rajju"] == "Kantha"
    assert NAKSHATRA_BY_EN["Purva Bhadrapada"]["rajju"] == "Udara"
    assert NAKSHATRA_BY_EN["Uttara Bhadrapada"]["rajju"] == "Kati"


def test_varga_d27_d30_d45_follow_bphs():
    from tamil_josiyam.engine.varga import varga_sign_index as v
    # D27: fire from Aries, earth from Cancer, air from Libra, water from Capricorn
    assert v(0.0, 27) == 0 and v(30.0, 27) == 3 and v(60.0, 27) == 6 and v(90.0, 27) == 9
    # D30 even sign (Taurus): Venus 0-5 Taurus, Mercury 5-12 Virgo, Jupiter 12-20 Pisces,
    # Saturn 20-25 Capricorn, Mars 25-30 Scorpio
    assert [v(30 + x, 30) for x in (2, 6, 11, 15, 22, 27)] == [1, 5, 5, 11, 9, 7]
    # D45: movable from Aries, fixed from Leo, dual from Sagittarius
    assert v(90.0, 45) == 0 and v(120.0, 45) == 4 and v(60.0, 45) == 8


def test_porutham_defaults_follow_prokerala():
    from tamil_josiyam.engine.porutham import _gana, _sthree
    assert _sthree("Ashwini", "Ashlesha")["match"] is False   # count 9
    assert _sthree("Ashwini", "Hasta")["match"] is False      # count 13 does not exceed 13
    assert _sthree("Ashwini", "Chitra")["match"] is True      # count 14
    assert _gana("Ashwini", "Krittika")["match"] is True      # groom Rakshasa: madhyamam
    assert _gana("Krittika", "Ashwini")["match"] is False     # bride Rakshasa: adhamam
