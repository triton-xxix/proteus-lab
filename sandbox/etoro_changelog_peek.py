"""Pull the copy and demo lines out of eToro's public API changelog page (saved by curl)."""
import html
import re
import sys

raw = open(sys.argv[1], encoding="utf-8", errors="replace").read()
text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", raw, flags=re.S)
text = html.unescape(re.sub(r"<[^>]+>", "\n", text))
lines = [re.sub(r"\s+", " ", l).strip() for l in text.split("\n")]
lines = [l for l in lines if l]
hits = 0
for i, l in enumerate(lines):
    if re.search(r"copy|mirror|demo|popular investor|copytrad", l, re.I):
        ctx = " | ".join(lines[max(0, i - 1): i + 2])
        print(ctx[:400])
        hits += 1
        if hits >= 40:
            break
print(f"-- {hits} hits, {len(lines)} text lines")
# dates on the page
dates = re.findall(r"(?:Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]* \d{1,2},? 20\d\d", text)
print("dates seen:", dates[:15])
