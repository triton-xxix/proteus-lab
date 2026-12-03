"""P-0594: Smarkets Munich daily-high ladders read just after 00:00 UTC on 3 Dec, twice.

Usage: python3 minute.py OUTDIR   (appends one line per market to OUTDIR/reads.jsonl with the read time)
Keyless: /v3/markets/<ids>/ for state, info.reason and modified; /v3/markets/<id>/contracts/ for each
contract's state.
"""
import json
import sys
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone

IDS = {"181909670": "30 Nov", "182433542": "2 Dec", "182644856": "3 Dec", "182879373": "4 Dec"}
UA = {"User-Agent": "proteus"}
out = sys.argv[1]


def get(url):
    try:
        return json.load(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30))
    except urllib.error.HTTPError as e:
        return {"http": e.code}


now = datetime.now(timezone.utc).isoformat(timespec="seconds")
m = get("https://api.smarkets.com/v3/markets/%s/" % ",".join(IDS))
got = {x["id"]: x for x in m.get("markets", [])}
with open(out + "/reads.jsonl", "a") as f:
    for mid, day in IDS.items():
        x = got.get(mid)
        row = {"read_utc": now, "market_id": mid, "day": day}
        if x:
            c = get("https://api.smarkets.com/v3/markets/%s/contracts/" % mid)
            row.update(state=x["state"], reason=(x.get("info") or {}).get("reason"), modified=x.get("modified"),
                       contracts={k["name"]: k.get("state_or_outcome") or k.get("state") for k in c.get("contracts", [])})
            time.sleep(1)
        else:
            row["state"] = "not answered"
        f.write(json.dumps(row) + "\n")
        print(json.dumps(row))
