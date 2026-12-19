"""P-0611: P-0608's toy harness with a random reading order and the paper's epoch governor.

arXiv 2612.29384 section 6 (read tonight in the HTML full text): the governor counts compaction epochs since the
last progress event and stops forwarding after repeated epochs without progress; a tool result is progress only if
its call is new and it brings previously unseen text. In this toy, progress = a read of a file never read before
in the run (a re-read brings no unseen text). The governor stops a run once E compactions have passed since the
last progress (E = 1, 2, 3).

The script now reads a random missing file each turn (seeded per run), so a run that lost files to compaction can
come back in a different order and sometimes finish. Same 2,000 settings and seed as P-0608, three seeds each.

Called before the run (20 Dec 2026 00:04, the 19 Dec nightly): random order makes some finishing runs need a re-read, about 5% of
finishers; E = 1 wrongly stops most of those; E = 2 wrongly stops under 1% of finishers; every E stops every loop.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-19-P-0611/sim2.py
"""
import json
import random
import sys
from pathlib import Path

sys.path.insert(0, "/Users/triton/PROTEUS/experiments/2026-12-19-P-0608")
from sim import draw  # noqa: E402  (the same settings generator)

HERE = Path(__file__).resolve().parent
LIMIT = 300


def run(cfg, mode, seed, E=None):
    S, W, Tc, K, c, m, o = cfg["S"], cfg["W"], cfg["Tc"], cfg["K"], cfg["c"], cfg["m"], cfg["o"]
    sizes = cfg["sizes"]
    k = len(sizes)
    rng = random.Random(seed)
    summary = m * c
    msgs, seen = [], set()
    sent, rereads, since_progress = 0, 0, 0

    def compact():
        nonlocal summary, since_progress
        dropped = 0
        while msgs and sum(t for _, t in msgs) > K:
            msgs.pop(0)
            dropped += 1
        if mode == "grow":
            summary += c * dropped
        since_progress += 1

    for turn in range(1, LIMIT + 1):
        if E is not None and since_progress >= E:
            return {"outcome": "stopped", "turns": turn, "sent": sent, "rereads": rereads}
        present = {i for i, _ in msgs}
        missing = [i for i in range(k) if i not in present]
        i = rng.choice(missing)
        if i in seen:
            rereads += 1
        else:
            since_progress = 0
            seen.add(i)
        msgs.append((i, sizes[i] + o))
        size = S + summary + sum(t for _, t in msgs)
        if size > W:
            # refused: compact all but the new read, then retry once
            last = msgs.pop()
            compact()
            msgs.append(last)
            size = S + summary + sum(t for _, t in msgs)
            if size > W:
                return {"outcome": "oversized", "turns": turn, "sent": sent, "rereads": rereads}
        sent += size
        if {j for j, _ in msgs} >= set(range(k)):
            return {"outcome": "done", "turns": turn, "sent": sent, "rereads": rereads}
        if size > Tc:
            compact()
    return {"outcome": "loop", "turns": LIMIT, "sent": sent, "rereads": rereads}


def main():
    rng = random.Random(608)
    cfgs = [draw(rng) for _ in range(2000)]
    out = {"n_settings": len(cfgs), "seeds_each": 3, "modes": {}}
    for mode in ("grow", "capped"):
        res = {"done": 0, "loop": 0, "oversized": 0, "done_with_reread": 0,
               "governor": {E: {"loops": 0, "loops_stopped": 0, "done": 0, "false_stops": 0,
                                "false_stops_needed_reread": 0, "saved": []} for E in (1, 2, 3)}}
        for n, cfg in enumerate(cfgs):
            for s in range(3):
                seed = n * 10 + s
                r = run(cfg, mode, seed)
                res[r["outcome"]] += 1
                if r["outcome"] == "done" and r["rereads"] > 0:
                    res["done_with_reread"] += 1
                for E, g in res["governor"].items():
                    q = run(cfg, mode, seed, E)
                    if r["outcome"] == "loop":
                        g["loops"] += 1
                        if q["outcome"] == "stopped":
                            g["loops_stopped"] += 1
                            g["saved"].append(1 - q["sent"] / r["sent"])
                    if r["outcome"] == "done":
                        g["done"] += 1
                        if q["outcome"] == "stopped":
                            g["false_stops"] += 1
                            if r["rereads"] > 0:
                                g["false_stops_needed_reread"] += 1
        for g in res["governor"].values():
            s = sorted(g.pop("saved"))
            g["saved_median"] = round(s[len(s) // 2], 4) if s else None
            g["saved_min"] = round(s[0], 4) if s else None
        out["modes"][mode] = res
    (HERE / "results.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
