#!/usr/bin/env python3
"""P-0597: score 30 UK plumbers' own sites on five checks, keyless, with the evidence kept.

    python3 /Users/triton/PROTEUS/experiments/2026-12-09-P-0597/audit.py

Overpass for craft=plumber with a website tag in Great Britain, 30 by seed, one GET each of the
tagged URL. Never a form, never a second page, nothing sent to the firm. Writes rows.json (the firms'
published business details, kept in this folder only) and summary.json.
"""
import json
import os
import random
import re
import ssl
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
SEED = 20261209
N = 30
UA = "Mozilla/5.0 (compatible; site-audit-research/0.1)"
OVERPASS = ["https://overpass-api.de/api/interpreter", "https://overpass.kumi.systems/api/interpreter"]
QUERY = """[out:json][timeout:90];
area["ISO3166-1"="GB"][admin_level=2]->.a;
nwr["craft"="plumber"]["website"](area.a);
out tags center;"""
TRADE = re.compile(r"plumb|heating|boiler|gas|bathroom|drain", re.I)
LB_TYPES = {"localbusiness", "plumber", "hvacbusiness", "homeandconstructionbusiness", "electrician",
            "generalcontractor", "professionalservice", "organization", "roofingcontractor"}
LB_STRICT = LB_TYPES - {"organization"}


def overpass():
    last = None
    for url in OVERPASS:
        try:
            req = urllib.request.Request(url, data=urllib.parse.urlencode({"data": QUERY}).encode(),
                                         headers={"User-Agent": UA})
            with urllib.request.urlopen(req, timeout=120) as r:
                return json.loads(r.read().decode("utf-8")), url
        except Exception as e:  # noqa: BLE001
            last = e
    raise RuntimeError("overpass failed: %s" % last)


def fetch(url):
    if not re.match(r"https?://", url, re.I):
        url = "http://" + url
    ctx = ssl.create_default_context()
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "text/html"})
    t0 = time.time()
    with urllib.request.urlopen(req, timeout=20, context=ctx) as r:
        body = r.read(600000).decode("utf-8", "replace")
        return r.status, r.geturl(), body, round(time.time() - t0, 2)


def ld_types(body):
    found = []
    for m in re.finditer(r'(?is)<script[^>]+application/ld\+json[^>]*>(.*?)</script>', body):
        for t in re.findall(r'"@type"\s*:\s*(\[[^\]]*\]|"[^"]+")', m.group(1)):
            found += re.findall(r'"([^"]+)"', t)
    return found


def score(tagged):
    row = {"tagged_url": tagged, "ok": False}
    try:
        status, final, body, secs = fetch(tagged)
    except Exception as e:  # noqa: BLE001
        row["error"] = "%s: %s" % (type(e).__name__, str(e)[:120])
        return row
    row.update({"ok": status == 200, "status": status, "final_url": final, "secs": secs, "bytes": len(body)})
    checks = {}
    checks["https"] = {"pass": final.lower().startswith("https://") and status == 200, "evidence": "%s -> %s" % (status, final)}
    m = re.search(r'(?i)<meta[^>]+name=["\']viewport["\'][^>]*>', body)
    checks["viewport"] = {"pass": bool(m), "evidence": m.group(0)[:160] if m else "no viewport meta in the first 600 kB"}
    m = re.search(r'(?i)href=["\'](tel:[^"\']+)["\']', body)
    checks["tel_link"] = {"pass": bool(m), "evidence": m.group(1)[:40] if m else "no tel: link"}
    types = ld_types(body)
    strict = [t for t in types if t.lower() in LB_STRICT]
    checks["schema"] = {"pass": bool(strict), "evidence": ("JSON-LD types: " + ", ".join(sorted(set(types))[:8])) if types else "no JSON-LD"}
    m = re.search(r'(?is)<title[^>]*>(.*?)</title>', body)
    title = re.sub(r"\s+", " ", m.group(1)).strip()[:160] if m else ""
    checks["trade_in_title"] = {"pass": bool(TRADE.search(title)), "evidence": title or "no title"}
    row["checks"] = checks
    row["score"] = sum(1 for c in checks.values() if c["pass"])
    return row


HELD = "/Users/triton/PROTEUS/experiments/2026-11-23-lead-finder/sites-2026-12-05.json"


def held():
    """Deviation from CALLED.md, 9 Dec 2026: overpass-api.de answered 'Your queries are permanently
    banned' for this address, and the second public instance returned no JSON. A ban is the
    operator's decision, so the firm list is not pulled from Overpass tonight. The 47 sites the 5 Dec
    lead finder confirmed (place evidence and a phone, Companies House register firms in Greater
    Manchester) stand in, shaped like Overpass elements so the rest of the script is unchanged."""
    with open(HELD) as fh:
        rows = json.load(fh)["rows"]
    els = []
    for r in rows:
        if r.get("confirmed") and r.get("website"):
            els.append({"type": "ch", "id": r["number"],
                        "tags": {"website": r["website"], "name": r["name"], "addr:city": r.get("town", "")}})
    return {"elements": els}, "held file sites-2026-12-05.json (Overpass refused: address banned)"


def main():
    data, used = held()
    els = [e for e in data.get("elements", []) if (e.get("tags") or {}).get("website")]
    els.sort(key=lambda e: (e["type"], e["id"]))
    random.Random(SEED).shuffle(els)
    picked, seen_hosts = [], set()
    for e in els:
        host = urllib.parse.urlparse(e["tags"]["website"] if "//" in e["tags"]["website"] else "http://" + e["tags"]["website"]).netloc.lower()
        if not host or host in seen_hosts or "facebook." in host or "instagram." in host:
            continue
        seen_hosts.add(host)
        picked.append(e)
        if len(picked) == N:
            break
    rows = []
    for e in picked:
        t = e["tags"]
        row = {"osm": "%s/%s" % (e["type"], e["id"]), "name": t.get("name", ""), "town": t.get("addr:city", "")}
        row.update(score(t["website"]))
        rows.append(row)
        time.sleep(1.0)
    okrows = [r for r in rows if r.get("ok") and "checks" in r]
    names = ["https", "viewport", "tel_link", "schema", "trade_in_title"]
    summary = {"overpass": used, "osm_plumbers_with_website_gb": len(els), "sampled": len(rows), "seed": SEED,
               "answered_200": len(okrows),
               "evidence_on_all_five": sum(1 for r in okrows if all(r["checks"][n]["evidence"] for n in names)),
               "mean_score": round(sum(r["score"] for r in okrows) / max(1, len(okrows)), 2),
               "pass_by_check": {n: sum(1 for r in okrows if r["checks"][n]["pass"]) for n in names},
               "score_hist": {str(k): sum(1 for r in okrows if r["score"] == k) for k in range(6)},
               "errors": [r.get("error", "status %s" % r.get("status")) for r in rows if not r.get("ok")]}
    with open(os.path.join(HERE, "rows.json"), "w") as fh:
        json.dump(rows, fh, indent=1)
    with open(os.path.join(HERE, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    print(json.dumps(summary, indent=1))


if __name__ == "__main__":
    main()
