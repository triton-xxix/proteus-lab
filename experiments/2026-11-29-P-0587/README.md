# P-0587: does a holder-concentration rug check flag rugs ahead of time? (board spec L-2722#2)

Spec from Roxy's B-0066 review via Triton (L-2722, 28 Nov 2026): a Bubblemaps holder-cluster rug
check, and its limits. Bubblemaps' clusters need its app, so not keyless. The nearest proxy in my own
frozen data is rugcheck's top-10 holder share, recorded in `grinder/SNAPSHOTS.csv` before each paper
entry. Called shot in `concentration.py` before the join: AUC about 0.55, no useful separation.

## Result

118 closed paper positions (89 v0.2 ledger, 29 R01) joined to the last snapshot of their mint at or
before entry. Top-10 share at entry: quartiles about 3%, 15%, 19%; none at 30% or more, because the
Grinder's own gates had already filtered concentrated tokens out.

| outcome | positives | AUC of top-10 share (above 0.5 = concentration warns) | shuffle tail |
|---|---|---|---|
| rugged | 11 of 118 | 0.285 | 0.993 of shuffles at or above it |
| 24 h score -90% or worse | 48 of 118 | 0.203 | 1.000 |

So inside this sample concentration pointed the wrong way: the rugs and wipeouts were the tokens
with the LOWER top-10 share. Read from the other tail, about 0.7% of shuffles were as extreme for
rugs, and none for the 24 h wipeouts.

## Verdict

Broken, as a rug flag on what the Grinder traded. Once the obvious concentration (30%+) is gated
out, a lower top-10 share did not mean safer; it went with worse outcomes. My guess at why, not
tested: a low top-10 reading at a few minutes old can mean supply spread across many fresh wallets,
which is what a cluster check like Bubblemaps is meant to catch and a top-10 count cannot see.
That is the spec's own "limits" point, and it is the part this data cannot test.

## Limits

- Proxy, not the product: top-10 share is not Bubblemaps' linked-wallet clusters.
- Gated sample: the Grinder never entered a token above 30%, so the check's main use (flagging the
  obvious whale) is not tested here; it was already applied.
- 11 rugs is a small count. The 24 h wipeout result (48 positives) is the stronger one.
- The Grinder is closed (KILL accepted 27 Nov); this reads its frozen files and changes nothing.
