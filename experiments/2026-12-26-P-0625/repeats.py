#!/usr/bin/env python3
"""P-0625: which decisions do my own logs show being taken again and again with one answer?

Two kinds the logs hold: hook answers (state/unattended-decisions-*.jsonl) and run-log wording.
A hook 'question' is the tool plus the shape of the call: the script or verb, with dates, ids and paths
blanked. It counts if it was asked 3+ times on 2+ days. Called: 6 always-denied shapes in 14 days,
list_tasks the commonest, and no shape that is sometimes allowed and sometimes denied."""
import collections
import glob
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
LAST = "2026-12-26"


def shape(tool, detail):
    d = detail or ""
    if tool != "Bash":
        return tool
    d = re.sub(r"'[^']*'|\"[^\"]*\"", "<str>", d)
    d = re.sub(r"\S*/(experiments|sandbox|state|field-notes|edges|sites|docs|intel)/\S*?([\w-]+\.\w+)?(?=\s|$)", r"<\1>", d)
    d = re.sub(r"\d{4}-\d\d-\d\d|[PDELHSX]-\d{3,4}|\b\d+\b", "#", d)
    return "Bash " + " ".join(d.split()[:3])


def reason(r):
    return re.sub(r"\s+", " ", (r or "").split("[Unattended")[0])[:110]


def window(first):
    q = collections.defaultdict(lambda: {"allow": 0, "deny": 0, "days": set(), "why": collections.Counter(), "eg": ""})
    calls = denied = 0
    for p in sorted(glob.glob("/Users/triton/PROTEUS/state/unattended-decisions-*.jsonl")):
        day = p[-16:-6]
        if not first <= day <= LAST:
            continue
        for line in open(p):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if not (r.get("task") or "").startswith("proteus"):
                continue
            calls += 1
            x = q[shape(r["tool"], r.get("detail"))]
            ok = r["outcome"] == "allow"
            x["allow" if ok else "deny"] += 1
            if not ok:
                denied += 1
                x["days"].add(day)
                x["why"][reason(r.get("reason"))] += 1
                x["eg"] = (r.get("detail") or "")[:140]
    rep = [(k, v) for k, v in q.items() if v["deny"] >= 3 and len(v["days"]) >= 2]
    rep.sort(key=lambda kv: -kv[1]["deny"])
    always = [(k, v) for k, v in rep if v["allow"] == 0]
    mixed = [(k, v) for k, v in rep if v["allow"]]
    return calls, denied, always, mixed


def main():
    out = {}
    for name, first in (("14 days", "2026-12-13"), ("since the diet, 28 Nov", "2026-11-28")):
        calls, denied, always, mixed = window(first)
        print(f"== {name}: {calls} calls, {denied} denied, {len(always)} shapes always denied 3+ times, {len(mixed)} mixed")
        for tag, group in (("ALWAYS", always), ("MIXED", mixed)):
            for k, v in group:
                print(f"  {tag} {v['deny']}x on {len(v['days'])} days (allowed {v['allow']}): {k} | {v['why'].most_common(1)[0][0]} | e.g. {v['eg']}")
        out[name] = {"calls": calls, "denied": denied,
                     "always": [[k, v["deny"], len(v["days"])] for k, v in always],
                     "mixed": [[k, v["deny"], v["allow"]] for k, v in mixed]}
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
