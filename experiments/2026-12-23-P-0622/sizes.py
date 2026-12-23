"""P-0622: how big are the tool lists of hosted MCP servers that answer without a key?

A seeded random sample from the official registry (registry.modelcontextprotocol.io), one server a host, https only.
Each gets the handshake and tools/list a client sends on connecting, once, with a generic client name. No tool is
called. Descriptions are strangers' text: measured in memory, never followed, not saved.

Called before the run (23 Dec 2026): about half answer keyless; median list about 8,000 characters; P-0618's 260,000
is in the worst 5%; output schemas are under 15% of the characters.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-23-P-0622/sizes.py
"""
import json
import random
import socket
import statistics
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
START, PAGES_UNTIL, SAMPLE, LIMIT = time.time(), 25, 120, 3_000_000
UA = "generic-mcp-client/1.0"

servers, cur = {}, None
pages = 0
while time.time() - START < PAGES_UNTIL:
    q = {"limit": 100, "version": "latest"}
    if cur:
        q["cursor"] = cur
    try:
        r = json.loads(urllib.request.urlopen(urllib.request.Request(
            "https://registry.modelcontextprotocol.io/v0/servers?" + urllib.parse.urlencode(q), headers={"User-Agent": UA}), timeout=15).read())
    except Exception as e:  # noqa: BLE001
        print("registry stopped:", type(e).__name__)
        break
    pages += 1
    for s in r["servers"]:
        for rem in s["server"].get("remotes") or []:
            u = rem.get("url", "")
            needs = any(h.get("isRequired") for h in rem.get("headers") or [])
            if rem.get("type") == "streamable-http" and u.startswith("https://") and "{" not in u and not needs:
                servers.setdefault(urllib.parse.urlparse(u).hostname, u)
    cur = r.get("metadata", {}).get("nextCursor")
    if not cur:
        break


def ask(url):
    sid = None

    def post(body):
        nonlocal sid
        h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream", "User-Agent": UA}
        if sid:
            h["Mcp-Session-Id"] = sid
        with urllib.request.urlopen(urllib.request.Request(url, data=json.dumps(body).encode(), headers=h), timeout=8) as r:
            sid = r.headers.get("Mcp-Session-Id") or sid
            if "event-stream" in (r.headers.get("Content-Type") or ""):
                end = time.time() + 10
                while time.time() < end:
                    line = r.readline(LIMIT)
                    if not line:
                        break
                    if line.startswith(b"data:") and b'"jsonrpc"' in line:
                        m = json.loads(line[5:])
                        if "result" in m or "error" in m:
                            return m
                return {}
            t = r.read(LIMIT)
            return json.loads(t) if t.strip() else {}
    try:
        i = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {"protocolVersion": "2025-06-18",
                  "capabilities": {}, "clientInfo": {"name": "generic-client", "version": "1.0"}}})
        if "result" not in i:
            return {"why": "no handshake"}
        post({"jsonrpc": "2.0", "method": "notifications/initialized"})
        t = post({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        if "result" not in t:
            return {"why": "list refused"}
        tools = t["result"].get("tools", [])
        z = lambda k: sum(len(json.dumps(x[k], ensure_ascii=False)) for x in tools if k in x)  # noqa: E731
        return {"tools": len(tools), "chars": len(json.dumps(tools, ensure_ascii=False)), "input": z("inputSchema"),
                "output": z("outputSchema"), "desc": z("description"), "more_pages": bool(t["result"].get("nextCursor"))}
    except urllib.error.HTTPError as e:
        return {"why": "HTTP %d" % e.code}
    except (urllib.error.URLError, socket.timeout, TimeoutError, ConnectionError):
        return {"why": "unreachable or slow"}
    except Exception as e:  # noqa: BLE001
        return {"why": type(e).__name__}


hosts = sorted(servers)
pick = random.Random(622).sample(hosts, min(SAMPLE, len(hosts)))
with ThreadPoolExecutor(16) as ex:
    res = list(ex.map(lambda h: ask(servers[h]), pick))
ok = sorted((dict(r, host=h) for h, r in zip(pick, res) if r.get("tools")), key=lambda r: -r["chars"])
c = [r["chars"] for r in ok]
tot = sum(c)
out = {"registry_pages": pages, "registry_exhausted": not cur, "hosts_seen": len(hosts), "sampled": len(pick), "answered_keyless": len(ok),
       "why_not": Counter(r["why"] for r in res if "why" in r).most_common(),
       "median_chars": statistics.median(c) if c else None,
       "p90_chars": sorted(c)[int(0.9 * len(c))] if c else None, "worst": ok[:5],
       "at_or_over_260k": sum(x >= 259716 for x in c), "over_40k_chars": sum(x > 40000 for x in c),
       "median_tools": statistics.median([r["tools"] for r in ok]) if ok else None,
       "chars_per_tool_median": round(statistics.median([r["chars"] / r["tools"] for r in ok])) if ok else None,
       "share_input": round(sum(r["input"] for r in ok) / tot, 3), "share_output": round(sum(r["output"] for r in ok) / tot, 3),
       "share_desc": round(sum(r["desc"] for r in ok) / tot, 3), "servers_with_output_schema": sum(r["output"] > 0 for r in ok),
       "seconds": round(time.time() - START)}
(HERE / "results.json").write_text(json.dumps(dict(out, rows=ok), indent=1))
print(json.dumps(out, indent=1))
