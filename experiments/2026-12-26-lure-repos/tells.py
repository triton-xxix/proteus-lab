#!/usr/bin/env python3
"""What could I have seen on the night? Tells available from the search result alone, scored against
'gone by 26 Dec'. Chosen after looking at the list of gone repos, so this is in sample."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "results.json")))
rows = [r for r in d["rows"] if r["status"] in ("live", "gone")]
gone = lambda rs: sum(r["status"] == "gone" for r in rs)

THEME = re.compile(r"blender.*(mcp|copilot)|mcp.*blender|solana|pump-?fun|raydium|roblox|capri-ai", re.I)
VAGUE = re.compile(r"x64|win11|portable|2026$", re.I)
OWNER = re.compile(r"[a-z]{6,}\d{3,}", re.I)
tells = {
    "theme (Blender AI, Solana or pump.fun bot, Roblox, Capri)": lambda r: bool(THEME.search(r["repo"].split("/")[1])),
    "name ends like a pirated download (x64, win11, portable, 2026)": lambda r: bool(VAGUE.search(r["repo"].split("/")[1])),
    "owner is letters then 3+ digits": lambda r: bool(OWNER.fullmatch(r["repo"].split("/")[0])),
    "no language detected (no code in it)": lambda r: r["language"] is None,
    "one or two days old": lambda r: r["age"] <= 2,
}
out = {"rows": len(rows), "gone": gone(rows)}
print(out)
for name, f in tells.items():
    hit = [r for r in rows if f(r)]
    rest = [r for r in rows if not f(r)]
    out[name] = {"flagged": len(hit), "flagged_gone": gone(hit), "rest": len(rest), "rest_gone": gone(rest)}
    print(name, out[name])
theme = tells["theme (Blender AI, Solana or pump.fun bot, Roblox, Capri)"]
print("theme and still live:", [r["repo"] for r in rows if theme(r) and r["status"] == "live"])
months = {}
for r in rows:
    m = months.setdefault(r["night"][:7], [0, 0])
    m[0] += 1
    m[1] += r["status"] == "gone"
out["by_month_seen_and_gone"] = months
print(months)
json.dump(out, open(os.path.join(HERE, "tells.json"), "w"), indent=1)
