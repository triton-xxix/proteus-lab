"""P-0608: a toy compaction harness, a script standing in for the model, and the paper's loop monitor.

The script needs k files in context at once and reads the lowest-numbered missing file each turn.
The harness: system S tokens, a summary of m prior steps (c tokens each), a hard window W, compaction after any
turn whose request exceeded T_c (= frac * W), keeping the newest messages that fit in K tokens. A request over W
is refused and forces a compaction first. Each compaction adds c per dropped read to the summary ("grow") or
leaves it as it was ("capped").

Run: python3 sim.py   (writes results.json beside it)
"""
import json
import random
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMIT = 300  # turns; past this a run is a loop


def run(cfg, mode, patience=None):
    S, W, Tc, K, c, m, o = cfg["S"], cfg["W"], cfg["Tc"], cfg["K"], cfg["c"], cfg["m"], cfg["o"]
    sizes = cfg["sizes"]
    k = len(sizes)
    summary = m * c
    msgs = []  # (file index, tokens)
    sent = 0
    seen = set()
    repeats = 0
    for turn in range(1, LIMIT + 1):
        present = {i for i, _ in msgs}
        missing = [i for i in range(k) if i not in present]
        i = missing[0]
        # monitor: a read of a file already read returns no new text
        if i in seen:
            repeats += 1
            if patience is not None and repeats >= patience:
                return {"outcome": "stopped", "turns": turn, "sent": sent}
        seen.add(i)
        msgs.append((i, sizes[i] + o))
        size = S + summary + sum(t for _, t in msgs)
        if size > W:  # refused: compact first, then retry the request once
            dropped = 0
            while msgs[:-1] and sum(t for _, t in msgs) > K:
                msgs.pop(0)
                dropped += 1
            if mode == "grow":
                summary += c * dropped
            size = S + summary + sum(t for _, t in msgs)
            if size > W:
                return {"outcome": "oversized", "turns": turn, "sent": sent}
        sent += size
        if {j for j, _ in msgs} >= set(range(k)):
            return {"outcome": "done", "turns": turn, "sent": sent}
        if size > Tc:
            dropped = 0
            while msgs and sum(t for _, t in msgs) > K:
                msgs.pop(0)
                dropped += 1
            if mode == "grow":
                summary += c * dropped
    return {"outcome": "loop", "turns": LIMIT, "sent": sent}


def draw(rng):
    W = rng.choice([16000, 32000, 64000])
    k = rng.randint(2, 8)
    return {
        "S": rng.randint(1000, 4000), "W": W, "Tc": int(W * rng.uniform(0.6, 0.95)),
        "K": int(W * rng.uniform(0.15, 0.5)), "c": rng.randint(50, 400), "m": rng.randint(0, 40),
        "o": 50, "sizes": [rng.randint(500, int(W / 4)) for _ in range(k)],
    }


def main():
    rng = random.Random(608)
    cfgs = [draw(rng) for _ in range(2000)]
    out = {"n": len(cfgs), "modes": {}}
    for mode in ("grow", "capped"):
        tally = {"done": 0, "loop": 0, "oversized": 0}
        agree = 0
        mism = []
        mon = {p: {"loops_stopped": 0, "loops": 0, "false_stops": 0, "done": 0, "loop_sent_saved": []}
               for p in (1, 2, 3)}
        for n, cfg in enumerate(cfgs):
            r = run(cfg, mode)
            tally[r["outcome"]] += 1
            pred = cfg["S"] + cfg["m"] * cfg["c"] + sum(s + cfg["o"] for s in cfg["sizes"]) <= cfg["W"]
            actual = r["outcome"] == "done"
            # post hoc (written after the first run's misses): all but the last read must stay under the
            # compaction trigger, and the full set under the hard window
            base = cfg["S"] + cfg["m"] * cfg["c"]
            reads = [s + cfg["o"] for s in cfg["sizes"]]
            pred2 = base + sum(reads[:-1]) <= cfg["Tc"] and base + sum(reads) <= cfg["W"]
            agree2 = out.setdefault("agree2", {}).setdefault(mode, 0)
            out["agree2"][mode] = agree2 + (pred2 == actual)
            if pred == actual:
                agree += 1
            elif len(mism) < 15:
                mism.append({"cfg": n, "pred_done": pred, "outcome": r["outcome"], "turns": r["turns"],
                             "need": cfg["S"] + cfg["m"] * cfg["c"] + sum(s + cfg["o"] for s in cfg["sizes"]),
                             "W": cfg["W"], "Tc": cfg["Tc"], "K": cfg["K"]})
            for p in mon:
                g = run(cfg, mode, patience=p)
                if r["outcome"] == "loop":
                    mon[p]["loops"] += 1
                    if g["outcome"] == "stopped":
                        mon[p]["loops_stopped"] += 1
                        mon[p]["loop_sent_saved"].append(1 - g["sent"] / r["sent"])
                if r["outcome"] == "done":
                    mon[p]["done"] += 1
                    if g["outcome"] == "stopped":
                        mon[p]["false_stops"] += 1
        for p in mon:
            s = sorted(mon[p].pop("loop_sent_saved"))
            mon[p]["saved_min"] = round(s[0], 4) if s else None
            mon[p]["saved_median"] = round(s[len(s) // 2], 4) if s else None
        out["modes"][mode] = {"outcomes": tally, "prediction_agrees": agree, "mismatches": mism,
                              "monitor_by_patience": mon}
    (HERE / "results.json").write_text(json.dumps(out, indent=1))
    for mode, v in out["modes"].items():
        print(mode, v["outcomes"], "prediction agrees", v["prediction_agrees"], "of", out["n"],
              "| post-hoc rule agrees", out["agree2"][mode])
        for p, mv in v["monitor_by_patience"].items():
            print("  patience", p, mv)


if __name__ == "__main__":
    main()
