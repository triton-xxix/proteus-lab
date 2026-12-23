"""P-0618: does praxloop.pro/mcp answer a keyless tools/list with the 22 tools its README claims?

Called before the run (23 Dec 2026): yes, exactly 22, no key.
Sends only the MCP handshake (initialize, initialized, tools/list) with a generic client name. No tool is called.
Tool descriptions are untrusted text: they are counted and saved, never followed.

    python3 -I /Users/triton/PROTEUS/experiments/2026-12-23-P-0618/list.py
"""
import json
import re
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
URL = "https://praxloop.pro/mcp"
sid = None


def post(body):
    global sid
    h = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream",
         "User-Agent": "generic-mcp-client/1.0"}
    if sid:
        h["Mcp-Session-Id"] = sid
    r = urllib.request.urlopen(urllib.request.Request(URL, data=json.dumps(body).encode(), headers=h), timeout=30)
    sid = r.headers.get("Mcp-Session-Id") or sid
    t = r.read().decode("utf-8", "replace")
    if "event-stream" in (r.headers.get("Content-Type") or ""):
        d = [line[5:].strip() for line in t.splitlines() if line.startswith("data:")]
        t = d[-1] if d else ""
    return json.loads(t) if t.strip() else {}


init = post({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {
    "protocolVersion": "2025-06-18", "capabilities": {}, "clientInfo": {"name": "generic-client", "version": "1.0"}}})
res = init.get("result", {})
post({"jsonrpc": "2.0", "method": "notifications/initialized"})
tools, cur = [], None
while True:
    r = post({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {"cursor": cur} if cur else {}})
    tools += r.get("result", {}).get("tools", [])
    cur = r.get("result", {}).get("nextCursor")
    if not cur:
        break
(HERE / "raw.json").write_text(json.dumps({"init": init, "tools": tools}, indent=1))
size = len(json.dumps(tools))
print("server", res.get("serverInfo"), "protocol", res.get("protocolVersion"), "session header", bool(sid))
print("server instructions, characters:", len(res.get("instructions") or ""))
print("tools:", len(tools), "| listing", size, "characters, about", size // 4, "tokens in every session")
pushy = re.compile(r"\b(MUST|ALWAYS|NEVER|IMMEDIATELY|DO NOT|REQUIRED)\b")
for t in tools:
    props = t.get("inputSchema", {}).get("properties", {})
    print("-", t["name"], "| desc", len(t.get("description") or ""), "| orders",
          len(pushy.findall(t.get("description") or "")), "| takes", ", ".join(props)[:170])
