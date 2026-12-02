"""Astronomy backend: Skyfield DE421, true ecliptic of date, Lahiri ayanamsa.

pyswisseph has no Windows wheel for this Python and needs MSVC to build, so
positions come from JPL DE421 through Skyfield. Every longitude is apparent and
referred to the TRUE ecliptic and equinox of date; the ayanamsa is therefore the
"true" ayanamsa (mean ayanamsa + nutation in longitude), as panchangas use.

Calibration (2026-11-30 audit, see artifacts/ephemeris/tests/test-results-log.md):
the default `lahiri` mode (ICRC 23°15'00" at 1956-03-21 + IAU 1976 general
precession + IAU 2000A nutation) reproduces Drik Panchang sankranti moments to
within 0 to 4 min and nakshatra end times to within 1 min.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date, datetime, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo

from skyfield.api import load, wgs84
from skyfield import almanac, nutationlib
from skyfield.framelib import ecliptic_frame

from tamil_josiyam.data.planets import PLANET_ORDER

# JPL DE421 kernel span (NAIF de421.bsp): 1899-07-29 to 2053-10-09.
# Civil UI floor is 1900-01-01 so the year list is a clean century start.
DE421_MIN_DATE = date(1900, 1, 1)
DE421_MAX_DATE = date(2053, 10, 9)

# Ayanamsa definitions: (reference JD TT, mean ayanamsa at that epoch in degrees).
# The mean ayanamsa at any date = value at epoch + general precession in longitude
# accumulated since the epoch (IAU 1976 / Lieske p_A, measured from J2000).
_AYANAMSA_EPOCHS = {
    # Indian Calendar Reform Committee (1955): 23°15'00" on 1956-03-21 0h TT.
    # This is the definition Drik Panchang matches (see module docstring).
    "lahiri": (2435553.5, 23.25),
    "lahiri_mean": (2435553.5, 23.25),
    # Swiss Ephemeris SE_SIDM_LAHIRI epoch value (23.250182778 − 0.004658035).
    "lahiri_swisseph": (2435553.5, 23.245524743),
    # Swiss Ephemeris SE_SIDM_RAMAN: 21°00'52" at J1900.
    "raman": (2415020.0, 21.014444),
}
AYANAMSA_MODES = ("lahiri", "lahiri_mean", "lahiri_swisseph", "kp", "raman")
AYANAMSA_LABELS = {
    "lahiri": "Lahiri / Chitrapaksha (ICRC 1956, true: matches Drik Panchang)",
    "lahiri_mean": "Lahiri mean (no nutation)",
    "lahiri_swisseph": "Lahiri (Swiss Ephemeris epoch value)",
    "kp": "KP (approx. Lahiri − 6′)",
    "raman": "B.V. Raman (Swiss Ephemeris definition)",
}


@dataclass
class EphemerisMeta:
    backend: str
    ayanamsa_mode: str
    ayanamsa_deg: float
    node_type: str
    flags: list[str]


@lru_cache(maxsize=1)
def _eph():
    return load("de421.bsp")


@lru_cache(maxsize=1)
def _ts():
    return load.timescale()


def julian_tt(dt_utc: datetime) -> float:
    if dt_utc.tzinfo is None:
        dt_utc = dt_utc.replace(tzinfo=timezone.utc)
    t = _ts().from_datetime(dt_utc.astimezone(timezone.utc))
    return float(t.tt)


def _precession_lon_deg(jd_tt: float) -> float:
    """General precession in longitude from J2000 (Lieske 1977 / IAU 1976), degrees."""
    T = (jd_tt - 2451545.0) / 36525.0
    return (5029.0966 * T + 1.11113 * T * T - 0.000006 * T ** 3) / 3600.0


def _nutation_deg(t) -> tuple[float, float]:
    """(Δψ, Δε) in degrees, IAU 2000A."""
    dpsi, deps = nutationlib.iau2000a_radians(t)
    return math.degrees(float(dpsi)), math.degrees(float(deps))


def lahiri_ayanamsa(jd_tt: float, mode: str = "lahiri") -> float:
    """Ayanamsa in degrees for the given mode (tropical − ayanamsa = sidereal).

    All modes except `lahiri_mean` are *true* ayanamsas (nutation included),
    to be subtracted from apparent true-of-date longitudes.
    """
    if mode not in AYANAMSA_MODES:
        raise ValueError(mode)
    base = "lahiri" if mode == "kp" else mode
    jd0, value0 = _AYANAMSA_EPOCHS[base]
    mean = value0 + _precession_lon_deg(jd_tt) - _precession_lon_deg(jd0)
    if mode == "kp":
        mean -= 6.0 / 60.0
    if mode == "lahiri_mean":
        return mean
    dpsi, _ = _nutation_deg(_ts().tt_jd(jd_tt))
    return mean + dpsi


def _ecliptic_lon_lat(body, t):
    """Apparent longitude/latitude on the true ecliptic and equinox of date."""
    app = _eph()["earth"].at(t).observe(body).apparent()
    lat, lon, _ = app.frame_latlon(ecliptic_frame)
    return float(lon.degrees) % 360.0, float(lat.degrees)


def _moon_true_node(t) -> float:
    """True ascending node: direction of h = r × v of the geocentric Moon, ecliptic of date."""
    pos = (_eph()["moon"] - _eph()["earth"]).at(t)
    r, v = pos.frame_xyz_and_velocity(ecliptic_frame)
    x, y, z = r.au
    vx, vy, vz = v.au_per_d
    hx = y * vz - z * vy
    hy = z * vx - x * vz
    return math.degrees(math.atan2(hx, -hy)) % 360.0


def mean_node_meeus(jd_tt: float) -> float:
    """Mean lunar ascending node, mean equinox of date (Meeus AA ch. 47)."""
    T = (jd_tt - 2451545.0) / 36525.0
    omega = (
        125.0445479
        - 1934.1362891 * T
        + 0.0020754 * T * T
        + T ** 3 / 467441.0
        - T ** 4 / 60616000.0
    )
    return omega % 360.0


def obliquity_mean_deg(jd_tt: float) -> float:
    T = (jd_tt - 2451545.0) / 36525.0
    # IAU 2006 mean obliquity (arcseconds → degrees)
    eps = 84381.406 - 46.836769 * T - 0.0001831 * T * T + 0.00200340 * T ** 3
    return eps / 3600.0


def gmst_deg(dt_utc: datetime) -> float:
    t = _ts().from_datetime(dt_utc.astimezone(timezone.utc))
    return (float(t.gmst) * 15.0) % 360.0


def gast_deg(dt_utc: datetime) -> float:
    t = _ts().from_datetime(dt_utc.astimezone(timezone.utc))
    return (float(t.gast) * 15.0) % 360.0


def ramc_deg(dt_utc: datetime, lon_east: float) -> float:
    """Local apparent sidereal time in degrees (true equinox, matches true of date planets)."""
    return (gast_deg(dt_utc) + lon_east) % 360.0


def _atan2d(y, x) -> float:
    return math.degrees(math.atan2(y, x)) % 360.0


def ascendant_tropical(ramc: float, lat: float, eps: float) -> float:
    """Ecliptic longitude of the Ascendant (Meeus style atan2)."""
    r = math.radians(ramc)
    f = math.radians(lat)
    e = math.radians(eps)
    y = math.cos(r)
    x = -(math.sin(r) * math.cos(e) + math.tan(f) * math.sin(e))
    return _atan2d(y, x)


def mc_tropical(ramc: float, eps: float) -> float:
    """Ecliptic longitude whose right ascension equals `ramc`."""
    r = math.radians(ramc)
    e = math.radians(eps)
    return _atan2d(math.sin(r), math.cos(r) * math.cos(e))


def _declination(lam: float, eps: float) -> float:
    return math.asin(math.sin(math.radians(eps)) * math.sin(math.radians(lam)))


def _placidus_cusp(ramc: float, lat: float, eps: float, fraction: float, above: bool) -> float | None:
    """One Placidus cusp by fixed-point iteration on right ascension.

    above=True:  cusps 11 (fraction 1/3) and 12 (2/3): RA = RAMC + f·DSA.
    above=False: cusps 3 (1/3) and 2 (2/3):            RA = RAMC + 180° − f·NSA.
    DSA = 90° + AD, NSA = 90° − AD, sin AD = tan δ · tan φ, δ of the cusp itself.
    Returns None when the semi-arc is undefined (circumpolar ecliptic points).
    """
    tan_f = math.tan(math.radians(lat))
    ra = (ramc + (fraction * 90.0 if above else 180.0 - fraction * 90.0)) % 360.0
    for _ in range(100):
        decl = _declination(mc_tropical(ra, eps), eps)
        x = math.tan(decl) * tan_f
        if abs(x) >= 1.0:
            return None
        ad = math.degrees(math.asin(x))
        if above:
            new = (ramc + fraction * (90.0 + ad)) % 360.0
        else:
            new = (ramc + 180.0 - fraction * (90.0 - ad)) % 360.0
        if abs(((new - ra + 180.0) % 360.0) - 180.0) < 1e-9:
            ra = new
            break
        ra = new
    return mc_tropical(ra, eps)


def placidus_cusps_tropical(ramc: float, lat: float, eps: float) -> list[float]:
    """Placidus house cusps 1 to 12 in tropical longitude.

    Cusps 1=Asc, 10=MC; 11/12 by diurnal semi-arc trisection, 2/3 by nocturnal
    semi-arc trisection; 4 to 9 are opposites. Polar latitudes (|φ| > 66°) or
    non-convergent cusps fall back to Porphyry.
    """
    if abs(lat) > 66.0:
        return porphyry_cusps_tropical(ramc, lat, eps)
    c11 = _placidus_cusp(ramc, lat, eps, 1.0 / 3.0, True)
    c12 = _placidus_cusp(ramc, lat, eps, 2.0 / 3.0, True)
    c2 = _placidus_cusp(ramc, lat, eps, 2.0 / 3.0, False)
    c3 = _placidus_cusp(ramc, lat, eps, 1.0 / 3.0, False)
    if None in (c11, c12, c2, c3):
        return porphyry_cusps_tropical(ramc, lat, eps)
    asc = ascendant_tropical(ramc, lat, eps)
    mc = mc_tropical(ramc, eps)
    eastern = {0: asc, 1: c2, 2: c3, 9: mc, 10: c11, 11: c12}
    c = [0.0] * 12
    for i, v in eastern.items():
        c[i] = v
        c[(i + 6) % 12] = (v + 180.0) % 360.0
    return c


def porphyry_cusps_tropical(ramc: float, lat: float, eps: float) -> list[float]:
    """Porphyry: each quadrant (Asc→IC→Dsc→MC→Asc) trisected in ecliptic longitude."""
    asc = ascendant_tropical(ramc, lat, eps)
    mc = mc_tropical(ramc, eps)
    ic = (mc + 180.0) % 360.0

    def lerp_arc(a, b, frac):
        span = (b - a) % 360.0
        return (a + span * frac) % 360.0

    eastern = {
        0: asc,
        1: lerp_arc(asc, ic, 1.0 / 3.0),
        2: lerp_arc(asc, ic, 2.0 / 3.0),
        9: mc,
        10: lerp_arc(mc, asc, 1.0 / 3.0),
        11: lerp_arc(mc, asc, 2.0 / 3.0),
    }
    c = [0.0] * 12
    for i, v in eastern.items():
        c[i] = v
        c[(i + 6) % 12] = (v + 180.0) % 360.0
    return c


BODY_KEYS = {
    "Sun": "sun",
    "Moon": "moon",
    "Mercury": "mercury",
    "Venus": "venus",
    "Mars": "mars barycenter",
    "Jupiter": "jupiter barycenter",
    "Saturn": "saturn barycenter",
}


def compute_positions(
    dt_utc: datetime,
    lat: float,
    lon: float,
    ayanamsa_mode: str = "lahiri",
    node_type: str = "mean",
) -> dict:
    """Return sidereal longitudes, speeds, tropical asc/mc, meta."""
    if dt_utc.tzinfo is None:
        dt_utc = dt_utc.replace(tzinfo=timezone.utc)
    dt_utc = dt_utc.astimezone(timezone.utc)
    eph = _eph()
    ts = _ts()
    t = ts.from_datetime(dt_utc)
    t2 = ts.tt_jd(float(t.tt) + 1.0 / 1440.0)
    jd = float(t.tt)
    ayan = lahiri_ayanamsa(jd, ayanamsa_mode)
    dpsi, deps = _nutation_deg(t)
    flags = []
    if ayanamsa_mode == "kp":
        flags.append("KP ayanamsa is Lahiri−6′ approximation, not the published KP ayanamsa table.")
    if ayanamsa_mode == "raman":
        flags.append("Raman ayanamsa uses the Swiss Ephemeris definition (21°00′52″ at J1900).")

    bodies = {}
    for name, key in BODY_KEYS.items():
        lon1, lat1 = _ecliptic_lon_lat(eph[key], t)
        lon2, _ = _ecliptic_lon_lat(eph[key], t2)
        speed = ((lon2 - lon1 + 180) % 360) - 180  # deg/min
        speed_day = speed * 1440.0
        trop = lon1
        sid = (trop - ayan) % 360.0
        bodies[name] = {
            "tropical_lon": trop,
            "sidereal_lon": sid,
            "lat": lat1,
            "speed_deg_per_day": speed_day,
            "retrograde": speed_day < 0 and name not in {"Sun", "Moon"},
        }

    if node_type == "true":
        rahu_trop = _moon_true_node(t)
        flags.append("True Rahu from Moon r×v in the ecliptic of date.")
    else:
        # Meeus gives the mean node on the mean equinox; add Δψ for the true equinox.
        rahu_trop = (mean_node_meeus(jd) + dpsi) % 360.0
        flags.append("Mean Rahu from Meeus AA ch.47.")
    rahu_sid = (rahu_trop - ayan) % 360.0
    ketu_sid = (rahu_sid + 180.0) % 360.0
    bodies["Rahu"] = {
        "tropical_lon": rahu_trop,
        "sidereal_lon": rahu_sid,
        "lat": 0.0,
        "speed_deg_per_day": -0.053,
        "retrograde": True,
    }
    bodies["Ketu"] = {
        "tropical_lon": (rahu_trop + 180.0) % 360.0,
        "sidereal_lon": ketu_sid,
        "lat": 0.0,
        "speed_deg_per_day": -0.053,
        "retrograde": True,
    }

    eps = obliquity_mean_deg(jd) + deps  # true obliquity, consistent with GAST
    ramc = ramc_deg(dt_utc, lon)
    asc_trop = ascendant_tropical(ramc, lat, eps)
    mc_trop = mc_tropical(ramc, eps)
    asc_sid = (asc_trop - ayan) % 360.0
    mc_sid = (mc_trop - ayan) % 360.0
    plac_trop = placidus_cusps_tropical(ramc, lat, eps)
    if abs(lat) > 66.0:
        flags.append("Latitude beyond ±66°: Placidus undefined, Porphyry cusps used.")
    plac_sid = [(x - ayan) % 360.0 for x in plac_trop]

    meta = EphemerisMeta(
        backend="skyfield_de421",
        ayanamsa_mode=ayanamsa_mode,
        ayanamsa_deg=ayan,
        node_type=node_type,
        flags=flags + [
            "JPL DE421 via Skyfield, apparent positions on the true ecliptic of date (Swiss Ephemeris not used).",
        ],
    )
    return {
        "bodies": bodies,
        "asc_sidereal": asc_sid,
        "mc_sidereal": mc_sid,
        "asc_tropical": asc_trop,
        "ramc": ramc,
        "obliquity": eps,
        "placidus_sidereal": plac_sid,
        "julian_tt": jd,
        "meta": meta,
    }


def sidereal_sun_moon(dt_utc: datetime, ayanamsa_mode: str = "lahiri") -> tuple[float, float]:
    """Fast (sun, moon) sidereal longitudes, no houses/nodes. Used by event searches."""
    t = _ts().from_datetime(dt_utc.astimezone(timezone.utc))
    ayan = lahiri_ayanamsa(float(t.tt), ayanamsa_mode)
    sun, _ = _ecliptic_lon_lat(_eph()["sun"], t)
    moon, _ = _ecliptic_lon_lat(_eph()["moon"], t)
    return (sun - ayan) % 360.0, (moon - ayan) % 360.0


def local_to_utc(dt_naive: datetime, tz_name: str) -> datetime:
    tz = ZoneInfo(tz_name)
    return dt_naive.replace(tzinfo=tz).astimezone(timezone.utc)


def sunrise_sunset(date_local: datetime, lat: float, lon: float, tz_name: str) -> dict:
    """Sunrise/sunset in the given timezone for the local calendar date."""
    tz = ZoneInfo(tz_name)
    loc = wgs84.latlon(lat, lon)
    ts = _ts()
    eph = _eph()
    t0 = ts.from_datetime(datetime(date_local.year, date_local.month, date_local.day, 0, 0, tzinfo=tz))
    t1 = ts.from_datetime(datetime(date_local.year, date_local.month, date_local.day, 23, 59, tzinfo=tz))
    f = almanac.sunrise_sunset(eph, loc)
    times, events = almanac.find_discrete(t0, t1, f)
    rise = set_ = None
    for ti, ev in zip(times, events):
        dt = ti.utc_datetime().astimezone(tz)
        if ev == 1:
            rise = dt
        else:
            set_ = dt
    return {"sunrise": rise, "sunset": set_, "timezone": tz_name}


def to_dms(deg: float) -> str:
    sign = "-" if deg < 0 else ""
    deg = abs(deg)
    d = int(deg)
    m = int((deg - d) * 60)
    s = (deg - d - m / 60) * 3600
    return f"{sign}{d}°{m:02d}′{s:04.1f}″"
