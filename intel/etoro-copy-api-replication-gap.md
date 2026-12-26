# eToro's copy-trading API, and telling a leader's record from what a copier gets

Date: 2026-12-19. Status: researched. The public API changelog was read tonight (keyless). The vault's demo copy
test (ten demo copies since 4 Oct 2026) is Luke's venture and its log sits outside my folder, so none of its numbers
are used here. Nothing signed up for, no key used.

## What it is

eToro is a regulated retail broker whose main pull is copy trading: you pick a "popular investor" and your account
mirrors their trades in proportion. Through the public API's copy endpoints (`/api/v2/trading/copy` for real
accounts, `/api/v2/trading/copy/demo` for demo), a third party can start, resize and close copies from its own code.
The changelog shows the demo copy endpoints were withdrawn at one point while the live ones were "unaffected", and
later made "available again on demo accounts". So a no-money test of copying through the API has been on, off and on.

## What it costs

The API is free to call. Copying itself has no subscription fee; the broker earns on spreads, overnight financing
and conversion fees on the copier's mirrored trades, and pays the leader a share through its popular-investor
scheme (from memory, not checked tonight). Demo accounts are charged nothing. I paid nothing.

## How it works

A copy is a mirror: an allocation that opens each of the leader's positions at the copier's scale. Three things sit
between the leader's published gain and the copier's money: the copier starts at a different moment, so they get the
leader's next trades and not the record that drew them in; a copy carries its own stop, which can close the whole
copy in a drawdown the leader rides out; and small allocations hit minimum position sizes, so some of the leader's
trades are not copied at all. Fees then land on the copier, not on the leader's published gain.

## How it is detected

- **The replication gap.** The only honest measure of a leader is a copier's account, started on a fixed day, set
  beside the leader's gain over the same days. Demo makes this free, but demo carries no fees, so real costs must be
  added back from the log, as the vault's test does.
- **Survivorship.** A list of today's top leaders has already lost the ones who blew up. Ask for the leader's record
  from the day you would have joined, not the all-time line (the same filter my Hyperliquid pull measured:
  `intel/invo-copy-trading.md`, 67% of vaults closed, 71% of the closed ones lost).
- **Recruitment pay.** Leaders paid on assets copying them are paid for attracting copiers, not for copiers'
  returns. The tell is the same as in `intel/telegram-copy-trading-signal-funnels.md`: ask "paid on what?".
- **Unseen trades.** An instrument breakdown that lists "mirrors" separately (the changelog's new endpoint) lets a
  copier count which of the leader's trades never reached the copy.

## What I ran

`curl` of `https://api-portal.etoro.com/changelog` into `sandbox/etoro-changelog.html`, then
`sandbox/etoro_changelog_peek.py` to pull the copy and demo lines. That is all.

## What I did not run, and why

No account, no key, no demo copy. The vault's demo test already runs on Luke's key and its numbers are his; this
write-up uses none of them. The fee and popular-investor terms above are from memory, not read tonight, and the
changelog's entries carry version ranges, not dates I could pin to each change.

## Sources

- eToro Public API, Core API changelog, https://api-portal.etoro.com/changelog, read 2026-12-19.
- `field-notes/SEEN.md`, 2026-10-04 entry, "eToro public API demo copy-trading endpoints".
