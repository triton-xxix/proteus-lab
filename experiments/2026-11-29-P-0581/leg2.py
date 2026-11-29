"""P-0581: mayhem age cut, leg two. For each of P-0571's 22 mints (born 26 Nov about 12:46Z), read the
newest burn with P-0545's newest_burn (keyless public RPC, read only) and say whether it fell at the
13:04Z or the 14:04Z slot on 27 Nov, and the burn age in hours, which brackets the age cut.

Called shot: most burns land at 14:04Z (cut above 24.25 h), but the public RPC's 20-signature window
may no longer reach a burn 34 hours back, in which case it is blocked."""
import importlib.util, json, time
from pathlib import Path

EXP = Path("/Users/triton/PROTEUS/experiments")
spec = importlib.util.spec_from_file_location("sweep", EXP / "2026-11-24-P-0545/sweep.py")
sweep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sweep)

src = json.loads((EXP / "2026-11-26-P-0571/results-1246.json").read_text())["rows"]
rows = []
for r in src:
    out = {"mint": r["mint"], "birth": r["birth"], "birth_utc": r["birth_utc"], "slots": r["slot_by_cut"]}
    try:
        out.update(sweep.newest_burn(r["mint"]))
    except Exception as e:  # noqa: BLE001
        out["error"] = f"{type(e).__name__}: {e}"[:120]
    if out.get("burn_blockTime"):
        out["burn_utc"] = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(out["burn_blockTime"]))
        out["burn_age_h"] = round((out["burn_blockTime"] - r["birth"]) / 3600, 3)
        h = time.gmtime(out["burn_blockTime"])
        out["slot"] = f"{h.tm_hour:02d}:{h.tm_min:02d}"
    rows.append(out)
    print(json.dumps({k: out.get(k) for k in ("mint", "n_recent", "burn_utc", "burn_age_h", "error")}), flush=True)
    time.sleep(0.5)
burned = [x for x in rows if "burn_age_h" in x]
at13 = [x for x in burned if x["burn_utc"].startswith("2026-11-27T13:0")]
at14 = [x for x in burned if x["burn_utc"].startswith("2026-11-27T14:0")]
summary = {"mints": len(rows), "burn_found": len(burned), "at_13_04": len(at13), "at_14_04": len(at14),
           "other": len(burned) - len(at13) - len(at14),
           "max_age_at_13": max((x["burn_age_h"] for x in at13), default=None),
           "min_age_at_14": min((x["burn_age_h"] for x in at14), default=None),
           "youngest_birth_burned_at_13": max((x["birth_utc"] for x in at13), default=None),
           "oldest_birth_burned_at_14": min((x["birth_utc"] for x in at14), default=None)}
(Path(__file__).parent / "results.json").write_text(json.dumps({"summary": summary, "rows": rows}, indent=1))
print(json.dumps(summary, indent=1))
