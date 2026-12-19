"""Where does a saved Skool About page keep its long text? Prints paths of string fields over 200 chars (lengths only)."""
import json
import re
import sys

raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
d = json.loads(re.search(r'<script id="__NEXT_DATA__"[^>]*>(.*?)</script>', raw, re.S).group(1))
pp = d["props"]["pageProps"]
print("pageProps keys", list(pp.keys()))


def walk(o, path="", depth=0):
    if depth > 7:
        return
    if isinstance(o, dict):
        for k, v in o.items():
            walk(v, path + "." + k, depth + 1)
    elif isinstance(o, list):
        for i, v in enumerate(o[:3]):
            walk(v, path + "[%d]" % i, depth + 1)
    elif isinstance(o, str) and len(o) > 200:
        print(len(o), path, "| starts:", o[:60].replace("\n", " "))


walk(pp)
