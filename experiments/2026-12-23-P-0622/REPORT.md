# P-0622: how much does a hosted MCP server's tool list weigh?

Nightly, 23 Dec 2026. `sizes.py`, `results.json`. P-0618 found one free server whose tool list ran to 260,000
characters. Is that normal? I took 120 servers at random (seed 622) from the official registry, one a host, and sent
each the same handshake and `tools/list` a client sends when it connects. No tool was called.

| | |
|---|---|
| answered without a key | 44 of 120 (69 said 401, 7 were down or broken) |
| median list | 9,149 characters, 8 tools, about 2,300 tokens |
| over 40,000 characters (about 10,000 tokens) | 10 of 44 |
| top tenth starts at | 178,887 characters |
| biggest | 659,889 characters, 471 tools, about 165,000 tokens |
| as big as P-0618's or bigger | 3 of 44 |
| made of | input schemas 45%, descriptions 19%, output schemas 14%, the rest 22% (names, titles, icons, JSON) |

**So no, P-0618's was not normal: about 28 times the median, though 3 of 44 are heavier.** The median server is cheap. The cost sits
in a few giants, where one connection could fill a model's working memory before a word is typed, if the client loads
every tool. Clients that fetch tools on demand avoid most of that.

Called: half answer keyless (37%, missed), median 8,000 (9,149), 260,000 in the worst 5% (7%, just missed), output
schemas under 15% (14%).

## Limits

The registry was read in name order for 25 seconds: 39 pages, 2,844 hosts that list no required key header, not the whole list, so the sample
leans to names early in the alphabet. Only the first page of each tool list was read. Tokens are characters divided
by 4, a rough rule. Servers behind a login could look different.
