#!/usr/bin/env python3
"""P-0637: the "x% of retail accounts lose money" line on UK CFD brokers' own pages.

One plain GET a firm, its UK page. A page that refuses or does not show the line in its HTML is counted as such and
not tried another way. The firms are the ones I could name before looking; no price, sign-up or form is touched.

Called before the pull (30 Dec 2026): the line is readable on 15 of the firms; median 70%, lowest about 60%, highest
about 82%.
"""
import html
import json
import os
import re
import statistics
import urllib.request
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
FIRMS = {
    "IG": "https://www.ig.com/uk", "CMC Markets": "https://www.cmcmarkets.com/en-gb", "Plus500": "https://www.plus500.com/en-gb",
    "eToro": "https://www.etoro.com/en-gb/", "Spreadex": "https://www.spreadex.com/", "City Index": "https://www.cityindex.com/en-uk/",
    "FOREX.com": "https://www.forex.com/en-uk/", "XTB": "https://www.xtb.com/en", "Pepperstone": "https://pepperstone.com/en-gb/",
    "OANDA": "https://www.oanda.com/uk-en/", "AvaTrade": "https://www.avatrade.co.uk/", "Trading 212": "https://www.trading212.com/",
    "Capital.com": "https://capital.com/en-gb", "Saxo": "https://www.home.saxo/en-gb", "Interactive Brokers": "https://www.interactivebrokers.co.uk/en/home.php",
    "FXCM": "https://www.fxcm.com/uk/", "Tickmill": "https://www.tickmill.com/uk", "FxPro": "https://www.fxpro.com/",
    "ActivTrades": "https://www.activtrades.com/en", "Markets.com": "https://www.markets.com/en-gb/", "Axi": "https://www.axi.com/uk",
    "Vantage": "https://www.vantagemarkets.co.uk/", "ThinkMarkets": "https://www.thinkmarkets.com/en/uk/", "Swissquote": "https://www.swissquote.com/en-uk",
    "Admirals": "https://admiralmarkets.com/?regulator=fca", "Hantec Markets": "https://hmarkets.com/uk/", "Trade Nation": "https://tradenation.com/en-gb/",
    "ETX Capital": "https://www.etxcapital.com/", "INFINOX": "https://www.infinox.com/uk/", "easyMarkets": "https://www.easymarkets.com/eu/"}
NUM = r"(\d{2}(?:[.,]\d{1,2})?)\s?%"
PATTERNS = [NUM + r"\s+of\s+(?:our\s+|all\s+)?(?:retail|CFD|investor|client)[^.%]{0,80}?(?:lose|lost|losing)",
            NUM + r"[^.%]{0,60}?accounts?[^.%]{0,30}?(?:lose|lost|losing)"]


def read(item):
    name, url = item
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (research script)", "Accept-Language": "en-GB"})
        with urllib.request.urlopen(req, timeout=25) as r:
            final, raw = r.geturl(), r.read(6_000_000).decode("utf-8", "replace")
    except Exception as e:
        return name, {"url": url, "status": "refused or failed", "why": (str(getattr(e, "code", "")) or repr(e))[:80]}
    text = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", html.unescape(html.unescape(raw).replace("\\u003c", "<").replace("\\u003e", ">"))))
    for p in PATTERNS:
        found = [m for m in re.finditer(p, text, re.I)]
        if found:
            vals = sorted({float(m.group(1).replace(",", ".")) for m in found})
            return name, {"url": final, "status": "read", "values": vals, "quote": found[0].group(0)[:140]}
    band = re.search(r"(\d{2})\s?(?:-|–|to|and)\s?(\d{2})\s?% of retail", text)
    return name, {"url": final, "status": "range only" if band else "not in the page's HTML", "quote": band.group(0) if band else None, "chars": len(text)}


with ThreadPoolExecutor(6) as ex:
    got = dict(ex.map(read, FIRMS.items()))
one = {n: g["values"][0] for n, g in got.items() if g["status"] == "read" and len(g["values"]) == 1}
v = sorted(one.values())
out = {"firms": len(FIRMS), "read": len(one), "more_than_one_value": [n for n, g in got.items() if g["status"] == "read" and len(g["values"]) > 1],
       "median": statistics.median(v) if v else None, "lowest": v[:1], "highest": v[-1:], "by_firm": dict(sorted(one.items(), key=lambda kv: kv[1])), "all": got}
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)
print({k: x for k, x in out.items() if k != "all"})
for n, g in got.items():
    print("%-20s %-24s %s %s" % (n, g["status"], g.get("values") or g.get("why") or g.get("chars") or "", (g.get("quote") or "")[:110]))
