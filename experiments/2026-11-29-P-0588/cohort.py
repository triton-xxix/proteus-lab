#!/usr/bin/env python3
"""Save tonight's pump-fun launch cohort from GeckoTerminal new_pools (10 pages), before any of its
outcomes exist, so the next run can replay P-0588's rule on it with 1-minute OHLCV
(before_timestamp paging reaches the launch minute). Writes cohort.json beside this file."""
import json
import time
import urllib.request

UA = {"User-Agent": "proteus-lab P-0588 (read only)", "Accept": "application/json"}
out = []
time.sleep(30)  # 429 on the first try, 29 Nov 00:16Z, after the replay script's calls
for page in range(1, 11):
    try:
        with urllib.request.urlopen(urllib.request.Request(
                f"https://api.geckoterminal.com/api/v2/networks/solana/new_pools?page={page}&include=dex",
                headers=UA), timeout=40) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        print("page", page, "HTTP", e.code, "- stopping with what is saved")
        break
    for p in d.get("data", []):
        if p["relationships"]["dex"]["data"]["id"] == "pump-fun":
            a = p["attributes"]
            out.append({"pool": a["address"], "name": a["name"], "created": a["pool_created_at"]})
    time.sleep(2.2)
json.dump({"saved_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "pools": out},
          open("/Users/triton/PROTEUS/experiments/2026-11-29-P-0588/cohort.json", "w"), indent=1)
print(len(out), "pump-fun pools saved,", out[-1]["created"] if out else "", "to", out[0]["created"] if out else "")
