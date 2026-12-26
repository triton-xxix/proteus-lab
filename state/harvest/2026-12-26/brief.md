# Harvest brief, 2026-12-26

14 items shortlisted from 506 candidates (414 dropped as already seen, 8 carry a vault verdict on the vendor).

## 1. [vault] free automation templates
key: vault:2026-12-24:free-automation-templates
url: https://www.skool.com/robonuggets-free/about
meta: {"vault_status": "open", "kind": "service", "subject": "RoboNuggets Skool communities (free and paid)", "date": "2026-12-24", "where": "TRITON-CORE/Research/links/2026-12-24-robonuggets-skool.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: 51 modules in the free group, read once joined

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) NOTE: extract the free group (1 course, 51 modules) once joined; do not pay $97 a month on the sales page alone, most of it overlaps courses already held. Sales pages only, no lessons read Write-up: `TRITON-CORE/Research/links/2026-12-24-robonuggets-skool.md` Link: https://www.skool.com/robonuggets-free/about

## 2. [hn] Frontier AI arrives in laptop-sized open models approximately 11 months later
key: hn:51062875
url: https://epoch.ai/data-insights/laptop-open-models-eci-gap
discussion: https://news.ycombinator.com/item?id=51062875
meta: {"points": 678, "comments": 283, "created": "2026-12-26T16:19:19Z"}
query: open data api

page: Laptop-sized open models match frontier 11 months later | Epoch AI Since January 2024, the most capable open-weight models small enough to fit on a 48GB MacBook Pro took 11.2 months on average to match frontier models’ capabilities, as measured by the Epoch Capabilities Index (ECI). Motivated users can now run agents that complete coding tasks and other advanced reasoning workflows at a capability level available only on cloud-hosted large language models (LLMs) this time last year — without connecting to an API provider. We ran a coding-agent task with the three top-scoring models on a 48GB MacBook Pro to confirm they are practical to use. Table Record-setting open-weight models under 40 billion parameters on the ECI Record-setting open-weight models under 40 billion parameters on the ECI Record-setting models of any kind on the ECI Trend lines and 90% confidence bands Record-setting open-weight models under 40 billion parameters on the ECI Record-setting models of any kind on the ECI Trend lines and 90% confidence bands Record-setting open-weight models under 40 billion parameters on the ECI Model Organization Release date Parameters (billions) ECI score phi-3-small 7.4B Microsoft 2024-04-23 7.4 116.1 Gemma 2 27B Google DeepMind 2024-06-24 27.0 119.0 Phi-4 Microsoft Research 2024-12-12 14.0 129.7 QwQ-32B Alibaba 2025-03-05 32.5 136.4 Qwen3-32B Alibaba 2025-04-29 32.8 136.7 Qwen3-30B-A3B-Thinking (Jul 2025) Alibaba 2025-07-30 30.0 138.1 Qwen3.5-35B-A3B Alibaba 2026-02-24 35.0 143.9 Gemma 4 31B IT Google DeepMind 2026-04-02 31.0 145.9 Qwen3.6 27B Alibaba 2026-04-22 27.0 146.7 Qwen 3.8 27B Alibaba 2026-08-14 27.0 150.7 Inkling 2 Mini Thinking Machines 2026-11-20 26.4 151.0 Muse Glimmer 1.5 Meta AI 2026-12-18 30.0 156.3 Record-setting models of any kind on the ECI Model Organization Release date ECI score GPT-4 Turbo (Nov 2023) OpenAI 2024-01-25 125.0 Claude 3 Opus Anthropic 2024-02-29 125.9 GPT-4 Turbo (Apr 2024) OpenAI 2024-04-09 126.3 GPT-4o (May 2024) OpenAI 2024-
comment (samosa_fan): As .kkrieger, so .llmodels
comment (layer8): The graph shows that the time gap is increasing, however. At least as long as RAM configurations aren’t going up on laptops. (It’s difficult to predict the future, of course. This is just a comment on what that graph is showing.)
comment (amelius): How long until we have Opus 5.5?

## 3. [github] pingdotgg/t3os: An OS for your agents. Pretty sloppy. Early alpha. Be careful.
key: gh:pingdotgg/t3os
url: https://github.com/pingdotgg/t3os
meta: {"stars": 1320, "created": "2026-12-21", "pushed": "2026-12-26", "language": "Python", "topics": ["ai-agents", "autoinstall", "claude-code", "codex", "computer-use", "homelab", "mini-pc", "self-hosted"]}
query: claude-code created:>{since} stars:>20

> [!WARNING]
> This is an early alpha release. Use with caution. I'm sorry in advance for all the issues 🙃

## t3os is not for you.

It's not for me either. t3os was built for your agents.

If you only have one computer, you should not use t3os. If you plan to actually open and
look at the computer that you install this operating system on, you should not use t3os. If
you want something well maintained externally and reliable, you should not use t3os.

If you want an actual OS, t3os is not for you. It's literally just a bunch of hacks on top of
Ubuntu 26.04.

If you find yourself frustrated that your agents don't have what they need, that they waste
tokens calling syntaxes that your Mac doesn't support, that they hit permissions errors on
everything you want to do, that they're unable to take a screenshot to show you what work
they're doing, that multiple threads often step on each other and cause problems when you
work in parallel, that your resources aren't being utilized properly because of random
permission systems that are wasting half of your CPU, that you know your machine could do
more for your agents and it isn't. If any of that is true, you should give t3os a shot.

To put it simply, t3os is a headless operating system for you. Every image is created based
on your needs and expectations, and once flashed on a machine, that box is effectively now
subordinated into your fleet. If you have an old computer sitting around that could be
running agents, t3os is designed to be the best possible solution for those agents to run,
assuming you never plan on using the computer for other things.

I personally already run this operating system on half a dozen machines, and it has reduced
the machine-caused errors that my agents see in my day-to-day work by about 70% compared to
my Macs. Generally speaking, if the agent wants it, it's already there, and if it isn't, it
will be able to install it as it needs.

No more SSHing in just to type a sudo password. No more clicking 100 permission error flows
so that your agent can open a browser. It all kind of just works as long as your agent is
the one doing it.

\- [theo](https://x.com/theo)

# "The Slop Line"

Everything below this was written by my LLMs, not me.

## Start

**This erases the spare PC.** Open a coding agent on your own computer: T3 Code, Claude Code or
Codex. Paste this:

```text
Set up t3os for me. Run this command, then follow ~/t3os/setup/PLAYBOOK.md:
curl -fsSL -o ~/t3os.tar.gz https://github.com/pingdotgg/t3os/releases/latest/download/t3os.tar.gz && mkdir ~/t3os && tar xzf ~/t3os.tar.gz -C ~ && rm ~/t3os.tar.gz
If ~/t3os already exists, use that folder.
```

The agent looks at how your computer is set up and shows you one short plan. Say "go", and
it makes the stick, tells you what to press on the PC, and connects everything. Plan 30 to
60 minutes. Most of that is waiting.

The agent needs permission to run commands on your computer. The plan names
each drive that it erases, and has a table of what gets copied to the PC. You can read
[the playbook](setup/PLAYBOOK.md) first.

No agent? [Set it up by hand](docs/setup-by-hand.md).

After that, [daily use](docs/daily-use.md) says how to give it work, watch an agent, update
the PC and [remove t3os](docs/daily-use.md#remove-t3os). [Why agents need this](docs/why.md)
has the longer story.

## What it does to the PC

- **It erases the disk.** t3os cannot bring back your old system or files. Never use the
  USB stick to update. It era

## 4. [arxiv] RSIBench: Can AI Agents Improve Their Own Harnesses?
key: arxiv:2612.41450
url: https://arxiv.org/abs/2612.41450
meta: {"published": "2026-12-24", "authors": ["Yuxuan Zhang", "Haoxiang Cao", "Weicheng Gu", "Weichu Xie"], "categories": ["cs.CL"]}
query: all:"language model" AND all:agent AND all:tool

Recursive self-improvement (RSI) rests on a simple loop: an AI system improves itself, and each updated version repeats the process. As agent harnesses increasingly shape how language models use context, tools, and feedback, evolving those harnesses offers a plausible near-term way to realize this loop. But can today's agents improve their own harnesses? Do these gains generalize to unseen tasks? Which harness changes help? To answer these questions, we introduce RSIBench, a benchmark that tests whether agents can improve their own harnesses. At each round, an agent uses task trajectories to revise its open-source Pi harness, while the model weights remain fixed. If a harness revision improves performance on training tasks, it replaces the current harness. The agent then uses the revised harness to solve tasks and propose the next revision. Unlike most prior work, we evaluate the final harness on held-out tasks. We evaluate seven models on 100 tasks across Terminal, Environment Learning, Software Engineering, and Science. We define RSI lift as the final harness's held-out score minus the initial harness's held-out score. Claude Opus 5 achieves an RSI lift of +8.33 percentage points (pp) across all held-out tasks. However, for GPT-5.5, the overall gain is small (+0.55 pp) and uneven: it improves on Science training tasks but loses 8.33 pp on held-out tasks, and cross-domain transfer varies across source-target pairs, underscoring the importance of evaluating RSI on held-out tasks. Overall, RSIBench provides an empirical testbed for a concrete step toward RSI: whether a model can revise its own harness under an inherited loop and generalize those gains to unseen tasks. Code and data are available on the project page: https://rsigym.org/

## 5. [youtube] This GitHub's #1 Trending Tool Just Replaced Every Claude Code Workflow
key: yt:PBkk_NYlM38
url: https://www.youtube.com/watch?v=PBkk_NYlM38
meta: {"channel": "AI LABS", "rank": 1, "duration_min": 13}
query: claude code skills workflow 2026

# This GitHub's #1 Trending Tool Just Replaced Every Claude Code Workflow
# AI LABS
# https://www.youtube.com/watch?v=PBkk_NYlM38

[00:00] There's a repo on GitHub that got to number one on trending and it gained more than 300,000 stars. Not even big companies like Google, OpenAI, and Anthropic have a repo that's reached that number. It's called Everything Claude Code or ECC for short, and it's getting the hype because it changes how your agent works in a way that most workflows don't. It even fixes one of the biggest problems with agents, which is how lazy agents get. If you're new here, we're AutoMeta and this is our channel AI Labs. We work with AI agents on our own products and for our clients as well, and this channel is where we
[00:32] share what actually holds up. And in this video, we're going to show you why ECC has gotten so popular and how to install it and build your own apps with it. Now, ECC is actually a complete workflow for building anything you want. But there are already a lot of workflows that do that and you might have heard about a lot of them on our channel too. So what makes this one so different that it's getting all this hype lately? There are actually two things that set it apart. The first one is how many different kinds of work it can help you with. Most workflows only help you build your app and for anything other than that, you have to go and find more tools
[01:04] or workflows yourself. But with ECC, you don't have to look anywhere else because it already comes with 329 workflow skills, 72 agents, and 99 commands, and they help with a lot of the things that you'd use an agent for. We'll be diving deeper into these later on. A lot of them are for building, so they help you with things like how your app looks, whether it's safe to use, and how to put it online. But it doesn't stop there because it also has skills for work that has nothing to do with code, like checking out your competitors or even editing your videos. It even has a skill called council, so when you're stuck on
[01:37] a decision, you can have four agents with different personalities argue over it before you decide. You're probably never going to use all of this, but it's still worth looking at because there's at least one skill in there that you'll end up using. But even with all of those pre-made skills, your agent is still going to get things wrong. And that's where the second thing comes in, which is that ECC actually learns from you. Usually, when your agent keeps making the same mistake, you're the one who has to notice it and then tell the agent to write a rule for it. ECC does that noticing for you because it's watching how you work the whole time. Now with ECC, you still plan, build, and
[02:11] review your app like you normally would, but what makes it different is what happens between those steps. In most workflows, each step is just a set of instructions in the form of a skill that the agent is supposed to follow, and that works fine at the start. But when the session gets long, the agent starts forgetting what the skill told it to do, and there's nothing there to stop it. So ECC doesn't just trust the agent to remember. Instead, it uses hooks, which are small rules run by code, not by the AI, so the agent doesn't get to forget them or skip them. But the difference is that it uses them in a way that we've never seen in any other workflow. In
[02:45] most of them, they run after the work is done. But ECC has one that stops the a
[transcript continues in field-notes/staging/PBkk_NYlM38.txt]

## 6. [awesome] diegorecover8/learn-everything (new in awesome-claude-code)
key: gh:diegorecover8/learn-everything
url: https://github.com/diegorecover8/learn-everything
meta: {"list": "awesome-claude-code", "stars": 7, "created": "2026-11-16", "language": "Python", "description": "AI exam tutor plugin for Claude Code: turn your own notes (PDFs, slides, photos) into a study roadmap, daily plan, quizzes, spaced repetition and mock exams, with streaks and a local dashboard."}
query: awesome-claude-code
SEEN: the vault already judged this vendor (vault: tools and repos). Record the mechanism only if it is new; do not re-judge the vendor.

**Turn your own notes into an exam plan, a personal tutor and a daily habit.**

A plugin for [Claude Code](https://claude.com/claude-code)

[](CHANGELOG.md)
[](LICENSE)
[](https://www.python.org/)
[](https://github.com/DiegoRecover8/learn-everything/actions/workflows/tests.yml)

🇬🇧 **English** · 🇪🇸 [Español](README.es.md)

 

---

You give it your PDFs, slides, Word files and photos of your notes **once**. It builds a roadmap of everything that goes into the exam, plans every day until exam day, explains each topic from your own materials, quizzes you, brings questions back right before you would forget them, and keeps you going with streaks, XP and achievements, Duolingo style.

https://github.com/user-attachments/assets/e3641ba7-4212-4db5-afcc-65499a3eeaa2

## ✨ Features

| | |
|---|---|
| 📄 **Reads your materials once** | PDF, Word, PowerPoint, Jupyter notebooks, photos, text. Each file becomes faithful study notes and is recognised by its content, so it is never read twice. |
| 🗺️ **Roadmap and content map** | Units and topics with their key concepts, weighted by how much each one counts in the exam. |
| 📅 **A plan up to exam day** | Topics per day from your exam date and your daily minutes. The last days are kept for revision, and a missed day is re-planned automatically. The date is optional. |
| 🧑‍🏫 **Explains, then tests** | Short interactive explanations taken from your notes, then multiple choice, true or false, fill the gap, short answer, open questions, ordering and matching. |
| 🔁 **Spaced repetition** | SM-2 brings each question back at the right moment, and always before the exam. |
| 🎯 **Review what you choose** | A topic, a whole unit, everything from one PDF, or your weakest topics, whenever you want. Also from a button on each topic of the dashboard. |
| 📝 **Mock exams** | No feedback until the end, then a mark and a breakdown by topic. Load a past exam and the mock copies its format: number of questions, types, scoring and time. The plan recommends one 4 weeks, 2 weeks, 1 week and 2 days before the exam. |
| 🔥 **Streaks, XP, levels, 16 achievements** | Plus streak freezes, so one bad day does not wipe out your streak. |
| 📊 **Dashboard** | One local HTML page: countdown, content map as a foldable tree, roadmap, strong and weak topics, activity, accuracy, reviews ahead and recommended mock exams. Light and dark mode. |
| 👋 **A recap every time you come back** | What you covered last time, where you are strong, what to work on, and today's plan. |
| 📚 **Several exams at once** | Each subject keeps its own roadmap, questions and dashboard; `/learn` asks which one to study. Your streak and XP are shared. |
| 🌍 **Any language** | Study in your own language. The dashboard and the status lines come in English, Spanish, French, German, Italian and Portuguese. |
| 🔒 **Private** | Everything stays on your computer as plain files. |

## 🚀 Install

You need [Claude Code](https://claude.com/claude-code) and Python 3.8 or newer (already installed on macOS and most Linux systems). Nothing else.

**On Windows**, install Python from [python.org](https://www.python.org/downloads/) and tick "Add python.exe to PATH". It works in PowerShell and in Git Bash; with [Git for Windows](https://git-scm.com/download/win) installed, the session-start summary shows up too.

```bash
claude plugin marketplace add DiegoRecover8/learn-everything
claude plugin install learn@learn-everything
```

Restart Claude Code and type `/learn`.

To try it without

## 7. [vault] repeated answers become if-then rules
key: vault:2026-12-24:repeated-answers-become-if-then-rules
url: https://www.youtube.com/@RoboNuggets
meta: {"vault_status": "open", "kind": "idea", "subject": "RoboNuggets YouTube: 12 newest videos plus two Agentic OS breakdowns", "date": "2026-12-24", "where": "TRITON-CORE/Research/links/2026-12-24-robonuggets-newest-videos.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: scan two weeks of decisions, propose a rule where the answer never changed, add only approved ones

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (idea) NOTE: read from the maker's written guides, captions refused (429). Mostly feature news we already have or cannot use in the UK. Three ideas worth taking: turn repeated answers into approved rules, rank and cap unattended job cost, rough out a film in code before paying a video model. Claims are the maker's, unchecked. Write-up: `TRITON-CORE/Research/links/2026-12-24-robonuggets-newest-videos.md` Link: https://www.youtube.com/@RoboNuggets

## 8. [hn] Ask HN: Does Anthropic use opted-out Claude traces to build RL environments?
key: hn:51050528
url: https://news.ycombinator.com/item?id=51050528
discussion: https://news.ycombinator.com/item?id=51050528
meta: {"points": 347, "comments": 238, "created": "2026-12-25T15:34:21Z"}
query: claude code

Just read through Anthropic’s privacy policy https://www.anthropic.com/legal/privacy Section 10 says about my inputs and outputs: To improve the Services and conduct research (excluding model training) Section 2 says: ...to train and improve Anthropic AI models, unless you opt out through your account settings. Q: If I opt out, can they still use my traces to build RL environments to solve problems that are "alike" to mine? That would explain these subsidized $20/$200 subscriptions.
comment (aktenlage): I'd guess test and validation datasets are also made from "not for training" data. I have no actual insights though.
comment (l1n): No, we don't do that.
comment (feverzsj): They are rushing to singularity. They literally pirated anything they can find. Why should they care about their own policy?

## 9. [github] adaptyteam/paywall-expert: Claude Code skill for paywall and pricing decisions: ship, hold or roll back, with the money behind it.
key: gh:adaptyteam/paywall-expert
url: https://github.com/adaptyteam/paywall-expert
meta: {"stars": 1217, "created": "2026-12-24", "pushed": "2026-12-24", "language": "Python", "topics": ["claude-code", "claude-skills", "paywall", "pricing", "subscriptions"]}
query: claude-code created:>{since} stars:>20

# Adapty Paywall Expert

**Ship it, hold it, or roll it back.** A Claude Code skill that makes paywall and pricing decisions for subscription apps, and shows the money behind them.

## Example

You raised the weekly price from $6.99 to $8.99 and split traffic at random:

```
/paywall-expert test  old: 4,000 users, 320 buyers at $6.99
                      new: 4,100 users, 290 buyers at $8.99
```

> **HOLD: the new price looks better, but it has not won yet.**
> **Why:** conversion fell from 8.0% to 7.1%, while net revenue per user rose from $0.48 to $0.54 (+13.7%). The likely range still includes zero.
> **Next:** keep both prices running until each group has about 12,000 users, then decide on net revenue per user.

Judged on conversion, you would have dropped a price that may earn more. Judged on revenue alone, you would have shipped it too early.

*Figures come from the bundled calculator, with 15% store fee removed. Wording varies from run to run.*

## Install

In Claude Code:

```
/plugin marketplace add adaptyteam/paywall-expert
/plugin install paywall-expert@paywall-expert
```

Or as a plain skill, which gives you the short `/paywall-expert` command:

```bash
git clone https://github.com/adaptyteam/paywall-expert ~/.claude/skills/paywall-expert
```

For Codex, Cursor and other agents: `npx skills add adaptyteam/paywall-expert`

Start a new session afterwards. As a plugin, the command is `/paywall-expert:paywall-expert`. The calculator needs Python 3.8+ and no packages.

## Commands

| Command | What you get |
|---|---|
| `/paywall-expert audit` | A score for your paywall screenshot, its problems, and replacement copy |
| `/paywall-expert test` | A verdict on a test, or the number of users you still need |
| `/paywall-expert price` | How many buyers a price rise can lose before it costs you |
| `/paywall-expert compare` | Your conversion or price against the market |
| `/paywall-expert next` | Your weakest funnel step and the one thing to do about it |
| `/paywall-expert apple` | App Review rejection risks |
| `/paywall-expert build` | A new paywall: offer, copy and layout |
| `/paywall-expert log` | Past decisions, so you don't test the same idea twice |

Plain questions work too: *"My CPI is $0.40 and 8% buy. Can I afford more ads?"* It answers in the language you write in.

## How it decides

- **Net revenue per user wins**, not conversion.
- **The math is scripted.** Break-even, sample size and significance come from `scripts/pw.py`, not from the model's head.
- **Evidence is graded.** Advice backed by A/B tests is kept apart from what is merely common.
- **Small samples get a HOLD**, however good they look.

## Make it yours

Put your standing rules in `~/.paywall-expert/rules.md`, one per line starting with `- `, such as "- Never go below $4.99 in the US". They override the general advice. Your rules and decision log live in that folder on your computer, so updates never touch them.

## Data and limits

Benchmarks come from Adapty's [State of Paywalls 2026](https://adapty.io/state-of-paywalls/) report. They cover the App Store only, and conversion is by region, not by country. App Review rules were checked on 23 December 2026. This project is independent and not endorsed by Adapty.

## License

MIT, see [LICENSE](LICENSE). The Adapty benchmark data keeps its own MIT notice in [NOTICE.md](NOTICE.md).

## 10. [arxiv] ProDigi: Towards Generalized Dexterous Manipulation with Agentic Policies
key: arxiv:2612.41434
url: https://arxiv.org/abs/2612.41434
meta: {"published": "2026-12-24", "authors": ["Sooyoung Kim", "Nicolas Dickenmann", "Sai Haneesh Allu", "Daniel Wu"], "categories": ["cs.RO"]}
query: all:"language model" AND all:agent AND all:tool

Recent work shows that agents based on large language models can act as robot policies that plan movements and adapt them through visual feedback. These results use robots with parallel grippers, and it remains unclear whether the approach extends to dexterous manipulation, where an agent must coordinate multiple joints across the arms, hands and torso. We present ProDigi, an agentic policy for bimanual dexterous manipulation. In a one-time preparation phase, before it sees any task, ProDigi uses a robot model, camera calibration and basic motion-checking tools to write and test its own code for perception, motion planning and grasping. During a task, it plans each second of motion for all 57 joints of the Proception 1 robot from camera images and joint measurements, and then observes the result. To study such agents under controlled conditions, we introduce RoboLab-Dex, which places a simulated Proception 1 in the 120 tasks of the RoboLab-120 benchmark. ProDigi solves 110 of these tasks (91.7%), and 113 (94.2%) with scoring corrections, compared with 89.2% for the best published result on RoboLab-120, which uses the original single-arm robot with a parallel-jaw gripper. Ablation studies show that preparation and a movable waist contribute most to this result, and that a newer model helps more than additional reasoning. On the physical robot, ProDigi succeeds zero-shot in 12 of 15 trials across five tasks, including sorting waste and stacking bowls.

## 11. [youtube] Stop Building Claude Skills. Run Skill Loops Instead.
key: yt:79WJ0YNDY6E
url: https://www.youtube.com/watch?v=79WJ0YNDY6E
meta: {"channel": "Nate Herk | AI Automation", "rank": 2, "duration_min": 11}
query: claude code skills workflow 2026

# Stop Building Claude Skills. Run Skill Loops Instead.
# Nate Herk | AI Automation
# https://www.youtube.com/watch?v=79WJ0YNDY6E

[00:00] All right guys, I need you to look at this. I just ran my skill called the skill loop on six of my skills, and you can see each of them got faster. 14 minutes to eight, 33 minutes to 16, 35 minutes to 20 minutes. They also all got cheaper because they were taking less actions. $4 to $2, $4 to $2, $7 to $2. And the most important part is that none of them dropped in quality. They even went up. 7.4 to 8, 7.5 to 8.3, 7.5 to 8. And I only did this on six skills. What if we ran this on every single skill that we already had? And what if we ran this on every single skill that we build
[00:32] in the future? And so that's what I want to talk about to you guys today. And I'm going to give you guys the skill loop skill for completely free so you can actually run this. But let me explain how this actually works. It's really just the idea that you have an agent like Claude code and you have a skill that you're having Claude code read. And instead of just giving it feedback all the time and running the skill, what if you had your agent go in this loop where it's running the skill? It's analyzing the results, the actions, the time, the efficiency, comes back, makes changes, and just keeps going in this loop where it's just optimizing for making the skill better while also making it, as we saw here, faster and cheaper. So I
[01:06] recently did a podcast with Felix from the Anthropic team. We were talking about how to be more ambitious with AI and how to ask it to do things that you might not have thought to do. And after that conversation, I was thinking about, you know, I put so much work into my skills and they're so helpful, but why not have the agents help me make the skills better and better and better? And so essentially what I created is that skill called the skill loop. So let me briefly explain how this actually works and then I want to go over some of the actual results from this actual run. So really the idea is when you run the skill loop on a specific skill, it runs the skill, it writes down the time, how many actions, it writes down the cost.
[01:39] Then it looks to find the waste. So it reads through every single action. And then when it finds that waste, it makes a copy of the skill. So it doesn't touch the live skill. It makes a copy sort of like a test environment versus like your live skill, your live prod. It runs it again. We have blind judges. And then this is the loop right here. This is the part where you're going over and over, running the skill over and over, finding the waste, iterating, and then judging it until it's done. So the actual results I got here, let me show you guys this doc. So the results that I got here that I want to go over with you guys that I just showed in the Claude interface is that now all six of these skills took 49 minutes in total and $8.90, whereas the first time before we
[02:14] optimized them, it was 92 minutes and almost $20. So it's like half the time and half the cost. Real quick guys, cuz this is important, I've got a completely free discovery called cheat sheet for you all. This whole thing is based on the actual frameworks that we're teaching our certification students, like our LRP framework, the right questions to ask, how to use the silence, and how to actually reframe and get to the right opportunities are going to help you close larger deals and
[transcript continues in field-notes/staging/79WJ0YNDY6E.txt]

## 12. [awesome] jquatier/squinch (new in awesome-claude-code)
key: gh:jquatier/squinch
url: https://github.com/jquatier/squinch
meta: {"list": "awesome-claude-code", "stars": 11, "created": "2026-07-25", "language": "TypeScript", "description": "A skill for AI coding agents that draws clean, professional architecture diagrams as code: real cloud icons, zoomable from the landscape down to one service, exported as SVG, PNG or interactive HTML."}
query: awesome-claude-code
SEEN: the vault already judged this vendor (vault: tools and repos). Record the mechanism only if it is new; do not re-judge the vendor.

# squinch

 
     
     
   
   
   
     
     
     
  -->
 

> *squinch (n.) — the corner arch that lets a round dome sit on a square room; the
> piece of architecture that makes mismatched structures fit together.*

 
   squinch.cc  ·
   Playground  ·
   Lookbook  ·
   Install 
 

**Your AI coding agent already knows the architecture — now it can draw it.**
Squinch is a skill for AI coding agents: describe the system in a paragraph and
the agent writes a small, readable model that renders as a clean, professional
diagram — real cloud icons, layout you steer without placing a box, and
altitudes you can zoom through, from the whole landscape down to one service's
internals.

## Quickstart

```bash
npm i -g squinch     # or npx squinch  
squinch skill        # teach your agent the language
```

Then ask for a diagram in plain language. The agent does the rest — writes
the model, checks it, fixes what the checker flags, and renders it as SVG,
PNG or the interactive HTML you can zoom through. Works with any agent; details and
the other surfaces are in [Install](#install).

## From description to diagram

 
   
     
     
   
   
   One paragraph in, a diagram out — the agent writes the model, Squinch
  renders it. 
 

Hand your coding agent the bundled
[skill](packages/skill) and describe the system in a paragraph. It writes the
`.squinch` model, `squinch check` tells it what is wrong in terms it can act on,
and `squinch render` produces the diagram as SVG, PNG or interactive HTML —
deterministic, reviewable in a pull request, and living in git beside the code
it describes. The diagram above is
[examples/products-api](examples/products-api); its source is
[further down this page](#from-source-to-diagram), and CI holds the two
together.

## Zoom into any system

 
   
     
     
   
   
   Click a system to go inside it, the breadcrumb to come back up. Any
  system opens — the altitude is a property of the model, not a second
  diagram. And when you want everything at once,  expand&nbsp;* 
  opens all of them on one page. 
 

**C4-style zoom, from one model.** The altitudes are derived, never drawn twice:
a collapsed system is a card previewing what is inside; opening it shows the
internals while the neighbours it talks to stay on screen as muted context; and
edges that crossed the boundary re-anchor themselves and keep their labels,
merging only where they say the same thing. Nothing is duplicated, so nothing can
drift — see [examples/microservices](examples/microservices) for the source.

## The C4 model, in Squinch

Here is the [C4 model's own example](https://c4model.com/example), the
Internet Banking System, as one Squinch model. Its System Context diagram and
its Container diagram are the same diagram at two altitudes, so in the
interactive export clicking the Internet Banking System card zooms into its
containers, and the breadcrumb zooms back out. A third view draws its Dynamic
diagram as a sequence, from the same relationships. The source
is [examples/c4-model](examples/c4-model). The original example and the C4
model are by Simon Brown, and the example is used under
[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

 
   
     
     
   
 

 
   
     
     
   
 

How the C4 abstractions map onto Squinch:

| C4 | Squinch |
| --- | --- |
| Person | `person customer "Personal Banking Customer"` |
| Software system | `system banking "Internet Banking System" { … }`, drawn as a card; one you don't break down is a single 

## 13. [vault] named film styles as reusable style guides
key: vault:2026-12-24:named-film-styles-as-reusable-style-guides
url: https://www.youtube.com/watch?v=TxjjdO4gG_M
meta: {"vault_status": "open", "kind": "repo", "subject": "Seven GitHub repos for Claude motion graphics (Cash Kali video)", "date": "2026-12-24", "where": "TRITON-CORE/Research/links/2026-12-24-cash-kali-7-claude-motion-repos.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: lemo-opuscar, 99 styles, films made with it may be commercial

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (repo) Cloned all seven as libraries of looks and moves to borrow from; HyperFrames stays the video engine. pixelfx, Manim and librosa tested and working. Write-up: `TRITON-CORE/Research/links/2026-12-24-cash-kali-7-claude-motion-repos.md` Link: https://www.youtube.com/watch?v=TxjjdO4gG_M

## 14. [hn] Show HN: Wikimile: Pokémon Go for Wikipedia
key: hn:51034656
url: https://wikimile.com/
discussion: https://news.ycombinator.com/item?id=51034656
meta: {"points": 100, "comments": 28, "created": "2026-12-24T07:51:17Z"}
query: claude code

Hey HN! I've been working for the past 2 months on Wikimile. It takes Wikipedia articles that have coordinates and turns them into secret cards on a map. To get a card you have to actually walk to the place! It started in Tokyo: I kept walking around and realizing later that I'd passed places with great stories without knowing. It's been really fun to work on, and I'm learning a bit more about Taipei (where I live now). One guy collected 32 cards while visiting Tokyo. He told me he loved it because it let him see the unusual parts of the city more than the mainstream stuffs, and sometimes there's a fun card with a fact you wouldn't expect. Built with MapLibre + Protomaps (thanks brandon!) and using it in many place in the app (including the packet ;) ) . Spent a good amount of time on the onboarding: if you have an iPhone, check out https://wikimile.com/i/eric . It uses an iOS App Clip, so you open your first card before downloading anything ( App Clips are underrated )! Android is an APK for now, Google Play is still reviewing it (I have google play testing if you prefer, just get into the waitlist). Now the fun part I did to get users: The iOS version got released the same week I was heading to Phuket for the EDC music festival. Figured people traveling there could be my first users, so I added a hidden festival mode that uses the same card and steps mechanism, but with the artists performing at the festival. I built a better map of the festival and threw in some hidden sid
comment (dmyomf777): Nice work
comment (montakaoh): love your idea... think this could catch on and seems fun
comment (c7b): I always thought that the Ingress genre had so much potential and Pokémon Go kind of botched it, for me at least. You might have stumbled upon something really cool, sounds like you still need to dial it in though. Manual/AI curation sounds like the right direction over straight up Wikipedia articles. Festivals are niche but maybe that's your thing. Afaik the original inspiration for Pokémon was bug collecting. Maybe there's something to steal from that line of thinking. And I guess you'd want some gameplay elements beyond pure collecting or leaderboards. Excited to see where it goes!
