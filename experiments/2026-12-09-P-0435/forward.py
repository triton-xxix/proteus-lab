"""P-0435: P-0434's Munich favourite count on the nights P-0434 never saw.

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-09-P-0435/forward.py

Same join and the same single cut (favourite mid 0.40 or more) as experiments/2026-11-13-P-0434/fav.py,
on markets that are in exchange/munich_outcomes.jsonl now and were not in P-0434's results.json
(its joined rows and its skipped rows both count as seen). Local files only. Paper only.
Called before the run (9 Dec 2026): 12 to 16 new nights join, 6 to 9 of them with a 0.40-plus
favourite, and those win about 55%, between the in-sample 79% and their mid; backing at the offer
makes about nothing.
"""
import csv, json, random
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
EX = Path("/Users/triton/PROTEUS/exchange")
OLD = Path("/Users/triton/PROTEUS/experiments/2026-11-13-P-0434/results.json")


def main():
    old = json.loads(OLD.read_text())
    seen = {r["market_id"] for r in old["rows"]} | {s["market_id"] for s in old["skipped"]}
    outcomes = {}
    for line in (EX / "munich_outcomes.jsonl").read_text().splitlines():
        if line.strip():
            o = json.loads(line)
            if o["market_id"] not in seen:
                outcomes[o["market_id"]] = o
    snaps = defaultdict(lambda: defaultdict(list))
    with open(EX / "SNAPSHOTS.csv") as f:
        for r in csv.DictReader(f):
            if r["market_id"] in outcomes:
                snaps[r["market_id"]][r["snap_utc"]].append(r)
    rows, skipped = [], []
    for mid_, o in sorted(outcomes.items(), key=lambda kv: kv[0]):
        by_snap = snaps.get(mid_, {})
        chosen = None
        for ts in sorted(by_snap):
            rs = by_snap[ts]
            if ts >= rs[0]["event_start"]:
                continue
            if any(r["mid"] for r in rs):
                chosen = ts
        if not chosen:
            skipped.append({"market_id": mid_, "event": o["event"], "snapshots": len(by_snap)})
            continue
        rs = by_snap[chosen]
        priced = sorted(((float(r["mid"]) / 10000.0, r) for r in rs if r["mid"]), key=lambda x: -x[0])
        p, fav = priced[0]
        spread = (float(fav["offer"]) - float(fav["bid"])) / 10000.0
        hours = None
        rows.append({"market_id": mid_, "event": o["event"], "snap_utc": chosen, "event_start": rs[0]["event_start"],
                     "two_sided": len(priced), "favourite": fav["contract"], "fav_mid": round(p, 4),
                     "fav_spread": round(spread, 4), "winner": o["winner"],
                     "fav_won": fav["contract_id"] == o["winner_id"]})
    mean = lambda xs: round(sum(xs) / len(xs), 4) if xs else None
    hi = [r for r in rows if r["fav_mid"] >= 0.40]
    lo = [r for r in rows if r["fav_mid"] < 0.40]

    def back(sel):
        pl = [((1.0 / (r["fav_mid"] + r["fav_spread"] / 2.0) - 1.0) * 0.98 if r["fav_won"] else -1.0) for r in sel]
        return {"n": len(pl), "total_units": round(sum(pl), 2), "mean_units": mean(pl)}

    rnd = random.Random(435)
    draws = 20000
    k = sum(1 for r in hi if r["fav_won"])
    p_hi = round(sum(1 for _ in range(draws) if sum(1 for r in hi if rnd.random() < r["fav_mid"]) >= k) / draws, 4) if hi else None
    summary = {"seen_in_p0434": len(seen), "new_outcomes": len(outcomes), "joined": len(rows), "skipped": len(skipped),
               "fav_won_all": sum(1 for r in rows if r["fav_won"]), "mean_fav_mid_all": mean([r["fav_mid"] for r in rows]),
               "fav_0.40_plus": {"n": len(hi), "won": k, "mean_mid": mean([r["fav_mid"] for r in hi])},
               "fav_under_0.40": {"n": len(lo), "won": sum(1 for r in lo if r["fav_won"]), "mean_mid": mean([r["fav_mid"] for r in lo])},
               "back_at_offer_0.40_plus": back(hi), "back_at_offer_under_0.40": back(lo), "back_at_offer_all": back(rows),
               "p_at_least_this_many_if_mids_true_0.40_plus": p_hi,
               "in_sample_p0434": old["summary"].get("fav_mid_0.40_plus")}
    (HERE / "results.json").write_text(json.dumps({"summary": summary, "rows": rows, "skipped": skipped}, indent=1, ensure_ascii=False))
    for r in rows:
        print(r["event"], "| snap", r["snap_utc"][5:16], "| fav", r["favourite"], r["fav_mid"], "spread", r["fav_spread"],
              "| winner", r["winner"], "| WON" if r["fav_won"] else "| lost")
    print("skipped (no two-sided snapshot before the day):", len(skipped))
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
