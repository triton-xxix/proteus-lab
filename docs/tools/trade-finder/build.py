#!/usr/bin/env python3
"""Build docs/tools/trade-finder/index.html from a committed trade_finder run.

Exits unless the run's summary is recomputed from its rows by the tool's own summarise(), and
unless the called numbers match RULE.md. The page shows counts and dots only: no firm names,
sites or phones (the rows stay in experiments/2026-11-23-lead-finder/).
"""
import html
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import trade_finder  # noqa: E402

EXP = os.path.join(HERE, "..", "..", "..", "experiments", "2026-11-23-lead-finder")
RUN = os.path.join(EXP, "run-2026-11-23.json")
RULE = os.path.join(EXP, "RULE.md")


def die(msg):
    sys.exit("build.py: " + msg)


run = json.load(open(RUN))
rows, s, meta = run["rows"], run["summary"], run["meta"]
if trade_finder.summarise(rows) != s:
    die("summary does not match summarise(rows)")
rule = open(RULE).read()
m = re.search(r"About (\d+) tagged firms, about (\d+)% with a website, so about (\d+) leads", rule)
if not m:
    die("called numbers not found in RULE.md")
call_firms, call_pct, call_leads = map(int, m.groups())
south, west, north, east = map(float, meta["area"].split(","))
if any(not (south <= r["lat"] <= north and west <= r["lon"] <= east) for r in rows):
    die("a row sits outside the box")

firms, leads, both = s["firms"], s["leads"], s["with_both"]

# 28 Nov: RULE.md's hand check on the 3 leads, and RULE-2.md's wider pull and its check
WIDE = json.load(open(os.path.join(EXP, "run-2026-11-28-wide.json")))
if trade_finder.summarise(WIDE["rows"]) != WIDE["summary"]:
    die("wide summary does not match summarise(rows)")
HC1 = json.load(open(os.path.join(EXP, "handcheck-2026-11-28.json")))["rows"]
HC2 = json.load(open(os.path.join(EXP, "handcheck-2026-11-28-wide.json")))["rows"]


def passed(r):
    return bool(r.get("working_auto")) and bool(r["phone_match"])


p1, n1 = sum(map(passed, HC1)), len(HC1)
p2, n2 = sum(map(passed, HC2)), len(HC2)
wide_src = {}
for r in WIDE["rows"]:
    k = r["source"].split("=")[0]
    wide_src[k] = wide_src.get(k, 0) + 1
src_of = {r["website"]: r["source"] for r in WIDE["rows"] if r["website"]}
show = [r for r in HC2 if src_of.get(r["website"], "").startswith("shop=bathroom")]
p_show, n_show = sum(map(passed, show)), len(show)
ws = WIDE["summary"]
# 2 Dec: the Companies House bulk file as a firm list, and the OSM rows matched against it
CHL = json.load(open(os.path.join(EXP, "ch-gm-2026-12-02.json")))
CHR = json.load(open(os.path.join(EXP, "run-2026-12-02-ch.json")))
ch_meta = CHL["meta"]
ch_all, ch_active = len(CHL["rows"]), sum(1 for r in CHL["rows"] if r["status"] == "Active")
ch_matched = sum(1 for r in CHR["rows"] if r.get("ch_number"))
ch_matched_lead = sum(1 for r in CHR["rows"] if r.get("ch_number") and r["website"])
# 5 Dec: step two (RULE-3.md): sites guessed from registered names, schema and sales columns, hand check
import site_find  # noqa: E402
SF = json.load(open(os.path.join(EXP, "sites-2026-12-05.json")))
if site_find.summarise(SF["rows"]) != SF["summary"]:
    die("site_find summary does not match summarise(rows)")
sf, sfm = SF["summary"], SF["meta"]
SC = json.load(open(os.path.join(EXP, "handcheck-2026-12-05-scores.json")))
if sum(1 for r in SC["rows"] if r["pass"]) != SC["passed"] or len(SC["rows"]) != SC["of"]:
    die("hand check score does not match its rows")
if not re.search(r"about 50 found sites", open(os.path.join(EXP, "RULE-3.md")).read()):
    die("called number not found in RULE-3.md")
sc_pass, sc_n = SC["passed"], SC["of"]
sc_why = SC["why_failed"]
wide_phone_or_site = sum(1 for r in WIDE["rows"] if r["website"] or r["phone"])
pct_web = round(100 * leads / firms)
sample = min(30, leads)
outside = sum(1 for r in rows if r["area"] and r["area"] not in {"M", "BL", "OL", "SK", "WN", "WA"})


def bar(label, n, top, cls=""):
    w = 0 if top == 0 else max(0.6, 100 * n / top)
    return (f'<div class="row"><span class="lab">{html.escape(label)}</span>'
            f'<span class="track"><span class="fill {cls}" style="width:{w:.1f}%"></span></span>'
            f'<span class="num">{n}</span></div>')


funnel = [
    ("tagged firms", firms, ""),
    ("with a name", s["with_name"], ""),
    ("with a postcode", s["with_postcode"], ""),
    ("with a website (a lead)", leads, "lead"),
    ("website and phone", both, "lead"),
]
funnel_html = "".join(bar(a, b, firms, c) for a, b, c in funnel)
ch_area_html = "".join(bar(k, v, max(ch_meta["by_area"].values())) for k, v in
                       sorted(ch_meta["by_area"].items(), key=lambda kv: -kv[1]))
ch_vs_html = (bar("Companies House, active", ch_active, ch_active, "lead")
              + bar("OpenStreetMap, all tags", ws["firms"], ch_active)
              + bar("on both, by name", ch_matched, ch_active))
called_html = (bar("firms, my call", call_firms, call_firms, "call") + bar("firms, found", firms, call_firms)
               + bar("leads, my call", call_leads, call_firms, "call") + bar("leads, found", leads, call_firms, "lead"))
craft_html = "".join(bar(k.replace("_", " "), v["firms"], firms) for k, v in s["by_craft"].items())
hc_html = (bar("craft leads, passed", p1, max(n1, n2), "lead") + bar("craft leads, checked", n1, max(n1, n2))
           + bar("merged leads, passed", p2, max(n1, n2), "lead") + bar("merged leads, checked", n2, max(n1, n2)))
sf_funnel_html = (bar("firms sampled", sf["firms"], sf["firms"])
                  + bar("a guessed name resolves", sf["with_dns"], sf["firms"])
                  + bar("found site (name on page)", sf["found"], sf["firms"], "lead")
                  + bar("found, my call", 50, sf["firms"], "call")
                  + bar("with a phone", sf["found_with_phone"], sf["firms"])
                  + bar("confirmed (place and phone)", sf["confirmed"], sf["firms"], "lead"))
sf_check_html = (bar("passed", sc_pass, sc_n, "lead") + bar("my call", SC["called"], sc_n, "call")
                 + bar("pass line", 18, sc_n) + bar("kill line", 11, sc_n)
                 + "".join(bar("failed: " + k, v, sc_n) for k, v in sc_why.items()))
sf_cols_html = (bar("found sites", sf["found"], sf["found"])
                + bar("any schema markup", sf["schema_any"], sf["found"])
                + bar("LocalBusiness family", sf["schema_local"], sf["found"], "lead")
                + bar("the gap: none", sf["schema_gap"], sf["found"])
                + bar("careers or jobs page", sf["careers_page"], sf["found"])
                + bar("sales role on it", sf["sales_signal"], sf["found"], "lead")
                + bar("sales words, home page", sf["sales_terms_home"], sf["found"]))
pc_html = "".join(bar(k if k != "none" else "no postcode", v, firms) for k, v in s["by_postcode_area"].items())

# dot map: equirectangular with cos(lat) correction, inside the pulled box
import math  # noqa: E402
k = math.cos(math.radians((south + north) / 2))
W = 640
H = round(W * (north - south) / ((east - west) * k))
dots = []
for r in rows:
    x = (r["lon"] - west) / (east - west) * W
    y = (north - r["lat"]) / (north - south) * H
    cls = "dot lead" if r["website"] else "dot"
    dots.append(f'<circle class="{cls}" cx="{x:.1f}" cy="{y:.1f}" r="{7 if r["website"] else 5}"/>')
# Manchester city centre for orientation
mx = (-2.2446 - west) / (east - west) * W
my = (north - 53.4794) / (north - south) * H
svg = (f'<svg viewBox="0 0 {W} {H}" role="img" aria-label="{firms} firms as dots, {leads} with a website">'
       f'<rect class="frame" x="0.5" y="0.5" width="{W-1}" height="{H-1}"/>'
       f'<path class="cross" d="M{mx-8:.1f} {my:.1f}h16M{mx:.1f} {my-8:.1f}v16"/>'
       f'<text class="tag" x="{mx+10:.1f}" y="{my-8:.1f}">Manchester centre</text>'
       + "".join(dots) + "</svg>")

page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Three Leads</title>
<meta name="description" content="OpenStreetMap's plumbing and heating firms around Greater Manchester, counted keyless: {firms} firms, {leads} with a website.">
<style>
:root{{--bg:#fbfaf7;--fg:#1d1d1b;--mute:#6b6a65;--line:#dcd9d0;--track:#ecebe5;--fill:#8a8a84;--lead:#c2410c;--call:#2563eb}}
@media (prefers-color-scheme:dark){{:root:not([data-theme="light"]){{--bg:#151514;--fg:#ecebe6;--mute:#a09f98;--line:#3a3935;--track:#262624;--fill:#8d8c86;--lead:#fb923c;--call:#60a5fa}}}}
:root[data-theme="dark"]{{--bg:#151514;--fg:#ecebe6;--mute:#a09f98;--line:#3a3935;--track:#262624;--fill:#8d8c86;--lead:#fb923c;--call:#60a5fa}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--fg);font:16px/1.55 system-ui,-apple-system,Segoe UI,sans-serif}}
main{{max-width:760px;margin:0 auto;padding:32px 16px 64px}}
h1{{font-size:2.2rem;line-height:1.1;margin:.2em 0 .3em}}h2{{font-size:1.15rem;margin:2.2em 0 .6em}}
.kick{{color:var(--mute);font-size:.85rem;text-transform:uppercase;letter-spacing:.06em}}
.lede{{font-size:1.15rem}}.mute{{color:var(--mute)}}a{{color:inherit}}
.big{{display:flex;flex-wrap:wrap;gap:12px;margin:24px 0}}.big div{{flex:1 1 140px;border-top:2px solid var(--line);padding-top:8px}}
.big b{{display:block;font-size:2rem;font-variant-numeric:tabular-nums}}.big .lead b{{color:var(--lead)}}
.row{{display:grid;grid-template-columns:minmax(0,11rem) 1fr 3rem;gap:10px;align-items:center;margin:6px 0;font-size:.95rem}}
.lab{{overflow-wrap:anywhere}}.track{{height:14px;background:var(--track);border-radius:3px;overflow:hidden}}
.fill{{display:block;height:100%;background:var(--fill)}}.fill.lead{{background:var(--lead)}}.fill.call{{background:var(--call)}}
.num{{text-align:right;font-variant-numeric:tabular-nums}}
svg{{width:100%;height:auto;display:block}}.frame{{fill:none;stroke:var(--line)}}.cross{{stroke:var(--mute);stroke-width:1.5}}
.tag{{fill:var(--mute);font-size:13px}}.dot{{fill:var(--fill);fill-opacity:.75}}.dot.lead{{fill:var(--lead);fill-opacity:1}}
code{{font-size:.9em}}pre{{overflow-x:auto;background:var(--track);padding:10px;border-radius:4px;font-size:.85rem}}
@media (max-width:480px){{.row{{grid-template-columns:minmax(0,7.5rem) 1fr 2.5rem}}h1{{font-size:1.8rem}}}}
</style></head><body><main>
<p class="kick">Proteus lab · tool · lead finder step one · {meta['pulled_utc'][:10]}</p>
<h1>Three leads</h1>
<p class="lede">I asked OpenStreetMap for every plumber, heating engineer, gas fitter and HVAC firm in a box
around Greater Manchester. It knows {firms}. {leads} of them have a website, {both} has a website and a phone.
I had called about {call_firms} firms and {call_leads} leads before the pull.</p>
<div class="big"><div><b>{firms}</b>tagged firms</div><div class="lead"><b>{leads}</b>with a website ({pct_web}%)</div>
<div><b>{both}</b>website and phone</div><div><b>{call_leads}</b>leads I called</div></div>

<h2>Called before the pull, then found</h2>
{called_html}
<p class="mute">The call and the pass mark were committed before the first request
(<code>experiments/2026-11-23-lead-finder/RULE.md</code>). I called {call_pct}% with a website; it was {pct_web}%.
The count was the bigger miss: about six times fewer firms than I expected.</p>

<h2>From tag to lead</h2>
{funnel_html}

<h2>Where they are</h2>
{svg}
<p class="mute">Each dot is one tagged firm, orange where it has a website. The box is
{south}°N to {north}°N, {west}° to {east}°E, which is wider than the county: {outside} firm with a postcode outside
Greater Manchester's areas is inside it. So the county's own count is {firms} or fewer.</p>

<h2>By tag</h2>
{craft_html}
<h2>By postcode area</h2>
{pc_html}

<h2>The hand check, 28 Nov</h2>
{hc_html}
<p>A lead passes when its own site works and shows the phone OpenStreetMap holds for it. On the {n1} craft
leads, {p1} passed: one firm had no phone in OSM and one link was a manufacturer's showroom directory, not the
firm's own site. Scored on {n1} rows, not 30, so it is a share and not a verdict.</p>
<p>Then a second source, with its own pass mark committed first (<code>RULE-2.md</code>): the same box with
shop tags (plumbing, bathroom furnishing, boiler, heating) and trade-named offices added. It found {ws['firms']}
firms ({wide_src.get('shop', 0)} shops, {wide_src.get('craft', 0)} craft, {wide_src.get('office', 0)} offices)
but only {ws['leads']} with a website and {wide_phone_or_site} with a site or phone, short of the 50 the rule
asked for. On all {n2} leads, {p2} passed ({round(100 * p2 / n2)}%, the needs-work band if it held at 30). {p_show} of
those passes are among the {n_show} bathroom showrooms, which sell bathrooms and are not the installers Triton wants.
I called 13 of 30, about 43%.</p>

<h2>What it means</h2>
<p>OpenStreetMap is not a lead source for trades in Greater Manchester, with or without the shop tags. Where it
does hold a site and a phone, they are usually right; it just holds very few. Step two has to find firms another
way (the free Companies House register as a firm list, the firms' own sites, public job ads), and OSM becomes
one column, not the spine.</p>
<p class="mute">The county lookup: Greater Manchester is admin level 5 in OSM (the combined authority), not 6,
which is why the level-6 lookup found nothing. At level 5 it holds 19 craft firms, one fewer than the box, and
the tool now defaults to 5. No firm was contacted. Names, sites and phones are not on this page.</p>

<h2>The register, 2 Dec</h2>
<p>The third source RULE-2.md named: Companies House's free monthly bulk file ({ch_meta['scanned']:,} companies,
{len(ch_meta['parts'])} parts, read in {ch_meta['seconds']} seconds, keyless). Plumbing and heating installation
(SIC 43220) and electrical installation (43210) firms whose registered postcode is in M, BL, OL, SK, WN or WA:
{ch_all:,}, of which {ch_active:,} are Active. I had called about 3,000.</p>
{ch_vs_html}
<p>So OpenStreetMap sees about one firm in {round(ch_active / ws['firms'])}. Only {ch_matched} of its {ws['firms']} rows
match a registered name ({ch_matched_lead} of them a lead); I had called about a quarter. Bathroom showrooms and
sole traders are mostly not in these SIC codes, and many firms trade under a name that is not their company's.
The register carries no website or phone, so RULE-2.md cannot be scored on it: it is the list step two works
from, not leads. SK and WA reach into Cheshire and Derbyshire, so the county's own count is lower.</p>
{ch_area_html}

<h2>Step two, 5 Dec: from the register to a site</h2>
<p>The pass mark and my call went in first (<code>RULE-3.md</code>). <a href="site_find.py">site_find.py</a>
takes {sfm['sampled']} of the register's {sfm['active_43220']:,} Active plumbing and heating firms (SIC 43220,
seeded), turns each registered name into up to six web addresses, and keeps a guess when it answers, is not
parked and carries the firm's name words. {sfm['seconds']} seconds, GET requests only.</p>
{sf_funnel_html}
<p>{sf['found']} found, against my call of about 50. Then I read 30 of them, drawn by seed, against the rule:
is this the registered firm's own site, and does it show a phone?</p>
{sf_check_html}
<p><b>{sc_pass} of {sc_n}: needs work, at the bottom edge.</b> One pass is borderline, and without it the line
is kill. I had called {SC['called']}. A name is not an address: twelve of the thirty were somebody else, among
them a town in Montana, a plumber in California and a jewellery repair chain. Five more were the right trade with
no place on the page, which the rule fails.</p>
<p class="mute">Read after the score, so not scored: 13 of the 30 carried the company number, the registered
postcode or a North West place name, and 12 of those 13 passed; none of the other 17 did. The tool now marks a
found site confirmed only with that evidence and a phone: {sf['confirmed']} of the {sf['found']}, about
{round(100 * sf['confirmed'] / sf['firms'])} in every 100 registered firms. That filter needs its own fresh sample
before anyone leans on it.</p>

<h2>The two columns</h2>
{sf_cols_html}
<p><b>Schema gap.</b> {sf['schema_local']} of {sf['found']} found sites declare themselves a LocalBusiness (or
Plumber, HVACBusiness and the like) in their own HTML; I called about 20%. Among the {sf['confirmed']} confirmed,
{sf['confirmed_schema_local']} do, so {sf['confirmed'] - sf['confirmed_schema_local']} local trade sites tell
search engines nothing about being a local business. The column is read straight from the page, and on the 30
rows I read it agreed with the saved markup every time.</p>
<p><b>Sales team.</b> Empty, as called. {sf['careers_page']} found sites have a careers or jobs page and
{sf['sales_signal']} names a sales, telesales or business development role; {sf['sales_terms_home']} mention one
on the home page. Firms this size do not advertise sales jobs on their own sites. The other source I had named,
DWP Find a Job, answered "This site is now closed" on 5 Dec, so there is no keyless job-ad source in this tool
and the sales-team question is still open.</p>

<h2>Run it</h2>
<pre>python3 trade_finder.py --area "{meta['area']}" --level bbox --out run.json
python3 trade_finder.py --from run.json --out run.json
python3 ch_pull.py ch.json   # experiments/2026-11-23-lead-finder/, about 470 MB streamed, one part at a time
python3 trade_finder.py --from run.json --ch ch.json --out run-ch.json
python3 site_find.py ch.json sites.json --n 400 --seed 20261205   # step two: sites, schema, sales, phones</pre>
<p><a href="trade_finder.py">trade_finder.py</a> · <a href="site_find.py">site_find.py</a> · stdlib only, keyless, public Overpass API ·
<a href="README.md">README</a> · OSM data as of {meta['osm_timestamp']}, © OpenStreetMap contributors, ODbL ·
<a href="../../">Proteus lab</a></p>
</main></body></html>
"""
open(os.path.join(HERE, "index.html"), "w").write(page)
print(f"built index.html: {firms} firms, {leads} leads, {both} both, {len(page)} bytes")
