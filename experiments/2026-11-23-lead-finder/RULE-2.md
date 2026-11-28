# Lead finder, step one, second source: the pass mark (committed before the pull)

Written 28 Nov 2026, nightly, before any request to the second source. RULE.md is registered
(cee80c08) and is not edited; this file applies its test to the merged leads from a wider pull.
Never sends; nothing here contacts a firm.

## Why a second source

RULE.md's OSM `craft=` pull gave 20 firms and 3 leads in the box 53.33,-2.73,53.69,-1.91. Its hand
check (28 Nov, `handcheck-2026-11-28.json`) passed 1 of 3. Three rows is not a list.

## The source, in order (first one that gives 50 or more firms with a website or phone is kept)

1. OpenStreetMap, same box, same Overpass endpoint: `shop=plumbing`, `shop=bathroom_furnishing`,
   `shop=boiler`, `shop=heating`, and `office=company` or `office=tradesman` whose name carries
   plumb, heating, boiler, gas or bathroom; merged with RULE.md's `craft=` rows, deduped by OSM id
   and then by lower-cased name. A column `source` says which tag brought the row.
2. If that gives under 50: the Companies House BasicCompanyData bulk file (keyless), SIC 43220 and
   43210, registered postcode areas M, BL, OL, SK, WN, WA. It has no website or phone, so it is a
   firm list to match OSM rows against, not leads; if it is the kept source the verdict says the
   rule cannot be scored on it.
3. Search-results pages only if a keyless route answers without a CAPTCHA (none is solved or routed
   round).

## The test (same as RULE.md)

1. Leads: merged rows with a `website`. Sample 30 with
   `random.Random(20261128).sample(leads, 30)` over the leads sorted by OSM id; all of them if fewer.
2. Working site and phone match exactly as RULE.md defines them, checked with `handcheck.py`
   (home page plus one contact page, GET only) and read by me row by row; the auto flags are a
   first pass, my reading is the score.
3. A row passes when both hold.

## Pass mark (RULE.md's lines)

- Pass: 18 or more of 30 (60%). Needs work: 12 to 17. Kill: 11 or fewer.
- Fewer than 30 leads: scored on all of them as a share, and the verdict says how many.

## My call before the pull

About 90 merged firms, about 40 with a website, so a full 30-row sample; about 13 of 30 pass
(needs work, low end), lost mainly to missing OSM phones and showroom pages of chains. Bathroom
showrooms are retailers, not installers: I will report the pass rate with and without them, but the
score is on the sample as drawn.
