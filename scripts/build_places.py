"""Build tamil_josiyam/data/places.tsv.gz from GeoNames (geonamescache), places with 500+ people.

Run once: python scripts/build_places.py   (needs: pip install geonamescache)
Columns: name, tamil name, lat, lon, time zone, country, population, search keys (| separated).
"""

import gzip
import pathlib
import re

import geonamescache

TAMIL = re.compile(r"[\u0B80-\u0BFF]")
WORD = re.compile(r"^[A-Za-z][A-Za-z .'-]{2,}$")

gc = geonamescache.GeonamesCache(min_city_population=500)
countries = {c["iso"]: c["name"] for c in gc.get_countries().values()}
out = []
for c in sorted(gc.get_cities().values(), key=lambda c: -c["population"]):
    alts = c.get("alternatenames") or []
    ta = next((a for a in alts if TAMIL.search(a)), "")
    keys = [c["name"].casefold()]
    keys += [a.casefold() for a in alts if WORD.match(a)][:8]
    keys += [a for a in alts if TAMIL.search(a)][:3]
    keys = list(dict.fromkeys(k.replace("|", " ").replace("\t", " ") for k in keys))
    out.append("\t".join([c["name"], ta, f"{c['latitude']:.4f}", f"{c['longitude']:.4f}", c["timezone"],
                          countries.get(c["countrycode"], c["countrycode"]), str(c["population"]), "|".join(keys)]))
path = pathlib.Path(__file__).resolve().parents[1] / "tamil_josiyam" / "data" / "places.tsv.gz"
path.write_bytes(gzip.compress(("\n".join(out) + "\n").encode("utf-8"), 9))
print(len(out), "places,", path.stat().st_size // 1024, "KB")
