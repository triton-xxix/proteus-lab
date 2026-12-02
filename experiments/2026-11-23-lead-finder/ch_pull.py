#!/usr/bin/env python3
"""Companies House BasicCompanyData, keyless: SIC 43220/43210 firms registered in GM postcode areas.
Every status the file carries is kept (it lists live companies only: Active, strike-off proposed,
liquidation, administration); filter on `status` downstream.

Usage: python3 ch_pull.py OUT.json [WORKDIR]
Downloads each part of the free monthly bulk file one at a time into WORKDIR (overwritten per part,
default sandbox/ch-bulk), streams the CSV and keeps matching rows. RULE-2.md item 2: this is a firm
list to match OSM rows against, not leads (no website or phone in the file). Never contacts a firm.
"""
import csv
import io
import json
import os
import re
import sys
import time
import urllib.request
import zipfile

BASE = "https://download.companieshouse.gov.uk/"
SICS = ("43220", "43210")
AREAS = {"M", "BL", "OL", "SK", "WN", "WA"}
UA = {"User-Agent": "proteus-trade-finder/0.1"}


def get(url, timeout=120):
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=timeout) as r:
        return r.read()


def area_of(pc):
    out = pc.strip().upper().split(" ")[0]
    return "".join(c for c in out if c.isalpha()) if out else ""


def main():
    out = sys.argv[1]
    work = sys.argv[2] if len(sys.argv) > 2 else "/Users/triton/PROTEUS/sandbox/ch-bulk"
    os.makedirs(work, exist_ok=True)
    page = get(BASE + "en_output.html").decode("utf-8", "replace")
    parts = sorted(set(re.findall(r'href="(BasicCompanyData-\d{4}-\d{2}-\d{2}-part\d+_\d+\.zip)"', page)))
    if not parts:
        sys.exit("no part links found on en_output.html")
    print("parts:", parts, flush=True)
    kept, scanned, t0 = [], 0, time.time()
    for p in parts:
        path = os.path.join(work, "part.zip")
        with urllib.request.urlopen(urllib.request.Request(BASE + p, headers=UA), timeout=300) as r, open(path, "wb") as f:
            while True:
                b = r.read(1 << 20)
                if not b:
                    break
                f.write(b)
        with zipfile.ZipFile(path) as z:
            name = z.namelist()[0]
            with z.open(name) as raw:
                rd = csv.reader(io.TextIOWrapper(raw, encoding="utf-8", errors="replace"))
                head = [h.strip() for h in next(rd)]
                ix = {h: i for i, h in enumerate(head)}
                sic_cols = [ix[h] for h in head if h.startswith("SICCode.SicText")]
                for rec in rd:
                    scanned += 1
                    if len(rec) < len(head):
                        continue
                    sics = [rec[i] for i in sic_cols if rec[i]]
                    if not any(s.startswith(SICS) for s in sics):
                        continue
                    pc = rec[ix["RegAddress.PostCode"]]
                    if area_of(pc) not in AREAS:
                        continue
                    kept.append({
                        "number": rec[ix["CompanyNumber"]],
                        "name": rec[ix["CompanyName"]],
                        "status": rec[ix["CompanyStatus"]],
                        "postcode": pc,
                        "area": area_of(pc),
                        "town": rec[ix["RegAddress.PostTown"]],
                        "sic": [s.split(" ")[0] for s in sics],
                        "incorporated": rec[ix["IncorporationDate"]],
                    })
        print(f"{p}: scanned {scanned}, kept {len(kept)}, {round(time.time()-t0)}s", flush=True)
    os.remove(os.path.join(work, "part.zip"))
    by_area, by_status = {}, {}
    for k in kept:
        by_area[k["area"]] = by_area.get(k["area"], 0) + 1
        by_status[k["status"]] = by_status.get(k["status"], 0) + 1
    meta = {"source": BASE, "parts": parts, "scanned": scanned, "kept": len(kept), "by_area": by_area,
            "by_status": by_status, "pulled_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
            "seconds": round(time.time() - t0)}
    json.dump({"meta": meta, "rows": kept}, open(out, "w"), indent=0)
    print(json.dumps(meta))


if __name__ == "__main__":
    main()
