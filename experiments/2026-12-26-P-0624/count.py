#!/usr/bin/env python3
"""P-0624: count what the Everything Claude Code repo holds, and what its skill list would cost a session.
Reads the source tarball in memory (no install, nothing executed, nothing unpacked) and the public repo page.
Called: 329, 72 and 99 match within 5; the names and descriptions alone pass 60,000 characters."""
import collections
import io
import json
import os
import re
import sys
import tarfile
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1] if len(sys.argv) > 1 else "affaan-m/everything-claude-code"


def get(url):
    r = urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "repo-count/1.0"}), timeout=90)
    with r:
        return r.geturl(), r.read(150_000_000)


def front(text):
    m = re.match(r"\ufeff?---\s*\n(.*?)\n---", text, re.S)
    if not m:
        return None, None
    body = m.group(1)
    name = re.search(r"^name:\s*(.+)$", body, re.M)
    desc = re.search(r"^description:\s*(.*?)(?=^\w[\w-]*:|\Z)", body, re.M | re.S)
    return (name.group(1).strip() if name else None), (re.sub(r"\s+", " ", desc.group(1)).strip() if desc else None)


def main():
    final, page = get(f"https://github.com/{REPO}")
    page = page.decode("utf-8", "replace")
    star = re.search(r'id="repo-stars-counter-star"[^>]*title="([\d,]+)"', page) or re.search(r'title="([\d,]+)"[^>]*id="repo-stars-counter-star"', page)
    name = final.split("github.com/")[1]
    _, blob = get(f"https://codeload.github.com/{name}/tar.gz/HEAD")
    tar = tarfile.open(fileobj=io.BytesIO(blob), mode="r:gz")
    top = collections.defaultdict(list)
    skills, files = {}, 0
    for m in tar:
        if not m.isfile():
            continue
        files += 1
        p = m.name.split("/", 1)[1]
        parts = p.split("/")
        if parts[-1] == "SKILL.md":
            top["SKILL.md under " + "/".join(parts[:-2])].append(p)
            if parts[0] == "skills":
                skills[p] = tar.extractfile(m).read().decode("utf-8", "replace")
        elif p.endswith(".md") and parts[0] in ("agents", "commands"):
            top[parts[0]].append(p)
    descs = [front(t) for t in skills.values()]
    listing = sum(len(n or "") + len(d or "") for n, d in descs)
    sizes = sorted(len(d or "") for _, d in descs)
    out = {"repo": name, "stars": star.group(1) if star else None, "files": files, "tar_mb": round(len(blob) / 1e6, 1),
           "counts": {k: len(v) for k, v in sorted(top.items(), key=lambda kv: -len(kv[1]))[:20]},
           "skills_in_skills_dir": len(skills), "skills_without_description": sum(d is None for _, d in descs),
           "name_plus_description_chars": listing, "about_tokens": listing // 4,
           "median_description": sizes[len(sizes) // 2] if sizes else None,
           "body_chars_total": sum(map(len, skills.values()))}
    print(json.dumps(out, indent=1))
    json.dump(out, open(os.path.join(HERE, "results.json"), "w"), indent=1)


if __name__ == "__main__":
    main()
