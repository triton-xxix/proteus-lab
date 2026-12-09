# Harvest brief, 2026-12-09

14 items shortlisted from 498 candidates (387 dropped as already seen, 11 carry a vault verdict on the vendor).

## 1. [vault] split-screen previz vs final reveal format
key: vault:2026-12-03:split-screen-previz-vs-final-reveal-format
url: https://www.instagram.com/reel/Dgc3UFTBILT/
meta: {"vault_status": "open", "kind": "service", "subject": "swahshots: Blender previz vs AI final split-screen reel", "date": "2026-12-03", "where": "TRITON-CORE/Research/links/2026-12-03-swahshots-blender-vs-final-render.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: cheap proof-of-craft reel for Neptune or LBB once previz is running

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) NOTE, light: same Blender-previz-into-AI-video route as the 18 Oct entry; the split-screen reveal with comment-for-process is the only new part Write-up: `TRITON-CORE/Research/links/2026-12-03-swahshots-blender-vs-final-render.md` Link: https://www.instagram.com/reel/Dgc3UFTBILT/

## 2. [hn] Show HN: Frostbyte – A lightweight Linear alternative for you and Claude Code
key: hn:50802246
url: https://getfrostbyte.dev/?via=hn
discussion: https://news.ycombinator.com/item?id=50802246
meta: {"points": 56, "comments": 38, "created": "2026-12-07T23:38:36Z"}
query: claude code

Hi HN! I'm Thomas. I've been triyng to build and plan apps since I was 13 (I'm 22 now). I've tried using Trello, Notion, Linear and a few other tools, but none of them have really helped me turn my thoughts into something real. So, for the last 12 months I've been building Frostbyte to solve my own problem. Most of my code now is written by Claude or Codex. Last year, I kept my plan/vision in local markdown files that were stored in the repo. This worked for a while, but it got confusing for me rather quickly. I couldn't easily corrolate my plan to any product feedback, and I needed something more visual that would update as I worked (I need to review whatever the agent is doing). Frostbyte is a leaner take on Linear and Jira, where your agent works from and manages the product plan alongisde you and anyone else in your team. It connects via MCP, with plugins for Claude Code, Codex, Cursor and other agents. At the start of a session the agent reads any active task, the active release currently in development and any decisions it's made along the way, and update's them as it goes. The biggest improvment I've found over the other platforms is the less complicated approach. I never used most of the features the big tools offer, so Frostbyte railroads you into the three things I think are the most important: - Getting ideas out of my head and into a more detailed plan before I forget them - Planning work in releases, so the first version and any that follow only have what they ne
comment (dolebirchwood): Cool ad. But we can all just build our own now.
comment (nonethewiser): Reusing software is so 2025
comment (MattDamonSpace): Best of luck. Everyone’s saying “roll your own” but we have no idea what 3/4/5 yrs out looks like, who knows?

## 3. [github] QwinkleTee/fastsh: Fast native Windows 10/11 command runner, smart web distiller, and MCP server in a standalone Rust .exe
key: gh:qwinkletee/fastsh
url: https://github.com/QwinkleTee/fastsh
meta: {"stars": 1566, "created": "2026-12-06", "pushed": "2026-12-09", "language": "Rust", "topics": []}
query: mcp server created:>{since} stars:>30

# fastsh

**Run AI coding agents on Windows at Linux speed — in one standalone `.exe`.**

---

## Why AI Agents Are Slow on Windows

AI coding agents are significantly slower on Windows than on Linux for two direct technical reasons:

1. **Every command starts a new shell process.** Each tool call launches a new PowerShell or Git Bash process from scratch. OS process creation, Windows Defender scanning, and shell startup add **~150 ms+** of delay before any command executes, repeated for every single command.
2. **Agents keep waiting after a command finishes.** Even when a command completes in milliseconds, if a spawned background process leaves stdout or stderr open, the agent does not receive an EOF signal. It waits until the shell hits its maximum timeout and closes (`25–60 s`).

## How `fastsh` Fixes These Problems

Instead of spawning a new Windows shell for every tool call, your AI agent sends its commands to a single already-running program: **`fastsh`**. Because `fastsh` stays open from the start, per-command shell startup is eliminated completely, and the agent is notified the instant each command finishes with its output ready — eliminating `25–60 s` pipe-hang stalls and seconds of repeated startup delay per task.

- **59 built-in commands provided:** Common developer tools (`rg`, `fd`, `awk`, `jq`, `sed`, `diff`, `outline`, `slice`, `date`, `hostname`, `whoami`, `printenv`, `time`, `fetch`, …) execute directly inside `fastsh` with a live-invalidated **64 MB RAM cache** — zero child processes spawned. For example, `outline --match 'fn run_' src` lists matching Rust function declarations with their paths and line numbers.
- **Instant command/tool completion:** As soon as a command exits, `fastsh` returns its output to the agent immediately. If an external command leaves background child pipes open, `fastsh` closes those handles after **150 ms** instead of waiting out a `25–60 s` timeout.
- **Parallel batch execution:** Agents can send **10–15 independent commands in a single `run_batch` call**, returning all results together instead of spawning a shell per command and avoiding extra LLM round-trips.
- **Lower cost per task with `smart_digest`:** Suppose an agent only needs Chapter 6 of a research paper. Stock web fetches pull the entire page, exceed the inline cutoff (`10 KB` in Antigravity), write to a temp output file, and force the agent to read through it across multiple follow-up calls. `fastsh` returns a compact structural map under `8.8 KB` inline so the agent reads the exact section it needs directly.

*Recorded side-by-side runs of the same 22-check Windows 11 benchmark, sped up to ~10 s: Antigravity drops from 61.5 s to 28.7 s wall time (38.0 s → 2.0 s tools), and the Claude Code app drops from 32.7 s to 19.6 s wall time (12.5 s → 0.72 s tools).*

---

## It's.. Really Really Fast. Take a look at the benchmarks.

### 1. Command & Microprocess Speed (up to ~3,730× faster)

*50 mixed micro-commands (`echo`, `pwd`, `basename`, `dirname`, `test`, `true`, `hostname`, `whoami`, `date`, `$(( ))` × 5): Stock PowerShell 5.1 runs first at `1×` real time (`6.34 s` total, `126.7 ms/cmd` avg), then `fastsh` sweeps all 50 built-ins in **`1.70 ms`** (`0.034 ms/cmd` avg, shown in `2,000×` slow-mo → **`~3,730× faster`**; `8.03 ms` / `789×` across 50 separate sequential MCP `run` calls).*

*Live Windows 11 run across 6 real-world workloads (`7,134`-file `django/django`, `60k`-line logs, `outline --match`, and `worker_boot.py`): **`176×

## 4. [arxiv] TWMI-Bench: Benchmarking Active Visual Agents across Multiple Images
key: arxiv:2612.13699
url: https://arxiv.org/abs/2612.13699
meta: {"published": "2026-12-08", "authors": ["Xiaoyu Liu", "Yongdong Luo", "Yuhao Chen", "YiFan Zhang"], "categories": ["cs.CV"]}
query: all:"language model" AND all:agent AND all:tool

Multimodal large language models are evolving from passive visual perceivers into active visual agents that transform images with tools or code, a paradigm known as Think-with-Images (TWI). However, existing evaluations largely center on a single focal image, use small fixed tool inventories, and provide rigid process supervision, leaving coordinated visual operations across images largely untested. We introduce TWMI-Bench, a benchmark for Think-with-Multiple-Images (TWMI). It contains 1,349 human-verified tasks across eight capability categories, stratified by three difficulty levels and strong versus weak inter-image dependencies. We evaluate ten representative MLLMs under four protocols: Direct, Tool, Tool Search, and Code. The tool-based protocols expose 61 single- and multi-image visual tools. Beyond final-answer accuracy, our flexible process-level evaluation measures trajectory intent, step correctness, and tool-use efficiency while accommodating equivalent operations and valid execution orders. Results reveal a substantial capability gap: the strongest model reaches only 62.86% accuracy, while specialized TWI models remain below 29%. Tool access is not uniformly beneficial, improving GPT-5.4 Thinking by 11.16 percentage points but reducing Thyme by 4.92 points. Moreover, most models severely underuse multi-image tools relative to expert trajectories, and higher-quality trajectories consistently align with better final-answer accuracy. Together, these findings show that effective TWMI depends not on tool access alone, but on an agent's ability to select and coordinate appropriate visual operations across images. Code is available at https://github.com/lxysl/TWMI-Bench.

## 5. [youtube] How AI Agent Memory Works: MemGPT & Memory Types | Stanford CS329Z Lecture 7 with Michael Ryan
key: yt:qh5tP6PBZ6U
url: https://www.youtube.com/watch?v=qh5tP6PBZ6U
meta: {"channel": "Stanford Online", "rank": 3, "duration_min": 78}
query: agent memory architecture explained

# How AI Agent Memory Works: MemGPT & Memory Types | Stanford CS329Z Lecture 7 with Michael Ryan
# Stanford Online
# https://www.youtube.com/watch?v=qh5tP6PBZ6U

[00:05] Today's lecture is on agent memory architectures, which should be an exciting subject because many people have been asking me about memory, and I think a few people are working on projects related to it. All right. So we're going to talk about agent memory today. So I have some motivating examples here. First comes from this Andon Labs' Luna agent, which was running a company and had written all these policies about how to handle different situations. And so you could see they have an employee handbook that this agent had generated about what to do when an employee is late.
[00:38] And then you could see when it's actually deployed. This is somewhere in the memory of the agent. And the employee says, I'm running late like 45 minutes late or something like that. And the Luna agent just says, no problem at all, just get here. And apparently, they claim that this happened many, many, many times and it never gave them any warnings or any of these things. So sometimes the memory is not always accessed. And maybe comedic example that we've presented in lecture before is somebody had written-- well, I guess it wasn't very comedic to this person. But it said, "Check this inbox and suggest what I should
[01:11] archive and delete." The inbox was so long it got compacted and the agent forgot that they were supposed to check and suggest, and instead just started deleting all their emails. So memory is pretty essential for long running multi-session agents. And today we're going to introduce some types of agent memory and a few concrete agent memory architectures for you to build on top of. So the learning objectives for today are to recognize the importance of memory in multi-session user-facing agent systems, differentiate architectures for agent memory
[01:43] based on various design patterns, and identify some ongoing challenges with memory. And the way we're going to go about this. This is our overview for today. First, I'm going to start by motivating agent memory a little bit more than just those two examples. We're going to review types of agent memory, which Diyi covered in the very first lecture overview of the class. But we're going to go in a bit more depth today. Then we're going to talk for most of the class on a few agent memory architecture patterns. So I believe we have four that we're going to cover. And then I have some benchmarks that
[02:15] are used to evaluate agent memory commonly. And so I'll talk through how those were constructed and what has gone into those benchmarks. And finally, we'll conclude with some challenges and open problems, which maybe will also help as you're thinking about how you're going to implement memory for your projects. So any questions about the lecture today? Cool. If no questions, then I will move on to motivating agent memory. So I'm going to motivate this in two ways. Examples of some problems without memory, and then some
[02:48] reasons why memory helps us out. So first of all, some problems when we don't have memory. First of all, there's lots of these three things. There's loss of procedure. So every time you're interacting with the agent, you have to reinstruct it on what to do if you don't have memory. So let's say you're working with your coding agent implementing some project, and you have some script that you need to r
[transcript continues in field-notes/staging/qh5tP6PBZ6U.txt]

## 6. [awesome] aklofas/kicad-happy (new in awesome-claude-code)
key: gh:aklofas/kicad-happy
url: https://github.com/aklofas/kicad-happy
meta: {"list": "awesome-claude-code", "stars": 1970, "created": "2026-03-09", "language": "Python", "description": "AI coding agent skills for KiCad electronics design. Works with Claude Code and OpenAI Codex. Analyze schematics, review PCB layouts, EMC pre-compliance, SPICE simulation, download datasheets, source components, and prep boards for fabrication."}
query: awesome-claude-code
SEEN: the vault already judged this vendor (vault: tools and repos). Record the mechanism only if it is new; do not re-judge the vendor.

# ⚡ kicad-happy

[](https://github.com/aklofas/kicad-happy/actions/workflows/ci.yml)
[](https://www.python.org/)
[](LICENSE)
[](https://github.com/joanbono/awesome-kicad)

AI-powered design review for KiCad. Analyzes schematics, PCB layouts, and Gerbers. Catches real bugs before you order boards.

Works with **[Claude Code](https://docs.anthropic.com/en/docs/claude-code)**, **[OpenAI Codex](https://github.com/openai/codex)**, **[GitHub Copilot CLI](https://docs.github.com/en/copilot)**, **[Google Antigravity](https://antigravity.google)**, and **[opencode](https://github.com/sst/opencode)**, as a **GitHub Action** for automated PR reviews, or as standalone Python scripts you can run anywhere.

These skills turn your AI coding agent into a full-fledged electronics design assistant that understands your KiCad projects at a deep level: parses schematics and PCB layouts into structured data, cross-references component values against datasheets, detects common design errors, and walks you through the full prototype-to-production workflow.

## 🔬 What it looks like in practice

Point your agent at a KiCad project and it does the rest — parses your schematic and PCB files, traces the nets, computes rail voltages from the feedback dividers it finds, and tells you what's wrong before you spend money on boards.

> "Analyze my KiCad project at `hardware/rev2/`"

Here's a condensed example from an open-source robot controller board. The agent found all of this automatically:

**It builds your power tree** — tracing each regulator it recognises from input to load, computing output voltages from feedback dividers:

```
VBUS (USB-C / battery input, fused)
├── AP63357 buck (500kHz switching) → 5V
│   └── Feedback: R8/R9 ratio=0.155 → Vout=3.87V
│       Power dissipation: ~0.15W (85% efficiency assumed)
└── RT9080-3.3 LDO → 3.3V
    └── Decoupling: 16 caps, 10.8µF total
```

**It identifies subcircuits** — not just passives, but the functional blocks and how they connect:

| Subcircuit  | Details                                                                                       |
| ----------- | --------------------------------------------------------------------------------------------- |
| Motor drive | 9x P-MOSFET switches (DMG2305UX), transistor-driven H-bridges                                |
| Filters     | RC signal conditioning at 16Hz, 169Hz, and 1.03kHz (input filtering and debounce)             |
| Lighting    | WS2812B addressable LED chain on GPIO, 60mA estimated draw                                    |
| Sensors     | Onboard sensor interface, crystal oscillator with load cap validation                         |
| Protection  | ESD clamp on USB D+/D-, dual input fuses (0.75A signal, 2.5A motor)                          |

**It audits connectors for ESD protection** — and flags the ones that are exposed:

```
ESD coverage: 19 connectors audited

  USB-C:     ESD clamp on D+/D-  ✓ (partial — 13 signal pins per ground ⚠️)
  Fuse F1:   2.5A motor input  ✓
  Fuse F2:   0.75A signal input  ✓
  ⚠️ 6-pin header:    no protection (exposed signals)
  ⚠️ Motor outputs:   no protection (exposed to back-EMF)
  ⚠️ Servo connectors: no protection (exposed signals)
  ⚠️ Sensor port:     no protection
  ... 19 of 19 connectors have coverage gaps
```

**It validates your passive networks** — computing actual circuit behavior from component values:

| Detection | Components | Computed Value | What It Means |
|-----------|-----------|---------------|-----

## 7. [vault] free preview before payment for an AI product with near-zero cost
key: vault:2026-11-27:free-preview-before-payment-for-an-ai-product-with-near-zero
url: https://www.youtube.com/watch?v=GsfaPlYgu-0
meta: {"vault_status": "open", "kind": "idea", "subject": "Unique Song: AI personalised song store teardown (THE ECOM KING)", "date": "2026-11-27", "where": "TRITON-CORE/Research/links/2026-11-27-ecom-king-unique-song-ai-digital-product.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: six-minute preview with countdown, then the paid version

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (idea) Interesting mechanism, outside our lane. Free preview plus high-AOV upsells fund thousands of ad variants. Revenue figures are ad-spy estimates. Write-up: `TRITON-CORE/Research/links/2026-11-27-ecom-king-unique-song-ai-digital-product.md` Link: https://www.youtube.com/watch?v=GsfaPlYgu-0

## 8. [hn] Show HN: Minimail – A Gmail client for multiple accounts and AI agents
key: hn:50807502
url: https://github.com/riseandignite/minimail
discussion: https://news.ycombinator.com/item?id=50807502
meta: {"points": 50, "comments": 29, "created": "2026-12-08T12:47:36Z"}
query: claude code

I have multiple Gmail accounts and got tired of Spark upselling me AI features. So I decided to build my own email client. It runs locally, uses my Claude Code subscription and connects to Claude/Codex when I need them. It's free and open source. How I use it: 1. All my Gmail accounts sit in one inbox 2. From time to time I ask Claude or Codex to read, draft or send something over MCP 3. Claude CLI does summaries, tags, drafts and auto-spam 4. Unsubscribe from promotions and marketing email in one click, snooze things, view mail as plain text and keep images off, so senders don't know I opened it What it can't, yet: 1. It's local, so no mobile support 2. Gmail only 3. No local models support. AI features use Claude CLI, so that text goes to Anthropic You can run a quick demo without connecting anything: "bun i && bun run demo". If you want to use it after, you have to create a Google Cloud OAuth client to connect Gmail, takes under 5 minutes. I know that many spend hours in email every day and want to optimize/automate different things. I see Minimail as a primitive or starting point for others to build on. So fork it and tell your Claude/Codex what you wish your Gmail would do. Any feedback is welcome.
comment (flowerlad): Add the ability to reply to emails via your own custom domain. Gmail has that feature but Google is taking it away starting Jan. Add ability compose a reply in markdown, then you convert to HTML when sending. Add ability to use AI (user supplies API key) to fix grammar mistakes while staying close to the original.
comment (gokulakrishnanj): unsubscribing from marketing emails across all accounts is by far the best feature
comment (pjerem): Sorry someone have to ask and I’ll do : I don’t get why it’s Gmail only. Looks like it would have been easier to just support smtp/imap. What is Gmail specific in this app ?

## 9. [github] EL4CTEO/rust-blender-mcp: Blender MCP, in Rust. 20x faster tool calls.
key: gh:el4cteo/rust-blender-mcp
url: https://github.com/EL4CTEO/rust-blender-mcp
meta: {"stars": 1152, "created": "2026-12-03", "pushed": "2026-12-08", "language": "Rust", "topics": ["3d", "3d-modeling", "ai-agents", "blender", "blender-addon", "claude", "claude-code", "gamedev"]}
query: claude-code created:>{since} stars:>20

Blender MCP, in Rust. 30x faster tool calls.  

 
     
     
     
   
   
 

- **21 typed tools** for modelling, materials, UVs, baking, animation, rendering and export, so the model rarely has to write Python. `batch` runs up to 200 of them in one round trip, all or nothing.
- **Every change is a transaction**: one undo step, a diff of the scene in the reply, and a rollback if it fails.
- **It renders**: any pass, several cameras or saved viewpoints into one folder, in the background with progress and cancel, and every output checked before it counts.
- **It can see**: one image with labelled angles, the camera, the viewport, wireframe, clay, face orientation, material or UV diagnostics, a zoomed crop, a texture, or a difference between two images.
- **Safe by default**: Python runs under a guarded policy, or not at all with `--exec off`.
- Windows, Linux and macOS. Blender 4.2 or newer.

## Speed

   

Measured against [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender) 2.4.1 with both servers on the same Blender 5.3 (Windows 11). Reproduce it with [`docs/bench.mjs`](docs/bench.mjs); the chart is drawn by [`docs/speed_chart.py`](docs/speed_chart.py). Startup, scripts, scene reads and building were re-measured for this release on a headless Blender; the screenshot and Python server rows are from the earlier run.

## Install

Rust Blender MCP works best with the latest stable Blender release.

```sh
npm install -g @el4cteo/rust-blender-mcp   # or: cargo install rust-blender-mcp
rust-blender-mcp install                   # adds the extension to Blender
claude mcp add --scope user blender -- rust-blender-mcp
```

Any other client: `{"mcpServers": {"blender": {"command": "rust-blender-mcp"}}}`.

Open Blender and ask for something. `rust-blender-mcp doctor` checks the whole chain.
In Blender, open the 3D Viewport sidebar with **N** and select **MCP** to see
the bridge status, connected clients, and Blender PID.

## Tools

| | |
|---|---|
| See | `scene` `inspect` (datablocks, the Blender API, mesh data) `look` `measure` (distances, rays, sections and mesh checks) |
| Build | `object` `modifier` `mesh_edit` (and raw geometry) `set` |
| Shade | `material` `nodes` `uv` `bake` `assets` (Poly Haven) |
| Animate and render | `animate` `stage` `render` |
| Files and sessions | `file` (open, save, export, import, validate) `undo` `session` |
| Anything else | `exec` (Python, as a transaction) `batch` (many calls, one undo step) |

Also four prompts (`game_asset`, `product_render`, `print_ready`, `review_scene`) and three resources (`blender://scene`, `blender://file`, `blender://instances`).

## Options

| Flag | Env | |
|---|---|---|
| `--exec off\|guarded\|full` | `BMCP_EXEC` | What scripts may do (default `guarded`) |
| `--read-only` | `BMCP_READ_ONLY` | Refuse anything that changes the scene or writes files |
| `--blender  ` | `BLENDER_PATH` | Blender executable to use |
| `--pid  ` | | Talk only to this Blender process |
| `--factory-startup` | `BMCP_FACTORY_STARTUP` | Start the Blenders this server launches without user add-ons or startup file |
| `--connect  ` | `BMCP_CONNECT` | Talk to a remote bridge over TCP instead of local instances |
| `--token  ` | `BMCP_TOKEN` | Token of that remote bridge (the `token` field of its instance file) |
| `--tcp-listen  ` | `BMCP_TCP_LISTEN` | Make launched Blenders also listen on TCP (port 0 picks a free one) |

### Remote Blender

The bridge only listens on a local socket unless Blender sta

## 10. [arxiv] Rethinking LLM-based Web Vulnerability Scanning with Bounded Agency
key: arxiv:2612.13578
url: https://arxiv.org/abs/2612.13578
meta: {"published": "2026-12-08", "authors": ["Gianluca De Stefano", "Aleksei Stafeev", "Prerak Mittal", "Tim Recktenwald"], "categories": ["cs.CR"]}
query: all:"language model" AND all:agent AND all:tool

A web vulnerability scanner cannot find flaws in functionality it never visits. In today's web applications, much of the security-critical behavior sits behind multi-step, state-dependent interactions that automated tools fail to navigate reliably, as traditional crawling strategies frequently break down on them. Large language models can reason about what a particular application does and how it is meant to be used, but turning that ability into a working scanner means tying such reasoning together across three tasks: finding workflows, recovering when their execution fails, and testing for vulnerabilities in a state-aware manner. We introduce Scannolo, an LLM-driven scanner built around application workflows, designed to deliberately limit the model's autonomy. LLM-based components are consulted only for judgments that depend on application semantics, whereas orchestration of the scan as a whole stays in explicit control logic. One component proposes workflows the application supports, a second chooses the browser actions needed to carry them out, and a third judges the outcome of each execution. A central scan loop combines their decisions and handles scheduling, state management, recovery, execution trace recording, and vulnerability testing. Our evaluation compares Scannolo with 10 classical scanners drawn from commercial, open-source, and academic sources, as well as two agentic penetration-testing tools, on 17 instances of 8 real-world web applications. Scannolo explores more thoroughly than every competitor: it places first in both code and form coverage on 11 instances, reaches more known vulnerable endpoints than any other tool, and finds 24.62% more unique forms than the runner-up. Of the 73 confirmed true positives reported across all scanners, Scannolo accounts for 49; 13 of these are previously unknown vulnerabilities, and 34 were detected by no other tool.

## 11. [youtube] Streamlit Explained: Build Data Apps in Plain Python (Open Source)
key: yt:Hn_Udo13HHI
url: https://www.youtube.com/watch?v=Hn_Udo13HHI
meta: {"channel": "Ilm Initiative", "rank": 3, "duration_min": 1}
query: open data uk api project

# Streamlit Explained: Build Data Apps in Plain Python (Open Source)
# Ilm Initiative
# https://www.youtube.com/watch?v=Hn_Udo13HHI

[00:00] You have a model, a spreadsheet, or a pile of data, and turning it into an app means learning a whole front-end stack. What if plain Python was enough? How many dashboards did you give up on because of the web code? And do you want people to adjust the numbers themselves? This is Streamlit, a free open-source Apache licensed Python framework with over 46,000 stars on GitHub. Each app is plain Python written by you or your coding agent with no separate front end or API layer. You save it as a file and run streamlit run on it. It is made for data. You can hand a pandas data frame
[00:34] straight to a table or chart. Wrap a section in a fragment so only that part reruns and cached queries can refresh in the background. The readme list dashboards, forecasting apps with what if sliders and workflow apps with editable tables and forms. It also names AI chat apps and ML modtos. A towel to install run pip install streamlit. The Redmi also offers a command called streamlit skills which installs skills for plot code and agents that read the shared agent skills folder. On honest note, the readme says Streamlit has paused accepting pull requests from
[01:08] outside its maintainer team. You can still report bugs and request features. So, can plain Python become a data app? Yes, Streamlit gives you the interface state and caching without a separate front end. Now your turn. What data would you turn into an app first? Tell me in the comments. That's it for today. If you enjoyed this, take a peek at the links below. We would love to see you there.

## 12. [awesome] christian-katzmann/app-it (new in awesome-claude-code)
key: gh:christian-katzmann/app-it
url: https://github.com/christian-katzmann/app-it
meta: {"list": "awesome-claude-code", "stars": 219, "created": "2026-05-30", "language": "Shell", "description": "Turn your local web projects into Mac apps you can launch from the Dock, with their own window, name and icon."}
query: awesome-claude-code
SEEN: the vault already judged this vendor (vault: tools and repos). Record the mechanism only if it is new; do not re-judge the vendor.

# app-it

[](docs/APP-IT-COMPATIBLE.md)

Turn a local web project — or any hosted web app — into a macOS Dock-launchable `.app` bundle — a native window, its own Dock icon, and clean start/stop — **without Electron, Tauri, or a rewrite.**

> **Unofficial community project** — not affiliated with, endorsed by, or sponsored by Anthropic or OpenAI. "Claude Code" and "Codex" are their respective owners' marks, named here only to say which assistants app-it plugs into. This is an independent open-source tool built by one developer.

*A real `app-it` build, in motion. `Fjord` is an ordinary local web project (`node server.js`); app-it turns it into a native macOS app — double-click launches it, the window opens with its own Dock icon, and ⌘Q quits the app **and** frees the dev-server port. The actual generated app, not a mockup.*

**Status** — Working, in daily use. The launcher templates are battle-tested across 12+ real projects; `v0.1.0` is the first standalone, marketplace-installable release. macOS only, by design.

**Windows beta** — macOS is in daily use; Windows is an early beta, now with its first real-hardware fixes but still needing more. A complete sibling plugin (`plugins/app-it-windows/`), gated by a required `windows-latest` CI job (build · PowerShell lint · manifest parse · icon round-trip), mirrors the macOS contract with Windows primitives. The author runs only macOS, so for a long time it had never touched real Windows hardware; that changed with [#8](https://github.com/Christian-Katzmann/app-it/pull/8), the first run on an actual Windows machine, and a run of fixes since — a real start, not a finish line. If you're on Windows and want to help harden it, the doorway is [docs/WINDOWS.md](docs/WINDOWS.md).

**Local-first** — app-it reads your project *on your machine* to choose a launcher strategy. It uploads nothing, runs no telemetry, adds no runtime dependencies, and never touches your business-logic source. The only thing it produces is an `.app` on your own Dock. For a hosted web app — a published Claude Artifact, a deployed dashboard, an internal tool — the supported networked path is explicit: wrap the hosted URL so the host handles login and keeps usage on each user's own account. See [Privacy](PRIVACY.md) and [Terms](TERMS.md) for the plain-language policy.

`app-it` is an assistant-agnostic plugin/skill. It works with **Claude Code** and **Codex**, and builds a small, repeatable launcher around an existing local project or hosted web app so that double-clicking starts the right runtime, opens a native window, keeps the Dock icon as *your* app, and cleans up when you quit.

## What app-it is not

- **Not Electron, Tauri, or a native rewrite.** It wraps your existing dev setup; it doesn't replace it, migrate it, or add a bundler to your dependency tree.
- **Not a general signed distribution system.** No notarization, no App Store, no auto-update, no installer. A wrapper around a hosted web app is self-contained enough to zip and share, but it is still an ad-hoc-signed local bundle; recipients must trust the bundle and sign in with their own account.
- **Not cross-platform.** macOS only — and on purpose. Windows is a genuinely different problem (WebView2, `.lnk`, `.ico`, SmartScreen), so it belongs in a separate plugin rather than a blurred promise. See [Compatibility](docs/COMPATIBILITY.md).
- **Not a hosted service.** Nothing runs in the cloud and there is no live demo to visit — the proof is the apps on your own Doc

## 13. [vault] audit-scored lead finder by trade and city with an evidence view
key: vault:2026-11-27:audit-scored-lead-finder-by-trade-and-city-with-an-evidence-
url: https://www.youtube.com/watch?v=TTRwwaH_6DQ
meta: {"vault_status": "open", "kind": "service", "subject": "Vendasta interview: Mark Huffman's automated lead-to-onboarding machine ($600/month clients)", "date": "2026-11-27", "where": "TRITON-CORE/Research/links/2026-11-27-vendasta-huffman-lead-machine.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: discover 100 businesses, score what is broken (SEO, AI visibility, tracking, reviews), pitch the findings

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) Strong mechanism, partly a Vendasta ad. The valuable piece is prospect audit plus ready-made preview site as the outreach, and AI agents handling onboarding. Needs a UK PECR check before any bulk email. Write-up: `TRITON-CORE/Research/links/2026-11-27-vendasta-huffman-lead-machine.md` Link: https://www.youtube.com/watch?v=TTRwwaH_6DQ

## 14. [hn] Show HN: Free Bank Money – how I earned $8300 opening US bank accounts
key: hn:50795469
url: https://freebankmoney.com/
discussion: https://news.ycombinator.com/item?id=50795469
meta: {"points": 32, "comments": 18, "created": "2026-12-07T14:14:01Z"}
query: car data

Hi HN, I've made $8,300 in bank bonuses by opening checking and savings accounts. I built Free Bank Money ( https://freebankmoney.com ) because I was tired of sites that rank offers by affiliate payout, showing me promotions I wasn't actually eligible for, and keeping track of everything in a spreadsheet. It is the most comprehensive list of bank bonuses anywhere, more than any other website: 102 live bonuses from 48 banks and credit unions, 73 checking and 29 savings. We scan 124 banks weekly to find you the best promotion for you. No credit cards or APY-only promos. No impact to your credit, other than some rare exceptions. - Filter by state, monthly direct deposit, available cash, and account type. - Ranked by fastest payout first, then bonus size. Ranking is never affected by affiliate payouts. - I read the terms and break them down for you. The site tells you which bonuses you actually qualify for, and when you can earn another bonus from a bank you already opened. - Free sign-in to track your bonuses and applications. No bank sign-ins, ever. I also wrote up what opening bank accounts does to your credit, from my own reports: 35 banks, 1 hard pull total. You'll also see the raw data of how I made $8300: https://freebankmoney.com/does-opening-a-bank-account-affect... Stack: React + Vite, Node + Express, Postgres. Email me at phil@freebankmoney.com and I'll personally help you make money from banks.
comment (jt2190): First of all: Great work! It’ll be interesting to see how sustainable (measured in dollars) this is long term. I’ve already seen discussions about mortgage rates moving a bit higher long term as most people start refinancing immediately when rates drop, unlike today where the time/effort to refinance causes many people to stay at a suboptimal rate. (The context being that the people who pay too much interest subsidize those who refinance optimally, but if most/all people refinance optimally there is no more subsidy)
comment (bob1029): > Generally no. Opening a bank account does not affect your credit score. When you apply for a checking or savings account, the bank usually checks ChexSystems, not your credit file. A ChexSystems entry is not a credit hard pull and does not change your credit score. This is false. You will wind up on the velocity rules leaderboard in their database for account opening activity. You have no clue what integrations a bank uses in the back office. Oftentimes it happens asynchronously, so you wouldn't see the problem until many days or weeks later. The credit score is just one piece of the puzzle.
comment (xnx): Often these bonuses are barely better than the opportunity cost of a high interest savings account.
