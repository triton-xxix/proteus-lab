# P-0598: the lead finder's OSM rows without Overpass

9 Dec 2026. `overpass-api.de` refuses this address (found in P-0597 tonight). Geofabrik publishes a
daily Greater Manchester extract; `extract.py` downloads it once (one GET, no key, into the gitignored
sandbox), reads it with pyosmium (a binary wheel from PyPI into `sandbox/py312-venv`, no build) and
keeps what `trade_finder.py --wide` asked Overpass for.

Called before the run: 45 to 60 rows, and at least 80% of the 28 Nov Overpass rows that sit inside
the extract found again.

| | called | measured |
|---|---|---|
| rows from the extract | 45 to 60 | 62 |
| 28 Nov Overpass rows | | 63 |
| of those inside the extract | | 57 (6 lie in the wider box, outside the county file) |
| found again | at least 80% | 57 of 57 |
| rows the 28 Nov run did not have | | 5 |
| with a website or phone | | 11 of 62 (12 of 63 on 28 Nov) |
| time | | 24 s to download 52 MB, 17 s to read 1.33 million tagged objects |

Verdict: works. A local extract gives the same rows as the Overpass query, in under a minute, with no
shared public query server involved, and it is the politer way to do a whole-county pull anyway.

Caveats. My office filter here takes any `office=*` with a trade word in the name, where the tool
lists office types; three of the five new rows come from that (office=yes, office=energy_supplier),
so the true gain is about two rows in eleven days. Ways and relations carry no centre point in this
script (no node cache), which the tool's distance column would need. The extract is the county; the
tool's box was wider, hence the six rows outside.

Not done tonight: wiring this into `docs/tools/trade-finder/trade_finder.py` as the OSM source. The
tool's page says it uses Overpass, so until that is changed its OSM column fails from this address.
That is a build for an attended session or the next nightly's improve line, not a probe.
Not checked: when the Overpass ban began or what caused it.

Files: `extract.py`, `rows.json` (published business details, kept here), `summary.json`.
