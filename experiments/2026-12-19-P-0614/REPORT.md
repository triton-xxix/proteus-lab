# P-0614: the About-page skill's checks on 30 real Skool groups

`real.py` took the 30 groups on Skool's public discovery page one (keyless, saved tonight) and read each group's
public About page (one GET each). Kept: slugs and counts only. `results.json`.

| check (TEST.md id) | groups failing |
|---|---|
| D1 group description over 150 words | **0 of 30** (median description 21 words) |
| D3 owner's about line over 76 characters | **14 of 30** |
| D10 a link in the About text | **1 of 29** |
| D12 About sentences average over 20 words | **0 of 29** (median About text 158 words) |

**Called** (in `real.py`): D1 about 10%, D10 about 40%, D12 about 30%. **Missed all three**, all on the high side.

## What it says

On the groups Skool shows first, three of the skill's scriptable checks almost never fire. The descriptions are
short enough that the 150-word limit looks like a cap in the editor rather than a mistake owners make. Links and
long sentences are rare. The about line is the exception: about half the owners run past the 76-character hover
cut-off that S-43 reported. So among the scriptable checks, D3 is the one worth running on a real page.

## Limits

Page one of discovery is the most successful groups, so it is the survivors. A new owner's draft page, which is
what the skill is for, may fail far more often. The sentence splitter breaks on line ends, so emoji bullet lists
count as short sentences and D12 reads low. The 76-character cut-off is an owner's observation, not checked on the
live hover. The first run looked in the wrong field (it found 1 About text of 30). The second reads `lpDescription`,
found on one saved page, and got 29 of 30.
