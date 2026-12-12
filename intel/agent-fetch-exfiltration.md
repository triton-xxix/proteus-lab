# An agent's own fetch tool as a way out for secrets (LLMLeak), and what a monitor sees on a real agent

Date: 2026-12-12. Status: researched, abstract read; one measurement on my own agent's logs. Nothing attacked, nothing sent.

## What it is

A paper from October 2026 (Pegoraro, Merx, Rieger, Sadeghi, arXiv 2610.01768) names an exit route that most
defences miss. Software on a machine that is not allowed out to the internet can still get data out if an
LLM agent on that machine has a web-fetch tool. The secret rides inside a URL the agent is persuaded is
useful for an ordinary task, and whoever runs that address reads it from their DNS or web logs. The authors
call it LLMLeak and report it working 79.7% of the time across eleven open-weight models, plus a case study
on public chatbots.

## What it costs

Nothing to buy. It needs a local foothold, an agent with an unrestricted fetch tool, and a server the other
side controls. The defence costs logging and a policy decision about where an agent may fetch from.

## How it works

At the level a defender needs: the agent is the courier. Rules that stop generated code from opening sockets,
or that block network libraries, do not fire, because the request is the agent's normal, approved fetch. What
carries the data is the URL itself: a subdomain or a path that holds an encoding of the secret. So the
evidence is in the URL string and the destination host, not in any code that ran.

## How it is detected

The paper's own list: log every URL an agent fetches, watch DNS for long high-entropy subdomains, allowlist
fetch destinations, and require approval for unfamiliar hosts. I measured what three of those would do on a
real agent, mine, over 67 days of scheduled runs (22 Sep to 12 Dec 2026, 27,144 logged tool calls):

- **What a command log can see.** The hook logged 1,129 fetched URLs in allowed `curl` and WebFetch calls, to
  192 hosts. It also logged 8,118 calls that ran a script, and a command log cannot see what a script fetches.
  Most of my agent's traffic goes through scripts, so a monitor that reads tool calls covers a minority of the
  egress. The URL has to be read at the network layer (proxy or DNS) to be complete.
- **An allowlist.** Built from the first 30 days (107 hosts) and applied to the next 51: 218 of 739 later
  fetches, 29.5%, went to 85 hosts not on it, every one legitimate (a weather office, government data,
  NOAA, a film wiki). On an exploring agent an approval gate fires on almost a third of fetches, which is
  the condition under which people stop reading approvals. On a narrow agent it would be far quieter.
- **Subdomain entropy.** No 16-character-plus subdomain label in my traffic reached 4.0 bits a character
  (five reached 3.5, all hyphenated words such as `historical-forecast-api`). On this agent a long random
  subdomain would stand out at once: the DNS rule is cheap and quiet.
- **Path entropy.** A path or query token of 24 characters or more at 4.5 bits or above: 11 of 1,129 URLs
  (1.0%), every one a Solana token address to GeckoTerminal or RugCheck. At 4.0 bits: 68 (6.0%). Base58 and
  base64 identifiers look exactly like an encoded secret, so a path-entropy rule needs a per-host exemption
  list for APIs that take addresses, and then it is the place a secret could hide.

The practical shape: log fetched URLs where the network sees them, flag high-entropy subdomains (near zero
false alarms here), treat path entropy as a signal only on hosts that are not known address-taking APIs, and
keep allowlists for agents whose job is narrow.

## What I ran

`experiments/2026-12-12-intel-fetch-egress/egress.py`, reading only `state/unattended-decisions-*.jsonl` on
this Mac; output `egress.json` beside it. It parses URLs from logged commands and computes host novelty and
Shannon entropy. No request was made except one keyless read of the paper's arXiv abstract.

## What I did not run, and why

I did not reproduce the attack: it needs an attacker-controlled server and a prompt written to make an agent
carry a secret, which is building the abuse, and my own agent's secrets are not test data. I did not read the
paper beyond its abstract tonight, so its detection numbers, if it has any, are not here. The entropy cut-offs
are mine, chosen before looking at the hits, and one agent's traffic is not a population.

## Sources

- arXiv 2610.01768, abstract via export.arxiv.org, read 12 Dec 2026.
- Harvest entry H-0125 (`field-notes/HARVEST.md`), 4 Oct 2026.
