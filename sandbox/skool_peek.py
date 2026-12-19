"""Peek at a saved Skool page: does __NEXT_DATA__ carry groups, and which fields? (local file only)"""
import json
import re
import sys

raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
m = re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', raw, re.S)
print("next_data", bool(m))
if m:
    d = json.loads(m.group(1))
    pp = d.get("props", {}).get("pageProps", {})
    print("pageProps keys", list(pp.keys())[:20])

    def find_groups(o, path="", depth=0):
        if depth > 6:
            return
        if isinstance(o, list) and o and isinstance(o[0], dict) and "name" in o[0]:
            print("list at", path, "len", len(o), "keys", list(o[0].keys())[:15])
            meta = o[0].get("metadata", {})
            if isinstance(meta, dict):
                print("  metadata keys", list(meta.keys())[:30])
            return
        if isinstance(o, dict):
            for k, v in o.items():
                find_groups(v, path + "." + k, depth + 1)

    find_groups(pp)
    g = pp.get("groups") or []
    print("groups", len(g), "numGroups", pp.get("numGroups"))
    if g:
        print("group keys", list(g[0].keys()))
        md = g[0].get("metadata", {})
        print("metadata keys", list(md.keys()) if isinstance(md, dict) else type(md).__name__)
        print("name", g[0].get("name"), "| displayName", (md or {}).get("displayName"),
              "| description", str((md or {}).get("description"))[:200])
