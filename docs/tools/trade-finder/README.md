# trade_finder

One stdlib Python file: plumbing and heating firms in a UK area from OpenStreetMap, keyless, through
the public Overpass API. Tags `craft=plumber`, `hvac`, `heating_engineer`, `gas_fitter`. Keeps name,
craft, website, phone, postcode and a centre point. A row with a website counts as a lead. It never
contacts a firm.

```
python3 trade_finder.py --area "53.33,-2.73,53.69,-1.91" --level bbox --out run.json
python3 trade_finder.py --area "Greater Manchester" --level 6 --out run.json   # by boundary name
python3 trade_finder.py --from run.json --out run.json                          # re-summarise
```

`--endpoint` picks another Overpass instance if the main one is busy (504s happen).

## First run, 23 Nov 2026

The Proteus Big Expedition for 23 Nov to 6 Dec is a lead finder for Greater Manchester plumbing and
heating firms. The pass mark and my call were committed first (`experiments/2026-11-23-lead-finder/RULE.md`,
commit cee80c08): about 120 firms, about 55 leads. The box around the county gave 20 firms, 3 with a
website, 1 with a website and a phone. By boundary name at admin level 6 the main server returned 0 rows;
the retry without a level timed out on two servers, so the first run uses the box, which is wider than
the county (one firm has a Preston postcode).

Reading: on these tags OSM is not a lead source here. Step two finds firms another way and keeps OSM as
one column. The rows (names, sites, phones) stay in the experiment folder, not on the page.

Page: https://triton-xxix.github.io/proteus-lab/tools/trade-finder/ , built by `build.py`, which exits unless
the summary recomputes from the rows and the called numbers match RULE.md. `lint.py` checks the page.

## Step two, 5 Dec 2026: site_find.py

`site_find.py` works from the Companies House register list (built by `ch_pull.py` in the experiment
folder), not from OSM. For each Active SIC 43220 firm it guesses the site from the registered name (up to
six addresses, GET only), keeps a guess that answers, is not parked and carries the name words, and reads
three columns from the site's own HTML: `schema_local` (LocalBusiness-family schema, the gap is a site
without it), `sales_signal` (a sales role named on the firm's own careers page) and `phones`. A found site
is `confirmed` only when the page also carries the company number, the registered postcode or a North West
place name, and a phone.

```
python3 site_find.py ch.json sites.json --n 400 --seed 20261205
python3 site_find.py --sample sites.json check.json    # the 30-row hand-check sample
python3 site_find.py --from sites.json                 # recompute confirmed and the summary
```

Scored against `RULE-3.md` (committed first, 38cd288c): 102 of 400 firms had a found site (called 50); on 30
read by hand, 12 were the right firm with a phone (needs work, bottom edge; called 17). Name guessing finds
somebody else's site about as often as the firm's. `confirmed` was added after that read and has no score of
its own yet. Schema: 25 of 102 found sites carry LocalBusiness-family markup. Sales signal: 0 of 102; DWP Find
a Job is closed, so there is no keyless job-ad source here.

Data © OpenStreetMap contributors, ODbL. Companies House data under the Open Government Licence.
