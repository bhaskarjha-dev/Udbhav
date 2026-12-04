# Case Studies: Open-Source and Developer-Tool Launches

> **Phase:** P0–P4 · **Outcomes:** O1, O2, O3, O4, O5, O7, O8, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-11-28)

## TL;DR

- Twelve launches from 2017 to 2026, each read through the Launch Equation and the seven allocators: Supabase, Plausible, Tailwind CSS, Bun, Astral (Ruff and uv), Hoppscotch, n8n, Immich, Ghostty, Zed, shadcn/ui and OpenClaw. Hoppscotch, n8n and Immich began with one maintainer and no audience; Plausible, Bun and Ruff began with very little.
- **The repeatable core:** one claim a stranger can verify in minutes (a benchmark, a working link, a one-line install) plus near-zero switching cost (drop-in compatibility, "open-source alternative to X", copy-and-paste code). Conversion carried more of these launches than Reach did, and none was ignited by paid placement (inference).
- **Winners launched many times.** Supabase holds a Launch Week several times a year; Bun, Astral and Zed each made a second launch as large as the first or larger (author's judgment); Immich treated every release as a small launch. Plan a sequence, not a day.
- **Starting advantages set the size of the first spike, not whether the method works.** Ghostty, Tailwind, Zed and OpenClaw began with well-known founders or large audiences. Copy their preparation, not their expectations.
- **What has changed since.** Hacker News now restricts Show HNs from accounts with little history and bans generated text ([Hacker News](../04-channels/launch-platforms/hacker-news.md)). AI assistants answer questions that used to send readers to documentation, which broke Tailwind's funnel. To the author's knowledge, Bun, Astral and OpenClaw's founder all ended up inside AI labs rather than running independent businesses (verify).
- **Survivorship warning.** Every case here is a survivor, and half of all Show HN posts finish with two points or fewer (same file). Use the cases to choose mechanisms, never to forecast results.

## How to read these cases

- **Evidence.** Written from memory of the creators' own posts, launch threads and reporting; nothing was re-checked. Numbers and dates appear only where the author is confident, each is marked "verify" with the page to check, and all are listed again under Sources and verification. Where no trustworthy figure is remembered, the case says what happened without one.
- **Skeleton.** Context (with starting advantages: audience, money, backer, timing) → What they did → Results → Why it worked → Steal this → Caveats.
- **"Why it worked" is the author's inference,** mapped to the [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md) and to the seven allocators as numbered in [STRUCTURE.md](../STRUCTURE.md): 1 ranking algorithms, 2 human gatekeepers, 3 social graphs and dark social, 4 owned audiences, 5 paid placement, 6 platforms and ecosystems, 7 AI answer engines and agents. Numbers in brackets in the cases refer to this list.
- **Selection bias.** These were chosen because they worked and were written about. For each one, similar tools used similar tactics and went nowhere. Luck versus skill is weighed in [patterns across cases](06-patterns-across-cases.md); failures are in [failed and troubled launches](05-failed-and-troubled-launches.md).

The table is editorial judgment, not measurement.

| # | Case | First public launch | Head start | Ignition | Term that carried it | Outcomes won |
|---|---|---|---|---|---|---|
| 1 | [Supabase](https://supabase.com) | 2020 | Medium: accelerator and seed money | Hacker News, then Launch Weeks | Reach, through cadence | O2, O5, O8 |
| 2 | [Plausible](https://plausible.io) | 2019 | None | An essay on Hacker News | Resonance | O4, O7 |
| 3 | [Tailwind CSS](https://tailwindcss.com) | 2017 | Large: owned audience | Own audience, Twitter (now X) | Resonance | O2, O4, O10 |
| 4 | [Bun](https://bun.sh) | 2022 | Small | Hacker News and X | Conversion | O1, O2, O5 |
| 5 | [Astral](https://astral.sh) (Ruff, uv) | 2022 and 2024 | Small | Blog post, adopters' pull requests | Conversion | O2, O5, O10 |
| 6 | [Hoppscotch](https://hoppscotch.io) | 2019 | None | Developer blogs, GitHub Trending | Conversion | O1, O5 |
| 7 | [n8n](https://n8n.io) | 2019 | None | Show HN | Referral | O2, O4, O5 |
| 8 | [Immich](https://immich.app) | 2022 | None | Reddit | Retention | O2, O8 |
| 9 | [Ghostty](https://ghostty.org) | 2024 | Very large: famous founder | Private beta, then Hacker News | Product truth | O1, O2, O7 |
| 10 | [Zed](https://zed.dev) (open-sourcing) | 2024 | Large: pedigree and funding | Hacker News, GitHub Trending | Referral, through contributors | O1, O8 |
| 11 | [shadcn/ui](https://ui.shadcn.com) | 2023 | Medium: a following | X, then AI app builders | Conversion | O7, O10 |
| 12 | OpenClaw | 2025–2026 | Large: founder with an exit | X, creators, press | Referral | O1, O7 |

## The cases

### 1. Supabase: launching as a ritual

- **Context.** Founded in 2020 by Paul Copplestone and Ant Wilson as "the open source Firebase alternative": hosted Postgres with auth, storage and instant APIs. **Starting advantages:** Y Combinator (summer 2020), seed money and a famous incumbent to be measured against; no large personal audience.
- **What they did.** A 2020 Hacker News thread carrying the "Firebase alternative" line brought the first wave of users. From 2021 the team bundled finished work into a **Launch Week**: one major announcement a day for five days, each with its own blog post, demo video and thread. Later editions added a hackathon and personalised, shareable "tickets" tied to a prize draw. They repeat it several times a year and number each one.
- **Results.** By the founders' account, that first thread multiplied hosted databases by an order of magnitude or more within days. The series reached Launch Week 15 in 2025, a year in which the company raised at multi-billion-dollar valuations (verify: Supabase blog and Launch Week archive). Many developer-tool companies now run launch weeks of their own.
- **Why it worked.** *Reach:* five legitimate stories instead of one, each for a different sub-audience, so ranking algorithms (1) get five chances. Tickets turn the owned audience (4) into social-graph exposure (3). *Retention:* existing users get a scheduled reason to return. *Resonance:* the incumbent's name explains the product in four words. A public date also forces shipping.
- **Steal this.** Batch three to five finished features, give each its own day and artefact, and end with something users make. Tier S version: a release week of three posts, each on the channel that fits it, not three Show HNs. See [relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md).
- **Caveats.** It needs real features: a thin week teaches your audience to skip the next (heuristic). Funding paid for videos and prizes, and prize draws for sharing are regulated in many places ([ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md); not legal advice). Postgres's rising popularity was a tailwind they did not create.

### 2. Plausible Analytics: an essay as the spike, no investors

- **Context.** A lightweight, privacy-first, open-source alternative to Google Analytics, started by Uku Täht around the end of 2018; Marko Saric joined as marketing co-founder in 2020. **Starting advantages:** almost none: two people, no funding, no audience, no backer. Timing helped later (privacy enforcement in Europe, the forced move to Google Analytics 4).
- **What they did.** Stopped announcing the product and argued the case instead: opinionated essays on privacy and on what Google Analytics costs a site, one of which led Hacker News in 2020. They made their own dashboard public as a live demo, published revenue milestones and a public roadmap, led with one number (script size against the incumbent's), bought no ads, and moved from the MIT licence to AGPL so the code could not be resold as a closed service.
- **Results.** By their own published account, recurring revenue was about $400 a month after more than a year of work and passed $1 million a year roughly two years after the second founder joined (verify: Plausible blog, bootstrapping posts).
- **Why it worked.** *Resonance:* a named enemy and a value readers already held; an essay clears a ranking algorithm (1) and newsletter editors (2) where a pitch does not. *Conversion:* the live demo shows the whole product before sign-up. Comparison pages kept earning search traffic (1) after the spike.
- **Steal this.** Write the argument your product is the conclusion of, and post that. Make the demo real data. Publish your numbers if trust is your edge. See [SEO and content marketing](../04-channels/amplification/seo-and-content-marketing.md).
- **Caveats.** The first year is the lesson: the same product earned almost nothing until someone owned distribution. Regulatory timing was luck. Several similar privacy-analytics tools launched in the same years and most stayed smaller.

### 3. Tailwind CSS: audience first, a contrarian idea, a paid complement

- **Context.** A utility-first CSS framework released in late 2017 by Adam Wathan with Jonathan Reinink, David Hemphill and Steve Schoger. **Starting advantages:** large. Wathan had a developer audience from a podcast, courses and live-coding streams, and was already independent; Schoger had a design-tips following. No investors or employer.
- **What they did.** Built it on streams, published an essay arguing for utility classes months before release, treated documentation as the main product surface, and launched major versions as events. Then sold complements to the same audience: a design book (2018) and Tailwind UI, a paid component library (2020).
- **Results.** Wathan's 2020 retrospective reported nearly $2 million of Tailwind UI revenue in its first five months (verify: his blog). The framework became a front-end default, including in AI-generated code.
- **Why it worked.** The owned audience (4) guaranteed a first hearing. *Resonance:* a polarising idea people argued about in public, which is free distribution through social graphs (3). *Retention:* the docs. *Revenue:* a free tool created demand for a paid complement, with docs traffic as the funnel.
- **Steal this.** Teach in public before you launch ([audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)). Publish the argument first and the tool second. Charge for a complement (components, templates, hosting, support), not the core ([monetization models](../07-monetization-and-funding/01-monetization-models.md)).
- **Caveats.** The funnel proved fragile. In January 2026 Wathan said publicly that the company had cut most of its engineering team: docs traffic was down about 40% since early 2023 and revenue close to 80%, which he attributed to AI assistants answering without a docs visit (verify: his statement in the Tailwind repository and the reporting on it). Being popular with allocator 7 pays nothing unless you own the relationship ([AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).

### 4. Bun: a benchmark, a one-line install, two launches

- **Context.** A JavaScript runtime, bundler, test runner and package manager in one binary, built largely alone by Jarred Sumner from 2021. **Starting advantages:** small: no company, no funding until after launch, and a following he grew while building by posting benchmark results. Deno had already taught the market to expect a Node successor (inference).
- **What they did.** Private beta in Discord, then a public beta in July 2022 with a landing page that led with benchmark charts, a one-line install and Node compatibility, so `bun install` worked in an existing project. Venture funding (as Oven) followed within weeks. Version 1.0 in September 2023 was a second launch with a keynote-style video.
- **Results.** By the author's recollection both launches led Hacker News, and the repository became one of the most-starred in its category. To the author's knowledge, Anthropic announced in December 2025 that it was acquiring Bun (verify: Bun blog).
- **Why it worked.** *Resonance:* one word, "fast", with numbers on the page. *Conversion:* adopt one piece without migrating anything. *Referral:* speed is a claim users can reproduce and screenshot. Allocators 1 and 3: Hacker News and X, fed by the arguments benchmarks always start.
- **Steal this.** Choose one measurable claim, publish the method, make first use incremental, and treat beta and 1.0 as two launches a year apart ([launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)).
- **Caveats.** Early releases crashed often enough to draw criticism: Reach arrived before Product truth was complete. Benchmarks invite hostile audits, so publish only what a stranger can rerun. Deno, announced by Node's own creator, shows that fame does not rescue Conversion when existing code will not run; it made Node and npm compatibility the headline of version 2 in 2024.

### 5. Astral (Ruff, then uv): drop-in speed, launched in sequence

- **Context.** Charlie Marsh released Ruff, a Python linter written in Rust, in 2022. **Starting advantages:** strong engineering experience and the freedom to work on it full-time, but a small following, no funding at first and no standing in Python tooling. Rewriting slow tools in a fast language was already a familiar story.
- **What they did.** Launched with a blog post arguing that Python tooling could be far faster, with benchmarks. Matched the incumbents' rule codes and configuration so switching was a small diff. Put well-known adopters and maintainers' testimonials high in the README. Founded Astral on seed funding in 2023, then launched uv in February 2024 as a drop-in for pip (`uv pip install`) and widened it later that year into a project and Python-version manager.
- **Results.** Large projects, FastAPI and pandas among them, switched linters in public pull requests within months, and uv became a common default in new tutorials and agent-written setup scripts (observation, not a measured share). To the author's knowledge, OpenAI announced an agreement to acquire Astral in 2026 (verify: Astral blog).
- **Why it worked.** *Product truth* you can measure with a stopwatch. *Conversion:* the incumbent's interface makes trial quick and reversible. *Reach* through ecosystems (6) and gatekeepers (2): each prominent project that switched showed the tool to all its contributors. Each launch spent trust the previous one had earned.
- **Steal this.** Copy the interface people already know. Help two or three respected projects migrate, only where it helps them, and ask to list them ([GitHub repo and README](../03-assets/03-github-repo-and-readme.md)). Launch the adjacent tool after the first is trusted.
- **Caveats.** Venture funding of core tooling worried part of the community, and an acquisition changes who steers the roadmap. Most tools have no single number as easy to demonstrate as speed.

### 6. Hoppscotch (first "Postwoman"): the link is the product

- **Context.** In 2019 Liyas Thomas, a developer in Kerala, India, built a free, browser-based, open-source API client as an answer to Postman. **Starting advantages:** none: no audience, funding or employer behind it. Many developers already found the incumbent heavy and account-gated (inference).
- **What they did.** Shipped a web app that worked on load, with no install and no sign-up. Wrote first-person "I built this" posts on developer blogging platforms; the project then reached Hacker News and GitHub Trending. Renamed it Hoppscotch in 2020 after criticism of the original name.
- **Results.** Tens of thousands of GitHub stars and, to the author's knowledge, a seed round of about $3 million in 2021 from an open-source-focused fund (verify: Hoppscotch blog).
- **Why it worked.** *Conversion:* time-to-first-value of seconds, because the link in every post was the working tool. *Resonance:* the pitch, a lightweight Postman in your browser, names the frustration. Allocators: blogging-platform feeds and editors (1, 2), then GitHub Trending (1) amplifying the first spike.
- **Steal this (Tier S).** If your tool can run in a browser tab, make that the launch link. Tell the story in the first person on [developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md). Test the name on people unlike you before launch: a rename costs links, search history and momentum.
- **Caveats.** Feeds were less crowded in 2019. The attention did not dislodge the incumbent, and stars are neither usage nor revenue ([GitHub discovery and trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md)).

### 7. n8n: a solo Show HN that compounded for six years

- **Context.** Jan Oberhauser built n8n, a node-based workflow automation tool you can self-host, alone in Berlin and released it in 2019. **Starting advantages:** none of note: no audience, no employer behind it and no funding at launch.
- **What they did.** Posted a Show HN that positioned it as an alternative to Zapier, with a one-line trial (`npx n8n`). Chose a source-available licence that forbids reselling, named the approach "fair-code" and argued for it in public. Then built compounding surfaces: a page per integration, a public library of user workflows, community-built nodes.
- **Results.** A seed round led by Sequoia followed within months. In 2025, after AI-agent workflows became a main use, the company raised at a reported valuation of about $2.5 billion (verify: n8n blog).
- **Why it worked.** *Resonance:* an alternative to a known product, on your own server, needs no explanation ([positioning](../01-foundations/05-positioning-narrative-and-messaging.md)). *Conversion:* one command. *Referral:* workflows are files users share, and each shared template is a search landing page (1). Platforms (6): every integration gives another community a reason to care. Later, creators' tutorials (2) carried it into the AI wave.
- **Steal this.** Make what users build shareable and indexable ([growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)). State your licence and the reason for it in the launch post, before anyone asks. Follow today's [Show HN rules](../04-channels/launch-platforms/hacker-news.md), which are stricter than in 2019.
- **Caveats.** Criticism that the licence is not open source has followed it from the start; decide whether you want that argument. The breakout came six years after launch, on a wave nobody could schedule: the patience was skill, the timing was luck.

### 8. Immich: one subreddit, constant releases, a patron

- **Context.** Alex Tran started Immich in 2022 as a self-hosted photo and video backup with a mobile app, an alternative to Google Photos. **Starting advantages:** none: a solo developer with no audience, funding or backer. Timing helped: Google had ended free unlimited photo storage the year before.
- **What they did.** Announced it in Reddit's self-hosting community, where the pain was daily, and kept coming back with frequent releases and plain release notes. Kept a prominent README warning that the project was under heavy development and must not be anyone's only backup. In 2024 the core team joined FUTO to work on it full-time, still open source and with no paywalled features; optional supporter licences came later.
- **Results.** One of the most-starred self-hosted projects on GitHub, a paid full-time team and a stable 2.0 release in 2025 (verify: Immich blog and release notes).
- **Why it worked.** *Beachhead:* one community with the exact pain ([audience, ICP and beachhead](../01-foundations/04-audience-icp-and-beachhead.md)). *Product truth:* parity on the incumbent's core job, automatic phone backup. *Retention:* a photo library is as sticky as software gets. *Reach:* a subreddit's ranking and moderators (1, 2), renewed by every release, then self-hosting creators and group chats (3).
- **Steal this (Tier S).** Find the community that already complains about your problem and become a regular there, inside its self-promotion rules ([Reddit](../04-channels/launch-platforms/reddit.md)). Treat every release as a small launch. Be blunt about immaturity: it buys trust.
- **Caveats.** A patron of this kind is rare and cannot be planned for ([open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)). Subreddit rules on self-promotion change; read the current ones before you post.

### 9. Ghostty: two years of private beta, then 1.0

- **Context.** A fast, native terminal emulator by Mitchell Hashimoto, co-founder of HashiCorp, begun as a side project around 2022. **Starting advantages:** as large as they come: a famous name, a big developer following and no need for revenue or investors.
- **What they did.** Ran a long invite-only beta through Discord with thousands of testers, wrote technical devlogs on his own blog, and held the public release until product, documentation, website and packages were all ready. Released 1.0 under the MIT licence on 26 December 2024, and later placed the project under a non-profit fiscal sponsor.
- **Results.** By the author's recollection it led Hacker News on release and gained stars by the tens of thousands in its first weeks (verify: the repository and the author's blog).
- **Why it worked.** Owned audience (4) plus scarcity: invitations were requested in public, so demand was visible in social graphs (3) before launch. *Product truth:* beta users had already found the rough edges, so day-one discussion was about quality, not bugs. *Resonance:* fast, feature-rich and native at once, where rivals made you choose.
- **Steal this.** Beta with real users until launch day is boring ([beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)). Write devlogs: they gather the right audience and become launch-day proof. Ship docs and packages with the release, not after it.
- **Caveats.** The size of the spike is not reproducible without the name. A holiday-week release suited an audience with free time and a founder who needed nothing from the press; do not generalise it (inference).

### 10. Zed: open-sourcing as the second launch

- **Context.** A high-performance code editor written in Rust by Nathan Sobo, Antonio Scandurra and Max Brunsfeld, veterans of the Atom editor and Tree-sitter. **Starting advantages:** strong: pedigree, venture funding and an existing base of beta users.
- **What they did.** Shipped first as a free, closed-source macOS beta. On 24 January 2024 they open-sourced it, with copyleft licences for the editor, a permissive one for the UI framework, a post explaining why, and live pairing sessions to bring contributors in. Linux support followed that year and Windows later, each announced as its own launch.
- **Results.** By the author's recollection the announcement was among the most-discussed developer launches of early 2024, outside contributors arrived at once, and the company raised a further round in 2025 (verify: Zed blog).
- **Why it worked.** Open-sourcing is a genuinely new event, so ranking algorithms (1) and moderators (2) treat it as news rather than a repost. *Referral and community:* users became contributors, and contributors widened platform support. *Resonance:* the Atom lineage plus speed you can see.
- **Steal this.** If you have a closed tool with users, schedule the open-sourcing as a launch: contribution guide, labelled first issues, public roadmap and live sessions in week one ([community and contributors](../06-post-launch-growth/02-community-and-contributors.md)). Make each new platform a launch too.
- **Caveats.** Pedigree and funding did much of the work. Editors are a brutal market: AI-first rivals took much of the attention in the same period, which no launch tactic controls.

### 11. shadcn/ui: changing the distribution format

- **Context.** A set of React components released in 2023 by the developer known as shadcn. **Starting advantages:** moderate: a following from earlier open-source work, no funding, and two popular foundations to build on, Tailwind CSS and Radix UI. He later joined Vercel.
- **What they did.** Refused the usual package. Components are copied into your repository, by hand or with a one-line CLI, and become your code. The site led with that distinction (not a component library, but code you own), showed every component live, and later added a registry so that others could distribute components the same way.
- **Results.** One of the most-starred front-end projects on GitHub and the default output of several AI app builders, Vercel's v0 among them (verify: the project site and repository).
- **Why it worked.** *Product truth:* it removed the real pain of component libraries, fighting them to customise. *Conversion:* adopt one component at a time. Embedded distribution: the code sits in thousands of repositories and starter templates (6) in a plain form that coding agents can read and reproduce (7), so assistants generate it by default (inference).
- **Steal this.** Question the default delivery format in your category. Make what you ship legible to coding agents: plain files, conventional structure, a CLI ([AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)). Build on the stack your audience already uses.
- **Caveats.** The payoff was reputation and a job (O7), not product revenue. Nobody can apply to be an AI default, and defaults move.

### 12. OpenClaw (2026): a viral agent, a forced rename, a security bill

- **Context.** A self-hosted personal AI agent that you message from chat apps and that acts on your own machine, released in late 2025 by Peter Steinberger as Clawdbot. **Starting advantages:** large: a founder with a previous exit (PSPDFKit), an engaged following, full-time freedom, and models that had just become good enough for the idea to work.
- **What they did.** Shipped in the open at high tempo, showed real sessions rather than staged demos, and let users extend it with shareable skills. When it went viral in January 2026, a trademark complaint forced a rename in mid-spike, to Moltbot and then OpenClaw.
- **Results.** To the author's knowledge: a six-figure star count within weeks, among the fastest climbs GitHub has seen; old handles seized by scammers during the rename; researchers reporting exposed installations and malicious skills; and in February 2026 the founder announcing that he was joining OpenAI, with the project moving to a foundation (verify all of it against the repository and the founder's blog, and check the project's current state).
- **Why it worked.** *Product truth* anyone could feel in one message. *Referral:* every user's chat transcript was a shareable artefact in social graphs (3) ([virality mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)). Platforms (6): skills let others build on it. Gatekeepers (2), creators and then the press, amplified what the graph had started.
- **Steal this.** Put your output where people already talk, in a form they can screenshot. Before you seek a spike, clear the name and hold every handle; in a rename, never release the old ones. Ship safe defaults before scale ([crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)).
- **Caveats.** Timing and founder profile explain much of the size. Stars measured curiosity, not retained use. AutoGPT in 2023 is the earlier example of the same curve ([AI launches](03-ai-launches.md)).

## Seven questions to take into your own plan

- [ ] **One verifiable claim.** What can a stranger confirm in five minutes, and where is the method published? (Bun, Ruff, Plausible)
- [ ] **The link is the product.** Does your launch link open a working tool, a live demo with real data or a one-line install? (Hoppscotch, Plausible, n8n)
- [ ] **Borrowed interface.** Which incumbent's commands, configuration or name can you match so that trying you is quick and reversible? (uv, Ruff, Supabase)
- [ ] **One room.** Which single community has this pain every day, and what are its self-promotion rules? (Immich, Tailwind)
- [ ] **The next launch.** What will you launch next quarter, and is this launch earning the trust that one will spend? (Supabase, Astral, Zed)
- [ ] **Spike-proofing.** At a hundred times the attention you planned for, what breaks first: the name, the handles, the licence argument or the security defaults? (OpenClaw, Hoppscotch, n8n)
- [ ] **Capture.** Which step of your funnel is a page view an AI assistant can absorb, and what owned relationship replaces it? (Tailwind, shadcn/ui)

Take the answers into the [launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md) and the [solo developer scenario](../09-scenarios/01-solo-developer-open-source-tool.md). Other launches worth the same six-part reading: Excalidraw, Deno, PostHog, Cal.com, Ollama, LangChain, AutoGPT, htmx, Uptime Kuma and Coolify.

## Related

- [Case studies: index and method](README.md) · [startups and SaaS](02-startups-and-saas.md) · [AI launches](03-ai-launches.md) · [consumer, hardware and crowdfunding](04-consumer-hardware-and-crowdfunding.md) · [failed and troubled launches](05-failed-and-troubled-launches.md) · [patterns across cases](06-patterns-across-cases.md)
- [Scenario: solo developer launching an open-source tool](../09-scenarios/01-solo-developer-open-source-tool.md) · [VC-backed startup](../09-scenarios/03-vc-backed-startup.md) · [AI product, model or agent](../09-scenarios/04-ai-product-model-or-agent.md)
- [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Reddit](../04-channels/launch-platforms/reddit.md) · [GitHub discovery and trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md) · [package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) · [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [Launch readiness and time to value](../02-pre-launch/01-launch-readiness-and-time-to-value.md) · [GitHub repo and README](../03-assets/03-github-repo-and-readme.md) · [docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [Relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md) · [monetization models](../07-monetization-and-funding/01-monetization-models.md) · [open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)

## Sources and verification

Written from the author's knowledge without web verification. Nothing below was re-checked on 2026-11-28; treat every dated or numeric claim as a lead to confirm.

**Repository files relied on**

- [STRUCTURE.md](../STRUCTURE.md) and [the Launch Equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md): vocabulary, equation terms, allocator numbering.
- [Hacker News](../04-channels/launch-platforms/hacker-news.md): Show HN base rates and current posting rules (web-researched).
- [GitHub discovery and trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md): why stars are not usage (web-researched).
- [Scenario: solo developer open-source tool](../09-scenarios/01-solo-developer-open-source-tool.md): the plan these cases are meant to inform.

**Official pages named in the text** (home pages and repositories only; find the named post or archive from there)

- [Supabase](https://supabase.com) and [supabase/supabase](https://github.com/supabase/supabase): blog, Launch Week archive.
- [Plausible Analytics](https://plausible.io) and [plausible/analytics](https://github.com/plausible/analytics): blog posts on bootstrapping and the licence change; the public dashboard.
- [Tailwind CSS](https://tailwindcss.com), [tailwindlabs/tailwindcss](https://github.com/tailwindlabs/tailwindcss) and [Adam Wathan's blog](https://adamwathan.me): the 2020 retrospective; the January 2026 statement.
- [Bun](https://bun.sh) and [oven-sh/bun](https://github.com/oven-sh/bun): blog, release history.
- [Astral](https://astral.sh), [astral-sh/ruff](https://github.com/astral-sh/ruff) and [astral-sh/uv](https://github.com/astral-sh/uv): blog, the README's list of adopters.
- [Hoppscotch](https://hoppscotch.io) and [hoppscotch/hoppscotch](https://github.com/hoppscotch/hoppscotch): blog, repository history.
- [n8n](https://n8n.io) and [n8n-io/n8n](https://github.com/n8n-io/n8n): blog, licence page.
- [Immich](https://immich.app) and [immich-app/immich](https://github.com/immich-app/immich): blog, release notes.
- [Ghostty](https://ghostty.org), [ghostty-org/ghostty](https://github.com/ghostty-org/ghostty) and [Mitchell Hashimoto's blog](https://mitchellh.com): devlogs, the 1.0 announcement.
- [Zed](https://zed.dev) and [zed-industries/zed](https://github.com/zed-industries/zed): blog.
- [shadcn/ui](https://ui.shadcn.com) and [shadcn-ui/ui](https://github.com/shadcn-ui/ui): documentation, repository.
- OpenClaw: its GitHub repository and Peter Steinberger's blog. Not linked here, because impostor handles and sites appeared during the rename: confirm the official address yourself.
- [Deno](https://deno.com): the version 2 announcement.

**Claims to verify before relying on them**

1. Supabase: founding year and accelerator batch; the size of the jump after the 2020 Hacker News thread; 2021 as the year of the first Launch Week; Launch Week 15 falling in 2025; the 2025 valuations.
2. Plausible: the roughly $400 monthly revenue figure and its date; when $1 million of annual revenue was passed; that an essay led Hacker News in 2020; the MIT-to-AGPL change.
3. Tailwind: the release date; the Tailwind UI revenue figure in the 2020 retrospective; the January 2026 layoff, traffic and revenue figures and their attribution to AI.
4. Bun: the July 2022 beta and September 2023 1.0 dates; the funding sequence; the December 2025 acquisition by Anthropic. Deno: that version 2 (2024) led with Node and npm compatibility.
5. Astral: Ruff's 2022 release; the 2023 seed round; uv's February 2024 launch; the named adopters; the 2026 acquisition agreement with OpenAI.
6. Hoppscotch: the 2019 start, the 2020 rename, and the size, year and lead investor of the seed round.
7. n8n: the 2019 Show HN; the Sequoia-led seed; the licence history; the 2025 valuation.
8. Immich: the 2022 start and first Reddit announcement; the 2024 FUTO arrangement and its terms; the supporter licences; the date of 2.0.
9. Ghostty: the length and size of the private beta; the 26 December 2024 release; the later non-profit fiscal sponsorship.
10. Zed: the 24 January 2024 open-sourcing and its licences; the Linux and Windows dates; the 2025 round.
11. shadcn/ui: the 2023 release; the creator's move to Vercel; which AI app builders default to it today.
12. OpenClaw: every item under Results, the sequence of names and the reason for the rename, and what has happened to the project since February 2026.
