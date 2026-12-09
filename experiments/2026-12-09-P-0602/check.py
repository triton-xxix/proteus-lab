"""P-0602: how many scanner sessions carry a shifted clock, and does any stock rule read it?

    /Users/triton/PROTEUS/.venv/bin/python3 /Users/triton/PROTEUS/experiments/2026-12-09-P-0602/check.py
"""
import inspect
import json
import os
import re
import sys

sys.path.insert(0, "/Users/triton/PROTEUS/edges/scan")
import scan  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
out = {"first_bar_minute": {}, "kept_sessions_shifted": {}}
for s in scan.STOCKS:
    days = scan.prepare(scan.yahoo_5m(s), "stock")
    firsts = {}
    for D in days:
        m = int(D["min"][0])
        firsts[m] = firsts.get(m, 0) + 1
    out["first_bar_minute"][s] = {str(k): v for k, v in sorted(firsts.items())}
    shifted = sorted(D["date"] for D in days if int(D["min"][0]) != 570)
    out["kept_sessions_shifted"][s] = {"n": len(shifted), "first": shifted[0] if shifted else None,
                                       "last": shifted[-1] if shifted else None, "kept": len(days)}
# static read: which functions touch the minute of day, and which RULES rows reach them
src = inspect.getsource(scan)
users = sorted(set(re.findall(r"def (\w+)\([^)]*\):(?:(?!\ndef ).)*?bar_at\(", src, flags=re.S)))
out["functions_calling_bar_at"] = users
rules = []
for kind, name, fn in scan.RULES:
    code = inspect.getsource(fn) if hasattr(fn, "__code__") else ""
    cv = inspect.getclosurevars(fn)
    start = cv.nonlocals.get("s") if cv.nonlocals else None
    defaults = fn.__defaults__ or ()
    reads_clock = ("asian(" in code) or ("start_min" in code and any(d is not None for d in defaults[2:3]))
    rules.append({"kind": kind, "rule": name, "reads_clock": bool(reads_clock)})
out["rules_reading_clock"] = [r for r in rules if r["reads_clock"]]
out["stock_rules_reading_clock"] = [r["rule"] for r in rules if r["reads_clock"] and r["kind"] == "stock"]
out["vwap_trend_default_start_bar"] = inspect.signature(scan.vwap_trend).parameters["start"].default
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print(json.dumps({k: out[k] for k in ("kept_sessions_shifted", "functions_calling_bar_at", "stock_rules_reading_clock",
                                      "vwap_trend_default_start_bar")}, indent=1))
print("rules reading the clock:", [(r["kind"], r["rule"]) for r in out["rules_reading_clock"]])
