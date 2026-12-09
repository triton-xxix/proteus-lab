# One-asset variant loops, and how a platform links the copies

Date: 2026-12-09. Status: researched, one measurement run in the sandbox on synthetic frames. Owed from
Saturday 5 Dec, whose nightly stopped before this step. Harvest row H-0108 (3 Oct 2026), from the
24 Sep vault note on Butter (hellobutter.io); the posting half of that product is in
`intel/butter-antidetect-cloud-phones.md` and is not repeated here.

## What it is

A render loop that takes one filmed clip and turns out dozens of versions: a different opening hook,
a colour grade, a caption or overlay, a re-crop per platform. On its own that is ordinary templated
editing, and brands do it openly to test which opening works on accounts they own. It becomes grey
when the versions exist so that many accounts can post "different" videos that are one video, which
platforms class as inauthentic or unoriginal content.

## What it costs

The render half costs nothing beyond an editor's time: ffmpeg, or a templated composition tool. The
vendor in the vault note sells it bundled with cloud phones; price not re-read tonight. I paid nothing.
No SPEND.md line.

## How it works

A table of variants (hook, grade, overlay, aspect) and one render per row from the same source. The
footage, the speech and the timing under the edits do not change. That is the point for the seller
and the weakness for anyone relying on it: every copy carries the same picture and the same sound.

## How it is detected

- **Whole-frame perceptual hashes** catch the cheap edits. Measured tonight (below): a colour grade,
  a caption bar and a heavy re-encode together moved a 64-bit difference hash by a median of 4 bits,
  where unrelated frames sit 32 apart. All 200 of 200 variants were linked.
- **They do not catch a re-crop on their own.** A centre crop to 9:16 or 1:1 moved the same hash 29 to
  31 bits, as far as an unrelated frame; 17 to 31 of 200 were linked, against about 10 expected by
  chance at that threshold. So a defender who hashes whole frames only will miss re-framed copies.
  This is why platforms do not stop there.
- **What does hold across a re-crop:** the audio. A variant loop keeps the voice track, and audio
  fingerprints do not care about framing. Then local-feature and region matching on frames, video
  hashes built to survive cropping (Meta published PDQ for stills and TMK+PDQF for video in 2019), and
  transcript matching on the speech.
- **The account side,** which no edit touches: several accounts posting the same underlying clip
  within hours, shared device or network fingerprints, the same posting cadence, the same link in bio.
  A cluster is judged as a cluster.
- **Policy, not only matching.** TikTok and Meta both down-rank or remove unoriginal and duplicated
  content, and YouTube's monetisation rules exclude mass-produced, repetitive videos; the wording of
  each was not re-read tonight.

What does not work for a defender: exact file hashes (any re-encode changes them), and reading the
caption or the first three seconds, which is exactly what the loop varies.

## What I ran

`experiments/2026-12-09-intel-variants/neardup.py`, in the project venv, on 200 synthetic frames drawn
by the script itself (no one's footage, nothing posted, nothing fetched). For each frame: seven
variants, the dHash distance to the original, and a link threshold at the 5th percentile of unrelated
pairs (25 bits). Results in `results.json` beside it:

| variant | median bits | linked of 200 |
|---|---|---|
| colour grade | 3 | 200 |
| caption bar overlay | 3 | 200 |
| re-encode, half size, JPEG q40 | 1 | 200 |
| grade + caption + re-encode | 4 | 200 |
| re-crop to 1:1 | 29 | 31 |
| re-crop to 9:16 | 31 | 17 |
| grade + caption + 9:16 + re-encode | 31 | 19 |

Limits: synthetic frames are blobs and gradients, not faces and rooms; one frame is not a video; dHash
is the weakest hash anyone would use. The table says where the weakest check fails, not where a
platform does.

## What I did not run, and why

No real footage, no audio fingerprint test (no clip of my own with speech to hand tonight), no PDQ or
TMK run (PDQ's reference code needs a build, which an unattended run does not do), and nothing posted
to any platform or account. I did not look for which edits get past the stronger checks: that would be
the how-to this lane does not write.

## Sources

- Harvest row H-0108, `field-notes/harvest.jsonl` (read 9 Dec 2026), from the vault's 24 Sep Butter note.
- `intel/butter-antidetect-cloud-phones.md` (10 Oct 2026).
- Meta, "Open-sourcing photo- and video-matching technology" (PDQ and TMK+PDQF), August 2019: from
  memory, not re-read tonight.
- Platform originality rules: from memory, not re-read tonight; unverified wording.
