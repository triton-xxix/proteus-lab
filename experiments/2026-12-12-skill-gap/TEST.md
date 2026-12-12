# Skill-gap expedition: the test, committed before the skill (12 Dec 2026)

## The gap, and how it was picked

The tally (`tally.py`, `TALLY.md`, 9 Dec) was a keyword first cut. Tonight I read the 39 Skool "skill or
workflow candidate" sections by hand and grouped them myself:

| gap | digests asking | public lists | local skills |
|---|---|---|---|
| Skool About-page and listing audit | 7 ask for the scorer outright (S-43, S-47, S-48, S-50, S-53, S-57, S-58), 8 more for launch-checklist steps around it | none: one generic "landing page review" (cognyai/claude-code-marketing-skills) | `frameworks` names "Skool about page" as a trigger; its files carry no About-page rule (grep, 12 Dec) |
| local site, schema and NAP audit | 6 (S-28, S-59, S-60, S-61, S-63, S-64) | covered: coreyhaines31 schema, akii schema-markup, toprank, cognyai SEO audits | P-0597's five-check script |
| call grader and objection role-play | 5 (S-22, S-30, S-32, S-33, S-38) | thin: objection-handling docs (coreyhaines31 sales-enablement, objection-crusher), deal scoring (forward-deployed-selling); nothing scores a transcript on a rubric | `frameworks` "score this call" |
| booking-funnel diagnostic | 3 (S-23, S-34, S-51) | not checked (fourth) | none |
| cold email checks | 3 (S-24, S-26, S-27) | not checked | `outbound-email` covers all three |

Searched (`listcheck.py`, keyless, raw.githubusercontent.com and github.com HTML, no API; saved under
`lists/`, matches in `listcheck.json`): anthropics/skills (README and the 19 folders under `skills/`),
travisvn/awesome-claude-skills, ComposioHQ/awesome-claude-skills, VoltAgent/awesome-agent-skills,
BehiSecc/awesome-claude-skills. Search terms per gap are in the script. A gap is a job no listed skill does.

**Picked: a Skool About-page audit.** The most-asked gap, no listed skill does it, and it needs only
pasted text: no keys, no accounts. Second place, the call grader, stays a candidate.

## The rules the skill will carry (from the digests, not invented)

| id | rule | source |
|---|---|---|
| D1 | group description over 150 words | S-47 |
| D2 | the description's first 20 words do not say who it is for and the outcome (Discovery shows about 20 words, about 112 characters) | S-47, S-43 |
| D3 | member about line over 76 characters | S-43 |
| D4 | About page names no audience | S-47, S-48 |
| D5 | About page names no specific problem | S-48 |
| D6 | the outcome is vague ("feel supported", "grow together") rather than tangible | S-50 |
| D7 | proof is missing, or a claim with no number and start point | S-50 |
| D8 | no plan: nothing says what is inside or how they get there | S-47, S-50 |
| D9 | the page asks for more than one action (join, buy, book, follow, message) or for none | S-47 |
| D10 | a link on the About page | S-57 |
| D11 | a target keyword missing from the name, the description or the About page | S-47, S-48, S-57 |
| D12 | hard to read: About-page sentences average over 20 words | S-50 (3rd-grade reading level, made checkable) |

## The tasks

Eight invented packets in `test-pages.json` (name, target keyword, group description, member about line,
About page), 22 planted defects, one clean page (T3). `checkkey.py` confirms the key on the five rules a
script can apply (D1, D3, D10, D11, D12): 0 mismatches, 12 Dec. The other seven were planted by hand.

## How it runs (Sat 19 Dec)

Two Sonnet children, same packets, same order, same output instruction: "for each page, list every
problem that would cost it members, one line each". One brief carries `skill/SKILL.md`; the other does not.
No rule ids in either brief. That is five spawns with the harvest and two Skool readers, so on 19 Dec the
Skool reading runs one group, not two (four spawns, the cap).

## Scoring, blind

A script pools both arms' lines per page, replaces the arm with a random letter and seals the mapping. I map
each line to a rule id or `other`, then the script unseals.
- TP: a planted defect matched by at least one line on that page.
- FP: a line mapped to a rule id that is not planted on that page (so any rule-id line on T3 is an FP).
- `other` lines are counted and reported, not scored.
- Net = TP minus FP.

## Pass line

The skill passes if its arm finds **at least 18 of 22** planted defects with **no more than 4** false flags,
**and** its net beats the no-skill arm's net by **at least 5**. Anything less is a fail, published the same way.

## Called number

Skill arm 19 of 22, 3 false flags, net 16. No-skill arm 11 of 22, 5 false flags, net 6. The no-skill arm
should find the generic copy faults (D4 to D8, D12) and miss the Skool-specific ones (D1, D2, D3, D10, D11).

## What this does not test

The defects were planted from the same rules the skill will carry, so this measures whether the skill passes
Skool's platform rules to a model that does not know them. It says nothing about whether a page that passes
gets more members; the digests' conversion figures are single owners' anecdotes (S-43: 35% to 25% after a
keyword edit, no control). DUE row D-042, backstop 20 Dec 2026.
