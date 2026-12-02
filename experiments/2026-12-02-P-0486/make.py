"""P-0486: copy P-0484 cities.py and P-0485 icon.py here with the window widened from 1-17 Nov to 1-30 Nov.
Only the date constants and paths change; the method is the registered one."""
import pathlib

HERE = pathlib.Path(__file__).parent
EXP = HERE.parent
c = (EXP / "2026-11-18-P-0484" / "cities.py").read_text()
subs_c = [("DAYS = range(1, 18)", "DAYS = range(1, 31)"),
          ("&year2=2026&month2=11&day2=18", "&year2=2026&month2=12&day2=1"),
          ('(HERE / "results.json")', '(HERE / "cities-results.json")')]
for a, b in subs_c:
    assert a in c, a
    c = c.replace(a, b)
(HERE / "cities.py").write_text(c)
i = (EXP / "2026-11-18-P-0485" / "icon.py").read_text()
subs_i = [("/Users/triton/PROTEUS/experiments/2026-11-18-P-0484/results.json", str(HERE / "cities-results.json")),
          ("&year2=2026&month2=11&day2=18", "&year2=2026&month2=12&day2=1"),
          ("end_date=2026-11-17", "end_date=2026-11-30"),
          ('(HERE / "results.json")', '(HERE / "icon-results.json")')]
for a, b in subs_i:
    assert a in i, a
    i = i.replace(a, b)
(HERE / "icon.py").write_text(i)
print("written cities.py and icon.py")
