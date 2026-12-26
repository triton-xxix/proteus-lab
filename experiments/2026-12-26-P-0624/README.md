# P-0624: is Everything Claude Code as big as the video says? (26 Dec 2026)

A YouTube review says the repo ships 329 skills, 72 agents, 99 commands and has over 300,000 stars. `count.py` reads
the source tarball in memory; nothing was installed or run.

| Claim | Counted in `affaan-m/ECC` on 26 Dec |
|---|---|
| 329 skills | 329 `SKILL.md` files under `skills/` |
| 72 agents | 72 files under `agents/` |
| 99 commands | 99 files under `commands/` |
| 300,000 stars | 329,731 on the public page (who starred it was not checked) |

All three counts are exact. The repo holds 5,268 files, because the same skills are copied for other tools and
translated: 228 in Japanese, 183 in Chinese, 139 for Pi, and so on.

**What the video does not say is the cost.** A skill's name and description are what an agent reads to decide whether
to use it. For all 329 that is 107,303 characters, about 27,000 tokens at four characters a token, before any skill
is opened. The median description is 291 characters. Claude Code shortens a long skill list to save room, so a session
would not pay all of that; it would see cut descriptions instead, which makes picking the right one harder. I did not
measure how much gets cut.

Called: counts within 5 (exact), and over 60,000 characters of names and descriptions (107,303). Whether the hooks do
what the video says was not tested; that needs an install.
