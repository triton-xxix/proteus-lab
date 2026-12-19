"""Blind pool, map and unseal for the skill-gap test (TEST.md, "Scoring, blind").

  python3 blind.py seal   pools both arms' lines per page, shuffles, writes pooled.md (no arm) and seal.json
  python3 blind.py score  reads mapping.json ({line_id: rule_id or "other"}), unseals, scores against the key

Arm files: /Users/triton/PROTEUS/state/agents/2026-12-19/skill-test-arm-{a,b}.json (a carried SKILL.md).
"""
import json
import random
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ARMS = Path("/Users/triton/PROTEUS/state/agents/2026-12-19")
PAGES = [f"T{i}" for i in range(1, 9)]


def seal():
    rng = random.SystemRandom()
    letters = ["X", "Y"]
    rng.shuffle(letters)
    arm_letter = {"a": letters[0], "b": letters[1]}
    pooled, sealmap = [], {}
    n = 0
    for page in PAGES:
        lines = []
        for arm in ("a", "b"):
            data = json.loads((ARMS / f"skill-test-arm-{arm}.json").read_text())
            for text in data.get(page, []):
                lines.append((arm, text))
        rng.shuffle(lines)
        for arm, text in lines:
            n += 1
            lid = f"L{n:03d}"
            pooled.append({"id": lid, "page": page, "text": text})
            sealmap[lid] = arm
    (HERE / "seal.json").write_text(json.dumps({"arm_letter": arm_letter, "lines": sealmap}, indent=1))
    out = ["# Pooled lines, arm hidden. Map each id to D1..D12 or other in mapping.json.", ""]
    for page in PAGES:
        out.append(f"## {page}")
        for p in pooled:
            if p["page"] == page:
                out.append(f"- {p['id']}: {p['text']}")
        out.append("")
    (HERE / "pooled.md").write_text("\n".join(out))
    print(f"sealed {n} lines over {len(PAGES)} pages")


def score():
    key = {p["id"]: set(p["planted"]) for p in json.loads((HERE / "test-pages.json").read_text())["pages"]}
    sealed = json.loads((HERE / "seal.json").read_text())["lines"]
    mapping = json.loads((HERE / "mapping.json").read_text())
    pages_of = {}
    for page in PAGES:
        pass
    pooled = (HERE / "pooled.md").read_text().splitlines()
    page = None
    for ln in pooled:
        if ln.startswith("## "):
            page = ln[3:].strip()
        elif ln.startswith("- L"):
            pages_of[ln[2:6]] = page
    total = sum(len(v) for v in key.values())
    res = {}
    for arm in ("a", "b"):
        found = {pg: set() for pg in PAGES}
        fp, other, fp_list = 0, 0, []
        for lid, a in sealed.items():
            if a != arm:
                continue
            rid = mapping[lid]
            pg = pages_of[lid]
            if rid == "other":
                other += 1
            elif rid in key[pg]:
                found[pg].add(rid)
            else:
                fp += 1
                fp_list.append(f"{lid} {pg} {rid}")
        tp = sum(len(v) for v in found.values())
        missed = [f"{pg} {r}" for pg in PAGES for r in sorted(key[pg] - found[pg])]
        res[arm] = {"lines": sum(1 for v in sealed.values() if v == arm), "tp": tp, "of": total,
                    "fp": fp, "net": tp - fp, "other": other, "missed": missed, "false_flags": fp_list}
    a, b = res["a"], res["b"]
    passed = a["tp"] >= 18 and a["fp"] <= 4 and (a["net"] - b["net"]) >= 5
    res["verdict"] = "PASS" if passed else "FAIL"
    res["called"] = {"a": "19 of 22, 3 FP, net 16", "b": "11 of 22, 5 FP, net 6"}
    (HERE / "score.json").write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1))


if __name__ == "__main__":
    {"seal": seal, "score": score}[sys.argv[1]]()
