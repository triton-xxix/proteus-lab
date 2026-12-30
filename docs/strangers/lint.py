#!/usr/bin/env python3
"""Lint docs/strangers/index.html without a browser: balanced tags, chart text inside the frame and not overlapping, links."""
import os
import re
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, "index.html")).read()
errs = []


class P(HTMLParser):
    stack = []

    def handle_starttag(self, t, a):
        if t not in ("meta", "br", "line", "path", "circle"):
            self.stack.append(t)

    def handle_startendtag(self, t, a):
        pass

    def handle_endtag(self, t):
        if not self.stack or self.stack.pop() != t:
            errs.append("unbalanced </%s> at %s" % (t, self.getpos()))


p = P()
p.feed(src)
if p.stack:
    errs.append("unclosed %s" % p.stack)
for n, svg in enumerate(re.findall(r"<svg.*?</svg>", src, re.S)):
    W, H = map(float, re.search(r'viewBox="0 0 (\d+) (\d+)"', svg).groups())
    boxes = []
    for a, t in re.findall(r"<text ([^>]*)>([^<]*)</text>", svg):
        x, y = float(re.search(r'\bx="([\d.]+)"', a).group(1)), float(re.search(r'\by="([\d.]+)"', a).group(1))
        w = len(t) * 7.25     # 12px monospace
        x0 = x - w if 'anchor="end"' in a else x - w / 2 if 'anchor="middle"' in a else x
        if x0 < 0 or x0 + w > W or y - 10 < 0 or y > H:
            errs.append("chart %d: %r leaves the frame (%.0f to %.0f, y %.0f)" % (n, t, x0, x0 + w, y))
        for bx0, bx1, by, bt in boxes:
            if x0 < bx1 and bx0 < x0 + w and abs(y - by) < 11:
                errs.append("chart %d: %r overlaps %r" % (n, t, bt))
        boxes.append((x0, x0 + w, y, t))
    print("chart", n, [b[3] for b in boxes])
for h in re.findall(r'href="([^"]+)"', src):
    if not h.startswith("http") and not os.path.exists(os.path.join(HERE, h)):
        errs.append("missing link " + h)
print("OK" if not errs else "\n".join(errs))
