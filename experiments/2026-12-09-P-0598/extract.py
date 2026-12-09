"""P-0598: the lead finder's OSM rows from a downloaded extract instead of Overpass.

    /Users/triton/PROTEUS/sandbox/py312-venv/bin/python /Users/triton/PROTEUS/experiments/2026-12-09-P-0598/extract.py

overpass-api.de refuses this address (9 Dec 2026). Geofabrik publishes a daily Greater Manchester
extract (about 52 MB, one GET, no key). This downloads it once into sandbox/geofabrik/ (gitignored),
reads it with pyosmium, keeps what trade_finder.py --wide asked Overpass for (craft plumber, hvac,
heating_engineer, gas_fitter; shop plumbing, bathroom_furnishing, boiler, heating; trade-named
offices) and compares the rows by OSM id with the 28 Nov Overpass run.

Called before the run (9 Dec 2026): the extract gives 45 to 60 rows (the county is smaller than the
28 Nov box), and at least 80% of the 28 Nov rows that fall inside the extract are found again.
"""
import json
import os
import re
import time
import urllib.request

import osmium

HERE = os.path.dirname(os.path.abspath(__file__))
URL = "https://download.geofabrik.de/europe/united-kingdom/england/greater-manchester-latest.osm.pbf"
DEST = "/Users/triton/PROTEUS/sandbox/geofabrik/greater-manchester-latest.osm.pbf"
OLD = "/Users/triton/PROTEUS/experiments/2026-11-23-lead-finder/run-2026-11-28-wide.json"
CRAFTS = {"plumber", "hvac", "heating_engineer", "gas_fitter"}
SHOPS = {"plumbing", "bathroom_furnishing", "boiler", "heating"}
TRADE = re.compile(r"plumb|heating|boiler|gas |bathroom", re.I)

t0 = time.time()
os.makedirs(os.path.dirname(DEST), exist_ok=True)
downloaded = False
if not os.path.exists(DEST) or time.time() - os.path.getmtime(DEST) > 7 * 86400:
    req = urllib.request.Request(URL, headers={"User-Agent": "osm-extract-reader/0.1"})
    with urllib.request.urlopen(req, timeout=300) as r, open(DEST, "wb") as fh:
        while True:
            chunk = r.read(1 << 20)
            if not chunk:
                break
            fh.write(chunk)
    downloaded = True
t_dl = time.time() - t0


class H(osmium.SimpleHandler):
    def __init__(self):
        super().__init__()
        self.rows = []
        self.counts = {"node": 0, "way": 0, "relation": 0}

    def take(self, kind, o, lat=None, lon=None):
        self.counts[kind] += 1
        t = o.tags
        craft, shop, office = t.get("craft"), t.get("shop"), t.get("office")
        if craft in CRAFTS:
            source = "craft=" + craft
        elif shop in SHOPS:
            source = "shop=" + shop
        elif office and TRADE.search(t.get("name", "")):
            source = "office=" + office
        else:
            return
        self.rows.append({"osm": "%s/%d" % (kind, o.id), "name": t.get("name", ""), "source": source,
                          "website": t.get("website") or t.get("contact:website") or "",
                          "phone": t.get("phone") or t.get("contact:phone") or "",
                          "postcode": t.get("addr:postcode", ""), "lat": lat, "lon": lon})

    def node(self, n):
        if len(n.tags):
            self.take("node", n, n.location.lat, n.location.lon)

    def way(self, w):
        if len(w.tags):
            self.take("way", w)

    def relation(self, r):
        if len(r.tags):
            self.take("relation", r)


t1 = time.time()
h = H()
h.apply_file(DEST)
t_parse = time.time() - t1

old = json.load(open(OLD))["rows"]
old_ids = {r["osm"] for r in old}
new_ids = {r["osm"] for r in h.rows}
again = old_ids & new_ids
# which of the old rows sit inside the extract at all? ask the file for their ids, tags or not
class Present(osmium.SimpleHandler):
    def __init__(self, want):
        super().__init__()
        self.want, self.seen = want, set()

    def node(self, n):
        if ("node/%d" % n.id) in self.want:
            self.seen.add("node/%d" % n.id)

    def way(self, w):
        if ("way/%d" % w.id) in self.want:
            self.seen.add("way/%d" % w.id)

    def relation(self, r):
        if ("relation/%d" % r.id) in self.want:
            self.seen.add("relation/%d" % r.id)


p = Present(old_ids)
p.apply_file(DEST)
by = {}
for r in h.rows:
    b = by.setdefault(r["source"], {"firms": 0, "website": 0, "phone": 0})
    b["firms"] += 1
    b["website"] += 1 if r["website"] else 0
    b["phone"] += 1 if r["phone"] else 0
summary = {"file_bytes": os.path.getsize(DEST), "downloaded_now": downloaded, "download_s": round(t_dl, 1),
           "parse_s": round(t_parse, 1), "tagged_objects_read": h.counts, "rows": len(h.rows),
           "with_website": sum(1 for r in h.rows if r["website"]), "with_phone": sum(1 for r in h.rows if r["phone"]),
           "with_website_or_phone": sum(1 for r in h.rows if r["website"] or r["phone"]),
           "by_source": dict(sorted(by.items(), key=lambda kv: -kv[1]["firms"])),
           "overpass_28_nov_rows": len(old), "of_those_inside_extract": len(p.seen),
           "found_again": len(again), "inside_but_not_found": sorted(p.seen - new_ids),
           "new_rows_not_in_28_nov": len(new_ids - old_ids)}
json.dump({"summary": summary, "rows": h.rows}, open(os.path.join(HERE, "rows.json"), "w"), indent=1)
json.dump(summary, open(os.path.join(HERE, "summary.json"), "w"), indent=1)
print(json.dumps(summary, indent=1))
