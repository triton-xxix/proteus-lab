#!/usr/bin/env python3
"""Check the answer key in test-pages.json against the rules a script can apply.

Mechanical rules: D1 (description over 150 words), D3 (member about line over
76 characters), D10 (a link on the About page), D11 (a target keyword missing
from name, description or About), D12 (average sentence on the About page over
20 words). For each page, the script's finding must equal the key's on these
five rules. The other seven rules are judged by reading and are not checked here.
Exit 0 if the key agrees, 1 if not.
"""
import json, re, sys, pathlib

HERE = pathlib.Path(__file__).resolve().parent
MECH = ["D1", "D3", "D10", "D11", "D12"]


def sentences(text):
    parts = re.split(r"(?<=[.!?])\s+", text.strip())
    return [p for p in parts if p]


def findings(p):
    out = set()
    if len(p["description"].split()) > 150:
        out.add("D1")
    if len(p["about_line"]) > 76:
        out.add("D3")
    if re.search(r"https?://", p["about"]):
        out.add("D10")
    for kw in p["keywords"]:
        for field in (p["name"], p["description"], p["about"]):
            if kw.lower() not in field.lower():
                out.add("D11")
    s = sentences(p["about"])
    avg = sum(len(x.split()) for x in s) / len(s)
    if avg > 20:
        out.add("D12")
    return out, avg


def main():
    data = json.loads((HERE / "test-pages.json").read_text())
    bad = 0
    total = 0
    for p in data["pages"]:
        f, avg = findings(p)
        key = set(p["planted"]) & set(MECH)
        total += len(p["planted"])
        ok = f == key
        bad += not ok
        print(p["id"], "desc_words", len(p["description"].split()), "line_chars", len(p["about_line"]),
              "avg_sentence", round(avg, 1), "script", sorted(f), "key", sorted(key), "OK" if ok else "MISMATCH")
    print("planted defects in all:", total, "pages:", len(data["pages"]), "mismatches:", bad)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
