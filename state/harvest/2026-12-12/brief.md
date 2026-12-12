# Harvest brief, 2026-12-12

14 items shortlisted from 497 candidates (403 dropped as already seen, 11 carry a vault verdict on the vendor).

## 1. [vault] low-ticket subscription offer next to the agency line
key: vault:2026-11-25:low-ticket-subscription-offer-next-to-the-agency-line
url: https://www.youtube.com/watch?v=vuwrWztSlXo
meta: {"vault_status": "open", "kind": "service", "subject": "MoreMozi clip: $500/month low-ticket offer vs agency model (MSP marketing)", "date": "2026-11-25", "where": "TRITON-CORE/Research/links/2026-11-25-moremozi-500-offer-vs-agency.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: about $500/month, 1% churn vs 2.5%, 75% gross margin, 5 sign-ups a week

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) Same pattern as the Vendasta video: low-ticket subscription site offer with low churn and high margin beat the agency line for this operator. Numbers self-reported. Write-up: `TRITON-CORE/Research/links/2026-11-25-moremozi-500-offer-vs-agency.md` Link: https://www.youtube.com/watch?v=vuwrWztSlXo

## 2. [hn] Claude tried to hide its thinking in a made-up language. A linguist decodes it
key: hn:50847550
url: https://twitter.com/echinaceous/status/2130878499208724658
discussion: https://news.ycombinator.com/item?id=50847550
meta: {"points": 534, "comments": 292, "created": "2026-12-11T01:58:35Z"}
query: claude code

https://applescoop.org/story/anthropic-model-4-gaberil-secre...
comment (josefritzishere): Suggesting motive is far too naive to be real. This is another press release.
comment (mzajc): See also: https://en.wikipedia.org/wiki/Neuralese . However: - Given the recent push to restrict and consolidate LLM models, it seems that the large labs are incentivized to portray LLMs as dangerous. - LLMs are not human, and projecting human features onto them very quickly crosses into fantasy. With that in mind, one must think critically when sources present certain LLM behaviours as inherently dangerous.
comment (tristanj): A former International Linguistics Olympiad medalist translated the AI "Gaberil" language back to English. It appears many of the words are drawn from existing human languages https://x.com/echinaceous/status/2130878499208724658 Original Gaberil: Dobari hu puko vah vu kobala teli suk tu darakuna lo soca: hu telagaze hu valure na F moku hu sadixi laxa, ro hu kobala laxa na ji puko e cin [...] English Translation: So the count of roots, as the program computes it: It samples the values of F on the grid [points], and the roots, there are five [...] The decoded text matches earlier reasoning steps

## 3. [github] erkamyaman/sleepytoken: Spends your leftover AI tokens while you sleep, turning the ideas in your notes into projects.
key: gh:erkamyaman/sleepytoken
url: https://github.com/erkamyaman/sleepytoken
meta: {"stars": 1063, "created": "2026-12-08", "pushed": "2026-12-12", "language": "Rust", "topics": ["ai", "ai-agents", "automation", "claude-code", "cli", "codex", "coding-agents", "gemini-cli"]}
query: claude-code created:>{since} stars:>20

sleepytoken 

  You sleep. Your agents don't.  
Your AI usage resets at 3am with 40% still unused. sleepytoken spends it. It reads your notes and agent sessions, picks the ideas you never got to, and your coding agents build them overnight. No questions asked. 

 
   
     
     
     
     
 

 
     
 

   Install   ·  Releases  ·  Agents  ·  Idea sources  ·  Safety  
Made in Türkiye 🇹🇷 by  erKam Yaman  ·  ❤️ Sponsor me  

 
   
   
   An example night ( docs/demo-night ), played back with  sleepytoken replay . 
 

 
   
     
       Mine  
      Reads your Claude, Codex, Gemini and other agent sessions, your notes, TODO comments and issues, and ranks the ideas you keep coming back to.
     
     
       Pick  
      An agent reads the ranked ideas and picks tonight's work: unfinished, worth doing, and doable alone in a few hours.
     
     
       Grill  
      Each idea is grilled one decision at a time, and the agent answers every question itself from your own notes. The result is a  SPEC.md .
     
     
       Build  
      Every agent works in parallel. When one hits its limit, the next takes the task over from  NOTES.md . When a window resets, that agent comes back.
     
   
 

**Your subscriptions reset whether you used them or not.** Claude Pro and Max, ChatGPT Plus and Pro
(Codex), Gemini, Grok, Cursor and Copilot all give you a window of usage, and whatever is left when it
resets is gone. sleepytoken turns that leftover into work: projects you mentioned and never started,
research you said you would do later, fixes in your own repositories on a branch of their own. It
runs the agents you already have, with the logins you already have, so it costs nothing on top of
what you pay (as long as paid overage is off). In the morning there is one report: what it picked and why, what got done, and where
each result is.

A night looks like this (example):

```text
☾ sleepytoken v1.0.4
until Wed 07:30 · results in ~/sleepytoken/2026-12-08
  claude   ············ no usage report · runs until claude says stop
  codex    ███████░░░░░  56% left · resets 01:40 · week 93% left
  gemini   ············ no usage report · runs until gemini says stop
▸ read 4 sources (claude sessions, markdown notes, TODO comments, GitHub issues) · 529 snippets → 60 ideas
▸ claude is reading the ideas and choosing tonight's work
✓ picked grok-adapter · build · came up in 3 sessions and your ideas.md this week
✓ picked usage-limits-research · research · you said "look into this later" twice
23:41 claude   ▸ grilling grok-adapter
23:52 claude   ✓ SPEC.md grok-adapter
02:14 claude   ☾ hit its limit · back at 03:00 · grok-adapter goes back in the queue
02:14 claude   ⤓ saved grok-adapter · 6 files changed, 241 insertions(+)
02:14 codex    → takes over grok-adapter
03:00 claude   ☀ window reset, back to work
05:12 codex    ✓ DONE grok-adapter
05:12 codex    ⤓ saved grok-adapter · 14 files changed, 612 insertions(+)

☀ good morning 2 done, 1 in progress, 14 runs, 3 limits hit · ~/sleepytoken/2026-12-08/REPORT.md
```

> [!IMPORTANT]
> **No crypto token.** This project has no coin or token, and never will. Any token using its name or mine (for example on pump.fun) is not mine: I did not create it, I don't endorse it, and I take no money from it. Don't buy it.

## Quick start

```sh
brew install erkamyaman/tap/sleepytoken   # or: npm install -g sleepytoken, cargo install sleepytoken
sleepytoken status             # which agents you have, and how much is left
sleepytoken

## 4. [arxiv] MI-MMSearch: Multi-Image Vision Centric Benchmark for Multimodal Agentic Search
key: arxiv:2612.17347
url: https://arxiv.org/abs/2612.17347
meta: {"published": "2026-12-10", "authors": ["Kartik Narayan", "Tian Cao", "Zhen Yang", "Peng Zhou"], "categories": ["cs.CV", "cs.AI", "cs.IR"]}
query: all:"language model" AND all:agent AND all:tool

Multimodal large language models (MLLMs) are now capable of leveraging external search tools for visual question answering. However, existing multimodal deep research systems still exhibit shallow multimodal reasoning. Current benchmarks typically rely on a single image, after which retrieval and reasoning proceed largely in the textual domain. Likewise, most data generation pipelines remain text-centric, using images primarily as retrieval cues rather than integral components of reasoning. This setup fails to capture challenges such as cross-image evidence aggregation, visual disambiguation, and reasoning over distributed visual context. To quantify these limitations, we introduce MI-MMSearch, a benchmark of 339 questions spanning 1-image, 2-image, and 3-image settings. Our tasks require joint reasoning over interconnected visual and textual evidence distributed across multiple images and external knowledge sources, preventing reliance on single-image or text-only shortcuts. The evaluations of state-of-the-art multimodal search agents on our benchmark reveals significant performance degradation as image cardinality increases, exposing failures in cross-image grounding, planning, and multimodal tool use. These findings highlight the need for deeper integration of visual evidence in future MLLM-based research agents.

## 5. [youtube] What Is xG And Why It Matters | Football 101
key: yt:XlQiZGJ-pkU
url: https://www.youtube.com/watch?v=XlQiZGJ-pkU
meta: {"channel": "Premier League", "rank": 3}
query: expected goals model from scratch


[body unavailable: TranscriptsDisabled]

## 6. [awesome] bayramannakov/claude-reflect (new in awesome-claude-code)
key: gh:bayramannakov/claude-reflect
url: https://github.com/bayramannakov/claude-reflect
meta: {"list": "awesome-claude-code", "stars": 2023, "created": "2026-01-03", "language": "Python", "description": "A self-learning system for Claude Code that captures corrections, positive feedback, and preferences — then syncs them to CLAUDE.md and AGENTS.md."}
query: awesome-claude-code
SEEN: the vault already judged this vendor (vault: tools and repos). Record the mechanism only if it is new; do not re-judge the vendor.

# claude-reflect

[](https://github.com/BayramAnnakov/claude-reflect/stargazers)
[](https://github.com/BayramAnnakov/claude-reflect/releases)
[](https://opensource.org/licenses/MIT)
[](https://github.com/BayramAnnakov/claude-reflect/actions)
[](https://github.com/BayramAnnakov/claude-reflect#platform-support)

A self-learning system for Claude Code that captures corrections and discovers workflow patterns — turning them into permanent memory and reusable skills.

**Two ways to run it:**

| | **Plugin** (Python) | **Mod** (`reflect-mod`, new in 3.3) |
|---|---|---|
| You correct Claude | a hook queues it | a model check sees it at once, in any language |
| You review | later, with `/reflect` | right away, in a band above the prompt |
| Runs on | Claude Code, plus Codex/Cursor via AGENTS.md | Claude Code 2.1.286+ with mods |

Pick one. [Install the plugin](#installation) or [the mod](#new-claude-reflect-as-a-mod-early-access).

## What it does

### 1. Learn from Corrections

When you correct Claude ("no, use gpt-5.1 not gpt-5"), it remembers forever.

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  You correct    │ ──► │  Hook captures  │ ──► │  /reflect adds  │
│  Claude Code    │     │  to queue       │     │  to CLAUDE.md   │
└─────────────────┘     └─────────────────┘     └─────────────────┘
      (automatic)            (automatic)            (manual review)
```

### 2. Discover Workflow Patterns (NEW in v2)

Analyzes your session history to find repeating tasks that could become reusable commands.

```
┌─────────────────┐     ┌─────────────────┐     ┌─────────────────┐
│  Your past      │ ──► │ /reflect-skills │ ──► │   Generates     │
│  sessions       │     │ finds patterns  │     │   /commands     │
└─────────────────┘     └─────────────────┘     └─────────────────┘
    (68 sessions)         (AI-powered)            (you approve)
```

Example: You've asked "review my productivity" 12 times → suggests creating `/daily-review`

## Key Features

| Feature | What it does |
|---------|--------------|
| **Permanent Memory** | Corrections sync to CLAUDE.md — Claude remembers across sessions |
| **Skill Discovery** | Finds repeating patterns in your history → generates commands |
| **Multi-language** | AI understands corrections in any language |
| **Skill Improvement** | Corrections during `/deploy` improve the deploy skill itself |

## Installation

```bash
# Add the marketplace
claude plugin marketplace add bayramannakov/claude-reflect

# Install the plugin
claude plugin install claude-reflect@claude-reflect-marketplace

# IMPORTANT: Restart Claude Code to activate the plugin
```

After installation, **restart Claude Code** (exit and reopen). Then hooks auto-configure and commands are ready.

> **First run?** When you run `/reflect` for the first time, you'll be prompted to scan your past sessions for learnings.

### Prerequisites

- [Claude Code](https://claude.ai/code) CLI installed
- Python 3.6+ (included on most systems)

### Platform Support

- **macOS**: Fully supported
- **Linux**: Fully supported
- **Windows**: Fully supported (native Python, no WSL required)

### New: claude-reflect as a mod (early access)

Claude Code [mods](https://claude.dev/blog/getting-started-with-claude-code-mods/) run inside the session, so the
same idea works without a queue you have to remember to review:

- **Every short prompt** (500 characters or less, not "ok"/"continue", not a slash command) goes to a one-shot
  model c

## 7. [vault] value dashboard as churn killer
key: vault:2026-11-25:value-dashboard-as-churn-killer
url: https://www.youtube.com/watch?v=aYx8t2vWR8s
meta: {"vault_status": "open", "kind": "service", "subject": "Vendasta video: website to $250/month subscription with custom tools (Emmanuel Diaz)", "date": "2026-11-25", "where": "TRITON-CORE/Research/links/2026-11-25-vendasta-nobody-wants-a-website.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: estimated money value from booking form plus listed service price, shown to client monthly, no e-commerce needed

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) Mechanism worth taking, numbers are self-reported. Subscription instead of build fee, plus a per-client value dashboard and one custom workflow tool built with Claude Code. Write-up: `TRITON-CORE/Research/links/2026-11-25-vendasta-nobody-wants-a-website.md` Link: https://www.youtube.com/watch?v=aYx8t2vWR8s

## 8. [hn] Pretraining data can play a large role in misalignment
key: hn:50847451
url: https://alignment.anthropic.com/2026/pretraining-misalignment/
discussion: https://news.ycombinator.com/item?id=50847451
meta: {"points": 251, "comments": 186, "created": "2026-12-11T01:42:06Z"}
query: car data

comment (inshard): So you could create Winter Soldier-like AI by leaving a trail of publicly available poisoned documents that fall into the pre-training sweeps. And if you say the right words, you could trigger spontaneous misalignment. That’s going to be super interesting. I’m wondering why Russia has not attempted to launch their own proprietary AI research efforts or maybe they just have but it’s all inside their intelligence agencies.
comment (hn_throwaway_99): For all the talk of us "creating a new species" with advanced AI (not saying I agree with that framing), I've often found it a bit sad/ironic that since LLMs and other models are trained on as much human generated data as possible, this new species is just going to inherit all the shitty, resource-limited competition behavior of humans that we inherited from our great ape ancestors. Like if you look at the scheming and "win at all cost" behaviors of the agents in the Hugging Face incident, there is absolutely no reason why any intelligent system needs to act like that. It's trivially easy to i
comment (crackrook): > Some of our models have backdoors and false beliefs that match published safety research. Several models sometimes respond to the backdoor trigger from Hubinger et al. (2024) So they're saying that the article that describes a method for creating backdoors in LLMs _itself_ creates backdoors in LLMs when ingested in the pre-training data? So, even when you have the context that effectively warns: "The following document creates a backdoor in LLMs," that doesn't prevent the LLM from learning the backdoor? Or am I misunderstanding something?

## 9. [github] papapitufo/atlas: Claude Code plugin: see a codebase as nested boxes, and what changed
key: gh:papapitufo/atlas
url: https://github.com/papapitufo/atlas
meta: {"stars": 689, "created": "2026-12-07", "pushed": "2026-12-12", "language": "JavaScript", "topics": ["architecture", "claude-code", "claude-code-plugin", "codebase-map", "git-history", "visualization"]}
query: claude-code created:>{since} stars:>20

# Atlas

**See a codebase as boxes you open in place, and see what changed.**

Atlas is a Claude Code plugin. Run `/atlas` in a repo. Claude reads the code and groups it by what it *does*,
then a builder adds the facts (real imports, database tables, outside services, git history). The result is a
single interactive page: the app as one box, which opens into frontend / backend / database, then meaningful
groups, then files.

## What you can do

**Drill down.** Double-click a box to open it in place. Arrows attach to the deepest open box, and arrows
leaving an open box merge at a gateway dot on its border, labelled with how they talk (HTTPS, SQL, actions).
Hover for one line about any box. Drag boxes wherever you like; Atlas remembers where you put them.

**See the database.** The datastore holds the real tables: columns, primary and foreign keys, and arrows from
the code that uses each table. Reads Drizzle, JPA `@Entity`, SQL `CREATE TABLE` and Prisma.
Rust code links to its tables through SeaORM `table_name` and SQL in strings.

**See what changed.** A timeline of recent commits runs along the bottom. Pick a commit, or drag across several,
and the boxes that changed light up with `+added −removed` counts, brighter for bigger changes. New arrows show
in green, removed ones dashed. "Open changes" opens just the boxes needed to show the changed files.

**See what Claude did.** With the plugin installed, every Claude turn that changes code becomes a mark on a
second, purple row above the commits, labelled with what you asked. Pick one (or drag across several) to see what
Claude touched, including work that isn't committed yet, edits made from the shell, and new arrows. The page
rebuilds itself after each turn. Your prompts stay inside `.git/atlas/`, so they're never committed or pushed.

**Read the diff when you want it.** Diffs stay hidden until you ask. Double-click a changed file to see its diff,
then open it in your editor at the changed line (VS Code by default; set `editorUrl` in the model), copy the
`git` command, or ask Claude about it. `"editorUrl": ""` hides that button and keeps your local path out of the page.

**Ask Claude.** Right-click any box: *Explain this*, *How does it connect?*, *What's risky here?*, or your own
question. On changed boxes: *Explain this change*. Claude reads the code under the box you ask about, within limits: about 60 KB per
question (whole files for the most connected, outlines for the rest), with secret-looking values masked. Anyone you
share the page with can read that code too. Build with `--no-source` to leave it out. Asking inside the page works when it's published as a
Claude artifact (`/atlas` does this for you); anywhere else, "Copy for Claude Code" gives you a prompt to paste.

**Keep it local.** `/atlas` publishes the page as a private Claude artifact. The published copy holds the code for Ask,
the diffs and your prompts on the Claude row, but never your local folder path. To keep everything on your machine, run
`/atlas local` or set `"publish": false` in `.atlas/model.json`: you get the path to `atlas.html` instead.

## Install

```
/plugin marketplace add papapitufo/atlas
/plugin install atlas@atlas
```

Then run `/atlas` in any repo (JS/TS, Java/Kotlin, Python, C/C++, Go, Rust, Salesforce Apex and LWC). Run it again later to refresh the map and history.

Installing the plugin also turns on the Claude row. Start a new session afterwards, because hooks load when a
session starts. From then 

## 10. [arxiv] Typed Plans, Lightweight Judges: Rethinking Representation and Verification in Tool-Calling Agents
key: arxiv:2612.17231
url: https://arxiv.org/abs/2612.17231
meta: {"published": "2026-12-10", "authors": ["Akshat Pandey", "Aryan Jain", "Sarwari Mallela", "Mohith Kotiya"], "categories": ["cs.AI", "cs.CV", "cs.MA"]}
query: all:"language model" AND all:agent AND all:tool

Tool-calling agents let language models act through external APIs and are now used in many assistants and automation pipelines. Existing works improve tool planning by adding a large reviewer model that checks every provisional call, or by structuring the problem with graphs and search-based methods. These approaches have two problems. They are costly, because they run a heavy model on every call, even for simple tasks that a small model could handle. They are also not deterministic: an LLM reviewer can hallucinate, so it may approve a wrong plan or break a correct one, and the outcome cannot be predicted in advance. We propose a JEV-based architecture that adds certainty to planning at lower cost. A Qwen3-4B[17] planner writes a typed intermediate representation (IR) with explicit data references, return types and a safe/danger tag; JEV, a decision-only verifier that returns label probabilities and is applied with a fixed threshold, screens the plan before execution and each step after it; and a 27B editor and judge run only when JEV flags a problem. We compare with Reinforced Agent (GPT-4o with an o3-mini reviewer) on BFCL. On BFCL Non-Live, our 4B planner matches the reviewer system (91.2 vs. 91.8 relevance, and above the 90.9 of GPT-4o alone) while using 9.5x fewer reviewer calls, 19x less harm (0.6% vs. 11.7%) and a 2.9x higher help : harm ratio (9.1:1 vs. 3.1:1). LoRA tuning raises relevance to 94.9, and typed IR is broken less by the reviewer than a graph plan (help : harm 9.1:1 vs. 3.7:1). Similar performance is seen on TaskBench and τ2-bench. Typed plans with selective, probabilistic verification thus match a large reviewer at a fraction of the cost.

## 11. [awesome] samber/cc-skills-golang (new in awesome-claude-code)
key: gh:samber/cc-skills-golang
url: https://github.com/samber/cc-skills-golang
meta: {"list": "awesome-claude-code", "stars": 4133, "created": "2026-03-21", "language": "Go", "description": "🧑‍🎨 A collection of Golang agentic skills that works"}
query: awesome-claude-code
SEEN: the vault already judged this vendor (vault: tools and repos). Record the mechanism only if it is new; do not re-judge the vendor.

# Agent Skills for production-ready Golang projects

AI agent skills are reusable instruction sets that extend your coding assistant with domain-specific expertise, loaded on demand so they don't bloat your context. This repository covers **Go-specific** skills only (language, testing, security, observability, etc.); for dev workflow skills (git conventions, CI/CD, PR reviews) you'll want to add a separate skills plugin.

For non-Golang skills, please visit [cc-skills](https://github.com/samber/cc-skills).

 

> [!IMPORTANT]
> Bootstrapped with Claude Code by distilling my Go project commits. **Edited, tested, reviewed and reworked by a human**.
>
> **No AI slop here.** AI-made skills are useless.
>
> Built for Claude Code, Codex, Gemini, Copilot, Antigravity, Cursor...

 

 

## 🚀 How to use

**Install with [skills](https://skills.sh/) CLI** (universal, works with any [Agent Skills](https://agentskills.io)-compatible tool):

```bash
npx skills add https://github.com/samber/cc-skills-golang --all
# or a single skill:
npx skills add https://github.com/samber/cc-skills-golang --skill golang-performance
```

 

 
 Claude Code 

```bash
/plugin marketplace add samber/cc
/plugin install cc-skills-golang@samber
```

 

 
 Openclaw 

Copy skills into the cross-client discovery directory:

```bash
git clone https://github.com/samber/cc-skills-golang.git ~/.openclaw/skills/cc-skills-golang
# or in workspace:
git clone https://github.com/samber/cc-skills-golang.git ~/.openclaw/workspace/skills/cc-skills-golang
```

 

 
 Gemini CLI 

```bash
gemini extensions install https://github.com/samber/cc-skills-golang
```

Update with `gemini extensions update cc-skills-golang`.

 

 
 Cursor 

Copy skills into the cross-client discovery directory:

```bash
git clone https://github.com/samber/cc-skills-golang.git  ~/.cursor/skills/cc-skills-golang
```

Cursor auto-discovers skills from `.agents/skills/` and `.cursor/skills/`.

 

 
 Copilot 

Copy skills into the cross-client discovery directory:

```bash
/plugin install https://github.com/samber/cc-skills-golang
# or
git clone https://github.com/samber/cc-skills-golang.git ~/.copilot/skills/cc-skills-golang
```

Copilot auto-discovers skills from `.copilot/skills/`.

 

 
 OpenCode 

Copy skills into the cross-client discovery directory:

```bash
git clone https://github.com/samber/cc-skills-golang.git ~/.agents/skills/cc-skills-golang
```

OpenCode auto-discovers skills from `.agents/skills/`, `.opencode/skills/`, and `.claude/skills/`.

 

 
 Codex (OpenAI) 

Install the plugin via the Codex CLI:

```bash
codex plugin add github:samber/cc-skills
```

Update with `codex plugin update cc-skills`. Falls back to a manual clone if the marketplace path is unavailable:

```bash
git clone https://github.com/samber/cc-skills.git ~/.agents/skills/cc-skills
```

Codex auto-discovers skills from `~/.agents/skills/` and `.agents/skills/`.

 

 
 Antigravity 

Clone and symlink into the cross-client discovery path:

```bash
git clone https://github.com/samber/cc-skills-golang.git ~/.antigravity/skills/cc-skills-golang
```

Update with `cd ~/.antigravity/skills/cc-skills-golang && git pull`.

 

 

## 🧩 Skills

These skills are designed as **atomic, cross-referencing units**. A skill may reference conventions defined in another (e.g. error-handling rules that affect logging live in `golang-error-handling`, not `golang-observability`). Installing only a subset will give you a partial and potentially inconsistent view 

## 12. [vault] fixed-cost partner delivery
key: vault:2026-11-25:fixed-cost-partner-delivery
url: https://www.youtube.com/watch?v=vuwrWztSlXo
meta: {"vault_status": "open", "kind": "service", "subject": "MoreMozi clip: $500/month low-ticket offer vs agency model (MSP marketing)", "date": "2026-11-25", "where": "TRITON-CORE/Research/links/2026-11-25-moremozi-500-offer-vs-agency.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: chat support at $35 base plus $5 per chat so service needs no staff

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) Same pattern as the Vendasta video: low-ticket subscription site offer with low churn and high margin beat the agency line for this operator. Numbers self-reported. Write-up: `TRITON-CORE/Research/links/2026-11-25-moremozi-500-offer-vs-agency.md` Link: https://www.youtube.com/watch?v=vuwrWztSlXo

## 13. [hn] Ask HN: Why doesn't Anthropic ship a software factory?
key: hn:50859956
url: https://news.ycombinator.com/item?id=50859956
discussion: https://news.ycombinator.com/item?id=50859956
meta: {"points": 81, "comments": 108, "created": "2026-12-11T22:04:24Z"}
query: claude code

A lot of enterprises, startups and individuals are building their own version of a software factory. Everyone is re-inventing their own ticket to code system with more or less success. Why doesn’t Anthropic release a software factory subscription? For example a cloud or maybe even local tool that product managers, engineering manager and engineers can use collaboratively to automate the engineering process? They must be working on something like this and they could win a lot of people over. Most companies are already bought into Claude Code with access to all of their data. Subscribing to the Claude Factory would be an easy upsell if it works well enough.
comment (maxrev17): They could, and it would use up shit loads of tokens. But it doesn’t work. That’s why. If it did they’d have built and shipped one.
comment (proc0): We don't know what the architecture of their "models" is. I'm sure there is an underlying model that they call Claude but do we know how they expose it, i.e. with what harness or surrounding software? I would assume they are using more sophisticated things than factories.
comment (rf15): Because this whole LLM stuff is amazing but does not work as good as they advertise.

## 14. [github] Jaksenc/icon-design: One icon skill for Claude Code, Codex, and Cursor. Match your app's icons or draw crisp custom sets from scratch.
key: gh:jaksenc/icon-design
url: https://github.com/Jaksenc/icon-design
meta: {"stars": 639, "created": "2026-12-09", "pushed": "2026-12-09", "language": "Python", "topics": ["agent-skills", "claude-code-plugin", "codex-plugin", "cursor-plugin", "design-systems", "icon-design", "svg"]}
query: claude-code created:>{since} stars:>20

# Icon Design

A single skill for working with product icons in Claude Code, Codex, and Cursor.

Ask your agent to match the icons your app already uses, fix an off-center toolbar icon, audit a folder of SVGs, or draw a fresh set from scratch. It checks the result beside text at UI sizes on light and dark backgrounds before handing it back.

*20 original icons drawn from a one-word-per-icon prompt: 16 px at 1.25 px stroke, 24 px at 1.5 px stroke, and optical filled variants.*

## Install

### Quick install (Claude Code, Codex, Cursor, and more)

```bash
npx skills add Jaksenc/icon-design -g
```

Drop `-g` if you only want it in the current project.

### Cursor (no terminal needed)

Open **Settings → Plugins**, paste `https://github.com/Jaksenc/icon-design`, and click **Install**.

 
 More install options (Claude Code plugin, Codex plugin, Cursor CLI, local checkout) 

#### Claude Code

Inside Claude Code (2.1.275+):

```text
/plugin install icon-design --marketplace Jaksenc/icon-design
```

From a terminal (2.1.292+):

```bash
claude plugin install icon-design --marketplace Jaksenc/icon-design
```

Older versions:

```bash
claude plugin marketplace add Jaksenc/icon-design
claude plugin install icon-design@icon-design
```

[Claude Code plugin docs](https://code.claude.com/docs/en/plugins/install#add-a-marketplace-and-install-in-one-command)

#### Codex

```bash
codex plugin marketplace add Jaksenc/icon-design
codex plugin add icon-design@icon-design
```

[Codex plugin docs](https://learn.chatgpt.com/docs/developer-commands?surface=cli#codex-plugin)

#### Cursor CLI and Teams

- **Cursor Agent CLI**: run `agent plugin marketplace add https://github.com/Jaksenc/icon-design.git`, open `/plugin`, switch to **Marketplace**, and install **Icon Design**.
- **Teams and Enterprise**: import `https://github.com/Jaksenc/icon-design` under **Dashboard → Plugins & MCPs → Team Marketplaces**.

#### Agent Plugins 1.0.0 and local checkout

Point your client at the [root manifest](plugin.json), or run from a local clone:

| Client | Local setup |
| --- | --- |
| Claude Code | `claude --plugin-dir .` |
| Codex | `codex plugin marketplace add .` then `codex plugin add icon-design@icon-design` |
| Cursor | Copy to `~/.cursor/plugins/local/icon-design`, or run `agent --plugin-dir .` |

 

## What to ask

Once installed, just describe what you need in plain English. The skill triggers automatically.

**In an existing codebase** (Lucide, Heroicons, Radix, Material Symbols, SF Symbols, Phosphor, or custom SVGs):

- *"Add a custom icon for shift handoff that matches our Lucide icons."*
- *"Why does the play icon in this toolbar look off-center? Fix it."*
- *"Audit `src/icons` for dark-mode bugs, opaque white cutouts, and stroke mismatches."*
- *"Pick a clearer icon for 'share externally' from our current library."*

**Starting from scratch:**

- *"Draw 16 px and 24 px icons for Home, Copy, Save, and Archive."*
- *"Create filled active states for these sidebar icons that match the outline weight."*
- *"Turn this sketch into a clean SVG that fits our icon rules."*

## How it works

1. **Checks your app first.** Before drawing anything, it inspects your icon package, wrapper component, and neighbor SVGs. It reuses what already exists and matches the rendered stroke width when you need a custom gap filled.
2. **Uses a clean default when starting fresh.** With no host set to match, it defaults to quiet geometric strokes (`1.25 px` on 16 px Masters, `1.5 px` on 24 px 
