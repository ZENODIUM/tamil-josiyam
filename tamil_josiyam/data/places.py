"""Search any town or village worldwide, offline.

places.tsv.gz is built from GeoNames by scripts/build_places.py: every place with
500 or more people, with latitude, longitude and IANA time zone, searchable in
English or Tamil. For smaller places the user gives map coordinates, and the
time zone comes from timezonefinder (also offline).
"""

from __future__ import annotations

import gzip
import pathlib
from functools import lru_cache

_FILE = pathlib.Path(__file__).with_name("places.tsv.gz")


@lru_cache(maxsize=1)
def _index() -> tuple[list[tuple], list[str]]:
    rows, keys = [], []
    for line in gzip.decompress(_FILE.read_bytes()).decode("utf-8").splitlines():
        name, ta, lat, lon, tz, country, pop, k = line.split("\t")
        rows.append((name, ta, float(lat), float(lon), tz, country, int(pop)))
        keys.append("|" + k)  # each spelling starts after a "|", so "|q" finds a prefix match
    return rows, keys


def _place(row: tuple) -> dict:
    name, ta, lat, lon, tz, country, pop = row
    return {"name": name, "ta": ta, "lat": lat, "lon": lon, "tz": tz, "country": country, "pop": pop}


@lru_cache(maxsize=512)
def search(query: str, limit: int = 6) -> tuple[dict, ...]:
    """Places with a spelling that starts with `query`; exact names first, then by population."""
    q = query.strip().casefold().replace("|", " ")
    if len(q) < 2:
        return ()
    rows, keys = _index()
    needle, whole = "|" + q, "|" + q + "|"
    exact, start = [], []
    for row, k in zip(rows, keys):  # rows are stored biggest first
        if needle in k:
            (exact if whole in k + "|" else start).append(row)
            if len(exact) >= limit:
                break
    return tuple(_place(r) for r in (exact + start)[:limit])


def label(place: dict, lang: str = "en") -> str:
    name = place["ta"] if lang == "ta" and place.get("ta") else place["name"]
    country = _COUNTRY_TA.get(place["country"], place["country"]) if lang == "ta" else place["country"]
    ns = "N" if place["lat"] >= 0 else "S"
    ew = "E" if place["lon"] >= 0 else "W"
    return f"{name}, {country} ({abs(place['lat']):.2f}°{ns} {abs(place['lon']):.2f}°{ew})"


_COUNTRY_TA = {"India": "இந்தியா", "Sri Lanka": "இலங்கை", "Singapore": "சிங்கப்பூர்", "Malaysia": "மலேசியா",
               "United States": "அமெரிக்கா", "United Kingdom": "இங்கிலாந்து", "Canada": "கனடா",
               "Australia": "ஆஸ்திரேலியா", "United Arab Emirates": "ஐக்கிய அரபு அமீரகம்"}


@lru_cache(maxsize=1)
def _tzf():
    from timezonefinder import TimezoneFinder
    return TimezoneFinder()


def timezone_at(lat: float, lon: float) -> str | None:
    return _tzf().timezone_at(lat=lat, lng=lon)
