import json, time, urllib.request, sys
OUT = "/Users/triton/PROTEUS/sandbox/regime-data/"
import os
os.makedirs(OUT, exist_ok=True)
HOURS = 96 * 130
def fetch(sym):
    end = int(time.time() * 1000)
    rows = []
    while len(rows) < HOURS:
        url = f"https://api.binance.com/api/v3/klines?symbol={sym}&interval=15m&limit=1000&endTime={end}"
        req = urllib.request.Request(url, headers={"User-Agent": "proteus-probe"})
        d = json.load(urllib.request.urlopen(req, timeout=30))
        if not d:
            break
        rows = d + rows
        end = d[0][0] - 1
        time.sleep(0.2)
    return rows[-HOURS:]
for s in ["BTCUSDT", "ETHUSDT", "SOLUSDT"]:
    r = fetch(s)
    json.dump([[x[0], float(x[4]), float(x[5])] for x in r], open(OUT + s + "-15m.json", "w"))
    print(s, len(r), r[0][0], r[-1][0])
