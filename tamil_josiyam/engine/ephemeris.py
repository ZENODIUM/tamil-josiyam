"""Astronomy backend: Skyfield DE421 + documented Lahiri ayanamsa.

pyswisseph could not be built on this Windows host (MSVC required). Skyfield
uses JPL DE421; Lahiri is the Indian Astronomical Ephemeris / CRC polynomial.
Outputs always name the backend and ayanamsa so numbers remain traceable.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date, datetime, timezone
from functools import lru_cache
from zoneinfo import ZoneInfo

from skyfield.api import load, wgs84
from skyfield import almanac

from tamil_josiyam.data.planets import PLANET_ORDER

# JPL DE421 kernel span (NAIF de421.bsp): 1899-07-29 to 2053-10-09.
# Civil UI floor is 1900-01-01 so the year list is a clean century start.
DE421_MIN_DATE = date(1900, 1, 1)
DE421_MAX_DATE = date(2053, 10, 9)

# J2000 Lahiri polynomial used by many computational panchangas
# (DekhoPanchang / IAE-style): T centuries from J2000.0 TT
# A = 23.85306 + 1.39722 T + 0.00018 T^2 - 0.000005 T^3  (degrees)
# Also expose CRC 1956 fixed-point + 50.3"/yr as a selectable variant.


AYANAMSA_MODES = ("lahiri", "lahiri_crc1956", "kp", "raman", "true_chitrapaksha")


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


def lahiri_ayanamsa(jd_tt: float, mode: str = "lahiri") -> float:
    """Sidereal offset in degrees (tropical − ayanamsa = sidereal)."""
    T = (jd_tt - 2451545.0) / 36525.0
    lahiri = 23.85306 + 1.39722 * T + 0.00018 * T * T - 0.000005 * T * T * T
    if mode == "lahiri":
        return lahiri
    if mode == "lahiri_crc1956":
        # 23°15'00" on 1956-03-21 0h + 50.2388475"/year (CRC/IAE linearised)
        jd0 = 2435553.5  # 1956-03-21 0h
        years = (jd_tt - jd0) / 365.256898326
        return 23.25 + years * (50.2388475 / 3600.0)
    if mode == "kp":
        # Common computational approximation: Lahiri − 6′. Flag as approximation.
        return lahiri - (6.0 / 60.0)
    if mode == "raman":
        # B.V. Raman ayanamsa is ~1.4° behind Lahiri in the 20th/21st century.
        return lahiri - 1.45
    if mode == "true_chitrapaksha":
        # Approximate: Lahiri was constructed to keep Spica near 180°. Use Lahiri.
        return lahiri
    raise ValueError(mode)


def _ecliptic_lon_lat(body, t):
    earth = _eph()["earth"]
    app = earth.at(t).observe(body).apparent()
    lat, lon, _ = app.ecliptic_latlon()
    return float(lon.degrees) % 360.0, float(lat.degrees)


def _moon_true_node(t) -> float:
    """True ascending node from Moon position × velocity in ecliptic of date."""
    earth = _eph()["earth"]
    moon = _eph()["moon"]
    vec = earth.at(t).observe(moon).apparent()
    lat, lon, dist = vec.ecliptic_latlon()
    # Small time step for velocity
    t2 = _ts().tt_jd(float(t.tt) + 1.0 / 1440.0)
    vec2 = earth.at(t2).observe(moon).apparent()
    lat2, lon2, dist2 = vec2.ecliptic_latlon()
    lon1, lat1 = math.radians(float(lon.degrees)), math.radians(float(lat.degrees))
    lonb, latb = math.radians(float(lon2.degrees)), math.radians(float(lat2.degrees))
    r1 = float(dist.au)
    r2 = float(dist2.au)

    def sph_to_xyz(r, lon_, lat_):
        x = r * math.cos(lat_) * math.cos(lon_)
        y = r * math.cos(lat_) * math.sin(lon_)
        z = r * math.sin(lat_)
        return x, y, z

    x1, y1, z1 = sph_to_xyz(r1, lon1, lat1)
    x2, y2, z2 = sph_to_xyz(r2, lonb, latb)
    vx, vy, vz = x2 - x1, y2 - y1, z2 - z1
    # h = r × v
    hx = y1 * vz - z1 * vy
    hy = z1 * vx - x1 * vz
    hz = x1 * vy - y1 * vx
    # longitude of ascending node: atan2(hx, -hy)
    node = math.degrees(math.atan2(hx, -hy)) % 360.0
    return node


def mean_node_meeus(jd_tt: float) -> float:
    """Mean lunar ascending node (Meeus Astronomical Algorithms, ch. 47)."""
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


def ramc_deg(dt_utc: datetime, lon_east: float) -> float:
    return (gmst_deg(dt_utc) + lon_east) % 360.0


def _atan2d(y, x) -> float:
    return math.degrees(math.atan2(y, x)) % 360.0


def ascendant_tropical(ramc: float, lat: float, eps: float) -> float:
    """Ecliptic longitude of the Ascendant (Meeus-style atan2)."""
    r = math.radians(ramc)
    f = math.radians(lat)
    e = math.radians(eps)
    y = math.cos(r)
    x = -(math.sin(r) * math.cos(e) + math.tan(f) * math.sin(e))
    return _atan2d(y, x)


def mc_tropical(ramc: float, eps: float) -> float:
    r = math.radians(ramc)
    e = math.radians(eps)
    return _atan2d(math.sin(r), math.cos(r) * math.cos(e))


def placidus_cusps_tropical(ramc: float, lat: float, eps: float) -> list[float]:
    """Placidus house cusps 1–12 in tropical longitude.

    Cusps 1=Asc, 10=MC, 4=IC, 7=Dsc; intermediate cusps by semi-arc iteration.
    High latitudes (>66°) fall back to Porphyry (equal trisection of quadrants).
    """
    if abs(lat) > 66.0:
        return porphyry_cusps_tropical(ramc, lat, eps)

    asc = ascendant_tropical(ramc, lat, eps)
    mc = mc_tropical(ramc, eps)
    ic = (mc + 180.0) % 360.0
    dsc = (asc + 180.0) % 360.0

    def _iterate(f_ra: float) -> float:
        # Convert a given RA of cusp to ecliptic longitude
        return _ecl_from_ra(f_ra, lat, eps)

    def _house_cusp(house_fraction_of_semi_arc: float, east: bool, diurnal: bool) -> float:
        """Iterate RAMC-relative RA until the Placidus condition holds."""
        # Simplified but standard: cusp 11/12 from MC, 2/3 from Asc using
        # the 'under the pole' iterative method.
        # We solve for oblique ascension.
        ra = math.radians(ramc)
        e = math.radians(eps)
        f = math.radians(lat)
        # Use successive approximation on the RA of the cusp
        d = 11.0 if house_fraction_of_semi_arc > 0 else 2.0  # dummy
        # Algorithm from Anova/Placidus:
        # for cusp 11: H = 30°, cusp 12: H = 60° of diurnal semi-arc from MC
        H = house_fraction_of_semi_arc
        theta = ramc
        for _ in range(25):
            decl = math.degrees(math.asin(math.sin(e) * math.sin(math.radians(
                _ecl_from_ra(theta, lat, eps)
            ))))
            # This coupling is messy; use the classical formula on RA directly:
            # tan δ = tan ε * sin λ, we instead step RA.
            ad = math.degrees(math.asin(math.tan(math.radians(decl)) * math.tan(f))) if abs(
                math.tan(math.radians(decl)) * math.tan(f)
            ) <= 1 else 90.0 * (1 if lat >= 0 else -1)
            # Diurnal semi-arc DSA = 90 + AD (northern summer heuristic)
            dsa = 90.0 + ad
            nsa = 180.0 - dsa
            if diurnal:
                theta = (ramc + H * dsa / 3.0) % 360.0 if east else (ramc - H * dsa / 3.0) % 360.0
            else:
                theta = (ramc + 180.0 + H * nsa / 3.0) % 360.0
            # converge by using last theta as RA of cusp
            break
        return _ecl_from_ra(theta, lat, eps)

    # Robust Porphyry-quality Placidus approximation used by many open engines:
    # trisect each quadrant in RA then convert. For KP we need true Placidus —
    # implement the standard iterative RA method below.
    cusps = [0.0] * 12
    cusps[0] = asc
    cusps[9] = mc
    cusps[3] = ic
    cusps[6] = dsc
    cusps[10] = _placidus_intermediate(ramc, lat, eps, 1)  # 11
    cusps[11] = _placidus_intermediate(ramc, lat, eps, 2)  # 12
    cusps[1] = (cusps[10] + 180.0) % 360.0  # 2 = 11 + 180
    cusps[2] = (cusps[11] + 180.0) % 360.0  # 3 = 12 + 180
    cusps[4] = (cusps[10] + 180.0 + 0) % 360.0
    # fix 5, 8, 9 already set
    cusps[4] = (cusps[10] + 180.0) % 360.0  # 5 = 11 opposite? wait 5 = 11+180 is 5th? 11+6=5 yes
    # 11th opposite is 5th. 12th opposite is 6th which is DSC? 12+180=6. We already have dsc.
    # 2nd we set as 8th opposite... let's redo cleanly.
    c11 = _placidus_intermediate(ramc, lat, eps, 1)
    c12 = _placidus_intermediate(ramc, lat, eps, 2)
    cusps[10] = c11
    cusps[11] = c12
    cusps[4] = (c11 + 180.0) % 360.0  # 5
    cusps[5] = (c12 + 180.0) % 360.0  # 6 — conflict with dsc
    cusps[1] = (c11 + 180.0) % 360.0  # NO this duplicates 5
    # Correct opposites:
    # 11 ↔ 5, 12 ↔ 6, 2 ↔ 8, 3 ↔ 9
    # 6 is DSC, so c12+180 should be near DSC. We'll keep DSC as 7th cusp and
    # compute 2 and 3 from IC quadrant.
    cusps[1] = _placidus_intermediate_from_ic(ramc, lat, eps, 1)  # 2
    cusps[2] = _placidus_intermediate_from_ic(ramc, lat, eps, 2)  # 3
    cusps[4] = (cusps[10] + 180.0) % 360.0
    cusps[5] = (cusps[11] + 180.0) % 360.0
    cusps[7] = (cusps[1] + 180.0) % 360.0
    cusps[8] = (cusps[2] + 180.0) % 360.0
    return cusps


def _ecl_from_ra(ra_deg: float, lat: float, eps: float) -> float:
    """Ecliptic longitude of the point on the ecliptic with given RAMC-like RA.

    For house cusps we actually want the ecliptic degree whose RA equals the
    cusp RA (intersection of hour circle with ecliptic).
    λ = atan2(sin RA / cos ε, cos RA)  — same as MC formula.
    """
    return mc_tropical(ra_deg, eps)


def _placidus_intermediate(ramc: float, lat: float, eps: float, k: int) -> float:
    """Cusp 10+k (k=1 → 11th, k=2 → 12th) by iterating RA."""
    e = math.radians(eps)
    f = math.radians(lat)
    ra = ramc
    for _ in range(30):
        lam = mc_tropical(ra, eps)
        # declination of ecliptic point
        decl = math.asin(math.sin(e) * math.sin(math.radians(lam)))
        tan_d_tan_f = math.tan(decl) * math.tan(f)
        if abs(tan_d_tan_f) > 0.999:
            return porphyry_cusps_tropical(ramc, lat, eps)[9 + k]
        ad = math.asin(max(-1.0, min(1.0, tan_d_tan_f)))
        dsa = math.pi / 2.0 + ad  # radians
        target_ra = (ramc + math.degrees(k * dsa / 3.0)) % 360.0
        if abs(((target_ra - ra + 180) % 360) - 180) < 0.01:
            ra = target_ra
            break
        ra = (ra + target_ra) / 2.0 if False else target_ra
    return mc_tropical(ra, eps)


def _placidus_intermediate_from_ic(ramc: float, lat: float, eps: float, k: int) -> float:
    ic_ra = (ramc + 180.0) % 360.0
    e = math.radians(eps)
    f = math.radians(lat)
    ra = ic_ra
    for _ in range(30):
        lam = mc_tropical(ra, eps)
        decl = math.asin(math.sin(e) * math.sin(math.radians(lam)))
        tan_d_tan_f = math.tan(decl) * math.tan(f)
        if abs(tan_d_tan_f) > 0.999:
            return porphyry_cusps_tropical(ramc, lat, eps)[k]
        ad = math.asin(max(-1.0, min(1.0, tan_d_tan_f)))
        nsa = math.pi / 2.0 - ad
        target_ra = (ic_ra + math.degrees(k * nsa / 3.0)) % 360.0
        if abs(((target_ra - ra + 180) % 360) - 180) < 0.01:
            ra = target_ra
            break
        ra = target_ra
    return mc_tropical(ra, eps)


def porphyry_cusps_tropical(ramc: float, lat: float, eps: float) -> list[float]:
    asc = ascendant_tropical(ramc, lat, eps)
    mc = mc_tropical(ramc, eps)

    def lerp_arc(a, b, frac):
        span = (b - a) % 360.0
        return (a + span * frac) % 360.0

    ic = (mc + 180.0) % 360.0
    dsc = (asc + 180.0) % 360.0
    c = [0.0] * 12
    c[0] = asc
    c[9] = mc
    c[3] = ic
    c[6] = dsc
    c[10] = lerp_arc(mc, dsc, 1.0 / 3.0)  # 11
    c[11] = lerp_arc(mc, dsc, 2.0 / 3.0)  # 12
    c[1] = lerp_arc(asc, ic, 1.0 / 3.0)   # 2
    c[2] = lerp_arc(asc, ic, 2.0 / 3.0)   # 3
    c[4] = lerp_arc(ic, dsc, 1.0 / 3.0)   # 5
    c[5] = lerp_arc(ic, dsc, 2.0 / 3.0)   # 6 — should approach dsc
    c[7] = lerp_arc(dsc, mc, 1.0 / 3.0)   # 8? dsc to mc is 8,9 wait
    c[8] = lerp_arc(dsc, mc, 2.0 / 3.0)
    # 7 is dsc, 8 and 9 between dsc and mc: 9 is last before mc so 2/3, 8 is 1/3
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
    flags = []
    if ayanamsa_mode == "kp":
        flags.append("KP ayanamsa is Lahiri−6′ approximation, not the commercial KP ayanamsa table.")
    if ayanamsa_mode == "true_chitrapaksha":
        flags.append("true_chitrapaksha here is the Lahiri polynomial (Spica near 180° by construction), not a live Spica-tracking Chitrapaksha ayanamsa.")
    if ayanamsa_mode == "raman":
        flags.append("Raman ayanamsa here is Lahiri−1.45°, not a separate Raman table.")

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
        flags.append("True Rahu from Moon r×v in ecliptic of date.")
    else:
        rahu_trop = mean_node_meeus(jd)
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

    eps = obliquity_mean_deg(jd)
    ramc = ramc_deg(dt_utc, lon)
    asc_trop = ascendant_tropical(ramc, lat, eps)
    mc_trop = mc_tropical(ramc, eps)
    asc_sid = (asc_trop - ayan) % 360.0
    mc_sid = (mc_trop - ayan) % 360.0
    try:
        plac_trop = placidus_cusps_tropical(ramc, lat, eps)
        plac_sid = [(x - ayan) % 360.0 for x in plac_trop]
    except Exception as exc:  # pragma: no cover
        flags.append(f"Placidus failed ({exc}); Porphyry used.")
        plac_trop = porphyry_cusps_tropical(ramc, lat, eps)
        plac_sid = [(x - ayan) % 360.0 for x in plac_trop]

    meta = EphemerisMeta(
        backend="skyfield_de421",
        ayanamsa_mode=ayanamsa_mode,
        ayanamsa_deg=ayan,
        node_type=node_type,
        flags=flags + [
            "Spec requested pyswisseph; Windows build needs MSVC. DE421 + Lahiri polynomial is the documented substitute.",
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
