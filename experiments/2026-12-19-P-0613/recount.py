"""P-0613: every edge-desk forward week, counted by script from DUE.md's result cells.

A forward week is a DUE row whose description says "forward week" and whose result cell is filled. Each edge's
verdict is the first PASS or FAIL after its first mention in the result cell, or the cell's leading verdict word
("PASS both", "FAIL for both") when its own stretch has none. A cell that names no edge takes the edges from the
description (D-031). Week number = order of the edge's rows. Binomial p two-sided against a coin.

Called before the run (20 Dec 2026, the 19 Dec nightly): it reproduces the hand count of 9 passes in 21 weeks
(6 of 14 first, 3 of 6 second, 0 of 1 third), the binomial p is about 0.66, and no family is significant; ORB is
the best family at roughly two in three.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-19-P-0613/recount.py
"""
import json
import math
import pathlib
import re

HERE = pathlib.Path(__file__).resolve().parent
DUE = pathlib.Path("/Users/triton/PROTEUS/DUE.md").read_text().splitlines()
FAMILY = {"E-011": "direction", "E-012": "ORB", "E-013": "VWAP", "E-014": "ORB", "E-015": "ORB", "E-016": "direction",
          "E-017": "gap", "E-018": "direction", "E-019": "ORB", "E-020": "gap", "E-021": "ORB", "E-022": "ORB",
          "E-023": "reversion", "E-024": "reversion", "E-025": "reversion"}


def binom_p(k, n):
    pk = math.comb(n, k) / 2 ** n
    return min(1.0, sum(math.comb(n, i) / 2 ** n for i in range(n + 1) if math.comb(n, i) / 2 ** n <= pk + 1e-15))


weeks = []
for line in DUE:
    cells = [c.strip() for c in line.split("|")]
    if len(cells) < 8 or not re.match(r"D-\d{3}$", cells[1]):
        continue
    did, desc, result = cells[1], cells[3], cells[6]
    if "forward week" not in desc.lower() or not result:
        continue
    lead = re.search(r"\b(PASS|FAIL)\b", result)
    ids = []
    for m in re.finditer(r"E-0\d\d", result):
        if m.group(0) not in [i for i, _ in ids]:
            ids.append((m.group(0), m.start()))
    if not ids:
        # only the row's own edge: D-031's description also names E-017 as "the mirror of" (fixed after run 1)
        ids = [(e, None) for e in re.findall(r"E-0\d\d", desc)[:1]]
        for e, _ in ids:
            weeks.append({"due": did, "edge": e, "verdict": lead.group(1) if lead else None})
        continue
    starts = [s for _, s in ids] + [len(result)]
    for (e, s), nxt in zip(ids, starts[1:]):
        seg = result[s:nxt]
        v = re.search(r"\b(PASS|FAIL)\b", seg)
        verdict = v.group(1) if v else (lead.group(1) if lead and lead.start() < s else None)
        weeks.append({"due": did, "edge": e, "verdict": verdict})

weeks = [w for w in weeks if w["verdict"]]
weeks.sort(key=lambda w: (w["edge"], int(w["due"][2:])))
seen = {}
for w in weeks:
    seen[w["edge"]] = seen.get(w["edge"], 0) + 1
    w["week"] = seen[w["edge"]]
    w["family"] = FAMILY.get(w["edge"], "?")


def tally(rows):
    k = sum(1 for r in rows if r["verdict"] == "PASS")
    return {"pass": k, "weeks": len(rows), "rate": round(k / len(rows), 3) if rows else None,
            "binom_p": round(binom_p(k, len(rows)), 3) if rows else None}


out = {"all": tally(weeks),
       "by_week": {n: tally([w for w in weeks if w["week"] == n]) for n in sorted({w["week"] for w in weeks})},
       "by_family": {f: tally([w for w in weeks if w["family"] == f]) for f in sorted({w["family"] for w in weeks})},
       "after_a_pass": tally([w for w in weeks if w["week"] > 1]),
       "weeks": weeks}
(HERE / "results.json").write_text(json.dumps(out, indent=1))
for k in ("all", "by_week", "by_family", "after_a_pass"):
    print(k, json.dumps(out[k]))
for w in weeks:
    print(w["due"], w["edge"], w["family"], "week", w["week"], w["verdict"])
