#!/usr/bin/env python3
"""Keyless check of public skill lists for the top three gaps (12 Dec 2026).

Fetches raw README files (raw.githubusercontent.com) and the anthropics/skills
repo page (github.com HTML, not the API), saves each under lists/, then counts
lines that match each gap's search terms. Writes listcheck.json.
"""
import json, re, pathlib, urllib.request

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE / "lists"
OUT.mkdir(exist_ok=True)

SOURCES = {
    "anthropics-skills-readme": "https://raw.githubusercontent.com/anthropics/skills/main/README.md",
    "anthropics-skills-page": "https://github.com/anthropics/skills",
    "anthropics-skills-tree-skills": "https://github.com/anthropics/skills/tree/main/skills",
    "travisvn-awesome": "https://raw.githubusercontent.com/travisvn/awesome-claude-skills/main/README.md",
    "composio-awesome": "https://raw.githubusercontent.com/ComposioHQ/awesome-claude-skills/master/README.md",
    "voltagent-awesome": "https://raw.githubusercontent.com/VoltAgent/awesome-agent-skills/main/README.md",
    "behisecc-awesome": "https://raw.githubusercontent.com/BehiSecc/awesome-claude-skills/main/README.md",
}

GAPS = {
    "local-site-audit": [r"schema", r"json-ld", r"local ?seo", r"\bnap\b", r"local business", r"site audit", r"seo audit", r"google business"],
    "about-page-audit": [r"skool", r"about page", r"landing page (copy|audit|review)", r"community (launch|page)", r"sales page"],
    "call-grader": [r"call (review|grad|scor)", r"sales call", r"role[- ]?play", r"objection", r"transcript.*(score|grade)", r"coaching"],
}


def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "proteus-listcheck/1"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode("utf-8", "replace")


def main():
    result = {"sources": {}, "gaps": {g: [] for g in GAPS}}
    for name, url in SOURCES.items():
        try:
            text = fetch(url)
            (OUT / f"{name}.txt").write_text(text)
            result["sources"][name] = {"url": url, "ok": True, "bytes": len(text), "lines": text.count("\n")}
        except Exception as e:
            result["sources"][name] = {"url": url, "ok": False, "error": str(e)[:200]}
            continue
        if name.endswith("page") or "tree" in name:
            # HTML: pull folder names out of the tree listing for the record
            names = sorted(set(re.findall(r'/anthropics/skills/tree/main/skills/([A-Za-z0-9_.-]+)', text)))
            result["sources"][name]["skill_folders"] = names
            text = "\n".join(names)
        for line in text.splitlines():
            low = line.lower()
            for gap, pats in GAPS.items():
                if any(re.search(p, low) for p in pats):
                    result["gaps"][gap].append({"source": name, "line": line.strip()[:300]})
    for gap in GAPS:
        result[gap + "_count"] = len(result["gaps"][gap])
    (HERE / "listcheck.json").write_text(json.dumps(result, indent=1))
    for name, s in result["sources"].items():
        print(name, "ok" if s["ok"] else "FAIL", s.get("bytes", s.get("error")), len(s.get("skill_folders", [])) or "")
    for gap in GAPS:
        print(gap, result[gap + "_count"])


if __name__ == "__main__":
    main()
