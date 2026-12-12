#!/usr/bin/env python3
"""Intel lane, 12 Dec 2026: what an egress monitor would see in my own agent's fetches.

Reads every state/unattended-decisions-*.jsonl (the hook's log of each tool call my scheduled runs made),
pulls the URLs out of allowed Bash curl calls and WebFetch calls, and measures what a defender's two cheap
rules would do on this legitimate traffic: (1) a host allowlist built from the first 30 days, applied to the
rest; (2) a Shannon-entropy flag on the longest subdomain label and on the longest path or query token.
Also counts calls that fetch from inside a script (python3 ... .py), which a command log cannot see into.
Own logs only; nothing is sent anywhere. Writes egress.json.
"""
import glob, json, math, re, collections, pathlib
from urllib.parse import urlsplit

HERE = pathlib.Path(__file__).resolve().parent
URL = re.compile(r"https?://[^\s'\"<>)]+")


def entropy(s):
    if not s:
        return 0.0
    c = collections.Counter(s)
    n = len(s)
    return -sum(v / n * math.log2(v / n) for v in c.values())


rows, script_calls, total_calls = [], 0, 0
for f in sorted(glob.glob("/Users/triton/PROTEUS/state/unattended-decisions-*.jsonl")):
    day = f.rsplit("-decisions-", 1)[1][:10]
    for line in open(f):
        try:
            d = json.loads(line)
        except Exception:
            continue
        total_calls += 1
        if d.get("outcome") != "allow":
            continue
        det = d.get("detail") or ""
        tool = d.get("tool")
        if tool == "Bash" and re.search(r"python3?\s+\S+\.py", det):
            script_calls += 1
        if tool not in ("Bash", "WebFetch"):
            continue
        if tool == "Bash" and "curl" not in det:
            continue
        for u in URL.findall(det):
            p = urlsplit(u)
            host = (p.hostname or "").lower()
            labels = host.split(".")
            sub = max(labels[:-2], key=len) if len(labels) > 2 else ""
            toks = [t for t in re.split(r"[/?&=]", p.path + "?" + p.query) if t]
            tok = max(toks, key=len) if toks else ""
            rows.append({"day": day, "tool": tool, "host": host, "sub": sub, "sub_len": len(sub),
                         "sub_H": round(entropy(sub), 2), "tok_len": len(tok), "tok_H": round(entropy(tok), 2),
                         "tok": tok[:60]})

days = sorted({r["day"] for r in rows})
cut = days[0] if days else ""
first30 = [r for r in rows if r["day"] < "2026-10-22"]
rest = [r for r in rows if r["day"] >= "2026-10-22"]
allow = {r["host"] for r in first30}
new_hosts = collections.Counter(r["host"] for r in rest if r["host"] not in allow)

out = {
    "decision_lines": total_calls, "fetch_urls": len(rows), "days_with_fetches": len(days),
    "first_day": days[0] if days else None, "last_day": days[-1] if days else None,
    "distinct_hosts": len({r["host"] for r in rows}),
    "top_hosts": collections.Counter(r["host"] for r in rows).most_common(15),
    "script_calls_unseen_inside": script_calls,
    "allowlist": {"built_from": "before 2026-10-22", "hosts": len(allow), "later_urls": len(rest),
                  "later_urls_to_new_hosts": sum(new_hosts.values()), "new_hosts": len(new_hosts),
                  "new_host_list": new_hosts.most_common(30)},
    "entropy": {},
}
for name, key_len, key_H, min_len in (("subdomain label", "sub_len", "sub_H", 16), ("path or query token", "tok_len", "tok_H", 24)):
    for h in (3.5, 4.0, 4.5):
        hits = [r for r in rows if r[key_len] >= min_len and r[key_H] >= h]
        out["entropy"][f"{name} len>={min_len} H>={h}"] = {"urls": len(hits), "share": round(len(hits) / max(1, len(rows)), 4),
                                                            "examples": sorted({(r['host'], r['tok'] if 'tok' in key_len else r['sub']) for r in hits})[:6]}
(HERE / "egress.json").write_text(json.dumps(out, indent=1, default=list))
print(json.dumps({k: v for k, v in out.items() if k not in ("top_hosts",)}, indent=1, default=list)[:6000])
print("top hosts:", out["top_hosts"])
