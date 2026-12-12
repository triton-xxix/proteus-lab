"""P-0604: does ICON-EU's own lead-1 cloud forecast mark the mornings on which ICON ran cold at London City?

Called shot (12 Dec 2026, before the run): forecast-overcast agrees with observed low cloud on about two days in
three; a +0.9 C nudge cuts ICON's November MAE by about 0.1 C in sample and less out of sample.

Inputs: experiments/2026-12-02-P-0486/icon-results.json (london rows: date, observed low cloud flag from METARs,
METAR high, ICON lead-1 high). New: Open-Meteo previous-runs `cloud_cover_previous_day1` from icon_eu at EGLC
(low cloud is not kept at lead 1 for any ICON model, checked 12 Dec), mean of 06 to 10 local. A morning is
forecast-overcast at 90% or more. Nudge: +0.9 C (P-0486's gap) on forecast-overcast days, scored in sample and
leave-one-out (the nudge is the mean ICON error on the other forecast-overcast days).

    python3 -I experiments/2026-12-12-P-0604/cloudnudge.py
"""
import json
import pathlib
import urllib.request

HERE = pathlib.Path(__file__).resolve().parent
P486 = json.loads(pathlib.Path("/Users/triton/PROTEUS/experiments/2026-12-02-P-0486/icon-results.json").read_text())
rows = [r for r in P486["london"]["rows"] if r.get("icon_lead1") is not None and r.get("metar_high") is not None]
d1, d2 = min(r["date"] for r in rows), max(r["date"] for r in rows)
u = ("https://previous-runs-api.open-meteo.com/v1/forecast?latitude=51.505&longitude=0.055&models=icon_eu"
     f"&hourly=cloud_cover_previous_day1&timezone=Europe/London&start_date={d1}&end_date={d2}")
h = json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "research-script/1.0"}), timeout=60).read())["hourly"]
morning = {}
for t, c in zip(h["time"], h["cloud_cover_previous_day1"]):
    if 6 <= int(t[11:13]) <= 10 and c is not None:
        morning.setdefault(t[:10], []).append(c)
for r in rows:
    m = morning.get(r["date"])
    r["fc_cloud_06_10"] = round(sum(m) / len(m), 1) if m else None
    r["fc_overcast"] = bool(m) and sum(m) / len(m) >= 90
    r["err"] = r["metar_high"] - r["icon_lead1"]  # positive = ICON too cold

scored = [r for r in rows if r["fc_cloud_06_10"] is not None]
both = sum(1 for r in scored if r["fc_overcast"] and r["low"])
fc_only = sum(1 for r in scored if r["fc_overcast"] and not r["low"])
obs_only = sum(1 for r in scored if r["low"] and not r["fc_overcast"])
neither = sum(1 for r in scored if not r["low"] and not r["fc_overcast"])


def mae(xs):
    return round(sum(abs(x) for x in xs) / len(xs), 3)


base = [r["err"] for r in scored]
insample = [r["err"] - (0.9 if r["fc_overcast"] else 0) for r in scored]
loo = []
for r in scored:
    if r["fc_overcast"]:
        others = [o["err"] for o in scored if o["fc_overcast"] and o is not r]
        k = sum(others) / len(others) if others else 0
        loo.append(r["err"] - k)
    else:
        loo.append(r["err"])
fo = [r["err"] for r in scored if r["fc_overcast"]]
nf = [r["err"] for r in scored if not r["fc_overcast"]]
summary = {
    "called": "agreement about 2 in 3; MAE cut about 0.1 C in sample, less out of sample",
    "days": len(scored), "observed_low_days": sum(r["low"] for r in scored), "forecast_overcast_days": len(fo),
    "confusion": {"both": both, "forecast_only": fc_only, "observed_only": obs_only, "neither": neither},
    "agreement": round((both + neither) / len(scored), 3),
    "icon_mean_err_forecast_overcast": round(sum(fo) / len(fo), 3) if fo else None,
    "icon_mean_err_other": round(sum(nf) / len(nf), 3) if nf else None,
    "mae_icon": mae(base), "mae_nudged_in_sample": mae(insample), "mae_nudged_leave_one_out": mae(loo),
}
print(json.dumps(summary, indent=1))
(HERE / "results.json").write_text(json.dumps({"summary": summary, "rows": scored}, indent=1))
