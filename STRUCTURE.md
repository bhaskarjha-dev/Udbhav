# STRUCTURE — Map, Shared Vocabulary and Authoring Conventions

This file is the contract for **Udbhav** (*The Ultimate Launch*), the launch knowledge base: what it is for, the vocabulary every file shares, the exact file tree, and the rules every file follows. Read it before reading or extending anything else. **Research status:** web research was paused at the owner's request on 28 November 2026. Files written since then are knowledge-based and follow section 8 at the end of this file. Unless your task says that research has resumed for your files, do not call `search_web`, `tools/resolve_urls.py` or `tools/fetch_text.py`. The plan for resuming the research is in [14-future-research/](14-future-research/README.md).

## 1. Mission

Answer one question exhaustively and executably:

> Given a finished (or nearly finished) creation — a product, tool, service, model, paper or breakthrough — how should **any** creator (solo developer → startup → enterprise → lab) release it so that it earns the **maximum attention, adoption and durable benefit** (users, revenue, sponsorship, investment, media, reputation, community, partnerships) for the creator, the users and every stakeholder, in the short term and the long term?

The reader is a builder who is good at making and has no system for distribution. They need three things at once: **exhaustive** coverage (nothing important missing), **prioritisation** (what matters most at their resource level), and **executable** detail (exact steps, timing, copy, checklists).

## 2. Shared vocabulary (use these terms exactly)

### 2.1 The Launch Equation

`Outcome ≈ Product truth × Reach × Resonance × Conversion × Retention × Referral` — repeated over many launches and compounded through owned assets. It is multiplicative: a zero in any term zeroes the result.

| Term | Question it answers |
|---|---|
| **Product truth** | Does it deliver real value, fast, for a specific person? |
| **Reach** | How many of the *right* people are exposed, and how many times? |
| **Resonance** | Does the message land in five seconds (positioning, story, proof, novelty)? |
| **Conversion** | How little friction is there between interest and first value (time-to-first-value, TTFV)? |
| **Retention** | Do they keep using it? |
| **Referral** | Do they tell others (built-in loops + remarkability)? |

### 2.2 The seven attention allocators

Who decides what people see. Every channel is a mix of these; winning a channel means serving its allocator's objective.

1. **Ranking algorithms** — feeds, trending pages, search, app-store charts.
2. **Human gatekeepers** — editors, moderators, journalists, newsletter writers, list maintainers, programme committees.
3. **Social graphs and dark social** — word of mouth, DMs, group chats, team Slack.
4. **Owned audiences** — email list, followers, existing users, your community.
5. **Paid placement** — ads, sponsorships, paid creators.
6. **Platforms and ecosystems** — marketplaces, registries, integrations, partner channels.
7. **AI answer engines and agents** — ChatGPT, Gemini, Claude, Perplexity, AI Overviews, coding agents that choose tools on a user's behalf.

### 2.3 Phases (T = launch day, in days)

`P0 Foundations` (strategy, before T-90) → `P1 Pre-launch` (T-90 … T-1) → `P2 Launch` (T0 … T+7) → `P3 Sustain` (T+8 … T+30) → `P4 Compound` (T+31 onward, including relaunch cycles).

### 2.4 The cascade (how channels are orchestrated)

`Seed → Ignite → Amplify → Capture → Compound`

- **Seed** — small rooms, beta users, allies, proof collected.
- **Ignite** — one to three spike channels fired inside a compressed window.
- **Amplify** — secondary channels cite the ignition ("front page of HN", "5k stars in 3 days") to create surround sound.
- **Capture** — convert borrowed attention into owned assets: email subscribers, followers, stars, installs, community members, customers.
- **Compound** — evergreen assets, growth loops, and the next launch.

### 2.5 Other shared terms

- **Channel classes:** Owned · Earned · Paid · Borrowed (partners, platforms, marketplaces) · Embedded (product-led loops).
- **Spike vs compounding:** spike channels decay in hours to days (HN, Product Hunt, press, a viral post); compounding channels grow for months to years (SEO, docs, evergreen video, registries, integrations, email list, community, AI-engine presence).
- **Outcome families:** `O1` Attention · `O2` Adoption · `O3` Advocacy and virality · `O4` Revenue (sales, sponsorship) · `O5` Investment and grants · `O6` Media and press · `O7` Reputation and career capital · `O8` Community and contributors · `O9` Partnerships and ecosystem position · `O10` Durable discoverability (search, AI, ecosystem defaults).
- **Resource tiers:** `Tier S` solo or indie (≤ ~$500, nights and weekends) · `Tier M` small team (~$5k–50k, 1–3 people on the launch) · `Tier L` funded startup or enterprise ($50k+, dedicated marketing/PR). Tag tactics with tiers wherever cost or effort matters.
- **Creator archetypes:** solo OSS developer · indie/bootstrapped SaaS · VC-backed startup · AI product/model lab · researcher/academic · consumer app · hardware · enterprise/large company · creator (book, course, content) · game studio.
- **Running example:** *Flakehound* — a **fictional** open-source CLI (Rust, MIT licence) built by a solo developer that detects, reproduces and explains flaky tests locally and in CI. Installable via `brew`, `cargo`, `npx`, `pip`/`uvx`, Docker and a GitHub Action; fictional site `flakehound.dev`; possible future paid team dashboard "Flakehound Cloud". Use it whenever a worked example is needed so files stay consistent, and always label it fictional.

## 3. File tree and ownership

`LEAD` = written by the coordinating author. Letters = research slices (see section 7). Paths are fixed: link to them even before they exist.

```
README.md                                   LEAD  entry point and full index
PLAYBOOK.md                                 LEAD  the answer in one document (master synthesis)
STRUCTURE.md                                LEAD  this file
SOURCES.md                                  LEAD  generated index of every external source
00-intent/                                  LEAD
  01-intent-from-first-principles.md
  02-rewritten-brief.md
  03-assumptions-and-open-questions.md
01-foundations/                             A
  01-first-principles-of-launch.md
  02-launch-equation-and-master-framework.md
  03-objectives-and-outcome-map.md
  04-audience-icp-and-beachhead.md
  05-positioning-narrative-and-messaging.md
  06-virality-and-word-of-mouth-mechanics.md
  07-launch-types-timing-and-cadence.md
02-pre-launch/                              B1
  01-launch-readiness-and-time-to-value.md
  02-audience-building-and-waitlists.md
  03-beta-seeding-and-social-proof.md
  04-supporter-and-relationship-mobilization.md
  05-validation-and-message-testing.md
03-assets/                                  B2
  01-website-and-landing-page.md
  02-launch-video-and-demos.md
  03-github-repo-and-readme.md
  04-docs-quickstart-and-onboarding.md
  05-brand-visuals-and-press-kit.md
  06-launch-content-inventory.md
04-channels/
  00-channel-map-and-prioritization.md      LEAD
  launch-platforms/                         C
    hacker-news.md
    product-hunt.md
    reddit.md
    lobsters-and-tech-aggregators.md
    launch-directories-and-listing-sites.md
    maker-and-indie-communities.md
  social/                                   D
    x-twitter.md
    linkedin.md
    youtube.md
    short-form-video.md
    bluesky-mastodon-threads.md
    discord-slack-telegram-communities.md
  developer-ecosystem/
    github-discovery-and-trending.md        E1
    package-registries-and-marketplaces.md  E1
    developer-blogging-platforms.md         E1
    awesome-lists-and-curated-collections.md E1
    developer-newsletters.md                E2
    ai-and-llm-discovery.md                 E2
  international/
    global-and-regional-channels.md         E2
  amplification/
    press-and-media-relations.md            F1
    influencers-and-creators.md             F1
    podcasts-and-interviews.md              F1
    events-conferences-and-talks.md         F1
    paid-advertising-and-sponsorships.md    F2
    seo-and-content-marketing.md            F2
    partnerships-integrations-and-comarketing.md F2
    email-and-owned-audience.md             F2
05-launch-execution/                        G1
  01-master-timeline.md
  02-launch-day-runbook.md
  03-launch-week-and-first-30-days.md
  04-crisis-and-failure-recovery.md
  05-relaunching-and-continuous-launching.md
06-post-launch-growth/                      G2
  01-converting-spikes-into-compounding-assets.md
  02-community-and-contributors.md
  03-activation-retention-and-feedback-loops.md
  04-growth-loops-and-product-led-distribution.md
07-monetization-and-funding/                H
  01-monetization-models.md
  02-open-source-sponsorship-and-grants.md
  03-fundraising-and-investor-attention.md
  04-accelerators-programs-and-credits.md
  05-reputation-career-and-ecosystem-capital.md
08-measurement/                             G2
  01-metrics-and-kpis.md
  02-analytics-attribution-and-tooling.md
09-scenarios/
  01-solo-developer-open-source-tool.md     I1  (flagship worked example)
  02-indie-saas-or-bootstrapped-product.md  I1
  03-vc-backed-startup.md                   I1
  04-ai-product-model-or-agent.md           I1
  05-research-breakthrough-or-paper.md      I2
  06-consumer-mobile-app.md                 I2
  07-hardware-or-physical-product.md        I2
  08-enterprise-b2b-or-large-company.md     I2
  09-creator-content-book-or-course.md      I2
  10-games.md                               I2
10-case-studies/                            J
  README.md
  01-open-source-and-developer-tools.md
  02-startups-and-saas.md
  03-ai-launches.md
  04-consumer-hardware-and-crowdfunding.md
  05-failed-and-troubled-launches.md
  06-patterns-across-cases.md
11-templates/                               K1
  README.md
  show-hn-post.md
  product-hunt-kit.md
  reddit-posts.md
  x-launch-thread.md
  linkedin-launch-post.md
  launch-blog-post.md
  launch-email-sequence.md
  press-release-and-journalist-pitch.md
  influencer-and-newsletter-outreach.md
  readme-template.md
  landing-page-copy.md
  launch-video-script.md
  sponsor-and-investor-pitch.md
  supporter-mobilization-messages.md
12-checklists/                              K2
  master-launch-checklist.md
  launch-readiness-scorecard.md
  channel-submission-tracker.md
  channel-submission-tracker.csv
  launch-day-checklist.md
13-risks-ethics-anti-patterns/              K2
  01-why-launches-fail.md
  02-anti-patterns-and-myths.md
  03-ethics-legal-and-platform-rules.md
14-future-research/                         LEAD  the research that was paused, and how to resume it
  README.md
  01-research-work-packages.md
  02-open-items-in-researched-files.md
  03-status-and-claims-by-file.md
  04-method-tools-and-lessons.md
  research-status.csv
tools/                                      LEAD
  check_kb.py
  build_sources.py
  build_research_status.py
  check_links.py
  resolve_urls.py
  fetch_text.py
  research_workflow.py
  manifest.txt
```

## 4. Authoring conventions

### 4.1 Every researched file starts like this

```markdown
# <Title>

> **Phase:** P1–P2 · **Outcomes:** O1, O2 · **Tiers:** S / M / L · **Last researched:** 2026-11-27

## TL;DR
- 4–7 bullets that give the answer, not a teaser.
```

…and ends with `## Related` (relative links into the tree) and `## Sources` (every external source actually used, as `- [Title](URL) — what it supports`).

### 4.2 Skeletons by file type

- **Channel file** (slices C, D, E1, E2, F1, F2): `TL;DR` → `Scorecard` (table: allocators · class · spike or compounding · impact 1–5 · effort 1–5 · cost · time-to-result · best for · poor fit; label it *editorial judgment*) → `How it really works` (ranking mechanics, gatekeepers, written and unwritten rules, "as of Nov 2026") → `Before you post` → `Playbook` (numbered, with timing) → `Copy and format examples` (short; full templates live in `11-templates/`) → `After you post` (engagement, follow-up, capture) → `Metrics and realistic expectations` → `Mistakes that kill it` → `Advanced / Tier M–L tactics` → `Related` → `Sources`.
- **Scenario file** (I1, I2): `TL;DR` → `Who this is for and what winning looks like` (O1–O10 ranked) → `Launch Equation diagnosis` (usual bottleneck) → `Channel stack` (must / should / could table) → `Timeline` (T-xx → T+90) → `Launch-day sequence` → `Budget by tier` → `Monetization and funding path` → `Metrics and honest expectations` → `Pitfalls specific to this scenario` → `Worked example` → `Related` → `Sources`.
- **Case study** (J): per case — `Context` → `What they did` (timeline, channels) → `Results` (sourced numbers) → `Why it worked` (mapped to the Launch Equation and allocators) → `Steal this` → `Caveats` (luck, survivorship, what has changed since).
- **Template** (K1): `When to use` → `Rules in 60 seconds` (link to the channel file) → fill-in template in a code block → worked example(s) using the running example → variations → pre-flight checklist → common mistakes. Templates need no `TL;DR` or `Sources`.
- **Checklist** (K2, `12-checklists/`): `- [ ]` items grouped by phase, each tagged Must / Should / Could and by tier, each linking to the file that explains it.

### 4.3 Style

- Second person, imperative, concrete: exact steps, numbers, timings, examples. No hype, no filler, no scene-setting introductions.
- Tables for comparisons, numbered lists for procedures, `- [ ]` for checklists.
- Depth target: foundation, channel and scenario files roughly 2,000–4,000 words, with a ceiling of about 4,500 unless a required table needs more or the brief asks for more; templates and checklists as long as they need to be. Depth means specifics, never padding.
- Cross-link generously using relative paths to the exact files above. Do not duplicate another slice's subject: summarise in one to three lines and link.
- GitHub-flavoured Markdown. No images. No HTML except `<details>` and `<br>` inside tables. Mermaid `flowchart` diagrams are allowed where they clarify.
- UTF-8, LF line endings, final newline, one paragraph per line (no hard wrapping).

## 5. Evidence and honesty rules (non-negotiable)

1. **No fabrication.** Never invent statistics, quotes, people, dates, prices or URLs. Cite only URLs that appeared in your search results, or the canonical official page of a well-known site you are certain of. Search results arrive as opaque redirect links (`vertexaisearch.cloud.google.com/grounding-api-redirect/…`): never cite those; resolve each to its direct URL with `tools/resolve_urls.py` first. For claims that matter, read the primary page yourself with `tools/fetch_text.py`; search summaries are machine-written and can be wrong.
2. **Cite at the point of use.** Every number, platform rule, price, quote or named case carries an inline link to its source where it is stated, and the source is repeated under `## Sources`.
3. **Label what is not sourced.** Practitioner wisdom without a source: `(heuristic)`. Your own reasoning: `(inference)`. Anything you tried and failed to confirm: `(unverified)`.
4. **Date what changes.** Platform mechanics, prices and programme availability change fast. Verify by search, write "as of Nov 2026", and say so when sources conflict or predate 2025. If something listed in the scope notes no longer exists, say so and give the current replacement.
5. **Prefer primary sources** — official guidelines, platform documentation, founders' own post-mortems, datasets and studies — over SEO listicles. Where only secondary sources exist, write "reported by".
6. **Honest odds.** State what typically happens (base rates), not only best cases. Flag survivorship bias.
7. **Ethics.** Recommend only tactics that comply with platform rules and the law. Warn explicitly against vote rings, fake stars or reviews, astroturfing, undisclosed paid endorsements and spam. Where a grey-area tactic is widespread, describe the risk and give the clean alternative.
8. **Not professional advice.** Say so wherever legal, tax, securities or immigration topics come up.

## 6. Checking your work

`python3 tools/check_kb.py <your dir or files>` must report `0 errors` for the files you own. It verifies the H1, `## TL;DR`, `## Sources`, that every relative link resolves to an existing or planned file, that no search-redirect URLs remain, and that no `TODO`/`TBD`/`FIXME` remain. `--stats` prints word and URL counts.

Two helpers support the evidence rules:

- `python3 tools/resolve_urls.py` (no arguments) reads the search results recorded in your own transcript and prints the direct URL behind every source of your new searches (`--all` lists every search again; `--conversation <ID>` or `--match "<words from one of your queries>"` select a transcript explicitly; redirect links can also be passed as arguments).
- `python3 tools/fetch_text.py '<url>' --grep '<keyword>'` prints the readable text of a public page so a rule, price or quote can be checked first-hand. If a site refuses the request or shows an anti-bot challenge, it stops; do not work around that.

## 7. Scope notes per slice

These are **minimum topic checklists and leads to verify, not verified facts**. Names are starting points: confirm each still exists and works as described as of Nov 2026, drop or replace what does not, and add what is missing. Each bullet is one file.

### Slice A — `01-foundations/`

- `01-first-principles-of-launch.md` — what a launch really is; attention scarcity; the seven allocators and each one's objective; why good products stay invisible (default outcome is silence, power laws, cumulative advantage — e.g. the Salganik/Watts MusicLab experiment); diffusion of innovations (Rogers), the chasm (Moore), Bass model, threshold models (Granovetter), effective frequency and surround sound; launch as a multiplier on product truth, not a substitute.
- `02-launch-equation-and-master-framework.md` — the equation in depth with diagnostics per term; phases P0–P4; the cascade; spike vs compounding; converting borrowed attention into owned assets; minimum effective launch vs maximal launch; tiers S/M/L; a decision tree for choosing launch shape.
- `03-objectives-and-outcome-map.md` — every purpose of a launch (O1–O10 plus feedback/learning, hiring, category creation, standard-setting, morale): leading indicators, the levers and channels that drive each, typical timelines, trade-offs between objectives, choosing one primary objective plus guardrails; stakeholder benefit map (creator, users, contributors, sponsors, investors, employer, ecosystem).
- `04-audience-icp-and-beachhead.md` — ICP, jobs-to-be-done, beachhead market, 1,000 true fans, early adopters vs mainstream, mapping watering holes, audience research methods, persona-to-channel fit, user vs buyer vs champion.
- `05-positioning-narrative-and-messaging.md` — positioning (e.g. April Dunford), category design, strategic narrative (e.g. Andy Raskin), one-liner formulas, naming, message hierarchy, proof points, objection handling, enemy/stakes/why-now, founder story, per-channel message adaptation, message testing.
- `06-virality-and-word-of-mouth-mechanics.md` — why things spread (e.g. Berger's STEPPS), K-factor and cycle time, kinds of virality, remarkability and demo-ability, shareable artifacts, status and identity, dark social, seeding (influentials vs easily influenced), build-in-public, controversy and its risks; honest caveat that virality is probabilistic — raise odds through surface area and repeated shots.
- `07-launch-types-timing-and-cadence.md` — soft launch, private/public beta, waitlist, hard launch, rolling launches, launch weeks, launching repeatedly, stealth vs build-in-public, embargoed launch, event-anchored launch; timing by day/time/season; collisions to avoid; news-jacking; readiness vs perfectionism; first-year cadence.

### Slice B1 — `02-pre-launch/`

- `01-launch-readiness-and-time-to-value.md` — readiness bar; minimising TTFV (one-line install, playground, no-signup demo); surviving a traffic spike; analytics and feedback channels in place; pricing/sponsor links live; licence, privacy, terms, name and handle clearance; security basics; the "wow in 30 seconds" test.
- `02-audience-building-and-waitlists.md` — starting before you are ready; build in public; email list and waitlist mechanics (including referral waitlists); teaser campaigns; earning standing in communities before you ask; timeline T-90 → T0.
- `03-beta-seeding-and-social-proof.md` — private beta and design partners; recruiting the first 10–100 users by hand; collecting testimonials, benchmarks, case studies and logos before launch; fixing top friction; identifying champions; third-party validation.
- `04-supporter-and-relationship-mobilization.md` — the launch crew (friends, users, communities, investors, employees); what you may and may not ask on each platform; briefing documents; warming up journalists, newsletter writers, creators and partners; allies list and lightweight CRM.
- `05-validation-and-message-testing.md` — smoke tests, landing-page and fake-door tests, headline tests, small-room launches, five-second tests, pricing tests, pre-sales as validation, go/no-go criteria, pre-mortem.

### Slice B2 — `03-assets/`

- `01-website-and-landing-page.md` — anatomy of a high-converting launch page, above-the-fold rules, proof, CTA, performance and resilience, Open Graph/social cards, email capture, analytics, differences between OSS and SaaS pages, tooling.
- `02-launch-video-and-demos.md` — formats (launch film, walkthrough, GIF/terminal cast, interactive demo, live demo); script structure; production tools and budgets from DIY to agency; platform-specific cuts; titles and thumbnails; captions; examples.
- `03-github-repo-and-readme.md` — README anatomy; repo metadata (description, topics, social preview); releases and changelog; community health files; issue/PR templates; good first issues; Discussions; `FUNDING.yml`; licence choice and its effect on adoption and monetisation; pre-launch hygiene.
- `04-docs-quickstart-and-onboarding.md` — quickstart, tutorials, reference (e.g. Diátaxis); playgrounds; examples and templates galleries; docs as marketing; AI-ready docs; first-run experience; migration and comparison pages.
- `05-brand-visuals-and-press-kit.md` — name, logo, colour, screenshots, social banners, OG images, press-kit contents, media page, consistency.
- `06-launch-content-inventory.md` — master list of every content asset with specs; atomising one core piece into many; canned replies for predictable objections; production timeline; format-by-channel table.

### Slice C — `04-channels/launch-platforms/`

- `hacker-news.md` — Show HN rules and guidelines; how ranking, flags and voting-ring detection work; title craft; timing; what to link; first comment; comment engagement; what HN rewards and punishes; second-chance pool; reposting rules; traffic expectations and spike readiness.
- `product-hunt.md` — how Product Hunt works as of Nov 2026 (featuring, ranking, the launch day cycle, hunters, teaser pages, comments, rules on soliciting votes); preparation timeline; relaunching; realistic traffic and conversion; when it is and is not worth it.
- `reddit.md` — rules and self-promotion norms, karma/age filters, moderators; a categorised list of relevant subreddits with their self-promotion rules; formats that work; engagement; Reddit's weight in search and AI answers; Reddit ads; what gets you banned.
- `lobsters-and-tech-aggregators.md` — Lobsters, Slashdot, Tildes, daily.dev, DZone, Hacker Noon, Techmeme, Lemmy instances, Stack Overflow, Quora and similar; how each admits content.
- `launch-directories-and-listing-sites.md` — categorised, assessed list: launch platforms, software review sites, OSS directories, AI-tool directories, deal sites; which are worth the time; free vs paid; submission process; batching strategy; scams to avoid.
- `maker-and-indie-communities.md` — Indie Hackers, WIP, Peerlist, build-in-public circles, hackathon platforms, recurring "what are you working on" threads, founder communities.

### Slice D — `04-channels/social/`

- `x-twitter.md` — ranking signals and link handling as of Nov 2026; launch-thread anatomy; native video; hooks; quote-post chains; replies; communities; build-in-public; timing; creator amplification; ads.
- `linkedin.md` — ranking signals; personal profile vs company page; founder-led content; employee advocacy; formats; engagement-pod risks; newsletters and live events; B2B reach; ads.
- `youtube.md` — YouTube as search engine and evergreen asset; launch, demo and tutorial videos; titles, thumbnails, retention; Shorts; working with tech creators; premieres and live streams.
- `short-form-video.md` — TikTok, Reels, Shorts: formats that work for launches, hooks, cadence, UGC creators, paid amplification, relevance by product type.
- `bluesky-mastodon-threads.md` — who is where, discovery mechanics (starter packs, feeds, hashtags, boosts), etiquette, cross-posting.
- `discord-slack-telegram-communities.md` — launching into existing communities (finding them, showcase-channel rules, regional messaging groups) and building your own (platform choice, when to start, onboarding, moderation, events).

### Slice E1 — `04-channels/developer-ecosystem/` (four files)

- `github-discovery-and-trending.md` — how Trending, Explore, topics and search surface repos; the star snowball; fake-star research and GitHub's rules; releases; GitHub's own programmes and editorial features; star-to-user conversion.
- `package-registries-and-marketplaces.md` — a matrix from tool type to every place it should be published: language registries, OS package managers, containers, cloud marketplaces, editor/IDE marketplaces, browser stores, app stores, SaaS ecosystems, AI ecosystems (model hubs, MCP registries, agent stores), CI marketplaces, infra registries, install one-liners and binary releases; listing optimisation; featuring mechanisms; supply-chain trust signals.
- `developer-blogging-platforms.md` — own blog as canonical; cross-posting to dev.to, Hashnode, Medium, Hacker Noon, DZone, freeCodeCamp, Substack and similar; canonical URLs; post types; titles that travel.
- `awesome-lists-and-curated-collections.md` — awesome-* lists and their contribution criteria, curated collections, alternatives lists; PR etiquette; timing; long-tail value.

### Slice E2 — newsletters, AI discovery, international

- `04-channels/developer-ecosystem/developer-newsletters.md` — newsletters by ecosystem with how each takes submissions; how editors choose; pitching; timing relative to launch.
- `04-channels/developer-ecosystem/ai-and-llm-discovery.md` — the seventh allocator: how AI assistants and coding agents pick sources and tools; GEO/AEO evidence; `llms.txt`; agent-readable docs; MCP servers; presence in the sources models cite; monitoring AI visibility; crawler policy; risks and unknowns.
- `04-channels/international/global-and-regional-channels.md` — China, Japan, Korea, India, Russia/CIS, Europe, Latin America, Southeast Asia and others: the equivalent communities, aggregators, newsletters and press; localisation; time-zone relay launches.

### Slice F1 — `04-channels/amplification/` (earned media)

- `press-and-media-relations.md` — what is newsworthy; media lists; pitch anatomy; embargo vs exclusive; press releases and wires; outlet tiers; journalist-request services; agencies vs DIY; awards and lists; Wikipedia notability and conflict-of-interest rules; analyst relations.
- `influencers-and-creators.md` — creator tiers; finding the right ones by niche; organic seeding; paid sponsorship with sourced price ranges; briefs and contracts; disclosure law; affiliate and ambassador programmes; measurement; red flags.
- `podcasts-and-interviews.md` — guesting strategy; shows by niche; pitching; preparation; repurposing; live audio, AMAs, webinars and streams.
- `events-conferences-and-talks.md` — launching at events (trade shows, startup stages, developer and research conferences); CFPs; meetups; hackathons; demo days; your own launch event; costs and return; follow-up.

### Slice F2 — `04-channels/amplification/` (paid, SEO, partners, email)

- `paid-advertising-and-sponsorships.md` — when paid helps at launch; every paid surface (search, social, Reddit, newsletters, podcasts, developer ad networks, creators, out-of-home, app-store ads); budgets by tier; creative testing; measurement; startup ad credits.
- `seo-and-content-marketing.md` — keyword strategy for a launch; comparison and alternative pages; programmatic SEO; docs SEO; backlinks from launch; free tools as marketing; the effect of AI answers on clicks; timelines.
- `partnerships-integrations-and-comarketing.md` — borrowed distribution: building on bigger platforms, launch partners, showcase pages, affiliates and resellers, bundles, foundations and standards bodies, customer co-marketing; platform risk.
- `email-and-owned-audience.md` — list building; launch sequence; deliverability; tooling; one-to-one personal outreach; in-product and community announcements; benchmarks; compliance.

### Slice G1 — `05-launch-execution/`

- `01-master-timeline.md` — integrated T-90 → T+90 timeline across all workstreams; 2-week, 6-week and 12-week variants; solo vs team responsibilities; critical path; a 7-day minimum viable launch.
- `02-launch-day-runbook.md` — hour-by-hour sequence with time zones; channel ordering; roles; response SLAs; monitoring; real-time amplification; handling criticism and bugs live; solo and team versions; what not to do.
- `03-launch-week-and-first-30-days.md` — second-wave channels, follow-up content, visible shipping momentum, turning users into proof, retro, long-tail work.
- `04-crisis-and-failure-recovery.md` — flop and crisis scenarios with response playbooks; diagnostic tree (reach vs resonance vs conversion); when and how to relaunch legitimately; incident communications; maker wellbeing.
- `05-relaunching-and-continuous-launching.md` — every major release as a launch; launch weeks; milestone launches; platform rules on relaunching; launch tiering; a year-one launch calendar.

### Slice G2 — `06-post-launch-growth/` and `08-measurement/`

- `06/01-converting-spikes-into-compounding-assets.md` — capture mechanisms, nurture, retargeting, turning launch artifacts into evergreen assets, channel half-lives, avoiding the post-launch trough.
- `06/02-community-and-contributors.md` — first 100 members, contributor ladder, governance, recognition, events, ambassador programmes, DevRel, burnout prevention.
- `06/03-activation-retention-and-feedback-loops.md` — activation and aha moments, onboarding, cohorts, feedback collection (including the PMF survey), fast iteration, public roadmap and changelog.
- `06/04-growth-loops-and-product-led-distribution.md` — viral, content, paid and sales loops; embedded virality; templates, plugins and integrations as distribution; referral programmes; open-source-led and community-led growth.
- `08/01-metrics-and-kpis.md` — north star; funnel metrics by phase and outcome; channel metrics; OSS and SaaS specifics; vanity vs actionable; launch scorecard.
- `08/02-analytics-attribution-and-tooling.md` — UTM conventions, analytics tools, GitHub traffic (short retention — export it), download statistics, star tracking, mention monitoring, dark-social attribution, dashboards, launch log.

### Slice H — `07-monetization-and-funding/`

- `01-monetization-models.md` — every model (hosted/cloud, open core, dual licence, support, usage-based, paid plugins, sponsorware, lifetime deals, donations, education, ads/sponsor slots, enterprise features, source-available licences); launch pricing; payment infrastructure; when to monetise; sourced cases.
- `02-open-source-sponsorship-and-grants.md` — sponsorship platforms, corporate sponsorship outreach, sponsorware, grant programmes and funds worldwide, bounties, realistic income data, fiscal hosts.
- `03-fundraising-and-investor-attention.md` — signals investors watch, inbound vs outbound, OSS-focused investors, angels, timing with accelerators, announcing funding as a second launch, crowdfunding, non-dilutive options, the case for staying bootstrapped.
- `04-accelerators-programs-and-credits.md` — accelerators, startup programmes and cloud/AI credits, fellowships, competitions, public innovation programmes by region; how launch traction feeds applications.
- `05-reputation-career-and-ecosystem-capital.md` — indirect returns (personal brand, offers, speaking, recognition programmes, citations, acquisition interest, hiring and employer brand) and how to capture them deliberately.

### Slice I1 — `09-scenarios/01`–`04`

- `01-solo-developer-open-source-tool.md` — **flagship**: a complete end-to-end plan for the running example on a Tier S budget — prioritised channel stack, six-week timeline, exact launch-day sequence, full funnel, monetisation paths, 90-day and 12-month follow-up, honest expectations, decision points, linking into every detailed file.
- `02-indie-saas-or-bootstrapped-product.md` · `03-vc-backed-startup.md` · `04-ai-product-model-or-agent.md` (demos, model hubs, benchmarks and leaderboards, papers, AI communities and newsletters, API launch, cost of going viral, agent ecosystems).

### Slice I2 — `09-scenarios/05`–`10`

- `05-research-breakthrough-or-paper.md` (preprints, project pages, code release, paper threads, institutional press offices and embargoes, science journalism, protecting IP before disclosure) · `06-consumer-mobile-app.md` (store optimisation and featuring, creators, waitlists, referral loops, paid acquisition) · `07-hardware-or-physical-product.md` (crowdfunding, reservations, review units, trade shows, retail, certification) · `08-enterprise-b2b-or-large-company.md` (launch tiering, internal enablement, analysts, lighthouse customers, keynote launches) · `09-creator-content-book-or-course.md` (pre-orders, launch teams, cart-open/close, podcast tours, affiliates) · `10-games.md` (wishlists, demos and festivals, streamers, early access, storefront mechanics).

### Slice J — `10-case-studies/`

- `README.md` (index and method) · `01-open-source-and-developer-tools.md` · `02-startups-and-saas.md` · `03-ai-launches.md` · `04-consumer-hardware-and-crowdfunding.md` · `05-failed-and-troubled-launches.md` · `06-patterns-across-cases.md` (cross-case synthesis, luck vs skill, survivorship caveat). Aim for 8–14 well-sourced cases per file, including 2024–2026 launches, each mapped to the Launch Equation.

### Slice K1 — `11-templates/`

One file per template listed in the tree, plus a `README.md` index. Each follows the template skeleton and uses the running example.

### Slice K2 — `12-checklists/` and `13-risks-ethics-anti-patterns/`

- `12/master-launch-checklist.md` — exhaustive, phase-ordered, Must/Should/Could, tier-tagged, linked.
- `12/launch-readiness-scorecard.md` — a scored rubric across product truth, TTFV, positioning, assets, audience, proof, channels, operations, measurement and monetisation, with go/no-go thresholds.
- `12/channel-submission-tracker.md` and `.csv` — every venue with category, URL, fit, cost, submission method, rule note, timing, priority tier and blank status columns.
- `12/launch-day-checklist.md` — one page.
- `13/01-why-launches-fail.md` — failure taxonomy mapped to the equation; base rates; diagnostics.
- `13/02-anti-patterns-and-myths.md` — myths and anti-patterns with the correct alternative.
- `13/03-ethics-legal-and-platform-rules.md` — platform manipulation rules, endorsement and fake-review law, email law, trademark and licence compliance, claim substantiation, fundraising-announcement rules, AI disclosure; not legal advice.

## 8. Files written without web research (from 28 November 2026)

On 28 November 2026 the owner asked for the knowledge base to be completed from existing understanding, without further web research. Files written after that point are **knowledge-based**: they come from the author's own knowledge and from the files already in the repository. They follow every convention above, with these changes, which take precedence where they differ from section 5.

1. **No web tools.** Do not call `search_web`, `tools/resolve_urls.py` or `tools/fetch_text.py`, and do not fetch pages any other way.
2. **Header.** In the header block, replace "Last researched" with `**Evidence basis:** author knowledge, not web-verified (YYYY-MM-DD)`, using the date you write the file.
3. **Durable before volatile.** Lead with mechanisms, procedures, decision rules and examples that stay true. Give a volatile fact (a price, fee, limit, ranking behaviour, programme term, date or audience size) only if you are confident of it, phrase it as knowledge at the time of writing, and tell the reader which official page to check. Never present such a fact as checked, and never write "as of Nov 2026" for something you did not verify.
4. **No invented specifics.** Never fabricate statistics, quotes, people, dates, prices or URLs. If you do not know, say what to check and where. Prefer a range labelled `(heuristic)` to false precision.
5. **Links.** Link only to home pages and official pages whose address you are certain of. Do not guess deep links: name the page in words instead.
6. **Reuse what is verified.** Where a web-researched file in the repository covers a fact, link to it and agree with it instead of restating the fact from memory.
7. **Sources section.** Title it `## Sources and verification`. Say in one line that the file was written from the author's knowledge without web verification. Then list the repository files it relies on, the canonical references named in the text (books, papers, official pages), and the specific claims a reader should verify before relying on them. End the section with a bulleted list introduced by the bold label **Verify before relying on this:**, naming each claim and the official page where it can be checked. The research plan in `14-future-research/` is compiled from these lists, so every knowledge-based file needs one, templates and checklists included.
8. **Length.** 1,500–3,000 words per file is enough; templates and checklists as long as they need to be.
