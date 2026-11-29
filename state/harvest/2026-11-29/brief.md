# Harvest brief, 2026-11-29

14 items shortlisted from 476 candidates (362 dropped as already seen, 10 carry a vault verdict on the vendor).

## 1. [vault] Agent402 free tier
key: vault:2026-11-28:agent402-free-tier
url: https://docs.google.com/document/d/1Oeeo6f3j8Rql5CMfcdV9mH4VWaR33dVQagUSY76Wx6c/edit
meta: {"vault_status": "open", "kind": "tool", "subject": "Agent402 MCP (500+ pay-per-call tools)", "date": "2026-11-28", "where": "TRITON-CORE/Research/links/2026-11-28-seb-ai-agent402-guide.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: 200+ CPU tools via one MCP, review source then test in a sandbox before any install

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (tool) NOTE: real open-source MCP, free CPU tier plus paid web/data tools; not installed, source review first Write-up: `TRITON-CORE/Research/links/2026-11-28-seb-ai-agent402-guide.md` Link: https://docs.google.com/document/d/1Oeeo6f3j8Rql5CMfcdV9mH4VWaR33dVQagUSY76Wx6c/edit

## 2. [hn] Does Task Framing Change How Claude Code Works? A Preliminary Study
key: hn:50676390
url: https://xinyadu.github.io/blog/claude-code-sabotage.html
discussion: https://news.ycombinator.com/item?id=50676390
meta: {"points": 887, "comments": 335, "created": "2026-11-28T10:37:40Z"}
query: claude code

comment (edot): Thanks for posting! How many samples did you run of each experiment? Also, I find it interesting this is Opus 5.5, whose model card does not say it will sandbag these sorts of tasks. Fable and Mythos are supposed to be the only ones that do this. I can't stand Anthropic. They did this back in June if anyone forgot: https://everettdutton.com/anthropic_trust_destruction
comment (snvzz): This needs serious investigation. It's at the level where the corporate veil could (and should) be lifted.
comment (throwaway260124): It’s not obvious to me how this is legal. Especially in Germany. - as general consumer protection - as anti-competitive behavior Does anyone know?

## 3. [github] DeadInternetStudios/100x-engineer-skill: 100x is a skill by a former Cursor engineer that turns prompts into formally verified, production-ready code
key: gh:deadinternetstudios/100x-engineer-skill
url: https://github.com/DeadInternetStudios/100x-engineer-skill
meta: {"stars": 1762, "created": "2026-11-23", "pushed": "2026-11-28", "language": "JavaScript", "topics": ["agent-skills", "ai-agents", "claude-code", "codex", "cursor", "formal-verification"]}
query: claude-code created:>{since} stars:>20

# 100× ENGINEER SKILL

 
   
   
 

 
   
     
     
   
 

### No more "almost works" agentic coding

[](https://github.com/DeadInternetStudios/100x-engineer-skill/actions/workflows/ci.yml)
[](https://github.com/DeadInternetStudios/100x-engineer-skill/releases)
[](https://nodejs.org/)
[](LICENSE)

[](https://github.com/DeadInternetStudios/100x-engineer-skill/stargazers)

*100x is a skill by a former Cursor engineer that turns prompts into formally verified, production-ready code. I use it to ship over 1,000 PRs to production every month, with a rollback rate below 2%.*

  English  ·  Español  ·  中文  ·  Português  ·  Русский  ·  日本語  ·  Français  ·  Deutsch  ·  العربية  ·  हिन्दी  ·  한국어  ·  Bahasa Indonesia  ·  Türkçe  ·  Tiếng Việt  ·  বাংলা  ·  Italiano  ·  Polski  ·  ไทย  ·  Українська  ·  Nederlands  

 

> **100x engineer** 
> /ˈwən ˈhən-drəd eks ˌen-jə-ˈnir/ 
> *noun*
>
> A software engineer said to possess the output of one hundred ordinary engineers, without the meetings, questions, or failing tests.

Your agent says it's done. You open it and it *kinda* works. It always looks fine, but it's never quite ready to ship.

**100x makes your coding agent solve the last 10% of development.**

**It splits the work into small blocks, formally verifies each one, then checks that the blocks work together.**

 
   
 

  136B tokens in 30 days · 1 engineer · Serious projects · Over 1,000 PRs · $250k cache savings  

It is an open-source skill for Claude Code, Cursor and Codex. Give it one job, like adding a feature to your app or building a small app from scratch. It plans the work, builds it, polishes it and tests the part that matters most. A second AI model reviews it. You get a report with screenshots, test results and anything still open.

 
     
 

 

## Formal verification, one small block at a time

Nobody formally verifies a whole app in one piece. But almost any well-designed software is made of small blocks, and a small block has things you can state exactly and check completely. 100x writes those down, checks every one, then checks that the blocks work together. It does this by default.

### Six questions for every block

| Ask | What you write down |
|---|---|
| State | what can exist |
| Transitions | how it can change |
| Preconditions | when a step is allowed |
| Postconditions | what is true after a step |
| Invariants | what always holds |
| Liveness | what must eventually happen, and what that assumes |

The prompt answers all six in plain sentences. Then 100x builds a small model that runs your real functions, and a checker visits every state the model can reach. When something breaks, it prints the shortest list of steps that gets there.

### Small blocks add up to a big system

 
   
 

Each block is checked on its own, so a failure points at one small thing. The seams are checked too: what one block hands over has to meet the next block's rules. Then the real blocks run together in one model, and the checker visits every state of the whole. Checked blocks plus checked seams add up to software you can trust. The blocks do not prove the seams for free, so 100x checks both.

### It stays true

The ledger is `verify/ledger.tsv`, in your repo, so it travels with every branch. Each row keeps a hash of the code it covers. Change that code and the row goes stale until someone reads the change, runs the check and syncs it. Every property has to fail once on a planted bug before it counts. `100x finish` refuses a property th

## 4. [arxiv] Routing and Cache Retention for Multi-Turn LLM Inference: Theory and Implementation
key: arxiv:2611.34584
url: https://arxiv.org/abs/2611.34584
meta: {"published": "2026-11-25", "authors": ["Sentao Miao", "Tianjiao Nie", "Yuan Zhou", "Song Yuan"], "categories": ["math.OC"]}
query: all:"language model" AND all:agent AND all:tool

Multi-turn AI agents execute iterative loops of large language model (LLM) inference and external tool calls, transforming cluster serving into a dynamic resource-allocation problem where routing and key-value (KV) cache retention jointly govern prefix reuse across inter-turn delays. We formulate a fluid approximation of this system and show that optimal admission, routing, and eviction are governed by endpoint-specific shadow prices for computation and memory together with session continuation values. Building on this structure, we propose an asymptotically optimal buffer-reserve policy that absorbs stochastic fluctuations using a vanishing share of capacity. To handle asynchronous arrivals, delayed load reports, and engine-local memory management in production clusters, we translate these principles into a practical controller named PARK, which pairs online projected subgradient price updates and one-turn migration lookahead with a local KV retention index ranked by expected reuse value per byte-epoch. In real GPU cluster experiments serving a 197-billion-parameter mixture-of-experts model on multi-turn software-engineering agent benchmarks (SWE and Terminal-Bench), PARK outperforms all five load-balancing and prefix-aware baselines across contrasting traffic regimes. On 16 H200 GPUs, PARK raises output throughput by $24.2\%$ over the strongest baseline ($336.9\%$ over round robin) on turn-intensive SWE trajectories and by $40.0\%$ over the strongest baseline ($63.3\%$ over round robin) on generation-intensive Terminal-Bench trajectories. Controlled single-replica ablations show that our retention index alone cuts prior-prefix token loss from $13.26\%$ to $2.17\%$ and increases throughput by $36.7\%$ over least-recently-used (LRU) eviction, while 128-GPU scale-up experiments sustain 50,789 to 67,363 output tokens/s across 16~replicas with prefix cache hit rates of $91.3\%$ to $97.4\%$.

## 5. [youtube] PumpFun Sniper Bot Explained! | How to Use Solana AI Trading Bot Tutorial!
key: yt:1lxaIQfLurI
url: https://www.youtube.com/watch?v=1lxaIQfLurI
meta: {"channel": "Sniper BOT - PumpFun | Coding Guru", "rank": 2, "duration_min": 2}
query: pump.fun sniper bot how it works

# PumpFun Sniper Bot Explained! | How to Use Solana AI Trading Bot Tutorial!
# Sniper BOT - PumpFun | Coding Guru
# https://www.youtube.com/watch?v=1lxaIQfLurI

[00:00] This isn't just a bot. It's your ticket into the world of high-speed crypto sniping. Welcome to Sniperbot on Salana. You're about to witness how trades happen before the rest of the market even sees them. Watch this. Right now, the bot is scanning tokens that just launched on Pump. Fun. Regular users will see them in a minute, but we see them now. Detection speed 0.01 seconds. Execution 0.05 seconds. This level of access used to be available only to funds. There it is, a new token with a favorable bonding curve. The bot enters, purchase
[00:34] completed. Now comes the analysis. We don't just rush in. We wait for the perfect exit. The algorithm monitors market cap. As soon as there's a plus 25% increase, first sell. Another plus 25%, we lock in more. If it drops by 10%, stop-loss. Everything's under control, even while you sleep. Price moves up, the sniper locks in profit. Fast, precise, automatic. This isn't luck. It's a strategy built to make money. And here's the important part. The bot doesn't hold your funds. You stay in full control. Integration is
[01:06] through a secure connection. And all the code is open source, full transparency, as any serious tool should have. Setting up the bot is simple. You specify the amount, acceptable slippage, profit targets, and stop-loss. The rest it handles for you. By the way, I'm using the standard settings right now. Here's another example. A token just launched. The bot's already in. 8 seconds later, exit at the peak. Instant profit. That's how Next Level Pro Trading works. You're not alone. Over 10,000 users are already using this bot. Every day, they earn in an environment where speed wins.
[01:40] Sniperbot isn't just a tool. It's your partner in the memecoin world. Success here isn't about luck. It's about precision. And precision is our specialty. Join us. Set it up. Start earning. While others are watching, you're already in the game. [Music]

## 6. [vault] qualifying application form
key: vault:2026-11-28:qualifying-application-form
url: https://ai-vault-ochre.vercel.app/
meta: {"vault_status": "open", "kind": "service", "subject": "SEB AI bait-to-Skool-to-DFY funnel", "date": "2026-11-28", "where": "TRITON-CORE/Research/links/2026-11-28-seb-ai-funnel.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: revenue, budget tier and start date questions before any call, compare with our outbound intake

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (service) NOTE: reel is unverified bait; ladder (keyword DM, cheap Skool, qualifying application for DFY builds) is a reusable shape Write-up: `TRITON-CORE/Research/links/2026-11-28-seb-ai-funnel.md` Link: https://ai-vault-ochre.vercel.app/

## 7. [hn] Show HN: bouncemarket – a live prediction market game for a bouncing ball
key: hn:50667726
url: https://bouncemarket.minhanhday.com/
discussion: https://news.ycombinator.com/item?id=50667726
meta: {"points": 415, "comments": 145, "created": "2026-11-27T15:01:50Z"}
query: car data

a ball will fall. trade on where it lands. I made this game! Some technical details: The entire drop of the ball is simulated server-side, then streamed to each client as server-sent events with a small buffer. Every drop is deterministic from its starting position, so rounds can be replayed exactly for later analysis, but tiny variations in starting position can change the ultimate outcome. There's some AI traders to keep the market moving, but they drop out in any round that has more than five people. They operate using a naive set of rules that I wrote for them, so they're not too hard to beat -- it's when the market is full of real people that it gets tricky. Curious to get feedback on anything you would change, and especially whether the mechanics were clear right away or not.
comment (elisgillberg): Hehe this is awesome!
comment (frenchmajesty): Surprising fun and awesome! Love it. It was not immediately clear how the game was played but it came to me soon enough. I think one or two "trial/tutorial" rounds would go a long way to give me a proper shot at the leaderboard. I wasted my first 2-3 balls as I was looking at the UI trying to understand how to play.
comment (suzukivenom): bouncemarket: bought Right x52 at avg 0.19, landed Right, +42.21 in one round https://bouncemarket.minhanhday.com/r/FYv-qiLU

## 8. [github] sol1560/Captae: Local media downloader and library for macOS, Windows and Linux, with a browser extension and an MCP server for AI assistants
key: gh:sol1560/captae
url: https://github.com/sol1560/Captae
meta: {"stars": 629, "created": "2026-11-26", "pushed": "2026-11-28", "language": "Rust", "topics": ["browser-extension", "downloader", "mcp", "media-library", "rust", "tauri", "video-downloader", "yt-dlp"]}
query: mcp server created:>{since} stars:>30

# Captae

简体中文 | [English](README.en.md)

macOS、Windows、Linux 上的本地媒体下载和管理工具。粘贴一个链接，或者在浏览器里点视频旁边的「下载」，Captae 挑好清晰度、下载、存成好用的文件，放进能搜字幕的素材库；
Claude、Cursor 这些 AI 助手也能通过 MCP 让它下载、找素材、转文字。所有文件、素材和登录状态都只在你自己的电脑上。开源，AGPL-3.0 许可。

## 能做什么

- **下载**：YouTube、B 站、X、抖音 / TikTok、Instagram 等网站的视频和音频（网页交给 yt-dlp），M3U8（HLS）流和媒体直链。
  下载前能看每一档清晰度多大；播放列表、多视频帖子、B 站分 P 可以挑着下；正在直播的可以「从现在开始录」，录够了「停止并保存」。
- **要登录的也能下**：在 Captae 自带的登录窗口里登录一次，或者用浏览器插件带上浏览器里的登录状态（见下面「登录」）。
- **说清楚为什么下不了**：要登录、要验证、地区限制、被网络拦截、视频已删除、受 DRM 保护……每种都有对应的说法和下一步按钮，不是一句笼统的「失败」。
- **素材库**：下好的文件自动入库，按标题、标签和字幕里的话搜；转换格式（MP4、WebM、MOV、ProRes、MP3、FLAC……）、精确剪辑、拼接、换音轨、生成和烧录字幕、在访达中显示。
  可以用你自己的 AI 模型（DeepSeek、OpenAI、本地的 Ollama……，自己填密钥）按内容分好类、加标签，分好的类能改名、合并，新下载的自动放进去；发过去的只有标题、简介和来源，看不出内容时附上封面和字幕的开头一段（最多 300 字）。
- **语音转文字**：没有字幕的视频在本机识别成字幕和文字稿（faster-whisper，声音不上传）。
- **发给 AI**：把一个视频整理成文字稿 + 关键画面，放进剪贴板，贴进 AI 对话就能让它理解视频内容。
- **复制了链接也能下**：复制了视频链接、1 分钟内打开 Captae，它在下载页问一句要不要下（复制的那一刻什么都不弹）；Captae 里也能直接粘贴。
- **浏览器插件**：网页里的视频旁边出现下载按钮和清晰度菜单，右下角显示进度；工具栏面板列出这一页能下的视频、声音和图片，最近找到的也会出现在 Captae 的侧栏里。
  YouTube、X、小红书、B 站、TikTok、抖音、Instagram、Facebook 上，「下载」按钮直接放进网站自己的那一排按钮里（点赞、分享旁边），信息流里每条帖子下的就是这条帖子的视频；
  小红书图文和 X 的图片帖能直接下原图；有字幕的视频，菜单里能单独下字幕（SRT）。
- **存网页**：在网页上点右键「把这个网页存下来」，或者插件面板里「存下 › 存成网页」，整个网页存成一个 .html，图片、字体、样式和视频当时的画面都在文件里，断网也能打开；Captae 开着就放进素材库。
- **复刻整站**：右键「复刻整站…」，把网页（可以连同链接到的同站网页，最多 30 页）打开时的每个请求原样录下来放进素材库；以后打开时 Captae 在你的电脑上回放，原网站的脚本照样运行，能点能翻页，断网也行。
- **用 AI 复刻成可改的工程**：电脑上装着 [magpie](https://github.com/yetone/magpie) 时，可以让 magpie 里的模型照复刻下来的网页写一份干净的 HTML / CSS 工程，写好以后和原网页截图对照、差得多就再改（最多 3 轮）。用的是 magpie 里的模型额度。
- **AI 助手**：MCP 服务器提供下载、转换、字幕、剪辑、拼接、查素材库、给素材分类、预设、发给 AI 等工具；你可以整个关掉，或者只开放一部分，每次调用都有记录。
- **多种语言**：界面、提示和命令行支持简体中文、English、繁體中文、日本語、한국어、Deutsch、Español、Français，默认跟随系统，设置里可以换。

| | |
|---|---|
|  |  |
|  |  |

## 录直播

- 读到正在直播的链接（含电台流）时，Captae 会说「这是正在进行的直播」，点「从现在开始录」才开始录。录制中在下载页、浏览器插件网页上的卡片、插件工具栏面板里都能点「停止并保存」，
  录到的部分整理成能播放的文件放进素材库；「取消录制」会删掉录到的，要先确认一次。直播自己结束了也会自动保存。
- 录过的直播链接不算「下载过了」：直播频道的链接每次录到的是不同的内容，插件按钮、清晰度菜单、工具栏面板都不会说「下载过了」。
- AI 助手让 Captae 录直播时，默认最多录 10 分钟（它可以说要录多久，最多 180 分钟），录满自动停止并保存；你也可以随时在 Captae 里提前「停止并保存」。
- 命令行：`captae download   --record-live [--max-minutes N]`。不写 `--max-minutes` 就一直录；录制中按一次 Ctrl-C 停止并保存，再按一次直接退出——
  没来得及整理的原始数据会留着，命令行会告诉你在哪，7 天后自动删掉。
- Captae 在录制中途退出了，下次打开时会把录到的部分整理好放进素材库，并提示一次放在哪。

## 连接 AI 助手

在 Captae 的「AI 助手」页：

- **Claude Desktop、Cursor**：点「一键写入」，先给你看会改哪个配置文件、加什么，确认了才写；写好以后重启 AI 助手。
- **Claude Code**：在终端里运行页面上那一行，形如 `claude mcp add captae -- /Applications/Captae.app/Contents/MacOS/captae mcp --stdio`。
- **其他支持 MCP 的 AI 助手**：MCP 命令是 ` /Contents/MacOS/captae mcp --stdio`（Windows 是安装目录里的 `captae.exe`，Linux 是 `/usr/lib/Captae/captae`；stdio 方式）。支持 Skill 的，点「导出 Skill 文件」，放进它的 skills 文件夹（内容同 `skills/captae/SKILL.md`）。

页面上可以整个关掉 AI 访问，或者单独关掉某个工具；高级模式打开后 AI 才能自己传 yt-dlp、aria2、ffmpeg 的参数。AI 助手看不到你的登录状态（cookie）；它让 Captae 下载时，和你自己下载一样会带上你在 Captae 里登录过的网站。它做过的每件事都记在「AI 最近做了什么」里。

## 支持范围

- 网页视频靠附带的 [yt-dlp](https://github.com/yt-dlp/yt-dlp)（安装包里自带，每天自动检查更新），覆盖上千个网站。网站改版以后 yt-dlp 可能暂时读不了，
  Captae 会说「下载引擎暂时读不了这个网站」，引导你用浏览器插件在网页里下（插件直接拿网页里正在播放的媒体地址）。
- yt-dlp 本来就不支持的网站、图片帖（小红书图文、抖音图集、Flickr……）同样引导用插件。微信视频号暂不支持。
- **不做 DRM**：Netflix、Disney+、Spotify、Apple Music、各家视频网站的 VIP 内容这类受数字版权保护的，Captae 认出来就直接说不能下载，不会尝试绕过。会员内容没登录只能拿到试看片段时，也算失败、不入库。
- 不自动识别或代填验证码：遇到人机验证，Captae 打开网页让你自己点。

**请只下载你有权下载的内容，遵守网站的服务条款和你所在地的法律。** Captae 是一个工具，怎么用由你负责。

## 下载

到 [Releases](https://github.com/sol1560/Captae/releases/latest) 下载最新版：macOS（Apple Silicon）的 `.dmg`、Windows 10 / 11（x64）的 `-setup.exe`、Linux（x86_

## 9. [arxiv] Crucible: Evaluating LLM Agents in Executable Chemistry Research Environments
key: arxiv:2611.34254
url: https://arxiv.org/abs/2611.34254
meta: {"published": "2026-11-25", "authors": ["Yinjun Liu", "Xinye Li", "Ruisen Peng", "Lang Gao"], "categories": ["cs.AI"]}
query: all:"language model" AND all:agent AND all:tool

Large language models (LLMs) perform well on chemistry knowledge benchmarks, which mainly assess question answering and isolated tasks. Chemical research, however, requires using specialized tools and interpreting their outputs to obtain chemically valid results. To address this gap, we introduce Crucible Bench to evaluate this ability across all four stages of the design-make-test-analyze (DMTA) cycle. The benchmark contains 1,078 tasks in 12 task families curated from 18 published datasets, covering molecular design, synthesis planning, experimental execution, closed-loop optimization, simulation, and analytical characterization. Agents access 75 domain-specific tools through the Model Context Protocol in seven isolated environments. Sandboxed graders verify the resulting synthesis routes, experimental protocols, and other outputs. Laboratory tasks use robotic simulators or previously measured experimental data. We evaluate 14 LLMs as agents and find that the best achieves an overall score of 0.545, with synthesis planning and closed-loop optimization emerging as the hardest domains. Overall performance does not predict optimization performance well: the model ranked twelfth overall achieves the highest score in closed-loop optimization. Error analysis also shows that agents often submit chemically invalid results despite running their tools successfully. Stronger models benefit more from tool access, but reliable use of chemical software remains a challenge that Crucible Bench can track as models improve.

## 10. [youtube] MOT Pass Rates by Car: Best and Worst
key: yt:FWkkZxh3OLU
url: https://www.youtube.com/watch?v=FWkkZxh3OLU
meta: {"channel": "lemonindex", "rank": 2, "duration_min": 0}
query: MOT data analysis uk

# MOT Pass Rates by Car: Best and Worst
# lemonindex
# https://www.youtube.com/watch?v=FWkkZxh3OLU

[00:00] Which popular car fails its MOT the most for its age? We checked 31.5 million tests from 2024. Overall, 72.7 % of cars passed first time. The best popular car against cars its age is the Mazda MX-5, 10.4 points better. The worst is the Citroen DS3, 15.5 points worse. And the Renault Clio and Megane are right behind it. UK drivers, find your car's pass rate at lemonindex.com. Follow for your car next.

## 11. [vault] lead magnet delivered as a daily email sequence, not a PDF
key: vault:2026-11-27:lead-magnet-delivered-as-a-daily-email-sequence-not-a-pdf
url: https://www.youtube.com/watch?v=nv1s7QrpUwQ
meta: {"vault_status": "open", "kind": "idea", "subject": "James Smith: lead magnet as a daily email drip, not a PDF", "date": "2026-11-27", "where": "TRITON-CORE/Research/links/2026-11-27-james-smith-email-drip-not-pdf.md", "has_transcript": false}
query: open
VAULT THREAD, status open: one theme split out of a link Luke sent the vault. Judge the idea on its own: what the mechanism is, how it would be done, what tools it needs. The vault's status and note are context about the vendor and about Luke's time, not a verdict on the idea. Keep it unless the mechanism itself is unlawful or crosses the charter line (fraud services, stolen data, impersonation, explicit deepfakes of real people, unlicensed gambling). Lens is mechanism.

Vault status: open, meaning nobody on the vault side has run it to a verdict.

The vault's note on this theme: one welcome email, one 60 to 90 second email a day, sell after about day five, stop unless they buy

The vault's verdict on the parent link, which judged the vendor and Luke's time, not this theme: (idea) Useful and simple. A short daily welcome sequence beats a PDF lead magnet. Fits an own-opt-in list. Evidence is his say-so. Write-up: `TRITON-CORE/Research/links/2026-11-27-james-smith-email-drip-not-pdf.md` Link: https://www.youtube.com/watch?v=nv1s7QrpUwQ

## 12. [hn] Show HN: I wrote an entire Vim manual over 4 years
key: hn:50655868
url: http://themouseless.dev/vim/
discussion: https://news.ycombinator.com/item?id=50655868
meta: {"points": 310, "comments": 118, "created": "2026-11-26T14:44:22Z"}
query: car data

I'm glad to announce that I'm releasing my new book, Learning to Play Vim. When I started using Vim more than a decade ago, I wished there was a manual out there teaching how to use this fantastic editor step by step, beginning with the foundations up to more advanced features. Of course at the time I did the vimtutor, but it was too dense for me to remember much from it. I also read the entire Vim manual (`:help manual`), but I didn't like it: it was too detailed in places (for example `02.8 Finding help` completely lost me for a while), and other features didn't get the treatment they deserved. So I decided to write my own Vim manual. It took me more than 4 years and 2987 focused pomodoros (1244 hours) of work to finally get it done! The result: - 21 chapters showing the most important Vim features step by step. - 170 exercises with solutions. - Many real-life examples to show how Vim can be used and configured for your own needs. - The related Vim's help pages to dig further into each feature. Most configs are both written in Vimscript and Lua for Neovim users. This book explores the common features between Vim and Neovim, so don't expect anything about Neovim-specific features (like treesitter or LSP for example). - The landing page: https://themouseless.dev/vim/ - A sample of the book with the entire table of contents and the first three chapters covering most of the basics: https://themouseless.dev/content/learning_to_play_vim_sample... . I wrote this with my bare hands
comment (aktenlage): Nice work. Luckily I think I don't need it anymore after using vim for 20+ years. As a motivation for new vim users, I'd like to mention that LLMs make it even more awesome to use such a malleable editor. When I think of some functionality I need, I'll just let Copilot write a small function and key binding and voila, it's done. It's pretty good at vimscript. Latest example: a key (gK) to show the full git commit message of the current line. Or, when used with a number (e.g. 4gK) the message of the nth previous commit touching that line.
comment (pullshark91): I use only Vim to edit my files everywhere. Today I tried to open a keystore file with vim inside Xarchiver. My XFCE froze and didn't recover from it without reboot. I tried it again and got the same results. Vim is fun.
comment (smashandgrab): I have this beautiful dream where I never touch my mouse again. Unfortunately the tools used by incident responders are mostly built in GUIs and tabbing through everything is less productive than just reaching for the mouse. I don’t hate you, mouse. I just have a dream.

## 13. [github] Moh4696/inkworks-skill: Inkworks: an agent skill for interactive 3D how-it-works pages drawn like an engineering sheet.
key: gh:moh4696/inkworks-skill
url: https://github.com/Moh4696/inkworks-skill
meta: {"stars": 575, "created": "2026-11-25", "pushed": "2026-11-25", "language": "JavaScript", "topics": ["3d", "agent-skills", "claude-code", "education", "explainer", "threejs"]}
query: claude-code created:>{since} stars:>20

Inkworks 

 Interactive 3D "how it works" pages that look like an engineering drawing, built by your coding agent. 

 
     
  &nbsp;
   
  &nbsp;
     
 

 
   
 

Ask your agent for "an interactive 3D page that shows how a car engine works" and it builds a white engineering drawing that moves. Light grey parts with ink outlines, numbered drafting balloons, and the machine running slowly enough to follow. Readers can pause it, step one phase at a time, scrub a cycle chart, follow one cylinder, open the throttle and orbit the camera.

Everything is code: three.js parts built from primitives, closed-form kinematics, no model files and no generated video. Every motion on the page comes from one driver angle, so stepping, scrubbing and slow motion are always exact.

 
   
       
       
   
 

 Left: the engine in the figure layout. Right: the second example, a bike pump, on the full sheet. Its delivery phase starts later on every stroke as the tyre fills. 

## Install

```bash
npx skills add Moh4696/inkworks-skill
```

That uses the [`npx skills`](https://github.com/vercel-labs/skills) CLI (Node 22.20+). It installs for Claude Code, Codex, Cursor, Gemini CLI, OpenCode and dozens more. Start a new agent session afterwards.

 
 Claude Code plugin 

```
/plugin marketplace add Moh4696/inkworks-skill
/plugin install inkworks-skill@inkworks-skill
```

 

 
 Codex plugin 

```bash
codex plugin marketplace add Moh4696/inkworks-skill
codex plugin add inkworks-skill@inkworks-skill
```

 

 
 Without Node 

```bash
curl -fsSL https://raw.githubusercontent.com/Moh4696/inkworks-skill/main/install.sh | bash
```

It clones the repo to `~/.inkworks-skill` and links the skill into every agent it finds. Run it again to update; `--uninstall` removes it.

 

## What it makes

Any machine with a cycle: engines, pumps, compressors, locks, gearboxes, turbines, sewing machines, steam valve gear, a beating heart. You get one page in one of two layouts. Both are always available, so you can switch with `?layout=`.

| Layout | What is on it | Best for |
| --- | --- | --- |
| `sheet` | Drawing border with zone letters, headline, phase panel with live readouts, gauge, input slider, slow-motion buttons, an x-y loop (P-V for the engine), transport buttons, title block, and a cycle chart you can drag to scrub | A page people explore |
| `figure` | The model alone on a rounded card, labels both sides, unit tags with dashed leaders, a status line and a slim control strip | Embeds, posts and clips |

 
   
 

## How it works

- **The kit** (`skills/inkworks/kit/`) is a complete page with no build step and three.js vendored. `kit.js` is the drawing style: toon parts with ink edges and constant-pixel outlines, hidden-line ghosts, glass, particle streams, sparks, gears and springs. `sheet.js` is everything around the machine: the DOM, state, loop, both layouts, controls, gauge, charts, labels and tags.
- **A mechanism** is one file. It holds the geometry, the kinematics as functions of one driver angle, phase names and text, labels, readouts, the camera, and what the slider drives. `starter.js` is the smallest complete one, with every field commented. `engine.js` and `pump.js` are the worked examples.
- **Tools.** `smoke.py` clicks every control in both layouts at three screen sizes and fails on any page error. `record.py` makes frame-exact 60 fps walkthrough clips with a drawn cursor and real mouse events, from a short plan file. `engine_sound.py` shows how to synthesise a

## 14. [youtube] Lichess Or ChessCom?
key: yt:q8zfyY31I5k
url: https://www.youtube.com/watch?v=q8zfyY31I5k
meta: {"channel": "Hans Niemann Clips", "rank": 3, "duration_min": 0}
query: lichess bot python engine

# Lichess Or ChessCom?
# Hans Niemann Clips
# https://www.youtube.com/watch?v=q8zfyY31I5k

[00:00] You guys know about this thing called lichess? Don't you guys love lichess? Isn't it a great website? Not infected by capitalistic greed, lies. So pure, right?
