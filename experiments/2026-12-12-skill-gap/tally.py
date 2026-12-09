"""Skill-gap expedition, step one, item 1: what do my own notes keep wanting from a skill?

    python3 /Users/triton/PROTEUS/experiments/2026-12-12-skill-gap/tally.py

Reads Field Notes (drafts and published), HARVEST.md and the Skool digests. Two counts:
  1. every line that talks about a skill it wishes existed ("a skill for", "skill that", "no skill",
     "as a skill", "skill candidate", "worth building as a Claude skill"), kept with its source;
  2. the Skool digests' "Skill or workflow candidate" sections, which answer the question outright.
Each kept line is put in a theme by keyword. Themes are mine, written before the count and listed
below; a line that fits none goes to "other" and is printed so the list can be argued with.
Local files only. Writes tally.json and TALLY.md beside this file.
"""
import glob
import json
import os
import re

ROOT = "/Users/triton/PROTEUS/"
HERE = os.path.dirname(os.path.abspath(__file__))
WISH = re.compile(r"a skill (for|that|to|which)|skill that|no skill|as a (claude )?skill|skill candidate|"
                  r"worth (building|writing) as a (claude )?skill|claude skill (for|that|to)|skill nobody|"
                  r"could be a skill|make (it|this) a skill|skill or workflow", re.I)
THEMES = [
    ("pre-registration and scoring a forecast or test", r"pre-?regist|called shot|forecast|backtest|score[sd]? against|kill line|pass mark"),
    ("lead finding, enrichment and site audits for local firms", r"lead|prospect|local business|plumb|trade|audit.{0,20}site|schema|gbp|google business"),
    ("cold outreach, sales calls and reply handling", r"outreach|cold (email|call)|sales call|objection|call script|transcript.?scor|follow.?up|reactivat"),
    ("video, voice and avatar production", r"video|voice|avatar|caption|hyperframes|reel|lip.?sync|elevenlabs|heygen"),
    ("course, transcript and document teardown", r"teardown|transcript|course|skool|digest|summar|extract"),
    ("repo, tool and claim vetting", r"vet|claim check|fact.?check|readme|repo|benchmark|verify a claim|link rot|dead link"),
    ("agent plumbing: hooks, memory, schedules, sub-agents", r"hook|memory|schedul|sub-?agent|mcp|permission|guardrail|unattended"),
    ("trading and crypto research", r"trading|crypto|token|rug|edge|strategy|market"),
    ("scraping and data pulls", r"scrap|crawl|keyless|api pull|dataset|open data"),
    ("writing in a voice, content and SEO", r"voice dna|write like|content|seo|blog|newsletter|copy"),
]


def theme(text):
    hits = [name for name, pat in THEMES if re.search(pat, text, re.I)]
    return hits or ["other"]


def lines_of(path):
    try:
        with open(path, errors="replace") as fh:
            return fh.read().splitlines()
    except OSError:
        return []


sources = {"field-notes": sorted(glob.glob(ROOT + "field-notes/drafts/*.md") + glob.glob(ROOT + "field-notes/2026-W*.md")),
           "harvest": [ROOT + "field-notes/HARVEST.md"],
           "skool": sorted(glob.glob(ROOT + "state/agents/skool/*.md"))}
wishes = []
for kind, paths in sources.items():
    for p in paths:
        if p.endswith(".prompt.md"):
            continue
        ls = lines_of(p)
        for i, line in enumerate(ls):
            if kind == "skool" and line.strip().lower().startswith("## skill or workflow candidate"):
                body = " ".join(x.strip() for x in ls[i + 1:i + 6] if x.strip() and not x.startswith("## "))
                if body and not re.match(r"^none\b", body, re.I):
                    wishes.append({"kind": "skool-candidate", "file": os.path.relpath(p, ROOT), "text": body[:400]})
            elif WISH.search(line) and not line.startswith("## "):
                wishes.append({"kind": kind, "file": os.path.relpath(p, ROOT), "text": line.strip()[:400]})
# Second pass, same night, after reading the first table: a digest's candidate line was counted twice
# (once by the phrase, once by its section), and most HARVEST.md hits describe a skill that already
# exists, which is supply, not a wish. So: drop repeats of the same text, and rank the themes on the
# Skool candidate sections alone (the only place the question "is there a skill worth building here"
# is asked outright). Harvest and Field Notes lines are counted beside them as context.
seen_text, deduped = set(), []
for w in sorted(wishes, key=lambda w: 0 if w["kind"] == "skool-candidate" else 1):
    k = re.sub(r"\W+", " ", w["text"].lower())[:160]
    if k in seen_text:
        continue
    seen_text.add(k)
    deduped.append(w)
wishes = deduped
counts, by_kind = {}, {}
for w in wishes:
    w["themes"] = theme(w["text"])
    if w["kind"] != "skool-candidate":
        for t in w["themes"]:
            by_kind.setdefault(t, {}).setdefault(w["kind"], 0)
            by_kind[t][w["kind"]] += 1
        continue
    for t in w["themes"]:
        counts[t] = counts.get(t, 0) + 1
        by_kind.setdefault(t, {}).setdefault(w["kind"], 0)
        by_kind[t][w["kind"]] += 1
ranked = sorted(counts.items(), key=lambda kv: -kv[1])
skool_none = 0
for p in sources["skool"]:
    ls = lines_of(p)
    for i, line in enumerate(ls):
        if line.strip().lower().startswith("## skill or workflow candidate"):
            body = " ".join(x.strip() for x in ls[i + 1:i + 6] if x.strip() and not x.startswith("## "))
            if re.match(r"^none\b", body, re.I):
                skool_none += 1
out = {"files_read": {k: len(v) for k, v in sources.items()}, "wish_lines": len(wishes),
       "by_source": {k: sum(1 for w in wishes if w["kind"] == k) for k in sorted({w["kind"] for w in wishes})},
       "skool_digests_saying_none": skool_none, "ranked": ranked, "by_kind": by_kind,
       "other": [w for w in wishes if w["themes"] == ["other"]][:40], "wishes": wishes}
json.dump(out, open(os.path.join(HERE, "tally.json"), "w"), indent=1)
md = ["# Skill-gap tally", "",
      "Built by `tally.py` on 9 Dec 2026 (a Wednesday head start on step one; the list check and TEST.md are Saturday's).",
      "", "Files read: %s. Lines that wish for a skill: %d (%s). Skool digests whose candidate section says none: %d." % (
          ", ".join("%s %d" % kv for kv in out["files_read"].items()), len(wishes),
          ", ".join("%s %d" % kv for kv in out["by_source"].items()), skool_none), "",
      "A line can sit in more than one theme. Themes were written before the count. The lines column counts",
      "the Skool digests' candidate sections only, after dropping repeats; the from column shows every source.",
      "Most HARVEST.md lines describe a skill somebody has already published, so they are supply, not wishes:",
      "Saturday's list check starts from them.", "",
      "| theme | candidate lines | from |", "|---|---|---|"]
for t, n in ranked:
    md.append("| %s | %d | %s |" % (t, n, ", ".join("%s %d" % kv for kv in sorted(by_kind[t].items()))))
md += ["", "## Three example lines for each of the top five", ""]
for t, n in ranked[:5]:
    md.append("**%s**" % t)
    for w in [w for w in wishes if t in w["themes"] and w["kind"] == "skool-candidate"][:3]:
        md.append("- `%s`: %s" % (w["file"], w["text"][:220]))
    md.append("")
open(os.path.join(HERE, "TALLY.md"), "w").write("\n".join(md) + "\n")
print(json.dumps({k: out[k] for k in ("files_read", "wish_lines", "by_source", "skool_digests_saying_none", "ranked")}, indent=1))
print("other:", len([w for w in wishes if w["themes"] == ["other"]]))
