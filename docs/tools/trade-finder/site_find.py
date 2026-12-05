#!/usr/bin/env python3
"""site_find: step two of the lead finder (RULE-3.md). From the Companies House register list, guess
each firm's own site from its name, and read three columns from the site's own HTML: LocalBusiness
schema, a sales-role signal on a careers page, and phones. GET only, no forms, never contacts a firm.

Usage: python3 site_find.py CH.json OUT.json [--n 400 --seed 20261205 --pages DIR]
       python3 site_find.py --from OUT.json                # recompute confirmed and the summary
       python3 site_find.py --sample OUT.json CHECK.json   # the 30-row hand-check sample
"""
import concurrent.futures as cf
import json
import os
import random
import re
import socket
import ssl
import sys
import time
import urllib.parse
import urllib.request

UA = {"User-Agent": "Mozilla/5.0 (proteus-lead-check; read-only)"}
CTX = ssl.create_default_context()
CTX.check_hostname = False
CTX.verify_mode = ssl.CERT_NONE
PARKED = ["domain is for sale", "buy this domain", "parked free", "this domain may be for sale",
          "godaddy.com/forsale", "sedo.com", "hugedomains", "domain parking", "is parked",
          "this domain has been registered", "coming soon"]
SKIP = {"ltd", "limited", "services", "service", "solutions", "group", "with", "from"}
PLACES = ["manchester", "bolton", "oldham", "stockport", "wigan", "warrington", "bury", "rochdale",
          "salford", "tameside", "trafford", "cheshire", "lancashire"]
LOCAL_TYPES = {"localbusiness", "plumber", "hvacbusiness", "electrician", "homeandconstructionbusiness",
               "generalcontractor", "roofingcontractor", "professionalservice"}
CAREERS = re.compile(r"career|jobs?\b|vacanc|recruit|join[- ]?us|work[- ](for|with)[- ]us", re.I)
SALES = re.compile(r"\b(tele-?sales|sales (executive|advis[eo]r|manager|representative|rep|consultant|agent|person|team)"
                   r"|business development|lead generat\w+|call cent(?:re|er)|appointment sett\w+|canvass\w+)\b", re.I)
POSTCODE = re.compile(r"\b([A-Z]{1,2}\d[A-Z\d]?)\s?(\d[A-Z]{2})\b")


def digits(s):
    d = re.sub(r"\D", "", s or "")
    if d.startswith("44"):
        d = d[2:]
    if d.startswith("0"):
        d = d[1:]
    return d


def phones_in(html):
    found = set()
    for m in re.finditer(r"tel:([+\d\s().-]{8,20})", html):
        found.add(digits(m.group(1)))
    text = re.sub(r"<[^>]+>", " ", html)
    for m in re.finditer(r"(?:\+44\s?\(?0?\)?|0)\s?\d[\d\s-]{8,13}\d", text):
        found.add(digits(m.group(0)))
    return {p for p in found if 9 <= len(p) <= 10}


def words_of(name):
    n = re.sub(r"\([^)]*\)", " ", name.lower()).replace("&", " and ")
    n = re.sub(r"[^a-z0-9 ]", " ", n)
    return [w for w in n.split() if w not in ("ltd", "limited")]


def guesses(name):
    w = words_of(name)
    if not w:
        return []
    stems = ["".join(w)]
    if len(w) >= 2:
        stems.append("-".join(w))
    return [f"{s}.{t}" for s in stems for t in ("co.uk", "com", "uk") if 3 <= len(s) <= 60]


def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=12, context=CTX) as r:
        return r.status, r.geturl(), r.read(600000).decode("utf-8", "replace")


def text_of(html):
    t = re.sub(r"(?is)<(script|style)[^>]*>.*?</\1>", " ", html)
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))


def schema_types(html):
    types = set()
    for m in re.finditer(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', html):
        for t in re.finditer(r'"@type"\s*:\s*(\[[^\]]*\]|"[^"]+")', m.group(1)):
            types.update(re.findall(r'"([^"]+)"', t.group(1)))
    for m in re.finditer(r'itemtype\s*=\s*["\']https?://schema\.org/([A-Za-z]+)', html):
        types.add(m.group(1))
    return sorted(types)


def one(firm, pages):
    out = {"number": firm["number"], "name": firm["name"], "postcode": firm["postcode"],
           "town": firm.get("town", ""), "tried": [], "found": False}
    need = [w for w in words_of(firm["name"]) if len(w) >= 4 and w not in SKIP]
    for host in guesses(firm["name"]):
        try:
            socket.getaddrinfo(host, 443)
        except OSError:
            out["tried"].append([host, "no dns"])
            continue
        try:
            st, final, html = get("https://" + host)
        except Exception as e:  # noqa: BLE001
            out["tried"].append([host, type(e).__name__])
            continue
        text = text_of(html)
        low = (html + " " + text).lower()
        parked = any(p in low for p in PARKED) or len(text) < 200
        named = bool(need) and all(w in low for w in need)
        out["tried"].append([host, f"{st} parked={parked} named={named}"])
        if st != 200 or parked or not named:
            continue
        title = re.search(r"<title[^>]*>(.*?)</title>", html, re.S | re.I)
        up = text.upper()
        pcs = sorted({f"{a} {b}" for a, b in POSTCODE.findall(up)})[:6]
        town = firm.get("town", "").lower()
        places = [p for p in PLACES + ([town] if town and town not in PLACES else [])
                  if p and re.search(r"\b" + re.escape(p) + r"\b", text.lower())]
        types = schema_types(html)
        out.update(found=True, website=final, host=urllib.parse.urlparse(final).netloc.lower(),
                   title=re.sub(r"\s+", " ", title.group(1)).strip()[:140] if title else "",
                   text_start=text.strip()[:260],
                   ch_number_on_page=firm["number"] in text,
                   postcode_on_page=firm["postcode"].upper() in pcs,
                   postcodes_on_page=pcs, places=places,
                   phones=sorted(phones_in(html)),
                   schema_types=types,
                   schema_local=any(t.lower() in LOCAL_TYPES for t in types),
                   sales_terms_home=sorted({m.group(0).lower() for m in SALES.finditer(text)})[:6],
                   careers_page="", sales_terms_careers=[], sales_signal=False)
        if pages:
            open(os.path.join(pages, firm["number"] + ".html"), "w").write(html)
        for m in re.finditer(r'(?is)<a\s[^>]*href\s*=\s*["\']([^"\'#]+)["\'][^>]*>(.*?)</a>', html):
            href, label = m.group(1), re.sub(r"<[^>]+>", " ", m.group(2))
            if href.startswith(("mailto:", "tel:", "javascript:")):
                continue
            if CAREERS.search(href) or CAREERS.search(label):
                url = urllib.parse.urljoin(final, href)
                if urllib.parse.urlparse(url).netloc.lower() != out["host"]:
                    continue
                try:
                    _, cfinal, chtml = get(url)
                    ctext = text_of(chtml)
                    out["careers_page"] = cfinal
                    out["sales_terms_careers"] = sorted({s.group(0).lower() for s in SALES.finditer(ctext)})[:6]
                    out["sales_signal"] = bool(out["sales_terms_careers"])
                    if pages:
                        open(os.path.join(pages, firm["number"] + "-careers.html"), "w").write(chtml)
                except Exception as e:  # noqa: BLE001
                    out["careers_page"] = f"error: {type(e).__name__}"
                break
        break
    return out


def confirm(rows):
    """Added after the 5 Dec hand check (not scored by it): a found site is confirmed only when the page
    carries the company number, the registered postcode or a North West place, and shows a phone."""
    for r in rows:
        if r["found"]:
            r["confirmed"] = bool((r["ch_number_on_page"] or r["postcode_on_page"] or r["places"]) and r["phones"])
    return rows


def summarise(rows):
    f = [r for r in rows if r["found"]]
    return {"firms": len(rows), "found": len(f),
            "confirmed": sum(1 for r in f if r.get("confirmed")),
            "confirmed_schema_local": sum(1 for r in f if r.get("confirmed") and r["schema_local"]),
            "redirected_off_guess": sum(1 for r in f if r["host"].replace("www.", "", 1) not in [t[0] for t in r["tried"]]),
            "with_dns": sum(1 for r in rows if any(t[1] != "no dns" for t in r["tried"])),
            "found_with_phone": sum(1 for r in f if r["phones"]),
            "found_location_evidence": sum(1 for r in f if r["ch_number_on_page"] or r["postcode_on_page"] or r["places"]),
            "schema_any": sum(1 for r in f if r["schema_types"]),
            "schema_local": sum(1 for r in f if r["schema_local"]),
            "schema_gap": sum(1 for r in f if not r["schema_local"]),
            "careers_page": sum(1 for r in f if r["careers_page"] and not r["careers_page"].startswith("error")),
            "sales_signal": sum(1 for r in f if r["sales_signal"]),
            "sales_terms_home": sum(1 for r in f if r["sales_terms_home"])}


def main():
    a = sys.argv[1:]
    if a and a[0] == "--sample":
        run = json.load(open(a[1]))
        found = sorted([r for r in run["rows"] if r["found"]], key=lambda r: r["number"])
        seed = run["meta"]["seed"]
        sample = found if len(found) <= 30 else random.Random(seed).sample(found, 30)
        keep = ["number", "name", "postcode", "town", "host", "title", "text_start", "ch_number_on_page",
                "postcode_on_page", "postcodes_on_page", "places", "phones", "schema_types", "schema_local",
                "careers_page", "sales_terms_careers", "sales_signal", "sales_terms_home"]
        json.dump({"source": a[1], "seed": seed, "found": len(found), "sampled": len(sample),
                   "rows": [{k: r[k] for k in keep} for r in sample]}, open(a[2], "w"), indent=1)
        print(f"{len(sample)} of {len(found)} found sites sampled to {a[2]}")
        return
    if a and a[0] == "--from":  # recompute the confirmed column and the summary of a saved run, no requests
        run = json.load(open(a[1]))
        run["summary"] = summarise(confirm(run["rows"]))
        json.dump(run, open(a[1], "w"), indent=1)
        print(json.dumps(run["summary"]))
        return
    src, dst = a[0], a[1]
    n = int(a[a.index("--n") + 1]) if "--n" in a else 400
    seed = int(a[a.index("--seed") + 1]) if "--seed" in a else 20261205
    pages = a[a.index("--pages") + 1] if "--pages" in a else ""
    if pages:
        os.makedirs(pages, exist_ok=True)
    ch = json.load(open(src))
    firms = sorted([r for r in ch["rows"] if r["status"] == "Active" and "43220" in r["sic"]],
                   key=lambda r: r["number"])
    sample = firms if len(firms) <= n else random.Random(seed).sample(firms, n)
    t0 = time.time()
    with cf.ThreadPoolExecutor(max_workers=20) as ex:
        rows = list(ex.map(lambda f: one(f, pages), sample))
    meta = {"register": os.path.basename(src), "active_43220": len(firms), "sampled": len(sample), "seed": seed,
            "pulled_utc": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()), "seconds": round(time.time() - t0)}
    s = summarise(confirm(rows))
    json.dump({"meta": meta, "summary": s, "rows": rows}, open(dst, "w"), indent=1)
    print(json.dumps({"meta": meta, "summary": s}))


if __name__ == "__main__":
    main()
