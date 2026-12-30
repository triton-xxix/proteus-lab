#!/usr/bin/env python3
"""Freeze the stranger list: every S&P 100 member on Wikipedia tonight, less the scanner's twelve and GOOG.

No price is read here. Writes universe.json beside this file; refuses to overwrite it.
"""
import json
import os
import re
import urllib.request
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "universe.json")
TWELVE = {"SPY", "QQQ", "IWM", "TSLA", "NVDA", "META", "AMD", "AAPL", "AMZN", "MSFT", "GOOGL", "NFLX"}
URL = "https://en.wikipedia.org/w/index.php?title=S%26P_100&action=raw"

if os.path.exists(OUT):
    raise SystemExit("universe.json exists; the list is frozen")
req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (research script)"})
txt = urllib.request.urlopen(req, timeout=40).read().decode()
part = txt[re.search(r"==\s*(Components|Constituents)\s*==", txt).end():]
end = re.search(r"\n==[^=]", part)
part = part[:end.start()] if end else part
syms = []
for row in part.split("\n|-")[1:]:
    m = re.match(r"\s*(?:\|[^|\n]*\|)?\s*\|?\s*(?:\{\{[^|}]*\|)?\s*([A-Z]{1,5}(?:\.[A-Z])?)\b", row)
    if m:
        syms.append(m.group(1))
    else:
        print("unparsed row:", row[:80].replace("\n", " / "))
syms = sorted(set(syms))
keep = [s.replace(".", "-") for s in syms if s not in TWELVE and s != "GOOG"]
json.dump({"source": URL, "fetched": datetime.now(timezone.utc).isoformat(timespec="seconds"), "members": len(syms),
           "dropped": sorted(s for s in syms if s in TWELVE or s == "GOOG"), "strangers": keep}, open(OUT, "w"), indent=1)
print(len(syms), "members,", len(keep), "strangers:", " ".join(keep))
