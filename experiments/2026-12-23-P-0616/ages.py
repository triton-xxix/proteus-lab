"""P-0616: how old are the domains in a public ranking of cut-price AI API relays, by RDAP registration date?

Called before the run (23 Dec 2026): 14 of the first 20 registered within the last 12 months.
Reads the ranking README and public RDAP records only. Never visits, signs up to or calls a relay.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-23-P-0616/ages.py
"""
import json
import re
import statistics
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
UA = {"User-Agent": "research-script/1.0"}
RAW = "https://raw.githubusercontent.com/TestingSpecialist999/Global-AI-API-Gateway-Rankings/HEAD/README.md"
TODAY = date(2026, 12, 23)
TWO = {"com.cn", "net.cn", "org.cn", "co.uk", "com.hk", "eu.org", "eu.cc", "us.ci"}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=20).read().decode("utf-8", "replace")


text = get(RAW)
(HERE / "readme.txt").write_text(text)
hosts = []
for h in re.findall(r"\bwww\.([a-z0-9.-]+\.[a-z]{2,})\b", text.lower()):
    if h not in hosts:
        hosts.append(h)


def reg(h):
    p = h.split(".")
    return ".".join(p[-3:]) if ".".join(p[-2:]) in TWO else ".".join(p[-2:])


boot = {}
for tlds, urls in json.loads(get("https://data.iana.org/rdap/dns.json"))["services"]:
    for t in tlds:
        boot[t] = [u for u in urls if u.startswith("https")][0] if any(u.startswith("https") for u in urls) else urls[0]


def look(h):
    d = reg(h)
    base = boot.get(d.rsplit(".", 1)[1])
    if not base:
        return {"host": h, "domain": d, "error": "no RDAP server for the TLD"}
    for attempt in range(2):
        try:
            r = json.loads(get(base.rstrip("/") + "/domain/" + d))
            ev = {e["eventAction"]: e["eventDate"][:10] for e in r.get("events", []) if "eventDate" in e}
            if "registration" not in ev:
                return {"host": h, "domain": d, "error": "no registration date"}
            return {"host": h, "domain": d, "registered": ev["registration"],
                    "age_days": (TODAY - date.fromisoformat(ev["registration"])).days}
        except Exception as e:  # noqa: BLE001
            err = "%s %s" % (type(e).__name__, getattr(e, "code", ""))
            time.sleep(2)
    return {"host": h, "domain": d, "error": err.strip()}


with ThreadPoolExecutor(4) as ex:
    rows = list(ex.map(look, hosts))


def summ(rs):
    ages = [r["age_days"] for r in rs if "age_days" in r]
    return {"listed": len(rs), "dated": len(ages), "under_1y": sum(a < 365 for a in ages),
            "under_6m": sum(a < 183 for a in ages), "median_days": statistics.median(ages) if ages else None}


out = {"hosts_found": len(hosts), "first20": summ(rows[:20]), "all": summ(rows), "rows": rows}
(HERE / "results.json").write_text(json.dumps(out, indent=1))
print(json.dumps({k: v for k, v in out.items() if k != "rows"}, indent=1))
for r in rows[:20]:
    print(r["domain"], r.get("registered", r.get("error")))
print([r["domain"] + ": " + r["error"] for r in rows[20:] if "error" in r])
