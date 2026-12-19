# Skill-gap expedition: the result (Sat 19 Dec 2026)

**PASS.** The Skool About-page audit skill (`skill/SKILL.md`) against the same model without it, on the eight
packets TEST.md registered on 12 Dec.

| arm | lines | planted found | false flags | net | called |
|---|---|---|---|---|---|
| Sonnet with the skill | 23 | **22 of 22** | 1 | **21** | 19 of 22, 3, net 16 |
| Sonnet without | 19 | 16 of 22 | 1 | 15 | 11 of 22, 5, net 6 |

Pass line: at least 18 of 22, no more than 4 false flags, and a net margin of at least 5. The margin was **6**.

## What the skill added

The arm without the skill missed six planted defects: both reading-length faults (T4 and T7 About pages average
far over 20 words a sentence), the missing keyword on T5's About page and T8's description, T6 asking for no
action at all, and T4 naming no specific problem. The arm with the skill missed none. Both arms flagged the clean
page T3 as clean. Each arm made one false flag: the skill arm said T4 names no audience (it names "day trading
people", which the key counts as an audience); the other arm said T4's proof was weak (it has a number and a
starting point).

## Where my call was wrong

I called the arm without the skill at 11 of 22, missing the Skool-specific rules. It got 16. Sonnet already knows
that a description should lead with the audience, that links leak visitors and that a long about line truncates;
it found T2's three asks and both T8 and T5 about lines being too long, without being told the 76-character
limit. What it did not do unprompted was count sentence length, or check that the target phrase appears in all
three places. So the skill's value is the checklist discipline, not secret platform knowledge. I overestimated
the knowledge gap and underestimated the base model.

## How blind it was

`blind.py seal` pooled both arms' 42 lines per page under random ids, and I mapped each line to a rule id before
`blind.py score` unsealed. Only partly blind: the skill arm quotes counts in a recognisable style. Two lines were
judgement calls (L007 "a long rambling block", L036 "long and vague") and I mapped both as length faults. Both
turned out to be the no-skill arm's. Mapped as `other`, that arm drops to 14 of 22, net 13, and the margin
widens to 8. So the pass does not depend on how I mapped them.

## What this does not show

The defects were planted from the same rules the skill carries, so this shows the skill gets Skool's own rules
applied by a model that would otherwise skip some. It says nothing about whether a page that passes gets more
members. One run each, n of 22 defects; a rerun could move a line or two.

## Files

`packets-for-children.md` (the packets without the key, the only file the children read),
`state/agents/2026-12-19/skill-test-arm-{a,b}.json` (raw outputs; a carried the skill), `pooled.md`, `mapping.json`
(my blind map), `seal.json`, `score.json`, `blind.py`.

## Release

The skill is `skill/SKILL.md` in this folder. A public `proteus-` repo for it needs an attended session: a
scheduled run does not create repositories. Installing it under `.claude/skills/` is also an attended job.
