#!/usr/bin/env python3
"""A clone rule without theme words: on the night a young starred repo is first seen, has any OTHER owner
already shown up (that night or earlier) with a young starred repo whose name shares enough words?
Uses only what the harvest knew that night. Scored against 'gone by 26 Dec' from results.json.
Called: at a word overlap of 0.5 it catches 25 of 46 and flags no more than 5 that are still live."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
STOP = {"the", "a", "for", "and", "of", "ai", "claude", "code", "codex", "agent", "agents", "skill", "skills", "mcp"}


def words(repo):
    return {w for w in re.split(r"[^a-z0-9]+", repo.split("/")[1].lower()) if len(w) > 1 and w not in STOP}


def main():
    rows = [r for r in json.load(open(os.path.join(HERE, "results.json")))["rows"] if r["status"] in ("live", "gone")]
    out = {}
    for cut in (0.34, 0.5, 0.67):
        for need in (1, 2):
            hit = []
            for r in rows:
                w, owner = words(r["repo"]), r["repo"].split("/")[0].lower()
                owners = set()
                for o in rows:
                    ow = o["repo"].split("/")[0].lower()
                    if ow == owner or o["night"] > r["night"] or not w:
                        continue
                    v = words(o["repo"])
                    if len(w & v) >= 1 and len(w & v) / len(w | v) >= cut:
                        owners.add(ow)
                if len(owners) >= need:
                    hit.append(r)
            gone = sum(r["status"] == "gone" for r in hit)
            live = [r["repo"] for r in hit if r["status"] == "live"]
            out[f"overlap {cut}, {need}+ other owners"] = {"flagged": len(hit), "gone": gone, "live": live}
            print(cut, need, "flagged", len(hit), "gone", gone, "of 46; live:", live)
    json.dump(out, open(os.path.join(HERE, "clones.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
