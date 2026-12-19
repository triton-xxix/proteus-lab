"""P-0612: Hyperliquid's public vaults eleven weeks after the 3 Oct 2026 pull (intel/invo-copy-trading.md).

Same definitions as sandbox/hl-vaults/pull.py and closed.py: closed = summary.isClosed; funded = open with tvl at
least 10,000; all-time PnL = last value of the allTime pnl series; a closed vault "lost" if its all-time PnL is
below zero, among those with more than 1 dollar either way. The cohort is the 236 funded open vaults of 3 Oct,
followed by vault address. Raw pulls stay in sandbox/ (7 MB); only the summary is kept here.

Called before the run (20 Dec 2026 00:10, the 19 Dec nightly): the closed share is about 70% (67% on 3 Oct), the
losing share of closed vaults is about 71% again, and about 15% of the 236 funded vaults have closed since.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-19-P-0612/cohort.py
"""
import json
import pathlib
import time
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OLD = pathlib.Path("/Users/triton/PROTEUS/sandbox/hl-vaults/out/vaults-raw.json")
NEWDIR = pathlib.Path("/Users/triton/PROTEUS/sandbox/hl-vaults/out-2026-12-19")
NEWDIR.mkdir(parents=True, exist_ok=True)


def last(v, period):
    for p, series in v.get("pnls", []) or []:
        if p == period and series:
            try:
                return float(series[-1])
            except Exception:
                try:
                    return float(series[-1][1])
                except Exception:
                    return None
    return None


def tvl(v):
    try:
        return float(v.get("summary", v).get("tvl", 0) or 0)
    except Exception:
        return 0.0


def summarise(vs):
    closed = [v for v in vs if v.get("summary", {}).get("isClosed")]
    c_at = [x for x in (last(v, "allTime") for v in closed) if x is not None]
    nz = [x for x in c_at if abs(x) > 1]
    funded = [v for v in vs if not v.get("summary", {}).get("isClosed") and tvl(v) >= 10_000]
    f_at = [x for x in (last(v, "allTime") for v in funded) if x is not None]
    return {"vaults": len(vs), "closed": len(closed), "closed_share": round(len(closed) / len(vs), 4),
            "closed_negative_share_of_nonzero": round(sum(1 for x in nz if x < 0) / len(nz), 4) if nz else None,
            "closed_sum_pnl_usd": round(sum(c_at)), "funded_open": len(funded),
            "funded_alltime_negative_share": round(sum(1 for x in f_at if x < 0) / len(f_at), 4) if f_at else None}


old = json.loads(OLD.read_text())
req = urllib.request.Request("https://stats-data.hyperliquid.xyz/Mainnet/vaults", headers={"User-Agent": "proteus-lab"})
new = json.loads(urllib.request.urlopen(req, timeout=90).read())
(NEWDIR / "vaults-raw.json").write_text(json.dumps(new))

addr = lambda v: v.get("summary", {}).get("vaultAddress")  # noqa: E731
now = {addr(v): v for v in new}
cohort = [v for v in old if not v.get("summary", {}).get("isClosed") and tvl(v) >= 10_000]
fate = {"still_open": 0, "closed": 0, "missing": 0, "still_open_ge_10k": 0}
pnl_moves, closed_pnls, closed_tvl_then = [], [], 0.0
for v in cohort:
    w = now.get(addr(v))
    if w is None:
        fate["missing"] += 1
        continue
    if w.get("summary", {}).get("isClosed"):
        fate["closed"] += 1
        closed_tvl_then += tvl(v)
        x = last(w, "allTime")
        if x is not None:
            closed_pnls.append(x)
    else:
        fate["still_open"] += 1
        if tvl(w) >= 10_000:
            fate["still_open_ge_10k"] += 1
        a, b = last(v, "allTime"), last(w, "allTime")
        if a is not None and b is not None:
            pnl_moves.append(b - a)
olds = {addr(v) for v in old}
born = [v for v in new if addr(v) not in olds]
out = {"pulled_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
       "then_2026_10_03": summarise(old), "now": summarise(new),
       "cohort_3oct_funded_open": len(cohort), "cohort_fate": fate,
       "cohort_closed_share": round(fate["closed"] / len(cohort), 4) if cohort else None,
       "cohort_closed_tvl_then_usd": round(closed_tvl_then),
       "cohort_closed_alltime_negative": sum(1 for x in closed_pnls if x < 0), "cohort_closed_with_pnl": len(closed_pnls),
       "cohort_open_pnl_change_positive_share": round(sum(1 for x in pnl_moves if x > 0) / len(pnl_moves), 4) if pnl_moves else None,
       "cohort_open_pnl_change_sum_usd": round(sum(pnl_moves)) if pnl_moves else None,
       "born_since": len(born), "born_since_closed": sum(1 for v in born if v.get("summary", {}).get("isClosed"))}
(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps(out, indent=1))
