"""P-0607: the lead finder's OSM rows that P-0598's Greater Manchester extract could not hold. Which Geofabrik
county files do, and what do those files cost in megabytes?

Called before the run (12 Dec 2026): the 6 rows fall in 2 or 3 neighbouring counties, and covering them adds more
than the 52 MB Greater Manchester file itself.

Rows: experiments/2026-11-23-lead-finder/run-2026-11-28-wide.json (Overpass, 28 Nov) less those P-0598 found in the
extract (experiments/2026-12-09-P-0598/rows.json), matched by OSM id. Counties: Geofabrik .poly outlines (keyless,
one small GET each), point in polygon by ray casting. Sizes: Content-Length of each county's latest .osm.pbf by
HEAD. Nothing large is downloaded.

    python3 -I experiments/2026-12-12-P-0607/neighbours.py
"""
import json
import pathlib
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
BASE = "https://download.geofabrik.de/europe/united-kingdom/england/"
COUNTIES = ["greater-manchester", "lancashire", "merseyside", "cheshire", "derbyshire", "west-yorkshire",
            "south-yorkshire", "north-yorkshire", "staffordshire"]
UA = {"User-Agent": "research-script/1.0"}

old = json.load(open("/Users/triton/PROTEUS/experiments/2026-11-23-lead-finder/run-2026-11-28-wide.json"))["rows"]
found = {r["osm"] for r in json.load(open("/Users/triton/PROTEUS/experiments/2026-12-09-P-0598/rows.json"))["rows"]}
outside = [r for r in old if r["osm"] not in found]


def fetch(url, method="GET"):
    req = urllib.request.Request(url, headers=UA, method=method)
    return urllib.request.urlopen(req, timeout=60)


def poly(name):
    for u in (f"{BASE}{name}.poly", f"{BASE}{name}/{name}.poly"):
        try:
            text = fetch(u).read().decode()
            break
        except Exception:  # noqa: BLE001
            text = None
    if not text:
        return None
    rings, cur = [], None
    for line in text.splitlines()[1:]:
        s = line.strip()
        if not s:
            continue
        if s == "END":
            if cur is not None:
                rings.append(cur)
                cur = None
            continue
        parts = s.split()
        if len(parts) == 2:
            try:
                cur.append((float(parts[0]), float(parts[1])))
            except (ValueError, AttributeError):
                pass
        else:
            cur = [] if not s.startswith("!") else None
    return rings


def inside(lon, lat, rings):
    hit = False
    for ring in rings:
        n = len(ring)
        for i in range(n):
            x1, y1 = ring[i]
            x2, y2 = ring[(i + 1) % n]
            if (y1 > lat) != (y2 > lat) and lon < (x2 - x1) * (lat - y1) / (y2 - y1) + x1:
                hit = not hit
    return hit


def size(name):
    for u in (f"{BASE}{name}/{name}-latest.osm.pbf", f"{BASE}{name}-latest.osm.pbf"):
        try:
            return int(fetch(u, "HEAD").headers.get("Content-Length"))
        except Exception:  # noqa: BLE001
            continue
    return None


polys = {c: poly(c) for c in COUNTIES}
for r in outside:
    r["counties"] = [c for c, p in polys.items() if p and inside(r["lon"], r["lat"], p)]
need = sorted({c for r in outside for c in r["counties"]} - {"greater-manchester"})
sizes = {c: size(c) for c in ["greater-manchester"] + need}
out = {"called": "2 or 3 counties, adding more than the 52 MB GM file",
       "overpass_rows": len(old), "found_in_gm_extract": len(old) - len(outside), "outside": len(outside),
       "polys_read": {c: bool(p) for c, p in polys.items()},
       "rows": [{"osm": r["osm"], "name": r.get("name"), "lat": r["lat"], "lon": r["lon"], "area": r.get("area"), "counties": r["counties"]} for r in outside],
       "neighbour_files_needed": need, "bytes": sizes,
       "mb_added": round(sum(v for k, v in sizes.items() if k != "greater-manchester" and v) / 1e6, 1),
       "mb_gm": round((sizes.get("greater-manchester") or 0) / 1e6, 1)}
print(json.dumps(out, indent=1))
(HERE / "results.json").write_text(json.dumps(out, indent=1))
