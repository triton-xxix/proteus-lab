#!/usr/bin/env python3
"""P-0638: whose work comes out of UK copyright on 1 January 2027? Wikidata query service, keyless.

UK copyright in a book, play, score or picture lasts to the end of the 70th year after its author dies, so people who
died in 1956 come out at the start of 2027. "Best known" here means how many Wikipedia language editions have a page.

Called before the pull (30 Dec 2026): Bertolt Brecht is the best-known writer, A. A. Milne is in the top five creators,
and Winnie-the-Pooh is the most widely covered single work.
"""
import json
import os
import time
import urllib.parse
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
CREATORS = {"writer", "novelist", "poet", "playwright", "composer", "painter", "sculptor", "architect", "children's writer", "essayist",
            "illustrator", "photographer", "lyricist", "songwriter", "librettist", "screenwriter", "short story writer", "graphic artist", "historian"}


def ask(q):
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(q)
    for k in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "public-domain-check/1.0 (one-off research script)", "Accept": "application/sparql-results+json"})
            return [{a: b["value"] for a, b in r.items()} for r in json.load(urllib.request.urlopen(req, timeout=70))["results"]["bindings"]]
        except Exception as e:
            err = e
            time.sleep(65)   # the service asked for one request a minute tonight (429, outage rule)
    raise err


people = ask("""SELECT ?p ?name ?d ?n (GROUP_CONCAT(DISTINCT ?ol; separator="|") AS ?jobs) WHERE {
 ?p wdt:P570 ?d . FILTER(?d >= "1956-01-01T00:00:00Z"^^xsd:dateTime && ?d < "1957-01-01T00:00:00Z"^^xsd:dateTime)
 ?p wikibase:sitelinks ?n . FILTER(?n >= 20) ?p rdfs:label ?name . FILTER(LANG(?name) = "en")
 ?p wdt:P106 ?o . ?o rdfs:label ?ol . FILTER(LANG(?ol) = "en") } GROUP BY ?p ?name ?d ?n ORDER BY DESC(?n)""")
made = [dict(p, n=int(p["n"]), jobs=sorted(set(p["jobs"].split("|")) & CREATORS), id=p["p"].rsplit("/", 1)[1]) for p in people]
made = [p for p in made if p["jobs"]]
print(len(people), "people with 20 or more pages,", len(made), "made something copyright covers")
time.sleep(65)
ids = " ".join("wd:" + p["id"] for p in made[:60])
works = ask("""SELECT ?p ?w ?title ?n (MIN(YEAR(?pub)) AS ?year) WHERE { VALUES ?p { %s } ?w (wdt:P50|wdt:P86|wdt:P170|wdt:P676) ?p .
 ?w wikibase:sitelinks ?n . FILTER(?n >= 12) ?w rdfs:label ?title . FILTER(LANG(?title) = "en")
 OPTIONAL { ?w (wdt:P577|wdt:P571|wdt:P1191) ?pub } } GROUP BY ?p ?w ?title ?n ORDER BY DESC(?n)""" % ids)
by = {}
for w in works:
    by.setdefault(w["p"].rsplit("/", 1)[1], []).append({"title": w["title"], "pages": int(w["n"]), "year": w.get("year")})
for p in made:
    p["works"] = by.get(p["id"], [])[:6]
name = {p["id"]: p["name"] for p in made}
top_works = [{"title": w["title"], "by": name[w["p"].rsplit("/", 1)[1]], "pages": int(w["n"]), "year": w.get("year")} for w in works[:30]]
out = {"people": len(people), "creators": len(made), "top_creators": [{k: p[k] for k in ("name", "n", "d", "jobs", "works")} for p in made[:60]], "top_works": top_works}
json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1, ensure_ascii=False)
for p in made[:32]:
    print("%3d %-32s %s %s | %s" % (p["n"], p["name"], p["d"][:10], ",".join(p["jobs"])[:40], "; ".join("%s (%s)" % (w["title"], w["year"]) for w in p["works"][:3])))
print("--- works")
for w in top_works:
    print("%3d %s, %s (%s)" % (w["pages"], w["title"], w["by"], w["year"]))
