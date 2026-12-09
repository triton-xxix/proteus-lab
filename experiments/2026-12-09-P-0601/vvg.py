"""VVG days on scan.py's 12 US names, Yahoo 60 days of 5-minute bars.

    /Users/triton/PROTEUS/.venv/bin/python3 vvg.py OUTDIR

arXiv 2605.11423 (Mesfin, MNQ futures 2021-25): a day is VVG when the absolute overnight gap, the
absolute first-30-minute return and the first-bar volume are all elevated against a 20-day baseline;
4.4% of sessions; 77.6% "reverse from their intraday peak before the close". The abstract gives no
thresholds, so mine are fixed here before the run: each of the three at or above 1.5 times its own
median over the previous 20 sessions of the same name (trailing only, no lookahead).

Outcome, chosen to be a thing one could trade and fixed before the run: does the rest of the day
(the 30-minute close to the session close) go against the first 30 minutes? Also the giveback: the
share of the move from the open to the day's extreme in the first-30m direction that the close hands
back. Each beside the same figure for every other symbol-day with 20 sessions of history.

Called before the run (9 Dec 2026): 20 to 30 VVG symbol-days of about 480 (4 to 6%); the rest of the
day opposes the first 30 minutes on 52% of them against 50% of other days: no difference.
"""
import json
import statistics
import sys

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

out_dir = sys.argv[1].rstrip("/")
K = 1.5
FIRST_SEEN = {}
rows_all, per_sym = [], {}
for s in scan.STOCKS:
    raw = scan.yahoo_5m(s)
    days = {}
    # Fix after the first run (9 Dec, 60 symbol-days instead of about 250): scan.yahoo_5m applies
    # today's UTC offset to every bar, so sessions before the US clock change on 1 Nov 2026 read as
    # 08:30 to 15:00 and a 09:30 filter cut their first hour and dropped them. A data fix, not a
    # threshold change: the session is now the day's own first bar plus 390 minutes.
    first = {}
    for ts, d, m, o, h, l, c, v in raw:
        first[d] = min(first.get(d, m), m)
    FIRST_SEEN.update({(s, d): first[d] for d in first})
    for ts, d, m, o, h, l, c, v in raw:
        if first[d] in (510, 570) and first[d] <= m < first[d] + 390:
            days.setdefault(d, []).append((m - first[d] + 570, o, h, l, c, v))
    feats, prev_close = [], None
    for d in sorted(days):
        bars = sorted(days[d])
        if len(bars) < 70 or bars[0][0] != 570:
            prev_close = bars[-1][4]
            continue
        op, close = bars[0][1], bars[-1][4]
        c30 = bars[5][4]
        f = {"sym": s, "date": d, "gap": abs(op / prev_close - 1) if prev_close else None,
             "r30": c30 / op - 1, "vol1": bars[0][5], "rest": close / c30 - 1}
        up = f["r30"] > 0
        ext = max(b[2] for b in bars) if up else min(b[3] for b in bars)
        move = abs(ext / op - 1)
        f["giveback"] = (abs(ext - close) / abs(ext - op)) if move > 0 else None
        feats.append(f)
        prev_close = close
    for i, f in enumerate(feats):
        hist = [g for g in feats[max(0, i - 20):i] if g["gap"] is not None]
        if len(hist) < 20 or f["gap"] is None:
            continue
        mg = statistics.median(g["gap"] for g in hist)
        mr = statistics.median(abs(g["r30"]) for g in hist)
        mv = statistics.median(g["vol1"] for g in hist)
        f["vvg"] = bool(f["gap"] >= K * mg and abs(f["r30"]) >= K * mr and f["vol1"] >= K * mv)
        f["opposes"] = bool(f["rest"] * f["r30"] < 0)
        f["fade_ret"] = -f["rest"] if f["r30"] > 0 else f["rest"]
        rows_all.append(f)
    per_sym[s] = sum(1 for f in rows_all if f["sym"] == s and f.get("vvg"))


def summ(sel):
    n = len(sel)
    if not n:
        return {"n": 0}
    gb = [f["giveback"] for f in sel if f["giveback"] is not None]
    return {"n": n, "opposes": sum(1 for f in sel if f["opposes"]), "share_opposes": round(sum(1 for f in sel if f["opposes"]) / n, 3),
            "mean_fade_pct": round(sum(f["fade_ret"] for f in sel) / n * 100, 4),
            "median_giveback": round(statistics.median(gb), 3) if gb else None,
            "share_giveback_over_half": round(sum(1 for g in gb if g > 0.5) / len(gb), 3) if gb else None}


vvg = [f for f in rows_all if f["vvg"]]
rest = [f for f in rows_all if not f["vvg"]]
dates = sorted({f["date"] for f in vvg})
out = {"threshold_times_20d_median": K, "symbol_days": len(rows_all), "vvg": summ(vvg), "other": summ(rest),
       "vvg_share": round(len(vvg) / len(rows_all), 4) if rows_all else None,
       "vvg_distinct_dates": len(dates), "vvg_by_symbol": per_sym,
       "vvg_dates": {d: sum(1 for f in vvg if f["date"] == d) for d in dates},
       "span": [min(f["date"] for f in rows_all), max(f["date"] for f in rows_all)] if rows_all else None,
       "spy_first_bar_minute_by_count": {str(k): sum(1 for (s, d), v in FIRST_SEEN.items() if s == "SPY" and v == k)
                                         for k in sorted({v for (s, d), v in FIRST_SEEN.items() if s == "SPY"})},
       "spy_last_date_first_bar_510": max([d for (s, d), v in FIRST_SEEN.items() if s == "SPY" and v == 510] or [None])}
json.dump({"summary": out, "vvg_rows": vvg}, open(out_dir + "/results.json", "w"), indent=1)
print(json.dumps(out, indent=1))
