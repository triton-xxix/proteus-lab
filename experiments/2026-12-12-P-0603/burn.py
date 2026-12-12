"""P-0603: how fast did something spend GitHub's unauthenticated allowance on this address after the 00:16Z reset on 10 Dec?

Reads experiments/2026-12-09-github-allowance/samples.jsonl (one rate_limit reading a minute; rate_limit reads are
free). Splits the readings by reset window, and in each window gives calls spent per minute between readings,
whether the spend is steady or in bursts, and when the window ran dry. Cross-checks the 9 and 10 Dec decision
logs for any Proteus call to api.github.com in the same minutes. Writes burn.json.
"""
import json, pathlib, statistics
from datetime import datetime, timezone

HERE = pathlib.Path(__file__).resolve().parent
S = [json.loads(l) for l in open("/Users/triton/PROTEUS/experiments/2026-12-09-github-allowance/samples.jsonl")]


def t(s):
    return datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ").replace(tzinfo=timezone.utc)


mine = []
for day in ("2026-12-09", "2026-12-10"):
    p = pathlib.Path(f"/Users/triton/PROTEUS/state/unattended-decisions-{day}.jsonl")
    if p.exists():
        for line in p.open():
            d = json.loads(line)
            if "api.github.com" in (d.get("detail") or "") and "rate_limit" not in (d.get("detail") or ""):
                mine.append(d["ts"])

windows = {}
for s in S:
    windows.setdefault(s["reset"], []).append(s)
out = {"samples": len(S), "first": S[0]["at"], "last": S[-1]["at"], "proteus_github_calls_9_10_dec_not_rate_limit": mine,
       "windows": []}
for reset, rows in windows.items():
    deltas = []
    for a, b in zip(rows, rows[1:]):
        mins = (t(b["at"]) - t(a["at"])).total_seconds() / 60
        deltas.append({"at": b["at"], "spent": b["used"] - a["used"], "per_min": round((b["used"] - a["used"]) / mins, 2)})
    spends = [d["spent"] for d in deltas]
    dry = next((r["at"] for r in rows if r["remaining"] == 0), None)
    w = {"reset_at": rows[0]["reset_at"], "readings": len(rows), "from": rows[0]["at"], "to": rows[-1]["at"],
         "used_first": rows[0]["used"], "used_last": rows[-1]["used"], "ran_dry_at": dry,
         "minutes_with_spend": sum(1 for x in spends if x > 0), "minutes_zero": sum(1 for x in spends if x == 0),
         "mean_per_min": round(statistics.mean(spends), 2) if spends else None,
         "max_in_a_minute": max(spends) if spends else None, "deltas": deltas}
    out["windows"].append(w)
(HERE / "burn.json").write_text(json.dumps(out, indent=1))
for w in out["windows"]:
    print({k: v for k, v in w.items() if k != "deltas"})
    print("  spends:", [d["spent"] for d in w["deltas"]])
print("proteus github calls (not rate_limit) 9-10 Dec:", mine)
