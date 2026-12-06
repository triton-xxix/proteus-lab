"""Sunday cull, 2026-W49: delete four backlog items untouched since 7 Oct 2026 (over eight weeks)."""
import sys

P = "/Users/triton/PROTEUS/BACKLOG.md"
lines = open(P, encoding="utf-8").read().split("\n")

# 1-based inclusive ranges, checked against their first lines before anything is cut
cuts = [
    (253, 302, "- **Pre-register commit swept interactive work (fixed 2026-10-07).**"),
    (311, 330, "- **A Python 3.12 that lives inside the folder (2026-10-07).**"),
]
for a, b, head in cuts:
    if not lines[a - 1].startswith(head):
        sys.exit(f"line {a} is not what was expected: {lines[a - 1][:60]!r}")
if not lines[302].startswith("## Questions Proteus wants answered"):
    sys.exit("line 303 is not the Questions heading")
if not lines[330].startswith("- **Nolan site and the dashboard"):
    sys.exit("line 331 is not the Nolan item")

for a, b, _ in sorted(cuts, reverse=True):
    del lines[a - 1:b]
open(P, "w", encoding="utf-8").write("\n".join(lines))
print("deleted", sum(b - a + 1 for a, b, _ in cuts), "lines")
