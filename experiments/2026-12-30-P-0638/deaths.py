#!/usr/bin/env python3
"""P-0638, second source: the Deaths lists on Wikipedia's "1956 in literature", "in music" and "in art" pages.

domain.py's Wikidata route was refused tonight (an outage rule, one request a minute), so it was left alone. Same measure:
how many language editions have a page on the person. Four or five polite requests.
"""
import json
import os
import re
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
UA = {"User-Agent": "public-domain-check/1.0 (one-off research script)"}
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=50).read().decode()
people, where = {}, {}
for page in ("1956 in literature", "1956 in music", "1956 in art"):
    t = get("https://en.wikipedia.org/w/index.php?action=raw&title=" + urllib.parse.quote(page.replace(" ", "_")))
    m = re.search(r"\n==+\s*Deaths\s*==+\s*\n(.*?)(?=\n==[^=]|\Z)", t, re.S)
    rows = [l for l in (m.group(1).split("\n") if m else []) if l.startswith("*")]
    for l in rows:
        l = re.sub(r"<ref.*?(?:</ref>|/>)", "", l)
        links = [x for x in re.findall(r"\[\[([^|\]#]+)", l) if not re.match(r"(January|February|March|April|May|June|July|August|September|October|November|December) \d", x)]
        if links:
            people[links[0]] = re.sub(r"\[\[(?:[^|\]]*\|)?([^\]]*)\]\]", r"\1", l).lstrip("* ").strip()[:160]
            where.setdefault(links[0], page.split()[-1])
    print(page, len(rows), "deaths listed")
    time.sleep(1)
names, count = list(people), {}
for i in range(0, len(names), 50):
    cont = {}
    while True:
        q = {"action": "query", "format": "json", "prop": "langlinks", "lllimit": "max", "redirects": 1, "titles": "|".join(names[i:i + 50]), **cont}
        d = json.loads(get("https://en.wikipedia.org/w/api.php?" + urllib.parse.urlencode(q)))
        for p in d["query"]["pages"].values():
            count[p["title"]] = count.get(p["title"], 0) + len(p.get("langlinks", []))
        for r in d["query"].get("redirects", []) + d["query"].get("normalized", []):
            people.setdefault(r["to"], people.get(r["from"], ""))
            where.setdefault(r["to"], where.get(r["from"], ""))
        time.sleep(0.5)
        if "continue" not in d:
            break
        cont = d["continue"]
rank = sorted(count, key=lambda k: -count[k])
out = [{"name": n, "editions": count[n] + 1, "field": where.get(n), "line": people.get(n, "")} for n in rank]
json.dump(out, open(os.path.join(HERE, "deaths.json"), "w"), indent=1, ensure_ascii=False)
print(len(out), "people")
for r in out[:45]:
    print("%3d %-10s %s" % (r["editions"], r["field"], r["line"]))
