"""Is Hyperliquid's public vault stats file (used by P-0612) stale or capped? Second source: info API vaultSummaries.

Called before the run (23 Dec 2026): the info API shows vaults created after 19 Dec that the file of 19 Dec could not
have, and the file is a capped list, so P-0612's 6 new vaults is an undercount.
Raw pulls stay in sandbox/.

    python3 -I check.py
"""
import json
import statistics
import time
import urllib.request
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SB = Path("/Users/triton/PROTEUS/sandbox/hl-vaults")
UA = {"User-Agent": "research-script/1.0", "Content-Type": "application/json"}


def get(url, body=None):
    for i in range(3):
        try:
            r = urllib.request.Request(url, headers=UA, data=json.dumps(body).encode() if body else None)
            return json.loads(urllib.request.urlopen(r, timeout=60).read())
        except Exception as e:  # noqa: BLE001
            err = e
            time.sleep(3)
    raise err


def day(ms):
    return datetime.fromtimestamp(ms / 1000, timezone.utc).strftime("%Y-%m-%d")


def shape(vs):
    s = [v.get("summary", v) for v in vs]
    made = sorted(x["createTimeMillis"] for x in s if x.get("createTimeMillis"))
    months = Counter(day(m)[:7] for m in made)
    tv = [float(x.get("tvl") or 0) for x in s if not x.get("isClosed")]
    return {"n": len(s), "unique": len({x["vaultAddress"] for x in s}), "closed": sum(bool(x.get("isClosed")) for x in s),
            "oldest": day(made[0]) if made else None, "newest": day(made[-1]) if made else None,
            "open_tvl": round(sum(tv)), "open_ge_10k": sum(t >= 10000 for t in tv),
            "created_by_month_last8": dict(sorted(months.items())[-8:])}


oct3 = json.loads((SB / "out/vaults-raw.json").read_text())
dec19 = json.loads((SB / "out-2026-12-19/vaults-raw.json").read_text())
now = get("https://stats-data.hyperliquid.xyz/Mainnet/vaults")
(SB / "stats-2026-12-23.json").write_text(json.dumps(now))
info = get("https://api.hyperliquid.xyz/info", {"type": "vaultSummaries"})
(SB / "info-2026-12-23.json").write_text(json.dumps(info))
A = lambda vs: {v.get("summary", v)["vaultAddress"] for v in vs}  # noqa: E731
o, d, n, i = A(oct3), A(dec19), A(now), A(info)
out = {"stats_3oct": shape(oct3), "stats_19dec": shape(dec19), "stats_23dec": shape(now),
       "info_api_23dec": shape(info) if info else {"n": 0},
       "in_23dec_file_not_19dec": len(n - d), "in_19dec_file_not_23dec": len(d - n), "in_19dec_not_3oct": len(d - o),
       "in_3oct_not_19dec": len(o - d), "info_not_in_23dec_file": len(i - n)}
(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
