# Harvest brief, 2026-12-02

14 items shortlisted from 485 candidates (368 dropped as already seen, 7 carry a vault verdict on the vendor).

## 1. [vault] attribute-first site plan: list attributes to own and not to own before any keyword
key: vault:2026-11-27:attribute-first-site-plan-list-attributes-to-own-and-not-to-
url: https://www.youtube.com/watch?v=pySFRAi6RIM
meta: {"vault_status": "open", "kind": "idea", "subject": "Kasra Dash: topical authority built on attributes, not keyword exports", "date": "2026-11-27", "where": "TRITON-CORE/Research/links/2026-11-27-kasra-dash-topical-authority-attributes.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: from sales calls, AI overview and PAA, competitor service pages

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (idea) Good method for the SEO/AI-search work, the tool is a paid funnel but the process needs no tool. Attribute list first, filter keywords against what you sell, one in-body bridge per page. Write-up: `TRITON-CORE/Research/links/2026-11-27-kasra-dash-topical-authority-attributes.md` Link: https://www.youtube.com/watch?v=pySFRAi6RIM

## 2. [hn] People report Claude sabotages any ML-related projects/tasks
key: hn:50698797
url: https://www.reddit.com/r/ClaudeCode/comments/1y73h5x/claude_isnt_just_refusing_ml_work_anymore_people/
discussion: https://news.ycombinator.com/item?id=50698797
meta: {"points": 1112, "comments": 374, "created": "2026-11-30T12:09:28Z"}
query: claude code

comment (Applied_AI): Very suspicious, but also reading some of the claims like models 'sabotaging' their performance code or CUDA i gotta say models in general have been notoriously bad at it. But other claims are wierdly suspicious
comment (thatsabadlook): Of course they are doing this. Reason number 1 million to not surrender your capabilities to vibes and go all in on a vendor that wants to rule the world.
comment (runwithdata): I’ve seen this repeatingly, too. It claims that fine-tuning wouldn’t help when discussing options, suggesting tests of the open-weight base model against Claude to determine “if the effort is worth it” up to burning GPU time “by mistake” Hard to believe that this is coincidence.

## 3. [github] sherwinvishesh/clara: Project management for software teams that work with coding agents. The board is Markdown in your repo; people use a CLI and a web board, agents use MCP.
key: gh:sherwinvishesh/clara
url: https://github.com/sherwinvishesh/clara
meta: {"stars": 747, "created": "2026-11-26", "pushed": "2026-12-01", "language": "TypeScript", "topics": ["agile", "ai-agents", "claude-code", "cli", "codex", "coding-agents", "developer-tools", "git-worktree"]}
query: claude-code created:>{since} stars:>20

# Clara

**Jira tracks work. Clara ships it.**

Guardrails and memory for AI-written code, living in your repo.

Project management for software teams that work with coding agents. The board is a folder of
Markdown files in your repository, so there is no server, no database and no account. People
use the command line or a web board; agents use the same board over MCP, claim tickets, work
in their own git worktrees and hand their work in for review. Around the board sits a second
brain: a wiki of the project that the agents keep, linked to every ticket, document and file
of code it names.

[](https://www.npmjs.com/package/clara-ipm)
[](https://www.apache.org/licenses/LICENSE-2.0)
[](#try-it-in-ten-seconds)
[](https://sherwinvishesh.github.io/clara/docs/MCP.html)
[](#what-clara-can-and-cannot-do-on-your-machine)

**[Website](https://sherwinvishesh.github.io/clara/)** ·
**[Try the demo](#try-it-in-ten-seconds)** ·
**[Getting started](https://sherwinvishesh.github.io/clara/docs/GETTING-STARTED.html)** ·
**[Commands](https://sherwinvishesh.github.io/clara/docs/CLI.html)** ·
**[MCP tools](https://sherwinvishesh.github.io/clara/docs/MCP.html)** ·
**[Concepts](https://sherwinvishesh.github.io/clara/docs/CONCEPTS.html)** ·
**[Status](https://sherwinvishesh.github.io/clara/docs/STATUS.html)** ·
**[Contributing](CONTRIBUTING.md)**

 

[](https://sherwinvishesh.github.io/clara/docs/media/demo.mp4)

 

 

| | At a glance |
| ---: | --- |
| **1** | folder, `.clara/`, holds the whole board: tickets as Markdown, the history as an append-only log, both merged by git |
| **102** | operations in one registry, behind the command line, the web board, MCP, REST and the TypeScript library alike |
| **19** | MCP tools for agents: find the next ready ticket, claim it, read its context, ask a question, hand it in |
| **1** | second brain: notes, tickets, sprints, people, labels, your docs and the code they name, as one linked graph |
| **5** | kinds of note the brain writes by itself: a chat's summary at hand-in, a sprint's planning and its retro, a plan's phases and the day's standup |
| **7** | coding agents set up by one command, plus a custom adapter for anything with a command line |
| **7** | importers: Jira, Linear, GitHub issues, Trello, Beads, Backlog.md and Vibe Kanban |
| **0** | servers, databases, accounts or telemetry. The web board listens on 127.0.0.1 only |

## Guardrails and memory

**Guardrails.** Each agent works a ticket on a branch, in a git worktree of its own. The
board's checks must pass on the commit it hands in, and a person approves: an agent cannot move
its own work to done, change who reviews, or trust a command. Nothing a repository's config
names runs until a person on this machine has read it and said yes.

**Memory.** A chat forgets everything when it ends; the project does not. Handing a ticket in
writes a note of what the chat did, its files, its checks, the questions it asked and how they
were answered, linked to the ticket, its epic and the people. Starting a sprint writes its
planning note, closing it a retro, and `clara standup --save` the day. The next chat on related
work opens with the notes that bear on it, so no one explains the same thing twice, and git
keeps all of it.

 

 
  Contents  

- [Guardrails and memory](#guardrails-and-memory)
- [Try it in ten seconds](#try-it-in-ten-seconds)
- [The loop](#the-loop)
- [A second brain for the project](#a-second-brain-for-the-project)
- [How it compares](#how-it-compares)


## 4. [arxiv] SpatialPaw: Delegating Spatial Reasoning for Fast, Lightweight Training-Free Agents
key: arxiv:2612.02447
url: https://arxiv.org/abs/2612.02447
meta: {"published": "2026-12-01", "authors": ["Minkyeong Jeon", "Seokju Cho", "Eunju Yang", "Donghwan Shin"], "categories": ["cs.CV", "cs.AI"]}
query: all:"language model" AND all:agent AND all:tool

Multi-step spatial agents achieve strong 3D/4D reasoning by planning and writing tool-calling code across turns, yet this iterative loop incurs heavy multi-turn decoding and tool latency even on large models, and struggles on lightweight vision-language models (VLMs) due to unrecovered code errors, repeated perception calls, and misread visual outputs. We propose SpatialPaw, a training-free agentic framework that delegates 3D spatial computation from the VLM to external modules, replacing multi-turn code generation with direct answering from compact text. Given a question, the VLM selects the relevant objects, keyframes, and viewpoint, whose 3D positions and motion are then computed and summarized in a compact text graph. The VLM prefills the video, question, and text graph only once and reuses the resulting KV cache to generate multiple answers in parallel for majority voting, substantially reducing redundant computation and inference latency. Without any training, SpatialPaw generalizes across model families and backbones from 0.8B to 125B. With a 4B backbone, it ranks first across seven benchmarks, outperforming spatially fine-tuned models and training-based agents while running 2.7x-7.1x faster than training-free agents, and at 125B it achieves accuracy competitive with recent multi-step agents while running up to 10.6x faster.

## 5. [youtube] 5 Claude Code Skills With 800K+ GitHub Stars 🤯 #shorts
key: yt:bBdY_uUbpzk
url: https://www.youtube.com/watch?v=bBdY_uUbpzk
meta: {"channel": "Levine Tech Talks", "rank": 1, "duration_min": 1}
query: claude code skills workflow 2026

# 5 Claude Code Skills With 800K+ GitHub Stars 🤯 #shorts
# Levine Tech Talks
# https://www.youtube.com/watch?v=bBdY_uUbpzk

[00:00] Here are five of the most famous Claude code skills that they have over 800,000 stars together, so you essentially need to have them. At number five, we have Find Skills by Vercel. 39,000 stars but millions of installs. Tell Claude what you're building and it finds and installs the right skills for you automatically by itself. At number four, we have Claude Memory with over 117,000 stars. [music] So Claude normally forgets everything between sessions, but this skill saves what it did in the previous session and feeds [music] it into the next session. So at number three, we have one of our favorite ones,
[00:33] UI UX Pro Max with over 149,000 stars. A library full of UI styles, fonts, pairings, and UI roles so your app stops looking AI generated. At number two, we have Entropic's official skills with over 188,000 stars, [music] front and design skill creator plus Word, PDF, PowerPoint, and Excel. Everything [music] in a single package. And finally, at number one, we have Super Powers with 317,000 stars. So it makes Claude to brainstorm before touching the code, write a plan, build a small test at steps, and review
[01:07] its work after it's all done. So it's an essential [music] skills install. So if you find any value in this post, like this video to save it and subscribe for more.

## 6. [awesome] accessproofhq/accessproof-fix (new in awesome-mcp-servers)
key: gh:accessproofhq/accessproof-fix
url: https://github.com/accessproofhq/accessproof-fix
meta: {"list": "awesome-mcp-servers", "stars": 0, "created": "2026-12-01", "language": "TypeScript", "description": "Find the accessibility problems on your site and get a fix for each. CLI, GitHub Action and MCP server for coding agents, built on axe-core."}
query: awesome-mcp-servers

# AccessProof Fix

[](https://glama.ai/mcp/servers/accessproofhq/accessproof-fix)

Find the accessibility problems on your site, see the exact element and WCAG rule for each, and get a fix you or
your coding agent can apply. It runs in your terminal, in GitHub pull requests, and inside Claude Code, Cursor or any
MCP client.

It drives a real Chromium browser and checks each page with [axe-core](https://github.com/dequelabs/axe-core) against
WCAG 2.2 A and AA. Free and open source under AGPL v3.

## Quick start

```sh
npx playwright install chromium        # once, to get the browser
npx accessproof-fix scan https://your-site.com
npx accessproof-fix scan dist          # a built site folder, served on 127.0.0.1 for the scan
npx accessproof-fix scan localhost:3000
```

What you get:

```text
  CRITICAL  image-alt: Images must have alternative text (WCAG 1.1.1, level A)
    Fix: Add an `alt` attribute that says what the image shows, or `alt=""` if it is only decoration.
    * img[src$="bouquet.svg"]
       
  SERIOUS  color-contrast: Elements must meet minimum color contrast ratio thresholds (WCAG 1.4.3, level AA)
    Fix: Darken the text or lighten the background until the contrast ratio is at least 4.5 to 1 (3 to 1 for large text).
    * p:nth-child(3)
       Order before noon for same-day delivery. 
```

The command exits with 1 when it finds problems at or above `--fail-on` (serious by default), so it can gate any CI.

## In pull requests

Add `.github/workflows/accessibility.yml`:

```yaml
name: Accessibility
on: pull_request

permissions:
  contents: read
  pull-requests: write

jobs:
  accessibility:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-node@v7
        with:
          node-version: 22
      - run: npm ci
      - run: npm run build
      - uses: accessproofhq/accessproof-fix@v0
        with:
          serve: dist
          urls: |
            /
            /pricing.html
```

Each run writes the report to the job summary and keeps one comment on the pull request up to date. To scan a preview
deploy instead of a build, leave out `serve` and list full addresses in `urls`.

| Input | Default | What it does |
|---|---|---|
| `urls` | | Pages to scan, one per line or comma separated |
| `serve` | | Built site folder to serve; `urls` become paths in it |
| `fail-on` | `serious` | `critical`, `serious`, `moderate`, `minor` or `none` |
| `baseline` | | Baseline file; known problems in it do not fail the check |
| `comment` | `true` | Comment the report on the pull request |
| `github-token` | `github.token` | Token used for the comment |

On pull requests from forks the token cannot comment, so the report stays in the job summary.

## With your coding agent

The MCP server lets an agent scan, read the fixes, change your code and scan again until the page is clean.

Claude Code:

```sh
claude mcp add accessproof-fix -- npx -y accessproof-fix mcp
```

Cursor, Windsurf and other MCP clients:

```json
{
  "mcpServers": {
    "accessproof-fix": { "command": "npx", "args": ["-y", "accessproof-fix", "mcp"] }
  }
}
```

Then ask: "Scan localhost:3000 for accessibility problems and fix them."

| Tool | What it does |
|---|---|
| `scan_accessibility` | Scans up to 20 addresses, or folders and HTML files inside the project, and returns each problem with a fix |
| `explain_rule` | Explains an axe-core rule, its WCAG criterion and how to fix it |

For agents, scans run one at a time and stay ins

## 7. [vault] funded-by-someone-else AI help for local businesses
key: vault:2026-11-27:funded-by-someone-else-ai-help-for-local-businesses
url: https://www.youtube.com/watch?v=Yro4jMTJUtE
meta: {"vault_status": "open", "kind": "service", "subject": "OpenAI OpenWorks: funded local AI experts, up to $8k/month stipend (US programme)", "date": "2026-11-27", "where": "TRITON-CORE/Research/links/2026-11-27-openai-openworks-8k-stipend.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: OpenAI pays partners so the business pays nothing; look for UK equivalents run by councils, growth hubs or banks

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) Real programme per the video, but US only on both sides, so not available here. The shape (free hands-on AI help paid by a funder, community days and a monthly workshop) is the useful part. Write-up: `TRITON-CORE/Research/links/2026-11-27-openai-openworks-8k-stipend.md` Link: https://www.youtube.com/watch?v=Yro4jMTJUtE

## 8. [hn] Ask HN: Apple suspended my dev account 69 days ago and no human will respond
key: hn:50697631
url: https://news.ycombinator.com/item?id=50697631
discussion: https://news.ycombinator.com/item?id=50697631
meta: {"points": 701, "comments": 229, "created": "2026-11-30T09:28:41Z"}
query: car data

I'm an independent iOS developer. On September 22, 2026, 44 minutes after an update of my app finished processing, Apple suspended my Apple Developer Program membership. The email said my business "might involve dealing with or transacting with digital assets" because I'm "located in the Russian Federation or the Republic of Belarus". Both points are wrong: - My app shows public exchange rates (including USDT) for exchange points in Argentina. It does not hold, trade, exchange or advise on any digital assets. - I'm an Argentine citizen with residence in Argentina. My account was originally registered years ago with Russian documents, which I believe is what an automated screening flagged. The same day I sent everything Apple asked for: written confirmation, Argentine ID, tax registration, citizenship certificate. Since then: - 0 decisions, 0 explanations, 0 named contacts - a formal notice under the Developer Program License Agreement, by email and registered mail: no reply after the 14-day deadline - several support cases: only auto-replies - phone support is now "unavailable" for my account, even during business hours - a GDPR / data access request: only an auto-reply so far I'm not asking for special treatment. I'm asking Apple to look at the documents it requested and make a decision. Instead, a developer's livelihood can be switched off by an automated flag, with no human, no timeline and no way to appeal. I'm honestly very disappointed. I've built for Apple platforms fo
comment (throwa356262): Apple is the new Google. (Not to mention that Google is now the new Apple with all the Android limitations, but that's a different discussion)
comment (calin2k): any chance you are part of GRU?
comment (kotaKat): "- My app shows public exchange rates (including USDT) for exchange points in Argentina. It does not hold, trade, exchange or advise on any digital assets." Okay, but what does it do? What do any of your apps do? For all we know, you're out here murdering baby seals and not giving us all of the information we need to make an actual judgement call as to if you're a reputable developer or if you're selling crypto sludge and trying to dodge some sanctions. For all we know you're building another frontend for a sanctioned Russian bank.

## 9. [github] wrong-nebula/forma: A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server
key: gh:wrong-nebula/forma
url: https://github.com/wrong-nebula/forma
meta: {"stars": 564, "created": "2026-12-02", "pushed": "2026-12-02", "language": "Rust", "topics": ["3d", "3mf", "ai-agents", "cad", "gltf", "mcp", "rust", "step"]}
query: mcp server created:>{since} stars:>30

# Forma

**A 1.2 MB pure-Rust rewrite of headless Blender built for AI agents — 3D B-rep modeling engine, CLI, and MCP server.**

 
   
 

Forma rewrites headless Blender's 3D modeling, boolean, and studio-preview workflow from scratch in pure Rust—replacing the 953 MB desktop stack and brittle `bpy` scripting with a compact declarative pipe language (`Forma-Pipe`), semantic edge/face selectors, guaranteed-manifold CSG booleans, transactional snapshots, and a built-in zero-GPU studio renderer.

| Metric | Stock Headless Blender 5.3 (`bpy`) | **Forma** | Improvement |
|---|---:|---:|---:|
| **Cold-Start Eval + GLB Export** | 1,306.8 ms | **16.9 ms** (`5.4 ms` batch flange) | **~77×–89× faster** |
| **Completion Tokens (12-model avg)** | 294,661 total | **84,551 total** | **3.49× fewer** (up to **15.5×**) |
| **Pass Rate (12 models / 10 labs)** | 79.1% (`bpy`) | **95.5% – 100%** | **+16.4 pp** |
| **Binary / Install Footprint** | 953 MB | **1.2 MB** | **~800× smaller** |
| **Peak Memory RSS** | 223 MB | **2.16 MB** | **103× less RAM** |
| **MCP Tool Schema Budget** | — | **789 `o200k` tokens** (4 tools) | Strictly ` 
   
 

---

## For AI Agents

Forma is designed for drop-in agent use via **MCP**, **CLI**, **Agent Skills**, or **GBNF constrained decoding**:

- **LLM Agent Skill:** [`SKILL.md`](SKILL.md)
- **Machine-readable index:** [`llms.txt`](llms.txt)
- **Full agent integration guide:** [`AGENTS.md`](AGENTS.md)
- **Constrained-decoding grammar:** [`grammar/forma_pipe.gbnf`](grammar/forma_pipe.gbnf) (`forma spec --gbnf`)

### MCP Server Setup (`forma-mcp` / `npx -p forma-3d forma-3d-mcp`)

Add Forma's MCP server (4 tools: `eval`, `inspect`, `tx`, `export` — **789 `o200k` tokens** total) to any MCP client:

```json
{
  "mcpServers": {
    "forma": {
      "command": "npx",
      "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"]
    }
  }
}
```

Or invoke directly from any shell-capable agent:
```bash
forma spec                                       # ~355-token language reference
forma eval --strict --out out.glb script.forma   # transactional eval + ~100-tok spatial diff
forma render --out preview.png script.forma      # 4-view studio PNG (~4 ms, zero GPU)
forma draw --out blueprint.svg script.forma      # dimensioned vector engineering blueprint
```

---

## npm Package (`forma-3d`)

[](https://www.npmjs.com/package/forma-3d)

Install or run Forma's zero-dependency WebAssembly engine directly from npm ([**npmjs.com/package/forma-3d**](https://www.npmjs.com/package/forma-3d)) on macOS, Linux, Windows, or in JavaScript/TypeScript:

```bash
npm install forma-3d          # JS/TS ESM + WASM library + CLI + MCP server
npx -y forma-3d eval --strict --out part.glb script.forma
npx -y -p forma-3d forma-3d-mcp  # stdio MCP server
```

```js
import { evalPipe, exportMesh, renderPng } from "forma-3d";

const obs = await evalPipe(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, { strict: true });
const glb = await exportMesh(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, "glb");
const png = await renderPng(`flange = box(4, 2, 0.4) | cut(cyl(0.5, 1))`, 512);
```

---

## Benchmarks

All models were evaluated head-to-head on stock headless **Blender 5.3.0 (`bpy`)** vs **Forma (`Forma-Pipe`)** across 6 cross-category exact-dimension tasks (`flange_plate`, `pipe_tee`, `beveled_enclosure`, `hex_nut`, `subdiv_mug`, `pedestal_bowl`), verified independently with `trimesh` + `scipy` (Chamfer distance, Hausdorff-99, Generalized Winding Number Volumetric IoU, wa

## 10. [arxiv] KnowinAgent-for-RoboDojo Technical Report
key: arxiv:2612.01893
url: https://arxiv.org/abs/2612.01893
meta: {"published": "2026-12-01", "authors": ["Chunyang Zhang", "Chenxu Wang", "Yehang Zhang", "Haojian Huang"], "categories": ["cs.RO"]}
query: all:"language model" AND all:agent AND all:tool

We present KnowinAgent-for-RoboDojo (KARD), an embodied-agent harness for bimanual manipulation built around a fixed vision-language model (VLM) without demonstrations or weight updates. A coding agent controls both arms through short Python programs with immediate outcome checks, delegating fine contact alignment to a local agent under explicit step and motion limits. During scored practice, the agent edits instructions and Python helpers through interaction; cross-run review removes scene-specific coordinates and angles before freezing the skill for testing. At test time, active wrist views and calibrated 3D tools estimate object poses from RGB images alone, while stage budgets and home-return checks bound recovery. In local evaluation across 270 RoboDojo episodes (54 task variants), the RSI version of KARD with GPT-6 Astra achieves a mean score of 87.60/100 (82.8% success rate) from a median of two practice episodes and reuses standard-layout skills unmodified on 11 of 12 randomized variants. Without demonstrations, KARD also achieves 95.0% average success across 10 RoboTwin 2.0 tasks and improves the open-weight Qwen3.8-Flash-Next on RoboDojo from 31.4 to 36.8. Physical trials demonstrate online correction under grasp slip, transparent-object depth failure, and occlusion.

## 11. [youtube] 26 Free Claude Skills You Should Know 🚀
key: yt:U8cesiiA3RU
url: https://www.youtube.com/watch?v=U8cesiiA3RU
meta: {"channel": "Nomad Krishnan", "rank": 3}
query: claude code skills workflow 2026


[body unavailable: TranscriptsDisabled]

## 12. [awesome] donparalon85/memory-v.2-alpha (new in awesome-mcp-servers)
key: gh:donparalon85/memory-v.2-alpha
url: https://github.com/donparalon85/memory-v.2-alpha
meta: {"list": "awesome-mcp-servers", "stars": 0, "created": "2026-11-27", "language": "Python", "description": "Local-first long-term memory for AI agents: one SQLite file, MCP server, no cloud, offline installers."}
query: awesome-mcp-servers

# Memory v2.1

[](https://github.com/DonParalon85/memory-v.2-alpha/actions/workflows/ci.yml)
[](https://github.com/DonParalon85/memory-v.2-alpha/releases)
[](LICENSE)
[](https://www.python.org/)
[](https://glama.ai/mcp/servers/DonParalon85/memory-v.2-alpha)

**Local-first long-term memory for AI agents and long-running projects.**

Memory v2.1 stores projects, conversation branches, messages and durable facts in
a single SQLite database. It is built for people who want their agent memory to
stay on their own machine: no cloud account, no vendor lock-in, no telemetry.

> **Status:** `2.1.0-alpha.4`. The core API, MCP server, web UI and offline
> installers are working and tested. Expect rough edges; back up your database.

## Why

Long agent sessions get lost when a workspace is recreated, a model is switched,
or a chat is closed. Memory v2.1 keeps the whole branch, not just a summary:

- one project can contain dozens of branches;
- a branch can be restored with one request;
- durable facts survive across sessions;
- full-text search covers both facts and messages;
- the database is a plain SQLite file you can copy and inspect.

## Features

- **Projects → branches → messages.** One project, many conversations, shared
  logic and search.
- **Durable memories.** Facts, decisions, constraints and preferences with
  importance, confidence, status and supersede links.
- **Message provenance.** Every message keeps its original source fingerprint;
  edits create revisions instead of silently changing the archive. Soft-deleted
  messages stay recoverable and are excluded from search.
- **Large branches.** Paginated message loading, load-earlier, in-branch search
  and jump-to-message; role editing and edit history are built in.
- **Full-text search.** SQLite FTS5 plus Russian morphology (`pymorphy3`);
  search memories and messages, optionally inside one project.
- **Idempotent archive.** Re-sending the same branch appends only new messages;
  duplicates are skipped.
- **Web UI.** Projects, branches, messages, memory cards, search, triggers,
  settings and first-run onboarding. No Node.js build step.
- **MCP server.** Ten tools for Claude Desktop, Claude Code, Cursor, Cline,
  Continue, Windsurf, Zed and other MCP clients.
- **Browser extension.** Save selected text or the current page from
  Chrome/Edge/Chromium and Firefox (experimental): context menu, `mem` + Tab, or
  the toolbar popup.
- **Offline installers.** Windows and Linux packages with Python 3.12 and all
  wheels included. A visible status window/stage progress shows what is
  happening; no internet is needed during installation.
- **Local-first.** SQLite file, loopback-only by default, no cloud services.
- **Backups and diagnostics.** One-click SQLite backup API, JSON project export,
  log rotation and `/diagnostics`.

## How it compares

Memory v2 is not a vector store and not an agent framework. It is a small,
inspectable archive that an agent can query over MCP.

| | Memory v2 | Hosted memory services (mem0, Zep Cloud) | Agent frameworks (Letta) | Markdown notes (basic-memory) | Plain files |
|---|---|---|---|---|---|
| Data location | one SQLite file on your disk | vendor cloud | your server | Markdown files | anywhere |
| Account required | no | yes | no | no | no |
| MCP server | built in (7 tools) | usually separate | yes | yes | no |
| Editable history | revisions + soft delete | limited | limited | git | manual |
| Search | FTS5 + morphology | embeddings | embeddings | M

## 13. [vault] pitch AI-search ranking (GEO/AEO) to firms already buying SEO
key: vault:2026-11-27:pitch-ai-search-ranking-geo-aeo-to-firms-already-buying-seo
url: https://www.youtube.com/watch?v=jVOk8oc-a70
meta: {"vault_status": "open", "kind": "idea", "subject": "Patrick Dang: 10 Claude side hustles ranked, with first-client routes (video)", "date": "2026-11-27", "where": "TRITON-CORE/Research/links/2026-11-27-patrick-dang-10-claude-side-hustles.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: 'you are not ranking in ChatGPT', Webflow sites as target list, first client 3k a month

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (idea) A coaching-funnel video, but the per-service first-client routes are concrete. Strongest for the agency lane: sample-first pitch, signal-scored list building, AI-search (GEO/AEO) pitch. Results self-reported. Write-up: `TRITON-CORE/Research/links/2026-11-27-patrick-dang-10-claude-side-hustles.md` Link: https://www.youtube.com/watch?v=jVOk8oc-a70

## 14. [hn] Show HN: Pryzmera – Fast PDF viewer, over 1200x faster rendering than Acrobat
key: hn:50730306
url: https://pryzmera.com/
discussion: https://news.ycombinator.com/item?id=50730306
meta: {"points": 91, "comments": 36, "created": "2026-12-02T15:27:15Z"}
query: car data

In September of 2021, my father told me he was struggling to open PDFs. As part of his job, he had to view many PDFs with millions of vector paths that were generated by CAD software, and we could not find any PDF viewer that would render them at more than a few frames per second. I thought that if we simply converted those paths into triangles the GPU could just blast through them. Today, after more than 5 years and 3 iterations in 3 different languages, I would like to share with you the 3rd iteration of my PDF viewer: Named "Pryzmera", I wrote it by hand with the goal to render those CAD PDFs at interactive frame rates, and with the intention to make every feature as fast as I could possibly imagine it to be. When Pryzmera opens a document, it first starts by interpreting each page. As a page is interpreted, it generates small clipping & tessellation jobs that run in parallel. Clipping & tessellation is performed by Pryzmera's own tessellator and produces the initial geometry for the page. This geometry is then collected and jointly optimized to produce a final GPU representation that mostly consists of colored/textured triangles. The representation is completely static, which in turn makes rendering performance (FPS) almost static, even when the view changes (e.g. panning/zooming/rotating). Once the representation is uploaded to the GPU, rendering a page typically requires only 3-4 draw calls. On my machine (GTX1080/i7-5820k), Pryzmera can render my father's CAD PDFs at h
comment (maxloh): What do you use for conformance and regression testing? How much of a real-world PDF test suite can it render accurately? For a PDF viewer, fidelity matters much more than rendering speed. Imagine using it to open CAD PDFs as you suggested, only to realize a few months later that sections of some files silently failed to render, by which point the ship has sailed. Relying on a renderer maintained by a single person or even a small team carries significant risks. There are too many things that can go wrong. For example, pdf.js (which powers Firefox) uses a test suite with 1,579 files and growin
comment (p1mrx): $60 for a closed source PDF viewer, with 1 year of updates. I wish you good luck finding customers.
comment (wewewedxfgdf): Is PDF performance a problem?
