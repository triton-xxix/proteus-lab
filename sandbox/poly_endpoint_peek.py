"""Does data-api.polymarket.com/v2/prices-history answer keyless for one London daily-high bucket?"""
import calendar
import json
import time
import urllib.request

UA = {"User-Agent": "research-script/1.0"}


def get(url):
    return json.loads(urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60).read())


ev = get("https://gamma-api.polymarket.com/events?slug=highest-temperature-in-london-on-december-5-2026")
print("events", len(ev))
m = ev[0]["markets"][3]
tok = json.loads(m["clobTokenIds"])[0]
ts = calendar.timegm(time.strptime("2026-12-05 09:00", "%Y-%m-%d %H:%M"))
for url in (
    "https://data-api.polymarket.com/v2/prices-history?tokenId=%s&start=%d&end=%d&bucketSeconds=3600" % (tok, ts - 86400 * 3, ts),
    "https://clob.polymarket.com/prices-history?market=%s&startTs=%d&endTs=%d&fidelity=60" % (tok, ts - 86400 * 3, ts),
):
    try:
        h = get(url)
        keys = list(h.keys()) if isinstance(h, dict) else type(h).__name__
        hist = (h.get("data") or h.get("history") or []) if isinstance(h, dict) else h
        print("pagination", h.get("pagination") if isinstance(h, dict) else None, "first", hist[:2])
        print(url.split("?")[0], "keys", keys, "points", len(hist), "last", hist[-1] if hist else None)
    except Exception as e:  # noqa: BLE001
        print(url.split("?")[0], "error", type(e).__name__, str(e)[:120])
print("bucket", m.get("groupItemTitle"))
