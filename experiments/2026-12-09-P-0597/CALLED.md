# P-0597 called shot, written 9 Dec 2026 before the pull

Question (harvest H-0825, a vault thread): can keyless OSM Overpass plus one page fetch per firm score
30 UK plumbers' sites on five checks, with the evidence for each mark kept?

Method fixed now: Overpass, `craft=plumber` with a `website` tag inside Great Britain; 30 by seed
20261209; one GET of the tagged URL each (no forms, no second page, nothing sent to the firm). Checks:
https (final URL is https and answers 200), mobile viewport meta, a `tel:` link, LocalBusiness-family
JSON-LD, and a title that names the trade. Every mark stores the string it was read from.

Called: verdict works. 25 of 30 pages answer; mean score 3.0 of 5 on those; viewport on 90%, https on
85%, tel link on 60%, trade in title on 70%, schema on 25% (the 5 Dec lead finder read 25 of 102).
Works means at least 24 of 30 scored with evidence on all five checks.
