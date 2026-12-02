#!/usr/bin/env python3
"""Match OSM rows to the Companies House GM list by normalised name, with postcode as a tie-break.

Usage: python3 ch_match.py RUN.json CH.json OUT.json
A match is an exact normalised-name hit (suffixes like LTD, LIMITED, UK, & SONS, punctuation and
'the' dropped). Postcode equality is recorded beside it, not required: firms register at an
accountant's or home address as often as at the premises. Never contacts a firm.
"""
import json
import re
import sys

DROP = r"\b(the|ltd|limited|plc|llp|uk|co|company|and|sons|son|group|services|service)\b"


def norm(s):
    s = s.lower().replace("&", " and ")
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    s = re.sub(DROP, " ", s)
    return " ".join(s.split())


def main():
    run, ch, out = sys.argv[1:4]
    rows = json.load(open(run))["rows"]
    firms = json.load(open(ch))["rows"]
    idx = {}
    for f in firms:
        k = norm(f["name"])
        if k:
            idx.setdefault(k, []).append(f)
    hits = []
    for r in rows:
        k = norm(r["name"])
        m = idx.get(k, []) if k else []
        r2 = dict(r)
        if m:
            pc = r["postcode"].replace(" ", "").upper()
            best = next((f for f in m if f["postcode"].replace(" ", "").upper() == pc), m[0])
            r2["ch_number"] = best["number"]
            r2["ch_status"] = best["status"]
            r2["ch_postcode_same"] = bool(pc) and best["postcode"].replace(" ", "").upper() == pc
        hits.append(r2)
    matched = [h for h in hits if h.get("ch_number")]
    s = {
        "osm_rows": len(rows),
        "named": sum(1 for r in rows if r["name"]),
        "matched": len(matched),
        "matched_leads": sum(1 for h in matched if h["website"]),
        "matched_postcode_same": sum(1 for h in matched if h["ch_postcode_same"]),
        "matched_by_source": {},
        "ch_firms": len(firms),
        "ch_active": sum(1 for f in firms if f["status"] == "Active"),
    }
    for h in matched:
        s["matched_by_source"][h["source"]] = s["matched_by_source"].get(h["source"], 0) + 1
    json.dump({"summary": s, "rows": hits}, open(out, "w"), indent=1)
    print(json.dumps(s))


if __name__ == "__main__":
    main()
