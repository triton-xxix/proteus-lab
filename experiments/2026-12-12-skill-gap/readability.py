#!/usr/bin/env python3
"""Field Notes ran-it, 12 Dec 2026: does textstat's grade agree with D12's sentence-length proxy?

D12 (TEST.md) turns S-50's "3rd-grade reading level" into "About-page sentences average over 20 words".
This runs textstat 0.7.x (installed in sandbox/textstat-pkgs) on the eight About pages and prints, per page,
the proxy, Flesch-Kincaid grade, Flesch reading ease and the Dale-Chall score, and whether a grade cut
would flag the same pages as the proxy. Writes readability.json.
"""
import json, pathlib, sys

sys.path.insert(0, "/Users/triton/PROTEUS/sandbox/textstat-pkgs")
import textstat  # noqa: E402

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from checkkey import sentences  # noqa: E402

pages = json.loads((HERE / "test-pages.json").read_text())["pages"]
rows = []
for p in pages:
    t = p["about"]
    s = sentences(t)
    rows.append({
        "id": p["id"],
        "proxy_avg_words": round(sum(len(x.split()) for x in s) / len(s), 1),
        "proxy_flags": "D12" in p["planted"],
        "fk_grade": textstat.flesch_kincaid_grade(t),
        "reading_ease": textstat.flesch_reading_ease(t),
        "dale_chall": textstat.dale_chall_readability_score(t),
        "textstat_sentences": textstat.sentence_count(t),
        "my_sentences": len(s),
    })
for cut in (3, 6, 8, 10, 12):
    flagged = {r["id"] for r in rows if r["fk_grade"] > cut}
    proxy = {r["id"] for r in rows if r["proxy_flags"]}
    print(f"FK grade over {cut}: flags {sorted(flagged)}; agrees with proxy: {flagged == proxy}")
for r in rows:
    print(r)
(HERE / "readability.json").write_text(json.dumps({"textstat": textstat.__version__ if hasattr(textstat, "__version__") else "unknown", "rows": rows}, indent=1))
