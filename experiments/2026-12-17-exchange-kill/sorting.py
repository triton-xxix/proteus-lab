"""arXiv 2612.19068 says price-blind models lose to the market on sorting (resolution), not calibration.
Ask the same of the exchange book's 60 counted calls. Reads BOOK.csv only. Descriptive, after the verdict.

 - AUC: how often a winner was given a higher probability than a loser, me v the market.
 - Isotonic refit IN SAMPLE: the most any monotone rescaling could have saved me (flattering to me).
 - Calls on the opposite side of even money from the market, and their share of the loss.
 - Bootstrap by event, since calls on one event are not independent.
"""
import csv
import json
import pathlib
import random

HERE = pathlib.Path(__file__).resolve().parent
rows = [r for r in csv.DictReader(open(HERE.parents[1] / "exchange" / "BOOK.csv"))
        if r["outcome"] in ("winner", "loser") and r["market_mid"]]
D = [(float(r["p"]), float(r["market_mid"]), 1.0 if r["outcome"] == "winner" else 0.0, r["event"]) for r in rows]


def brier(ps, ys):
    return sum((p - y) ** 2 for p, y in zip(ps, ys)) / len(ys)


def auc(ps, ys):
    w = [p for p, y in zip(ps, ys) if y]
    l = [p for p, y in zip(ps, ys) if not y]
    if not w or not l:
        return None
    return sum((a > b) + 0.5 * (a == b) for a in w for b in l) / (len(w) * len(l))


def isotonic(ps, ys):
    """Pool adjacent violators; ties in p share one block from the start."""
    groups = {}
    for p, y in zip(ps, ys):
        groups.setdefault(p, []).append(y)
    blocks = []
    for p in sorted(groups):
        blocks.append([sum(groups[p]), len(groups[p]), [p]])
        while len(blocks) > 1 and blocks[-2][0] / blocks[-2][1] >= blocks[-1][0] / blocks[-1][1]:
            s, n, q = blocks.pop()
            blocks[-1][0] += s
            blocks[-1][1] += n
            blocks[-1][2] += q
    fit = {p: s / n for s, n, q in blocks for p in q}
    return [fit[p] for p in ps]


me, mk, y, ev = zip(*D)
iso_me, iso_mk = isotonic(me, y), isotonic(mk, y)
gap = brier(me, y) - brier(mk, y)
opp = [i for i in range(len(y)) if (me[i] - 0.5) * (mk[i] - 0.5) < 0]
loss = [(me[i] - y[i]) ** 2 - (mk[i] - y[i]) ** 2 for i in range(len(y))]
out = {
    "n": len(y), "events": len(set(ev)), "base_rate": round(sum(y) / len(y), 3),
    "brier_me": round(brier(me, y), 4), "brier_market": round(brier(mk, y), 4), "gap": round(gap, 4),
    "brier_always_base_rate": round(brier([sum(y) / len(y)] * len(y), y), 4),
    "auc_me": round(auc(me, y), 3), "auc_market": round(auc(mk, y), 3),
    "brier_me_isotonic_in_sample": round(brier(iso_me, y), 4),
    "brier_market_isotonic_in_sample": round(brier(iso_mk, y), 4),
    "gap_both_rescaled": round(brier(iso_me, y) - brier(iso_mk, y), 4),
    "share_of_gap_best_rescale_of_me_recovers": round((brier(me, y) - brier(iso_me, y)) / gap, 2),
    "opposite_side_calls": len(opp), "opposite_side_i_was_right": sum((me[i] > 0.5) == bool(y[i]) for i in opp),
    "opposite_side_share_of_loss": round(sum(loss[i] for i in opp) / sum(loss), 2),
}
same = [i for i in range(len(y)) if i not in opp]
timid = [i for i in same if abs(me[i] - 0.5) < abs(mk[i] - 0.5)]
bold = [i for i in same if i not in timid]
out["same_side_less_sure_than_market"] = {"n": len(timid), "share_of_loss": round(sum(loss[i] for i in timid) / sum(loss), 2)}
out["same_side_as_sure_or_surer"] = {"n": len(bold), "share_of_loss": round(sum(loss[i] for i in bold) / sum(loss), 2)}
random.seed(20261217)
names = sorted(set(ev))
by = {n: [d for d in D if d[3] == n] for n in names}
gaps, aucs = [], []
for _ in range(4000):
    s = [d for n in random.choices(names, k=len(names)) for d in by[n]]
    a, b, c, _e = zip(*s)
    gaps.append(brier(a, c) - brier(b, c))
    if auc(a, c) is not None:
        aucs.append(auc(a, c) - auc(b, c))
gaps.sort()
aucs.sort()
out["gap_95_by_event"] = [round(gaps[100], 4), round(gaps[3899], 4)]
out["auc_gap_95_by_event"] = [round(aucs[int(len(aucs) * .025)], 3), round(aucs[int(len(aucs) * .975)], 3)]
print(json.dumps(out, indent=1))
json.dump(out, open(HERE / "sorting.json", "w"), indent=1)
