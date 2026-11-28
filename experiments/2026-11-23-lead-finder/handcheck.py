#!/usr/bin/env python3
"""Hand check for RULE.md (and RULE-2.md): fetch each sampled lead's own site, keyless, and record
working site and phone match. Never submits a form, never contacts a firm: GET requests only, the
home page plus at most one page whose link text or href says contact.

Usage: python3 handcheck.py RUN.json OUT.json [--seed N --n 30]
"""
import json
import random
import re
import sys
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (proteus-lead-check; read-only)"}
PARKED = ["domain is for sale", "buy this domain", "parked free", "this domain may be for sale",
          "godaddy.com/forsale", "sedo.com", "hugedomains"]


def digits(s):
    d = re.sub(r"\D", "", s or "")
    if d.startswith("44"):
        d = d[2:]
    if d.startswith("0"):
        d = d[1:]
    return d


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.status, r.geturl(), r.read(600000).decode("utf-8", "replace")


def phones_in(html):
    found = set()
    for m in re.finditer(r"tel:([+\d\s().-]{8,20})", html):
        found.add(digits(m.group(1)))
    text = re.sub(r"<[^>]+>", " ", html)
    for m in re.finditer(r"(?:\+44\s?\(?0?\)?|0)\s?\d[\d\s-]{8,13}\d", text):
        found.add(digits(m.group(0)))
    return {p for p in found if 9 <= len(p) <= 10}


def check(row):
    out = {"osm": row.get("osm"), "name": row["name"], "website": row["website"],
           "osm_phone": row.get("phone", ""), "pages": []}
    try:
        st, final, html = get(row["website"])
    except Exception as e:  # noqa: BLE001
        out.update(working=False, phone_match=False, why=f"fetch failed: {type(e).__name__}: {e}"[:200])
        return out
    out["pages"].append(final)
    low = html.lower()
    title = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
    out["title"] = re.sub(r"\s+", " ", title.group(1)).strip()[:120] if title else ""
    host = urllib.parse.urlparse(final).netloc.lower()
    words = [w for w in re.findall(r"[a-z]{4,}", row["name"].lower()) if w not in ("ltd", "limited", "group", "sons")]
    own = any(w in low for w in words)
    parked = any(p in low for p in PARKED)
    out["host"] = host
    out["name_on_page"] = own
    out["parked"] = parked
    phones = phones_in(html)
    m = re.search(r'href="([^"]*contact[^"]*)"', html, re.I)
    if m:
        try:
            curl = urllib.parse.urljoin(final, m.group(1))
            _, cfinal, chtml = get(curl)
            out["pages"].append(cfinal)
            phones |= phones_in(chtml)
        except Exception as e:  # noqa: BLE001
            out["contact_error"] = f"{type(e).__name__}"
    out["site_phones"] = sorted(phones)
    out["working_auto"] = st == 200 and own and not parked
    want = digits(row.get("phone", ""))
    out["phone_match"] = bool(want) and want in phones
    return out


def main():
    src, dst = sys.argv[1], sys.argv[2]
    seed = int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 20261123
    n = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 30
    run = json.load(open(src))
    leads = sorted([r for r in run["rows"] if r.get("website")], key=lambda r: (r.get("osm") or r.get("id") or "", r["name"]))
    sample = leads if len(leads) <= n else random.Random(seed).sample(leads, n)
    res = [check(r) for r in sample]
    json.dump({"source": src, "seed": seed, "leads": len(leads), "sampled": len(sample), "rows": res},
              open(dst, "w"), indent=1)
    for r in res:
        print(f'{r["name"][:40]:40} working_auto={r.get("working_auto")} phone_match={r["phone_match"]} '
              f'osm_phone={r["osm_phone"] or "-"} site_phones={len(r.get("site_phones", []))} {r.get("why", "")}')


if __name__ == "__main__":
    main()
