#!/usr/bin/env python3
"""Fetch an arXiv paper's HTML rendering and print windows around a search word (keyless, GET only).

    python3 -I /Users/triton/PROTEUS/sandbox/arxiv_find.py 2612.29384 monitor [max_hits] [width]
"""
import html
import re
import sys
import urllib.request

pid, word = sys.argv[1], sys.argv[2]
max_hits = int(sys.argv[3]) if len(sys.argv) > 3 else 6
width = int(sys.argv[4]) if len(sys.argv) > 4 else 500
req = urllib.request.Request("https://arxiv.org/html/" + pid, headers={"User-Agent": "research-reader"})
raw = urllib.request.urlopen(req, timeout=40).read().decode("utf-8", "replace")
raw = re.sub(r"(?s)<(script|style|math).*?</\1>", " ", raw)
text = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
print("chars", len(text))
last = -10 ** 9
n = 0
for m in re.finditer(word, text, re.I):
    if m.start() - last < width:
        continue
    last = m.start()
    print("--", m.start(), ":", text[max(0, m.start() - width // 3): m.start() + width])
    n += 1
    if n >= max_hits:
        break
