"""P-0614: three of the About-page skill's scriptable checks on 30 real Skool groups (discovery page one).

Input: the discovery page saved keyless tonight (sandbox/skool-discovery.html), whose __NEXT_DATA__ lists 30 groups.
For each, GET www.skool.com/<slug>/about (keyless, public, one request each, 0.5 s apart) and read its
__NEXT_DATA__. Checks (TEST.md ids): D1 group description over 150 words; D10 a link (http or www) in the About
text; D12 About-text sentences average over 20 words. Only slugs, field names and counts are kept, no group text.
The About text is the longest string field under the group's metadata (its key is recorded), so the check can be
audited.

Called before the run (20 Dec 2026, the 19 Dec nightly): D1 about 10% of groups, D10 about 40%, D12 about 30%.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-19-P-0614/real.py
"""
import json
import pathlib
import re
import time
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
DISC = pathlib.Path("/Users/triton/PROTEUS/sandbox/skool-discovery.html")
UA = {"User-Agent": "Mozilla/5.0"}


def next_data(raw):
    m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', raw, re.S)
    return json.loads(m.group(1)) if m else None


def words(t):
    return re.findall(r"[A-Za-z0-9'’]+", t or "")


def sentences(t):
    parts = [p for p in re.split(r"(?<=[.!?])\s+|\n+", t or "") if len(words(p)) >= 3]
    return parts


def strings(o, path="", out=None, depth=0):
    out = {} if out is None else out
    if depth > 4:
        return out
    if isinstance(o, dict):
        for k, v in o.items():
            strings(v, path + "." + k, out, depth + 1)
    elif isinstance(o, str):
        out[path] = o
    return out


groups = next_data(DISC.read_text(encoding="utf-8", errors="replace"))["props"]["pageProps"]["groups"]
rows = []
for g in groups[:30]:
    grp = g.get("group", {})
    slug = grp.get("name")
    md = grp.get("metadata", {}) or {}
    desc = md.get("description") or ""
    row = {"slug": slug, "desc_words": len(words(desc))}
    try:
        raw = urllib.request.urlopen(urllib.request.Request("https://www.skool.com/%s/about" % slug, headers=UA),
                                     timeout=40).read().decode("utf-8", "replace")
        nd = next_data(raw)
        pp = nd["props"]["pageProps"] if nd else {}
        cg = pp.get("currentGroup") or pp.get("group") or {}
        cmd = cg.get("metadata", {}) or {}
        # run 1 took the longest metadata string and found the owner record; the About text is lpDescription
        # (seen on one saved page, sandbox/skool_about_peek.py)
        key = "lpDescription"
        about = cmd.get(key) or ""
        try:
            owner = json.loads(cmd.get("owner") or "{}")
            bio = ((owner.get("metadata") or {}).get("bio")) or ""
        except Exception:  # noqa: BLE001
            bio = ""
        row["owner_bio_chars"] = len(bio) if bio else None
        if about.strip().startswith(("{", "[")):
            try:  # rich text stored as JSON: keep only its text leaves
                about = " ".join(strings(json.loads(about)).values())
            except Exception:  # noqa: BLE001
                pass
        sents = sentences(about)
        row.update({"about_key": key, "about_words": len(words(about)), "sentences": len(sents),
                    "avg_sentence_words": round(sum(len(words(s)) for s in sents) / len(sents), 1) if sents else None,
                    "links": len(re.findall(r"https?://|www\.", about))})
    except Exception as e:  # noqa: BLE001
        row["error"] = type(e).__name__
    rows.append(row)
    time.sleep(0.5)

ok = [r for r in rows if "error" not in r and r.get("about_words", 0) >= 20]
res = {"groups": len(rows), "about_read": len(ok), "errors": [r for r in rows if "error" in r],
       "about_keys": sorted({r["about_key"] for r in ok}),
       "D1_desc_over_150": sum(1 for r in rows if r["desc_words"] > 150),
       "D3_owner_bio_over_76": sum(1 for r in rows if (r.get("owner_bio_chars") or 0) > 76),
       "owner_bio_found": sum(1 for r in rows if r.get("owner_bio_chars")),
       "desc_words_median": sorted(r["desc_words"] for r in rows)[len(rows) // 2],
       "D10_link_in_about": sum(1 for r in ok if r["links"] > 0),
       "D12_avg_sentence_over_20": sum(1 for r in ok if (r["avg_sentence_words"] or 0) > 20),
       "median_about_words": sorted(r["about_words"] for r in ok)[len(ok) // 2] if ok else None,
       "rows": rows}
(HERE / "results.json").write_text(json.dumps(res, indent=1))
print(json.dumps({k: v for k, v in res.items() if k != "rows"}, indent=1))
