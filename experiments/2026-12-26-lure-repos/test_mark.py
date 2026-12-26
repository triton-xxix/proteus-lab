#!/usr/bin/env python3
"""Checks harvest.py's mark_clones on stored nights, writing nothing: 13 Nov had eight Blender clones."""
import json
import sys

sys.dont_write_bytecode = True
sys.path.append("/Users/triton/PROTEUS/bin")
import harvest  # noqa: E402

for night in ("2026-11-13", "2026-11-22", "2026-12-23", "2026-12-26"):
    pool = json.load(open(f"{harvest.WORK}{night}/candidates.json"))["candidates"]
    n = harvest.mark_clones(pool, night)
    young = sum(harvest.young_starred(c, night) for c in pool)
    print(night, "young starred", young, "marked", n, sorted(c["repo"] for c in pool if c.get("clone_of")))
