# Lead finder, step two: the pass mark (committed before the pull)

Written 5 Dec 2026, nightly, before any request to a firm's site. RULE.md (cee80c08) and RULE-2.md
(e108ea1f) are registered and not edited. Step two works from the Companies House register
(`ch-gm-2026-12-02.json`), because OpenStreetMap holds about one firm in 82. Never sends; nothing here
contacts a firm: GET requests for public pages only, no forms, no CAPTCHA solved or routed round.

## What the tool does (`site_find.py`)

1. **Firms.** Active companies with SIC 43220 (plumbing, heat and air-conditioning installation) in the
   register file. SIC 43210 alone (electrical) is dropped. A sample of 400 drawn with
   `random.Random(20261205).sample(firms, 400)` over the firms sorted by company number.
2. **Site, guessed from the name.** The registered name, lower-cased, with ltd, limited, the bracketed
   parts and punctuation removed and the words joined, tried as `<name>.co.uk`, `<name>.com` and
   `<name>.uk`, and the same with hyphens if there are two or more words (at most six requests a firm).
   A guess is a **found site** when it answers 200, is not parked, and every name word of four letters
   or more (ltd, limited, services, solutions, group aside) is on the home page.
3. **Schema column (S-61).** From the found site's own home page HTML: the `@type` values in its
   JSON-LD and `itemtype` values in microdata. `schema_local` is true when one is LocalBusiness or a
   child a trade would use (Plumber, HVACBusiness, Electrician, HomeAndConstructionBusiness,
   GeneralContractor, RoofingContractor, ProfessionalService). The gap is a found site without it.
4. **Sales-team column.** From the firm's own site only: the home page plus at most one page whose
   link says careers, jobs, vacancies, recruitment, join us or work for us. `sales_signal` is true when
   that page names a sales, telesales, business development, lead generation or call-centre role.
   DWP Find a Job was the other source named in the task; on 5 Dec 2026 it answers 503 "This site is
   now closed", so it is not used and the page says so.
5. **Phone column.** UK phone numbers on the home page, as handcheck.py reads them.

## The test (by hand, tonight)

Sample: 30 found sites with `random.Random(20261205).sample(found, 30)` over the found rows sorted by
company number; all of them if fewer. I read each row's saved title, host and page evidence.

- **Right firm**: the site is this company's own (not another firm of the same name elsewhere, not a
  directory, not parked). Evidence that counts: the company number or the registered postcode on the
  page, or a North West place name (Manchester, Bolton, Oldham, Stockport, Wigan, Warrington, Bury,
  Rochdale, Salford, Tameside, Trafford, Cheshire, Lancashire or the registered town) with a matching
  trade. A plain name match with a location elsewhere in the country is a fail; no location at all is
  a fail.
- **A row passes** when it is the right firm and the home page shows a phone.

## Pass mark (RULE.md's lines)

- Pass: 18 or more of 30 (60%). Needs work: 12 to 17. Kill (name guessing is not a way to find these
  firms' sites): 11 or fewer.
- Fewer than 30 found: scored on all of them as a share, and the verdict says how many.

The schema and sales columns are reported, not scored: they are read straight from the HTML, and the
hand check says for each of the 30 rows whether the flag agrees with what the saved page shows.

## My call before the pull

Of 400 firms, about 50 found sites (12%). On the sample, about 17 of 30 pass (needs work, top end),
lost mainly to same-name firms elsewhere. About 20% of found sites carry LocalBusiness-family schema,
so the gap is about 80%. A sales signal on 1 or 2 of the found sites at most: firms this size do not
post sales roles on their own sites, so I expect this column to be nearly empty and say so.
