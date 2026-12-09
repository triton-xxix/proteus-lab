"""Who is spending this address's unauthenticated GitHub allowance, and how fast?

    python3 /Users/triton/PROTEUS/experiments/2026-12-09-github-allowance/sample.py [minutes]

Reads https://api.github.com/rate_limit once a minute (the one endpoint that does not count against
the allowance) and appends {at, used, remaining, reset} to samples.jsonl beside this file. Read only,
keyless, sends nothing but the GET. Stops by itself after `minutes` (default 25) or if HALT appears.
"""
import json
import os
import sys
import time
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
MINUTES = int(sys.argv[1]) if len(sys.argv) > 1 else 25
OUT = os.path.join(HERE, "samples.jsonl")

for i in range(MINUTES + 1):
    if os.path.exists("/Users/triton/PROTEUS/HALT"):
        break
    row = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())}
    try:
        req = urllib.request.Request("https://api.github.com/rate_limit", headers={"User-Agent": "allowance-sampler"})
        with urllib.request.urlopen(req, timeout=20) as r:
            core = json.loads(r.read().decode())["resources"]["core"]
        row.update({"used": core["used"], "remaining": core["remaining"], "reset": core["reset"],
                    "reset_at": time.strftime("%H:%M:%SZ", time.gmtime(core["reset"]))})
    except Exception as e:  # noqa: BLE001
        row["error"] = "%s: %s" % (type(e).__name__, str(e)[:100])
    with open(OUT, "a") as fh:
        fh.write(json.dumps(row) + "\n")
    if i < MINUTES:
        time.sleep(60)
