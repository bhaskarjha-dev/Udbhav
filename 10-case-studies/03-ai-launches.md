# AI Launch Case Studies (2022–2026)

> **Phase:** P0–P4 · **Outcomes:** O1, O2, O3, O4, O7, O9 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-11-28)

## TL;DR

- **Ten AI launches, July 2022 to early 2026**, each read through the [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md) and the seven allocators. None is a cold start: every creator had money, a parent company, a known founder or an existing audience, and each case says which so that you can discount for it.
- **With Product truth in place, the breakouts won on Conversion, not Reach.** Each removed a gate that rivals kept: ChatGPT had no waitlist, Stable Diffusion and DeepSeek R1 gave away weights, Midjourney lived inside Discord, NotebookLM needed one click, Claude Code ran in the terminal already open.
- **The output was the advertisement.** A chat screenshot, an image, a podcast file, a reasoning trace, a replay link: each breakout produced, through normal use, an artifact that makes sense outside the product.
- **"Preview" bought forgiveness; a category claim bought an audit.** ChatGPT and Claude Code shipped as research previews and were judged on use. Devin and Manus led with a big claim behind a gate, got a loud first day, then a debunking cycle.
- **Open release recruits distribution and gives away capture.** Stable Diffusion's ecosystem outgrew the company that paid for it. Decide before T0 what you will own afterwards.
- **Spikes break things:** capacity (ChatGPT, GPT-4o images), an exposed database (DeepSeek), scalped invite codes (Manus), a forced rename and hijacked handles (OpenClaw). Write the degraded-mode plan first.
- **Luck and survivorship are large.** OpenAI's team did not forecast ChatGPT's reception, and DeepSeek did not plan a stock-market story. Copy the mechanisms, not the expectation.

## How to read these cases

Each case has six parts: Context (with the creator's starting advantages), What they did, Results, Why it worked, Steal this, Caveats. Facts come from the author's memory of the creators' announcements and of reporting at the time. Each date and number names its source in words; "verify" and `(unverified)` mark the least certain, and the final section says what to check and where. Every *Why it worked* and *Steal this* is inference. The author's knowledge thins during 2026: only one 2026 launch is here, and the later history of any company in this file may have moved on.

For launches from nothing, read the [open-source and developer-tool cases](01-open-source-and-developer-tools.md); for launches that went wrong, [failed and troubled launches](05-failed-and-troubled-launches.md); for the synthesis, [patterns across cases](06-patterns-across-cases.md).

## Cases at a glance

| # | Launch | When | Creator | Launch shape | Lesson |
|---|---|---|---|---|---|
| 1 | Midjourney | Jul 2022 | Self-funded team of about ten | Paid product inside Discord | Public use is the marketing |
| 2 | Stable Diffusion | Aug 2022 | Start-up with academic labs | Open weights after a staged beta | Openness recruits distribution and leaks capture |
| 3 | ChatGPT | Nov 2022 | AI lab | Free, ungated research preview | The simplest interface wins |
| 4 | Devin | Mar 2024 | Venture-backed start-up of about ten | Demo video, benchmark, waitlist | A category claim invites an audit |
| 5 | NotebookLM Audio Overviews | Sep 2024 | Small team inside Google | One feature on a year-old product | A portable artifact relaunches a product |
| 6 | DeepSeek R1 | Jan 2025 | Hedge-fund-owned lab | Weights, paper, cheap API and free app at once | Make the claim checkable and the price the story |
| 7 | Claude Code | Feb 2025 | AI lab | Research preview inside a model launch | Dogfood, preview, ship weekly |
| 8 | Manus | Mar 2025 | Start-up with an existing product | Invite-only demo launch | Scarcity spreads, then backfires |
| 9 | GPT-4o image generation | Mar 2025 | AI lab | Feature into an installed base | Users find the format; you amplify it |
| 10 | OpenClaw | Jan 2026 | One developer with an audience | Open-source project built in public | Expect the crisis inside the spike |

Cases 1 and 10 are the nearest to Tier S and M; the rest are Tier L. Across the ten, Paid placement did not visibly drive any launch, and AI answer engines and agents appear only at the edges: other AI products embedded DeepSeek R1, and Claude Code is itself an agent that chooses tools (inference from what was public).

## Cases

### 1. Midjourney (open beta, July 2022)

**Context.** An image generator from a self-funded lab led by David Holz, co-founder of Leap Motion. Starting advantages: a known founder with his own money, no investors, a team reported at about ten people (unverified), and timing: OpenAI's DALL·E 2 had been behind a waitlist since April 2022.

**What they did.** Opened the beta to everyone on 12 July 2022 (verify the day). The whole product was a Discord bot: join the server, type `/imagine` in a shared channel, and four images appear in front of everyone. A short free trial led to paid plans of about $10 and $30 a month. Each model version (V4 in November 2022, V5 in March 2023) was announced to the server as a repeat launch.

**Results.** The server became the largest on Discord, with well over ten million members during 2023 (check the live count). Holz told The Register in August 2022 that the company was already profitable (reported; verify). Free trials were paused in March 2023 when demand and abuse outran capacity.

**Why it worked.** *Conversion:* nothing to install and no blank page; newcomers copied the prompts scrolling past. *Referral:* generation was public by default, so use was tutorial, social proof and content at once. *Retention:* a community, plus a better model every few months. *Reach:* Platforms and ecosystems (Discord's installed base), Social graphs (images reposted elsewhere), an Owned audience (one announcement channel reaching every member) and Human gatekeepers once controversy began: an Economist cover and a state-fair art prize in 2022 were Midjourney images.

**Steal this.** Build the first version inside a place your users already spend the day: a bot, an extension, a plugin ([community platforms](../04-channels/social/discord-slack-telegram-communities.md)). Make use visible to other users where privacy allows. Charge in week one. Launch every version to the audience you own.

**Caveats.** A gated rival is a timing gift you cannot arrange. Public-by-default is wrong for most work tools. A full web app arrived only in 2024. Lawsuits from artists (2023) and from Disney and Universal (June 2025) show that a launch's legal cost can arrive years later.

### 2. Stable Diffusion (August 2022)

**Context.** A text-to-image model built by university researchers (the CompVis group in Munich) and Runway, with training compute paid for by Stability AI, a London start-up funded at first by its founder, Emad Mostaque. Starting advantages: a peer-reviewed architecture, an open training dataset (LAION), private money for compute, and the same timing gift as Midjourney.

**What they did.** A staged release: weights to researchers first, a public beta through a Discord bot, then on 22 August 2022 the weights for everyone under a permissive licence (CreativeML OpenRAIL-M), with a paid hosted app, DreamStudio, opening in the same window. The announcement stressed that the model ran on a consumer graphics card (under 10 GB of video memory; verify in Stability AI's release post).

**Results.** Within weeks outsiders had built web interfaces (AUTOMATIC1111's became the default), ports to Macs and small GPUs, plugins for Photoshop and Blender, fine-tuning methods and prompt-sharing sites. In October 2022 Stability AI announced a $101 million round led by Coatue and Lightspeed (company announcement; verify).

**Why it worked.** In cascade terms: Seed (researchers, then the Discord beta), Ignite (public weights), Amplify (hundreds of derivative projects). *Product truth:* quality close to gated rivals on hardware people owned, checkable by anyone. *Conversion:* a download for builders; third parties built the on-ramps for everyone else. *Referral:* every derivative tool named the model. *Retention* came from the ecosystem: years of add-ons targeted version 1.5. *Reach:* Platforms and ecosystems (Hugging Face, GitHub), Social graphs (Discord, Reddit, Twitter) and Human gatekeepers, for whom open versus closed was a story.

**Steal this.** Give others something they can build a product on (weights, an API, a permissive licence): each builder becomes a channel. Stage the release so that a crowd is waiting at T0. Open your own hosted on-ramp the same day, so that some of the demand lands with you ([converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).

**Caveats.** Capture was the weak stage. Most of the value went to the ecosystem; Mostaque resigned in March 2024 after reports of financial strain; the original researchers founded a rival lab that year; Getty Images and a group of artists sued in 2023; credit for the model was publicly disputed. An open release cannot be recalled when misuse appears.

### 3. ChatGPT (November 2022)

**Context.** OpenAI put a chat interface on a GPT-3.5 model. Starting advantages: Microsoft's money and cloud (a $1 billion investment in 2019), a name developers knew from GPT-3 and the public from DALL·E 2, executives with large Twitter followings, and a year in which image generators had primed the press.

**What they did.** Released it on 30 November 2022 as a free "research preview": a blog post, a tweet and a web page behind a free account. There was no waitlist, unlike OpenAI's earlier releases, and no share button, so people posted screenshots. The model family had been available to developers through the API for months; the new thing was the interface. When servers filled, an "at capacity" page held the queue. A paid tier, ChatGPT Plus at $20 a month, was announced on 1 February 2023.

**Results.** One million users in five days (Sam Altman on Twitter, 5 December 2022). An estimated 100 million monthly users in January 2023 (a UBS note using Similarweb data, reported by Reuters), at the time the fastest consumer-app growth on record. OpenAI staff told MIT Technology Review in 2023 that the response surprised them.

**Why it worked.** *Product truth:* useful in the first reply, for almost anyone. *Conversion:* free, ungated, first value in about a minute (heuristic). *Resonance:* a chat box needs no explanation. *Referral:* a screenshot of a surprising answer is self-contained and dares the viewer to try. *Retention:* a general-purpose tool has daily uses; OpenAI reported 100 million weekly users at its developer event in November 2023. *Reach* began with Owned audiences (OpenAI's and Altman's followers), spread through Ranking algorithms and Social graphs on Twitter, and reached the mainstream through Human gatekeepers within days.

**Steal this.** Put your capability behind the simplest interface your audience already knows. Call an early release a preview and mean it. Remove the gate if you can carry the load ([launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)). Make the output legible in a screenshot.

**Caveats.** Free access at that scale needs a large balance sheet. The novelty of the first good chatbot is spent. The team did not forecast the result, so nobody can call it a plan. The record fell in July 2023 to Threads, launched on top of Instagram's graph: for raw sign-ups, distribution beats novelty.

### 4. Devin (March 2024)

**Context.** Cognition was a start-up of about ten people. Starting advantages: founders known as competitive-programming champions, a $21 million Series A led by Founders Fund, well-connected backers who amplified the launch, and timing: agents were the expected step after chat, and SWE-bench, a public benchmark for coding agents, had appeared months earlier.

**What they did.** On 12 March 2024: a blog post; demo videos fronted by the chief executive; the phrase "the first AI software engineer"; one number (13.86% of a sample of SWE-bench issues resolved unassisted, against 1.96% for the prior best, per Cognition's post); a same-day Bloomberg profile; and a waitlist.

**Results.** One of the loudest developer-tool announcements of the year on X. Open-source alternatives (OpenDevin, now OpenHands; Princeton's SWE-agent) appeared within weeks, and press reports put the valuation at $2 billion in April 2024 (verify). Then came the audit. In April 2024 an engineer on YouTube took one demo apart frame by frame. General availability arrived only in December 2024, at $500 a month. In January 2025 Answer.AI published a month of use: 3 successes in 20 tasks. Cognition cut the entry price to $20 with Devin 2.0 in April 2025 and bought Windsurf that July.

**Why it worked.** *Resonance:* a job title is a category everyone understands, and it touches developers' identity, which drives replies and quote-posts. The proof was a number on a public benchmark plus long demos. *Reach:* Ranking algorithms on X, investors' Social graphs and Human gatekeepers in the press. *Conversion* was near zero by design, so *Product truth* could not be checked, and sceptics filled the gap.

**Steal this.** Name the category in the buyer's own words. Attach one number from a benchmark you do not control. Avoid claims that a hostile viewer can break frame by frame ([launch video and demos](../03-assets/02-launch-video-and-demos.md)), and avoid a gate so tight that nobody independent can test: give credible outsiders access before T0 and publish the failures yourself.

**Caveats.** The company's later position owes more to capital and continued shipping than to launch day. Many agents launched in 2024 with similar videos and are gone. Usage figures could not be verified.

### 5. NotebookLM Audio Overviews (September 2024)

**Context.** NotebookLM was a research assistant from Google Labs, first shown as Project Tailwind in May 2023, with a small team and a modest base of students and writers. Starting advantages: Google's compute, a long-context Gemini model and in-house speech synthesis, a Labs label that permitted experiments, and an existing product to launch into.

**What they did.** On 11 September 2024 the team added one button that turns your uploaded sources into a roughly ten-minute conversation between two synthetic hosts, downloadable as an audio file. The release was a blog post. Improvements shipped while attention lasted: steerable hosts in October, an interactive mode and a paid tier in December 2024.

**Results.** Clips spread across X, TikTok and Reddit through late September; people fed in CVs, theses, codebases and joke documents. Andrej Karpathy wrote publicly that the format reminded him of ChatGPT's arrival. Spotify used the technology for a personalised Wrapped podcast that December. No usage figure is given here because the author does not hold one worth trusting: check Google's blog, The Keyword.

**Why it worked.** *Conversion:* one click, no prompt, free. *Product truth:* a new way to absorb your own material. *Resonance:* startlingly natural banter. *Referral* was the engine: the output is a file that plays anywhere and is about the sharer's own material, which is social currency ([virality mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)). *Reach:* an Owned audience of existing users as the seed, then Social graphs and dark social, Ranking algorithms, and Human gatekeepers (podcasters covering an AI podcast). A product more than a year old got its breakout from one feature.

**Steal this.** Find the one-button artifact your product can make from the user's own material, and make it portable: a file or a public link that works without an account. Treat a strong feature as a launch ([relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md)). Ship the next two improvements within weeks.

**Caveats.** A parent company paid for the compute. The novelty faded and clones appeared within weeks. Three of the team's leaders left Google that December to start a company (verify): a breakout inside a large organisation does not guarantee that the team stays to compound it.

### 6. DeepSeek R1 (January 2025)

**Context.** DeepSeek is a Hangzhou lab owned by the quantitative hedge fund High-Flyer. Starting advantages: a parent with its own GPUs and no need for revenue or venture capital, a developer following earned with earlier cheap and capable models, and timing nobody could plan: the release landed the day before the $500 billion Stargate announcement, in the middle of an argument about chip export controls.

**What they did.** On 20 January 2025 DeepSeek released a reasoning model four ways at once: open weights under the MIT licence; a technical paper; an API compatible with OpenAI's client format and priced more than twenty-five times below OpenAI's o1 per token (check DeepSeek's pricing page); and a free chat app that showed the model's reasoning as it worked. Smaller distilled versions ran on a laptop.

**Results.** The app reached number one among free apps on the US App Store on about 27 January. That day Nvidia's shares fell about 17%, close to $600 billion of market value and a record one-day loss (widely reported). Cloud platforms and local runners added the model within days. The spike also broke things: DeepSeek restricted sign-ups, citing large-scale malicious attacks; researchers at Wiz found an exposed database; Italy's data-protection regulator blocked the app.

**Why it worked.** *Product truth* was verifiable, because anyone could run the weights. *Resonance:* three surprises in one sentence (open, cheap, Chinese) and a visible reasoning trace that demonstrated the product in every screenshot. *Conversion:* a free app, a drop-in API, downloadable weights. *Reach* ran through Platforms and ecosystems (Hugging Face, Ollama, cloud catalogues), Ranking algorithms (the App Store chart), Human gatekeepers (a market story reaches front pages) and other AI products that embedded the model for their own users.

**Steal this.** Make your main claim checkable by strangers. Let the price or the licence be the headline. Put the differentiator on screen. Be compatible with the incumbent, so that switching takes one line. Release in sizes people can run.

**Caveats.** The market reaction and the geopolitics were luck. The much-repeated cost of about $5.6 million came from an earlier DeepSeek paper and covered one training run, not the research behind it. A chart position says nothing about Retention. Security and privacy failures joined the story within ten days ([crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)).

### 7. Claude Code (February 2025)

**Context.** Anthropic's coding agent for the terminal began as an internal tool and spread through the company before release (the team's own account in interviews). Starting advantages: models already popular for coding inside other companies' tools, billions in funding, an existing developer audience, and a flagship model launch to ride.

**What they did.** Announced it on 24 February 2025 inside the Claude 3.7 Sonnet launch as a "limited research preview": one `npm` install, run in the repository you already have. An engineering post on best practices followed, with a public changelog and frequent releases. General availability came on 22 May 2025 with the Claude 4 models, IDE extensions and an SDK. Around then it moved from pay-per-token to inclusion in flat-rate subscriptions. Plain-text extension points (a `CLAUDE.md` instruction file, custom commands, hooks, MCP servers) let users publish their set-ups.

**Results.** Anthropic stated run-rate revenue from the product above $500 million in September 2025 and about $1 billion by the end of 2025 (company statements, unaudited; verify on Anthropic's news page). OpenAI and Google released terminal agents within months.

**Why it worked.** *Product truth* was established before T0 by internal use: the Seed stage, done inside the building. *Resonance:* preview framing, and attention borrowed from a model launch. *Conversion:* no new editor, first value in minutes (heuristic). *Retention:* a daily workflow tool, with the meter removed by subscription pricing. *Referral:* developers posted what they built and shared configuration files. *Reach:* Owned audiences, developer Social graphs and team chat, Ranking algorithms (X, Hacker News, YouTube), Platforms and ecosystems (npm, IDE marketplaces). The product is itself an instance of the seventh allocator, an agent that picks tools for its user ([AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).

**Steal this.** Prove it on your own team and say so. Attach a preview to a bigger announcement. Run where the user already works. Make customisation plain text, so that users share it. Ship visibly every week.

**Caveats.** A model maker pays no supplier margin and can subsidise usage; in mid-2025 Anthropic added weekly limits for heavy users and drew complaints. The revenue figures are the company's own. An independent developer cannot copy the distribution, only the sequence.

### 8. Manus (March 2025)

**Context.** Manus came from Butterfly Effect, a Chinese start-up that already sold Monica, an AI browser assistant. Starting advantages: an existing product with users and revenue, venture backing, a team practised at building on other labs' models, and timing: six weeks after DeepSeek, the press was primed for another Chinese AI surprise.

**What they did.** In early March 2025: a polished demo video in English, presented by a co-founder, showing whole multi-step tasks; the label "general AI agent"; a claimed top score on the GAIA agent benchmark; access by invite code only; and public replay links, so that anyone could watch a complete recorded run without an account. The interface showed the agent's cloud computer working in real time.

**Results.** A large spike on X and on Chinese social platforms. Invite codes were reported on resale sites, and an open-source imitation, OpenManus, appeared within days. Reviews were mixed: early testers documented failures, and a co-founder confirmed that the product ran on Anthropic's Claude and fine-tuned Alibaba models, which fed a "wrapper" backlash. Paid plans followed within weeks, then a $75 million round led by Benchmark in April 2025 (reported by Bloomberg) and, from memory, an acquisition by Meta announced in December 2025 (unverified).

**Why it worked.** *Resonance:* whole tasks shown end to end, not chat. *Referral:* an invite code is social currency, and a replay link is proof that travels. *Reach:* Ranking algorithms and Social graphs in two language spheres, then Human gatekeepers who applied the "next DeepSeek" frame. *Conversion* was throttled by design and by real capacity limits. *Product truth* held for some tasks and failed for others.

**Steal this.** Offer replays of real, complete runs: proof without access. If capacity forces a gate, give the first codes to people who will publish unedited results ([beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)). Avoid scarcity that ends in scalping, and say what you are built on before someone else reveals it.

**Caveats.** The frame was borrowed from another company's moment. Most agent launches with similar demos got the spike and nothing after it, so this outcome is survivorship. Check the company's later moves before citing them.

### 9. GPT-4o image generation (March 2025)

**Context.** OpenAI replaced the image generator inside ChatGPT with one built into its main model. Starting advantages: ChatGPT's installed base (OpenAI had reported 400 million weekly users the month before; verify), the brand and the compute.

**What they did.** Launched on 25 March 2025 with a livestream and a blog post. The model followed detailed instructions, rendered legible text and restyled an uploaded photo while keeping the people recognisable. Within a day users found a format, your own photo redrawn in the style of Studio Ghibli, and the chief executive adopted it as his avatar. As load climbed, Altman posted that the GPUs were melting; OpenAI imposed temporary rate limits, and free access arrived later with a daily cap.

**Results.** On 31 March Altman posted that ChatGPT had added one million users in an hour, against five days for its first million. Days later OpenAI's chief operating officer posted that more than 130 million people had made more than 700 million images in the first week (verify).

**Why it worked.** *Conversion* was as near zero as it gets: the feature appeared inside an app people already used, and the input was a photo they already had. *Resonance* and *Referral:* one repeatable format that is personal, flattering and legible at a glance, so that every shared image was both an advertisement and an instruction. *Reach:* an Owned audience of hundreds of millions, then Ranking algorithms on every image platform, family group chats (dark social) and Human gatekeepers drawn by the copyright argument.

**Steal this.** Design for "bring your own input": the user's photo, document or data gives them a stake in the result. Watch the first 24 hours for the format users invent, then feature that one everywhere with a copy-paste prompt. Prepare the degraded mode (queue, cap, plain-language notice) before launch.

**Caveats.** The trend imitated a living studio's style without its consent and drew sustained criticism: a meme can carry an ethical and legal cost ([ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)). Without the installed base the same feature would have spread far more slowly (inference). Fads decay in weeks.

### 10. OpenClaw (breakout, January 2026)

**Context.** An open-source personal agent written by one developer, Peter Steinberger, founder of the PDF-tools company PSPDFKit. Starting advantages: a large developer following, financial independence after his earlier company, months of public writing about building with coding agents, and timing: by late 2025 frontier models could sustain long multi-step tasks. This case sits at the edge of the author's knowledge: treat every date and number in it as unverified.

**What they did.** First released in late 2025 as Clawdbot: a self-hosted program that connects a model of your choice to the chat apps you already use (WhatsApp, Telegram, Slack and others) and to your own machine, with memory, scheduled actions and installable skills. Steinberger shipped daily and posted progress in public. In late January 2026, after Anthropic raised a trademark concern about the name, he renamed the project twice in a week (Moltbot, then OpenClaw).

**Results.** The repository passed 100,000 GitHub stars within weeks, among the fastest climbs GitHub has seen (check the repository). Trouble arrived at the same speed: scammers seized the abandoned handles to promote a fake token, researchers found exposed installations and malicious skills, and a third party's agents-only social site built on it became a story of its own. In February 2026 Steinberger announced that he was joining OpenAI and that the project would move to a foundation.

**Why it worked.** *Product truth:* it acted (sent the message, ran the job) instead of answering. *Resonance:* an assistant inside the chat app you already open. *Referral:* screenshots of conversations with one's own agent, and shared skills. *Reach:* an Owned audience first, then Ranking algorithms (X, GitHub Trending), developer Social graphs, and Human gatekeepers once the rename and the security reports became news. *Conversion* was easy for developers and risky for everyone else.

**Steal this.** Build in public for months before the spike, so that an audience exists when the product is ready ([audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)). Put the product inside channels people already use. Open an extension point so that users create the content. Avoid a name that leans on someone else's trademark, never release an old handle before the new one is secured everywhere, and ship safe defaults before powerful ones.

**Caveats.** The solo developer here was a known founder with an audience: Tier S in budget, not in reach. The outcome was a career result (O7) more than a business. The security incidents were part of the launch, not an aftermath.

## What transfers when you have no audience

Every spike above began with a large broadcast (an owned audience, a platform or the press), which matches the research in [virality mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md): big seed, modest sharing. You cannot copy the seed. You can copy the mechanisms that cost time instead of money, shown here for the **fictional** Flakehound CLI from the [solo-developer scenario](../09-scenarios/01-solo-developer-open-source-tool.md).

| Mechanism (cases) | Tier S version for Flakehound (fictional) |
|---|---|
| Remove the gate (ChatGPT, DeepSeek R1) | `npx flakehound` runs with no account and no configuration, and names the first flaky test in under five minutes |
| Output as advertisement (NotebookLM, GPT-4o images) | Every run writes a Markdown report that pastes cleanly into a pull request and names the tool |
| Live where users already are (Midjourney, Claude Code, OpenClaw) | A GitHub Action and a pull-request comment before any dashboard |
| Checkable claim (DeepSeek R1; Devin as the warning) | A reproducible benchmark on public repositories, with the misses listed |
| Others as distribution (Stable Diffusion) | MIT licence and a plugin interface for new test runners, with contributors credited in release notes |
| Plan for the spike (DeepSeek R1, OpenClaw) | Check the name for trademarks, reserve handles everywhere, and decide in advance what you switch off under load |

## Three more launches in brief

- **Nano Banana (Google, August 2025).** An unnamed image-editing model appeared in mid-August 2025 in blind comparisons on LMArena, a public site where users vote between anonymous outputs. Users hunted for it and posted results; on 26 August Google confirmed it as Gemini 2.5 Flash Image, released it in the Gemini app and the API the same day, and kept the nickname. Copy: if you win blind comparisons, let a neutral venue show it before you speak, and keep the name your users give you. Labs now do this routinely (OpenAI trialled a model there as "gpt2-chatbot" in 2024), so mystery alone is no longer news.
- **Sora (OpenAI).** Previewed with demo videos in February 2024 and released to paying subscribers only in December 2024; rivals shipped usable video models in between. Avoid: a demo without access starts a clock. An invite-only app followed in autumn 2025; check its current status, which the author cannot confirm.
- **LLaMA and llama.cpp.** Meta's research-only weights leaked in March 2023; one developer, Georgi Gerganov, published a port that ran them on a laptop, and an ecosystem formed around it. Copy: being first to make a new capability run on hardware people own is a strategy open to individuals.

## Related

- [Case studies index and method](README.md)
- [Open-source and developer tools](01-open-source-and-developer-tools.md) · [Startups and SaaS](02-startups-and-saas.md) · [Failed and troubled launches](05-failed-and-troubled-launches.md) · [Patterns across cases](06-patterns-across-cases.md)
- [Scenario: AI product, model or agent](../09-scenarios/04-ai-product-model-or-agent.md)
- [Virality and word-of-mouth mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md) · [Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)
- [Launch video and demos](../03-assets/02-launch-video-and-demos.md) · [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md) · [Growth loops and product-led distribution](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)
- [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)

## Sources and verification

This file was written from the author's knowledge, without web verification. Nothing in it was checked against a live page.

**Repository files relied on**

- [The Launch Equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md): the equation, the cascade and the order of fixes used to read each case.
- [Virality and word-of-mouth mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md): broadcast versus person-to-person spread, social currency, the shareable artifact.
- [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md): coding agents as the seventh allocator.
- [Scenario: solo developer open-source tool](../09-scenarios/01-solo-developer-open-source-tool.md): the fictional Flakehound example.
- [STRUCTURE.md](../STRUCTURE.md): vocabulary and the case-study skeleton.

**Where to check** (home pages only; find the named page from there)

- [OpenAI](https://openai.com): the ChatGPT, ChatGPT Plus and 4o image generation announcements; Sam Altman's posts on X. Reuters (February 2023) for the UBS estimate; MIT Technology Review (2023) for the team's account of building ChatGPT.
- [Stability AI](https://stability.ai): "Stable Diffusion Public Release" (August 2022) and the October 2022 funding announcement.
- [Midjourney](https://www.midjourney.com): documentation and plan history; The Register's August 2022 interview with David Holz.
- [Cognition](https://cognition.ai): "Introducing Devin" (March 2024). [SWE-bench](https://www.swebench.com) for the benchmark. [Answer.AI](https://www.answer.ai): "Thoughts on a month with Devin" (January 2025).
- [Google's blog, The Keyword](https://blog.google): the NotebookLM Audio Overview posts (September to December 2024) and the Gemini 2.5 Flash Image posts (August 2025). [LMArena](https://lmarena.ai) for the arena.
- [DeepSeek](https://www.deepseek.com): model and pricing pages. [arXiv](https://arxiv.org): the DeepSeek-R1 paper and the DeepSeek-V3 technical report. Wiz Research's write-up of the exposed database.
- [Anthropic](https://www.anthropic.com): the Claude 3.7 Sonnet and Claude 4 announcements, the engineering post on Claude Code best practices, and the 2025 funding and acquisition announcements that carry the revenue statements.
- [Manus](https://manus.im): the launch video and blog; TechCrunch and Bloomberg coverage from March and April 2025.
- OpenClaw: the project's repository on [GitHub](https://github.com) and Peter Steinberger's own blog and posts.

**Claims to verify before relying on them**, least certain first

1. OpenClaw: every date, the star count, the trademark exchange, the handle hijack, the security findings and the move to OpenAI.
2. Manus: the launch day, the resale of invite codes, the models it ran on, the Benchmark round and the Meta acquisition.
3. GPT-4o image generation: the first-week figure (130 million users, 700 million images), the 400 million weekly users, and the rate-limit and free-tier details.
4. Claude Code: both run-rate statements and their dates; the timing of the pricing change and of the weekly limits.
5. Midjourney: team size, the profitability statement, the open-beta day, plan prices, the member count and the web-app date.
6. Devin: the $2 billion valuation report, the dates and prices of general availability and Devin 2.0, and the Answer.AI tally.
7. DeepSeek R1: the price ratio against o1, the App Store and Nvidia dates and figures, and what the $5.6 million covered.
8. Stable Diffusion: the memory requirement, the October 2022 round, and the dates of the lawsuits and of Mostaque's resignation.
9. NotebookLM: the launch and follow-up dates, Karpathy's wording, the Spotify collaboration and the team departures.
10. ChatGPT: the wording of the Reuters report and the weekly-user figure.
11. The three brief notes (Nano Banana, Sora, LLaMA and llama.cpp): every date.
12. The current status of every company and product, which may have changed during 2026.
