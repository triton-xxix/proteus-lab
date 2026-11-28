#!/usr/bin/env python3
"""Why did area["admin_level"="6"]["name"="Greater Manchester"] return 0 rows on 23 Nov?
Lists every relation named Greater Manchester with its boundary tags, then counts craft rows
inside each one as an Overpass area. Keyless, read only."""
import json
import urllib.parse
import urllib.request

EP = "https://overpass-api.de/api/interpreter"
UA = {"User-Agent": "proteus-trade-finder/0.1"}


def q(s):
    body = urllib.parse.urlencode({"data": s}).encode()
    with urllib.request.urlopen(urllib.request.Request(EP, data=body, headers=UA), timeout=150) as r:
        return json.load(r)


rels = q('[out:json][timeout:60];rel["name"="Greater Manchester"];out tags;')["elements"]
out = []
for r in rels:
    t = r.get("tags", {})
    row = {"id": r["id"], "type": t.get("type"), "boundary": t.get("boundary"),
           "admin_level": t.get("admin_level"), "designation": t.get("designation")}
    try:
        c = q(f'[out:json][timeout:90];area(id:{3600000000 + r["id"]})->.a;'
              'nwr["craft"~"^(plumber|hvac|heating_engineer|gas_fitter)$"](area.a);out count;')
        row["craft_rows"] = c["elements"][0]["tags"]["total"] if c["elements"] else 0
    except Exception as e:  # noqa: BLE001
        row["craft_rows"] = f"error {type(e).__name__}"
    out.append(row)
    print(row)
json.dump(out, open("/Users/triton/PROTEUS/experiments/2026-11-23-lead-finder/area-lookup-2026-11-28.json", "w"), indent=1)
