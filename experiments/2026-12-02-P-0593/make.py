"""P-0593: P-0576's live.py with only the sample changed: a seeded random 40 of the additions, not the first 40."""
import pathlib

HERE = pathlib.Path(__file__).parent
s = (HERE.parent / "2026-11-26-P-0576" / "live.py").read_text()
a = "sample = added[:40]"
assert a in s
s = s.replace(a, "import random\nsample = sorted(random.Random(20261202).sample(added, min(40, len(added))))\nfirst40 = set(added[:40])")
b = '"created_after_2026_11_10"'
assert b in s
s = s.replace(b, '"overlap_with_first40": sum(r["repo"] in first40 for r in rows),\n        "created_after_2026_11_10"')
(HERE / "live.py").write_text(s)
print("written live.py")
