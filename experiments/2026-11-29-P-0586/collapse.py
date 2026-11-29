#!/usr/bin/env python3
"""P-0586, board spec L-2722#1 (Roxy via Triton): "most AI-persona tokens collapse".
Called shot, written before the pull: about 70% of AI-agent tokens sit 80%+ below their all-time
high, against about 60% for a meme-token baseline.

Keyless CoinGecko /coins/markets by category (ai-agents v meme-token), pages of 250 by market cap,
field ath_change_percentage. Survivorship: only coins still listed, so dead tokens are missing and
collapse is understated in both groups. A shuffle test on the pooled labels gives the luck figure.
"""
import json
import random
import sys
import time
import urllib.request

OUT = sys.argv[1]
UA = {"User-Agent": "proteus-lab P-0586 (read only)", "Accept": "application/json"}


def pull(cat, pages=2):
    rows = []
    for p in range(1, pages + 1):
        url = (f"https://api.coingecko.com/api/v3/coins/markets?vs_currency=usd&category={cat}"
               f"&order=market_cap_desc&per_page=250&page={p}")
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
            got = json.load(r)
        rows += got
        if len(got) < 250:
            break
        time.sleep(8)
    return [{"id": c["id"], "sym": c["symbol"], "mcap": c.get("market_cap"), "ath_chg": c.get("ath_change_percentage"),
             "ath_date": (c.get("ath_date") or "")[:10]} for c in rows if c.get("ath_change_percentage") is not None]


def share(rows, line=-80):
    return sum(1 for r in rows if r["ath_chg"] <= line) / len(rows) if rows else float("nan")


ai = pull("ai-agents")
time.sleep(8)
meme = pull("meme-token")
ai_ids = {r["id"] for r in ai}
meme_only = [r for r in meme if r["id"] not in ai_ids]  # AI-agent memes sit in both; keep the baseline clean
a, b = share(ai), share(meme_only)
pool = [(r["ath_chg"] <= -80) for r in ai + meme_only]
n_ai = len(ai)
rng = random.Random(20261129)
diffs = []
for _ in range(10000):
    rng.shuffle(pool)
    diffs.append(sum(pool[:n_ai]) / n_ai - sum(pool[n_ai:]) / (len(pool) - n_ai))
obs = a - b
p = sum(1 for d in diffs if d >= obs) / len(diffs)
med = lambda xs: sorted(xs)[len(xs) // 2]  # noqa: E731
res = {
    "pulled_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    "ai_agents": {"n": n_ai, "share_down_80": round(a, 3), "share_down_90": round(share(ai, -90), 3),
                  "median_ath_chg": round(med([r["ath_chg"] for r in ai]), 1)},
    "meme_baseline": {"n": len(meme_only), "share_down_80": round(b, 3), "share_down_90": round(share(meme_only, -90), 3),
                      "median_ath_chg": round(med([r["ath_chg"] for r in meme_only]), 1)},
    "overlap_removed": len(meme) - len(meme_only),
    "diff": round(obs, 3), "shuffle_p_one_sided": p,
    "called": {"ai_share_down_80": 0.70, "meme_share_down_80": 0.60},
    "ai_top20": sorted(ai, key=lambda r: -(r["mcap"] or 0))[:20],
}
json.dump(res, open(OUT, "w"), indent=1)
print(json.dumps({k: v for k, v in res.items() if k != "ai_top20"}, indent=1))
