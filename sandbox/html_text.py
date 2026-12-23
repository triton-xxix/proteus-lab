"""Print the plain text of a saved HTML file around a word. usage: html_text.py FILE [WORD] [WIDTH]"""
import html
import re
import sys

raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
raw = re.sub(r"(?s)<(script|style|svg)\b.*?</\1>", " ", raw)
t = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", raw)))
if len(sys.argv) < 3:
    print(t[:6000])
else:
    w = int(sys.argv[3]) if len(sys.argv) > 3 else 250
    for m in list(re.finditer(sys.argv[2], t, re.I))[:12]:
        print("...", t[max(0, m.start() - w):m.end() + w])
