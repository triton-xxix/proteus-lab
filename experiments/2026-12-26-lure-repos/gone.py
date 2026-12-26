#!/usr/bin/env python3
"""Of the young, quickly starred repos my harvest saw since late September, how many are gone, and how
many still-live READMEs carry the lure wording? Read-only: README text from raw.githubusercontent.com,
then the public repo page only for the ones whose README does not answer. Nothing else is fetched,
no release, archive or linked page is opened. No GitHub API (its allowance is the kill switch's).
"""
import glob
import json
import os
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = "/Users/triton/PROTEUS/state/harvest"
MIN_STARS, MAX_AGE = 100, 14
CUES = {
    "exe_step": r"(run|open|launch|execute|start)\s+[`*\"]*[\w .-]{1,40}\.exe",
    "archive_password": r"(archive|zip|rar)?\s*password\s*[:\-]\s*\S+",
    "telegraph_or_shortener": r"telegra\.ph|bit\.ly/|tinyurl\.com|mediafire\.com|mega\.nz",
    "inject": r"\binject (the )?(script|dll|code)\b",
    "disable_defender": r"(disable|turn off|add .{0,20}exclu).{0,40}(defender|antivirus|real-time)",
}


def load():
    seen = {}
    for p in sorted(glob.glob(ROOT + "/*/candidates.json")):
        night = os.path.basename(os.path.dirname(p))
        try:
            d = json.load(open(p))
        except ValueError:
            continue
        for c in d.get("candidates", []):
            m = c.get("meta") or {}
            repo, made, stars = c.get("repo"), m.get("created"), m.get("stars")
            if c.get("source") != "github" or not (repo and made and stars):
                continue
            age = (date.fromisoformat(night) - date.fromisoformat(made[:10])).days
            if repo not in seen and stars >= MIN_STARS and 0 <= age <= MAX_AGE:
                seen[repo] = {"repo": repo, "night": night, "age": age, "stars": stars, "language": m.get("language")}
    return list(seen.values())


def get(url, limit=400_000):
    for wait in (0, 4):
        time.sleep(wait)
        try:
            r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "readme-check/1.0"}), timeout=20)
            with r:
                return r.status, r.geturl(), r.read(limit).decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code != 429:
                return e.code, url, ""
            last = 429
        except Exception as e:
            last = type(e).__name__
    return last, url, ""


def check(x):
    for name in ("README.md", "readme.md"):
        code, _, text = get(f"https://raw.githubusercontent.com/{x['repo']}/HEAD/{name}")
        if code == 200:
            hits = [k for k, pat in CUES.items() if re.search(pat, text, re.I)]
            return {**x, "status": "live", "cues": hits}
        if code != 404:
            return {**x, "status": f"unknown {code}", "cues": []}
    return {**x, "status": "no-readme", "cues": []}


def page(x):
    code, final, _ = get(f"https://github.com/{x['repo']}", 1000)
    x["status"] = {200: "live"}.get(code, "gone" if code == 404 else f"unknown {code}")
    x["final"] = final
    return x


def main():
    todo = load()
    with ThreadPoolExecutor(8) as ex:
        rows = list(ex.map(check, todo))
    missing = [r for r in rows if r["status"] == "no-readme"]
    with ThreadPoolExecutor(2) as ex:
        list(ex.map(page, missing))
    count = {}
    for r in rows:
        count[r["status"]] = count.get(r["status"], 0) + 1
    print("repos", len(rows), count)
    print("GONE")
    for r in rows:
        if r["status"] == "gone":
            print(" ", r)
    print("LIVE WITH CUES")
    for r in rows:
        if r["status"] == "live" and r["cues"]:
            print(" ", r)
    json.dump({"min_stars": MIN_STARS, "max_age_days": MAX_AGE, "count": count, "rows": rows},
              open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
