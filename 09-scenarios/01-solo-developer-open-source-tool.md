# Scenario: Solo Developer Launching an Open-Source Tool (Flagship Worked Example)

> **Phase:** P0–P4 (T-42 → T+365) · **Outcomes:** O1–O10 · **Tiers:** S (scaling notes for M / L) · **Last researched:** 2026-11-28

This is the complete plan for the case this knowledge base was built around: one person, a finished open-source tool, no audience and almost no budget. It uses *Flakehound*, a **fictional** MIT-licensed Rust CLI that finds, reproduces and explains flaky tests. Every Flakehound number, date and line of copy is illustrative. Each step links to the file that explains it in depth; platform facts are as of Nov 2026.

## TL;DR

- **The plan.** In six weeks: get first value under five minutes, seed 10–20 real users and public proof, stock every registry, then fire one spike (Show HN, Sunday 12:00 US Eastern) with r/rust as the second ignition, pitch newsletters with the result, capture attention into stars, watchers and an email list, and compound through docs, registries, AI-engine hygiene and weekly releases. The essentials cost $15–$150 of a $500 ceiling (heuristic).
- **Honest odds.** Of 49,635 Show HN posts in the year to 25 Nov 2026, half finished with 2 points or fewer, 2.9% reached 50 points and 1.6% reached 100 ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). A quiet launch day is the most likely outcome; the plan is built so that it still leaves compounding assets and a legitimate second attempt.
- **Bottleneck.** Reach starts near zero, but fix in the order Product truth → Retention → Conversion → Resonance → Reach ([Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md)). Borrowed attention poured into a slow install is wasted.
- **Gates you cannot route around.** Hacker News is restricting Show HNs from accounts that are new to the site ([/showlim](https://news.ycombinator.com/showlim)), forbids asking anyone to upvote or comment, and forbids generated or AI-edited text ([Show HN rules](https://news.ycombinator.com/showhn.html), [guidelines](https://news.ycombinator.com/newsguidelines.html)). Earn the account, write by hand, tell nobody about the thread.
- **Winning is usage, not stars.** Target at T+90 (heuristic): 100 repositories running Flakehound weekly, 1,000 stars, 300 subscribers, 5 outside contributors. Stars "barely scratch the surface" of adoption ([Scarf](https://about.scarf.sh/post/below-the-surface-why-open-source-needs-analytics/)); fake ones are banned, help for less than two months and then become a liability ([GitHub](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies), [He et al.](https://arxiv.org/abs/2412.13459)).
- **Money comes late and mostly from companies.** 60% of surveyed maintainers are unpaid (Tidelift, reported by [Socket](https://socket.dev/blog/the-unpaid-backbone-of-open-source)). Plan for $0–$100 a month from sponsorship in year one (heuristic) and build towards company sponsors, paid support and a hosted team product.
- **The launch is the first of many.** Ship weekly, relaunch each new test-runner integration to its own community, and return to HN only with a significantly different version, once or twice a year ([HN moderator tips](https://news.ycombinator.com/item?id=22336638)).

## Who this is for and what winning looks like

You are one developer with a working open-source tool, about ten hours a week, at most about $500 (Tier S) and no audience. The fear of staying invisible is rational: developers created more than 230 new repositories every minute in 2025 ([Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/)) and GitHub now serves more than 225 million developers ([Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)). Nobody finds a repository by accident. Attention is allocated, and this plan works through the allocators one by one ([first principles of launch](../01-foundations/01-first-principles-of-launch.md)).

**Running example (fictional).** Flakehound 1.0 supports pytest, Jest and `cargo test`. Its author has a day job, 40 followers and a Hacker News account with a few years of occasional comments. The position ("flaky-test debugger"), its three pillars and five objections are worked out in [positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md); this file executes them.

Outcomes ranked for this scenario. Targets are heuristic planning numbers for Flakehound, not forecasts; rank your own with the [objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md).

| Rank | Outcome | Winning at T+90 | Winning at T+365 | Detail |
|---|---|---|---|---|
| 1 | O2 Adoption | 100 repositories run it weekly | 1,000+, including one well-known project | [Activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md) |
| 2 | O10 Durable discoverability | On every registry; a top result for "flaky tests" in GitHub and registry search | Named by AI assistants for narrow prompts; in three curated lists | [GitHub discovery](../04-channels/developer-ecosystem/github-discovery-and-trending.md), [SEO](../04-channels/amplification/seo-and-content-marketing.md) |
| 3 | O1 Attention | One spike reaching 5,000+ of the right people | Three spikes: 1.0, a new runner, 2.0 | [Channel map](../04-channels/00-channel-map-and-prioritization.md) |
| 4 | O3 Advocacy | Ten unprompted public mentions | "Found with Flakehound" appears in other projects' pull requests | [Virality mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md) |
| 5 | O8 Community | Five outside contributors | A co-maintainer | [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md) |
| 6 | O7 Reputation | Known as "the flaky-test person" in one community | A talk accepted; inbound job or consulting offers | [Reputation and career capital](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md) |
| 7 | O4 Revenue | Sponsor button live; first sponsor | $200–$2,000 a month from sponsors, support or pilots | [Monetization models](../07-monetization-and-funding/01-monetization-models.md) |
| 8 | O9 Partnerships | One integration merged upstream | Listed in a framework's or CI vendor's docs | [Partnerships](../04-channels/amplification/partnerships-integrations-and-comarketing.md) |
| 9 | O6 Media | One newsletter feature | A podcast interview | [Newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) |
| 10 | O5 Investment and grants | Not pursued | One application, or a deliberate no | [Fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md) |

**Floor** that still justifies the six weeks: 20 teams using it weekly, ten real conversations with users, 150 stars and a position you have tested. **Stretch:** 500 weekly-active repositories and 5,000 stars.

## Launch Equation diagnosis

Run the six tests in [the Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md) before choosing channels. Typical readings for a solo open-source tool, in fix order:

| Term | Typical state | Test and pass line | Fix before T0 |
|---|---|---|---|
| Product truth | Works on the author's repository only | Five strangers run it on their own code; three find a real flake | Narrow to the runners that work; fix the top three failures ([validation](../02-pre-launch/05-validation-and-message-testing.md)) |
| Retention | Unknown: a CLI is run once and forgotten | The CI integration is still in the workflow after 14 days | Make the GitHub Action the default path |
| Conversion | Needs a toolchain, a compile and a config file | Stopwatch: install to first reproduced flake in under five minutes on a clean machine (heuristic) | Prebuilt binaries, one-line installs, a `flakehound demo` command ([readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)) |
| Resonance | The README explains the architecture, not the pain | Four of five strangers can say what it is and who it is for after five seconds | Position sentence, recording and install line on the first screen ([README](../03-assets/03-github-repo-and-readme.md)) |
| Reach | Near zero | Reach map: your list, followers and rooms where you are a known member | Borrow it: HN, r/rust, newsletters, registries |
| Referral | Nothing travels | You can state the loop in one sentence | Reports and PR comments carry "found with Flakehound" ([growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)) |

**Usual bottleneck: Reach. Usual mistake: attacking it first.** The equation multiplies, so work down the table and spend borrowed attention last. Three facts from 2026 sharpen the diagnosis:

1. **Supply exploded.** Show HN posts rose from 2–3% of all HN stories to over 12% by December 2025, while their average score fell to 9.04 against 19.53 for all stories ([snubi](https://snubi.net/posts/Show-HN/)). This Week in Rust stopped taking project links by pull request because 40+ link submissions arrived each week, most of them project updates ([TWiR](https://github.com/rust-lang/this-week-in-rust/issues/8575)).
2. **Gatekeepers now screen for effort and human authorship.** "Don't post quickly-generated one-offs; anybody can do that now" ([Show HN rules](https://news.ycombinator.com/showhn.html)). Evidence of depth (commit history, a design write-up, bugs found in real projects) is now part of Resonance (inference).
3. **Agents allocate attention too.** As of September 2026 developers start more than 40% of pull requests with an agent ([Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/)): more changes wait on CI, and more tools are chosen by agents reading registries and docs (inference; [AI discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).

Why launches fail in general: [why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md).

## Channel stack

Must = do all of them, in this order. Should = do when the musts are green. Could = later or optional. Numbers in brackets are the attention allocators from [STRUCTURE.md](../STRUCTURE.md). Scoring across all channels: [channel map and prioritisation](../04-channels/00-channel-map-and-prioritization.md).

| # | Channel | Why it is in the stack | Fires |
|---|---|---|---|
| | **Must, in this order** | | |
| 1 | [Repository and README](../03-assets/03-github-repo-and-readme.md) as the landing page | Every channel sends people here; Show HNs linking to a GitHub repo reached 50 points 1.3× as often as other links (correlation, [The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)) | Public T-35, final T-7 |
| 2 | [Registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) | Compounding discovery by people, package search and coding agents (6, 7) | T-14 → T-7 |
| 3 | [Beta seeding](../02-pre-launch/03-beta-seeding-and-social-proof.md) and upstream fixes | Product truth, proof and the first word of mouth (3) | T-28 → T-8 |
| 4 | Capture plumbing ([email and owned audience](../04-channels/amplification/email-and-owned-audience.md)) | A spike with nothing to catch it is a rented crowd (4) | Live by T-7 |
| 5 | [Show HN](../04-channels/launch-platforms/hacker-news.md) | The one free post that can put a developer tool in front of thousands of peers in a day; harsh base rate (1, 2) | T0, 12:00 ET |
| 6 | [Reddit](../04-channels/launch-platforms/reddit.md): r/rust plus one problem-focused subreddit | Second ignition; r/rust is also the only source for This Week in Rust's Projects/Tooling section ([TWiR](https://github.com/rust-lang/this-week-in-rust/issues/8575)) (1, 2) | T0 + 2.5 h or T+1 |
| 7 | [Docs quickstart](../03-assets/04-docs-quickstart-and-onboarding.md) and a launch post on your own domain | The canonical page that search and AI retrieval will cite (1, 7) | T0 |
| 8 | [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) | Human curators carry proof into inboxes (2) | T+1 → T+3 |
| | **Should** | | |
| 9 | [X](../04-channels/social/x-twitter.md), [Bluesky and Mastodon](../04-channels/social/bluesky-mastodon-threads.md), [LinkedIn](../04-channels/social/linkedin.md) | Supporting channels when you have no audience; they carry the demo clip into dark social (1, 3) | T0 + 10 min |
| 10 | [Lobsters](../04-channels/launch-platforms/lobsters-and-tech-aggregators.md) | High-signal peers; invitation-only (2) | When eligible |
| 11 | Cross-posts on [developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md); the [Rust forum's announcements category](https://users.rust-lang.org/c/announcements/6) | Search tail; Rust users who avoid Reddit | T+1 → T+3 |
| 12 | [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) | Durable curated placement (2) | When thresholds are met |
| 13 | [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) hygiene | The seventh allocator; about half a day of work | T-14 → T+30 |
| 14 | Demo on [YouTube](../04-channels/social/youtube.md) | Evergreen proof you can link anywhere | T-7 |
| 15 | [Community chats](../04-channels/social/discord-slack-telegram-communities.md) and [maker communities](../04-channels/launch-platforms/maker-and-indie-communities.md) | Dark social; only rooms where you already take part (3) | T+1 → |
| 16 | [Integrations and partnerships](../04-channels/amplification/partnerships-integrations-and-comarketing.md) | Borrowed distribution that compounds (6) | T+30 → |
| 17 | [Podcasts](../04-channels/amplification/podcasts-and-interviews.md), [meetups and conferences](../04-channels/amplification/events-conferences-and-talks.md) | Reputation and deep trust (2) | T+14 → |
| | **Could** | | |
| 18 | [Launch directories](../04-channels/launch-platforms/launch-directories-and-listing-sites.md) such as [DevHunt](https://devhunt.org/), a weekly vote for developer tools | A cheap listing and a link | T+7 |
| 19 | [Product Hunt](../04-channels/launch-platforms/product-hunt.md) | Optional second spike once you have testimonials; its rules were not verified for this file (unverified) | T+30 → T+60 |
| 20 | Data study plus [press pitch](../04-channels/amplification/press-and-media-relations.md) | A real news hook: "flaky tests in 100 popular repositories" (2) | T+45 |
| 21 | One [sponsored newsletter slot](../04-channels/amplification/paid-advertising-and-sponsorships.md) | Paid reach only after organic proof (5) | T+30 |
| 22 | [Creators](../04-channels/amplification/influencers-and-creators.md), [short-form video](../04-channels/social/short-form-video.md), [regional communities](../04-channels/international/global-and-regional-channels.md) | Only with spare energy or visible regional pull | Later |

### Rules that shape the stack (as of Nov 2026)

- **Hacker News.** A Show HN must be something people can try, ideally with no sign-up; landing pages, blog posts and minor releases do not qualify ([Show HN rules](https://news.ycombinator.com/showhn.html)). Accounts new to the site are currently blocked from posting one, with no published threshold ([/showlim](https://news.ycombinator.com/showlim)). Read [Hacker News](../04-channels/launch-platforms/hacker-news.md) before anything else.
- **Reddit.** Reddit's rule pages refused automated checks for this file (unverified). Read each subreddit's rules on the day and lead with the technical lesson, not the product. This Week in Rust's editors pick project links only from r/rust posts that follow its guidelines ([TWiR](https://github.com/rust-lang/this-week-in-rust/issues/8575)).
- **Lobsters.** Invitation-only; "self-promo should be less than a quarter of one's stories and comments in the last year" and new users cannot submit their own work for their first 70 days ([Lobsters](https://lobste.rs/about)). Join at T-42 and you are eligible at T+28.
- **Newsletters.** [Console](https://console.dev/selection-criteria) reviews two or three developer tools a week, lists pre-1.0 betas separately, takes submissions at hello@console.dev and sells no reviews. [Changelog News](https://changelog.com/news/submit) has a form and says "submitting your own work is also encouraged". [PyCoder's Weekly](https://pycoders.com/submissions) takes links for the pytest audience. [Software Testing Weekly](https://softwaretestingweekly.com/) and [DevOps Weekly](https://www.devopsweekly.com/) are single-curator newsletters: send one short personal email. This Week in Rust still takes pull requests for human-written articles ([repository](https://github.com/rust-lang/this-week-in-rust)).
- **Awesome lists.** awesome-rust wants 50 stars or 2,000 crates.io downloads ([contributing](https://github.com/rust-unofficial/awesome-rust/blob/main/CONTRIBUTING.md)); awesome-cli-apps wants a project more than three months old with more than 20 stars ([contributing](https://github.com/agarrharr/awesome-cli-apps/blob/master/contributing.md)).
- **GitHub Trending** has no submission form; it follows star velocity created elsewhere (heuristic).

### Firing order

```mermaid
flowchart LR
  S["Seed: T-28 to T-8, beta users, upstream fixes, quotes"] --> I["Ignite: T0, Show HN then r/rust"]
  I --> A["Amplify: T+1 to T+7, newsletters, social, cross-posts"]
  A --> C["Capture: always on, star, watch, email, Discussions"]
  C --> K["Compound: T+8 onward, registries, docs, lists, integrations"]
  K --> N["Next launch: new runner, then 2.0"]
```

**One live thread at a time.** A solo developer can answer one busy comment thread well. HN goes first; Reddit follows when HN is either settled or clearly quiet. A front-page run often amplifies itself, because trending pages, aggregators and newsletter curators watch HN (heuristic).

### Where to publish: registries and marketplaces

Publish everywhere a developer or an agent might look, with the same one-line description on every surface. Depth: [package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md).

| Surface | Install line (fictional) | Ready by | Verified note |
|---|---|---|---|
| GitHub Releases | Prebuilt binaries and checksums for Linux, macOS and Windows | T-35 | With release assets in place, [cargo-binstall](https://github.com/cargo-bins/cargo-binstall) installs your binaries without compiling |
| crates.io | `cargo install flakehound` | Name at T-42 | Names are first-come, first-served and a publish is permanent ([Cargo Book](https://doc.rust-lang.org/cargo/reference/publishing.html)) |
| Homebrew | `brew install flakehound/tap/flakehound` | T-14 | Name the tap repository `homebrew-tap` ([Homebrew](https://docs.brew.sh/How-to-Create-and-Maintain-a-Tap)). homebrew-core normally wants a repository at least 30 days old with 75 stars, or 225 when you submit your own project ([policy](https://docs.brew.sh/Package-Acceptance-Policy)); only then does `brew install flakehound` work |
| npm | `npx flakehound` | T-14 | A thin wrapper package that fetches the platform binary (heuristic pattern) |
| PyPI | `uvx flakehound` | T-14 | maturin's `bin` bindings ship a Rust binary as a wheel ([maturin](https://www.maturin.rs/bindings)) |
| Container registry | `docker run ghcr.io/flakehound/flakehound` | T-14 | For CI systems other than GitHub Actions |
| GitHub Marketplace | `uses: flakehound/flakehound-action@v1` | T-14 | Needs its own public repository with a single `action.yml` at the root and a unique name; listed immediately, without review ([GitHub](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace)) |
| Agent surfaces | Markdown docs, `llms.txt`, an optional MCP server | T-14 → T+30 | The [MCP Registry](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/), an open catalogue of MCP servers, launched in preview in September 2025. `llms.txt` is cheap hygiene, not a proven signal: see [AI discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) |
| Community packaging | Scoop, winget, AUR, nixpkgs | T+30 → | Accept users' pull requests; do not maintain these alone (heuristic) |

**Skip at Tier S:** paid ads, PR agencies, paid "launch boosting" and anything that sells votes, stars or reviews ([anti-patterns and myths](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md), [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).

## Timeline

Worked dates: T-42 is Sunday 29 Nov 2026 and T0 is Sunday 10 Jan 2027. Budget ten to twelve hours a week. The generic version is the [master timeline](../05-launch-execution/01-master-timeline.md); every action also appears in the [master launch checklist](../12-checklists/master-launch-checklist.md).

### Six weeks to T0

| Week | Deliverables | Gate |
|---|---|---|
| **1 · Decide**<br>T-42 → T-36 | Write the launch brief: outcome ranking, beachhead and position sentence ([audience and beachhead](../01-foundations/04-audience-icp-and-beachhead.md), [launch type and date](../01-foundations/07-launch-types-timing-and-cadence.md)). Score yourself on the [readiness scorecard](../12-checklists/launch-readiness-scorecard.md). Reserve the name on GitHub, crates.io, npm, PyPI, a container registry, the domain and social handles. If your HN, Reddit or Lobsters history is thin, start contributing today; the HN file says T-60 or earlier. Start a metrics log ([metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)). | Three developers can repeat your position sentence back |
| **2 · First value fast**<br>T-35 → T-29 | Make the repository public. Automate releases; ship every install line; add `flakehound demo` on a bundled flaky project, so first value needs no setup; zero-config first run; readable errors; a compatibility table; the GitHub Action in its own repository. | A stranger on a clean machine reproduces a flake in under five minutes |
| **3 · Seed and prove**<br>T-28 → T-22 | Recruit 10–20 beta users one at a time: people who complained publicly about flaky tests, colleagues, maintainers ([supporter mobilisation](../02-pre-launch/04-supporter-and-relationship-mobilization.md), [message templates](../11-templates/supporter-mobilization-messages.md)). Run Flakehound on 20 public repositories and send three to five hand-verified fixes upstream, each with its reproduction command. Collect quotes with permission. Measure CI overhead and write down the method. | Five ran it on real code, three found a real flake, two are quotable. If not, move T0 |
| **4 · Assets**<br>T-21 → T-15 | README first screen, a 20–30 second terminal recording, a one-page site, the quickstart, the launch post, a "Why not retries?" page and a small press kit ([site](../03-assets/01-website-and-landing-page.md), [demo](../03-assets/02-launch-video-and-demos.md), [visuals](../03-assets/05-brand-visuals-and-press-kit.md), [content inventory](../03-assets/06-launch-content-inventory.md)). Repository settings: a 1280×640 social preview ([GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)) and up to 20 topics ([GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)). Wire up capture: email signup, Discussions, `FUNDING.yml`, CONTRIBUTING and five issues labelled `good first issue`, which GitHub surfaces to newcomers ([GitHub](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels)). | Five-second test: four of five strangers pass |
| **5 · Test and stock**<br>T-14 → T-8 | Run the message tests and watch three people install in silence. Publish a release candidate to every registry. Do the AI-discovery hygiene. Draft every post by hand from the [templates](../11-templates/README.md). List ten newsletters and podcasts in the [submission tracker](../12-checklists/channel-submission-tracker.md) ([CSV](../12-checklists/channel-submission-tracker.csv)). Open the email list ([audience building](../02-pre-launch/02-audience-building-and-waitlists.md)). Tell beta users the date and ask only for honest use. | Every install path green on clean CI runners; all copy drafted |
| **6 · Freeze and rehearse**<br>T-7 → T-1 | Feature freeze at T-7; tag v1.0.0 at T-2; re-test every install line at T-1. Write your answers to the five objections. Re-read each platform's rules, because they change. Clear all of T0 and the evening of T+1. | [Launch-day checklist](../12-checklists/launch-day-checklist.md) complete; go or no-go |

If a gate fails, move T0. A week's delay costs nothing; a first impression cannot be repeated (heuristic).

### T+1 to T+90

| Window | Do | Detail |
|---|---|---|
| T+1 → T+7 | Second-wave posts and newsletter pitches; answer every issue within 24 hours; ship v1.0.1 crediting reporters; publish a retrospective with real numbers; apply to awesome-rust once eligible; if HN gave no attention, repost at T+7 | [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md) |
| T+8 → T+30 | Weekly releases; interview ten activated users; two problem-led articles ("how to reproduce a flaky pytest test"); pitch two podcasts; hallway demos at FOSDEM, 30–31 Jan 2027 ([FOSDEM](https://fosdem.org/2027/)); Lobsters once eligible; first integration pull request | [SEO and content](../04-channels/amplification/seo-and-content-marketing.md) |
| T+31 → T+90 | homebrew-core once you pass the star threshold; awesome-cli-apps at T+55, when the repository is three months old; directories and optional Product Hunt; the data study; v1.1 adds a runner and launches to that community; sponsor outreach to companies in `ADOPTERS.md` | [Spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md) |

### Twelve months

| Quarter | Launch moment | Compounding work | Money |
|---|---|---|---|
| Q1 (to T+90) | 1.0, then 1.1 with a new runner | Registries, lists, docs, first contributors | Sponsor button; first company ask |
| Q2 | Go or Java support: a second beachhead with its own community launch; a meetup talk | Contributor ladder; integration in a framework's docs | Paid support or a fixed-price "flaky-test audit" |
| Q3 | Flakehound 2.0: a significantly different version earns a second Show HN, linked to the first ([HN moderator tips](https://news.ycombinator.com/item?id=22336638)) | A "state of flaky tests" report from public data; conference proposals | Grant applications where the fit is real; design partners for Flakehound Cloud |
| Q4 | Cloud private beta; an anniversary post with honest numbers | Rerun the diagnosis; drop channels that never converted | Decide: hobby, sponsor-funded project or company |

Cadence and relaunch rules: [relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md).

## Launch-day sequence

Worked date: Sunday 10 Jan 2027, 12:00 US Eastern (17:00 UTC, 18:00 CET). The evidence for the slot is correlational. Over the year to 25 Nov 2026, Show HNs posted in the 12 PM Eastern hour reached 50 points most often (4.1% against 2.9% overall), Sunday was the best day (3.3%) and Tuesday the most crowded (9,069 posts); 14 of 360 Sunday-noon posts reached 50 points ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). A study of 138 repository launches found 12–17 UTC the best window for star gains ([arXiv 2511.04453](https://arxiv.org/abs/2511.04453)). Sunday also costs a solo developer no leave. If you cannot attend for six hours then, take the early US evening or a weekday midday ([Hacker News](../04-channels/launch-platforms/hacker-news.md)); being present matters more than the slot. Minute-level template: [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

| Time (ET / UTC) | Action |
|---|---|
| T-1, 11:00 / 16:00 | Go or no-go. Test every install line in a clean container. Record baseline metrics. |
| 10:00 / 15:00 | Pre-flight: install matrix again; dashboards open; launch post live on your domain, not yet shared. |
| 12:00 / 17:00 | Submit the Show HN. Title as in the worked example; URL is the repository; text is your backstory. Check it is on /shownew; if the text did not attach, post it as the first comment ([HN moderator tips](https://news.ycombinator.com/item?id=22336638)). |
| 12:05 / 17:05 | Email beta users: 1.0 is out, with the repository and release notes. No mention of HN. |
| 12:10 / 17:10 | One complete post each on X, Bluesky, Mastodon and LinkedIn: hook, native demo clip, install line, link. No mention of HN. |
| 12:15–14:30 | Live in the thread. Answer every comment, fastest in the first hour. Concede real limits. Fix any README confusion that comes up twice. |
| 14:30 / 19:30 | **Decision.** On the front page: stay with HN all evening and move r/rust to T+1. Not on it: keep answering, and post to r/rust now. |
| 14:30–18:00 | The live thread gets your full attention. Hotfix install bugs and say so where they were reported. |
| 18:00 / 23:00 | Triage issues; label them; thank reporters by name. |
| 19:00 / 00:00 | Log the day: HN points, comments and best rank; GitHub unique visitors, stars, clones and referrers; installs per registry; signups; issues opened. Stop. |
| T+1 morning | Newsletter submissions with whatever proof exists; Rust forum announcement; cross-post with a canonical link. |
| T+1 evening | r/rust if not yet posted, otherwise the second subreddit; answer everything. |
| T+2 → T+3 | Ship v1.0.1; tell the list what you fixed; submit to DevHunt. |

Rules for the day, all verified:

- **Ask nobody for anything.** "Please don't ask friends to upvote or comment" ([Show HN rules](https://news.ycombinator.com/showhn.html)); "Don't solicit upvotes, comments, or submissions" ([guidelines](https://news.ycombinator.com/newsguidelines.html)); "Make sure your friends don't post booster comments" ([YC launch instructions](https://news.ycombinator.com/yli.html)). The HN file documents posts sunk by a casual mention in a group chat, so mention the thread nowhere.
- **Write the text yourself.** "Write your text by hand. Don't use an LLM to generate any of it" ([HN moderator tips](https://news.ycombinator.com/item?id=22336638)).
- **Stay.** "Reply when comments start appearing. Take breaks, but don't leave the thread for long without answering" ([YC launch instructions](https://news.ycombinator.com/yli.html)).
- **If it stalls, leave it.** "Please don't delete and repost the same story" ([HN FAQ](https://news.ycombinator.com/newsfaq.html)).
- **Export traffic.** GitHub shows repository visitors for the past 14 days only ([GitHub](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)); save it at T+1, T+7 and T+14.

**Fallback if HN shows /showlim.** Do not borrow an account or ask someone to submit for you; soliciting submissions is against the guidelines. Make r/rust the ignition at 12:30 ET, keep taking part on HN, and bring the Show HN back with 1.1 or 2.0 when the account is eligible.

## Capture plan

Attention from a spike is gone in 24–48 hours ([Hacker News](../04-channels/launch-platforms/hacker-news.md)). Every page a visitor lands on must offer one cheap way to stay in touch. Depth: [converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md).

| Asset | How | Where the ask lives | T+90 target (heuristic) |
|---|---|---|---|
| Stars | A free bookmark and social proof; never incentivised | Top of the README | 1,000 |
| Release watchers | GitHub can notify a user of new releases only | One line under the install block | 100 |
| Email list | Monthly release notes plus one flaky-test lesson; [Buttondown](https://buttondown.com/pricing) is free for the first 100 subscribers | Site, docs footer, release notes | 300 |
| Discussions | Public Q&A that search and AI engines can read; no chat server until about 50 weekly actives (heuristic) | Issue-template link | 30 threads |
| Adopters and quotes | `ADOPTERS.md` by pull request; ask every user whose issue you solve | After a fix | 10 names |
| Sponsors | `FUNDING.yml` adds the sponsor button ([GitHub](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository)) | Repository sidebar | 1–3 |

**Measure without spying.** Ship no telemetry, or opt-in only; developer tools lose trust fast over silent tracking (heuristic). Count activation from public signals: code search for the Action's `uses:` line and the config file, registry downloads, issues and Discussions. Tooling: [analytics, attribution and tooling](../08-measurement/02-analytics-attribution-and-tooling.md).

## Budget by tier

| Line | Tier S (solo, ≤ ~$500) | Tier M ($5k–50k) | Tier L ($50k+) |
|---|---|---|---|
| Domain, site, docs | Domain about $15–$20 a year; free static hosting (heuristic) | A designer for site and brand | Brand system, localisation |
| Demo | Terminal recording, $0 | Edited 90-second video | Launch film or event |
| Email, analytics | $0: free email tier, GitHub traffic | Paid tiers, product analytics | Marketing automation |
| Paid reach | None before T+30; then at most one niche newsletter slot from a $250 reserve | Two or three sponsored newsletters; disclosed creator demos | PR agency, analysts, ads |
| Signing | Optional: Apple Developer Program, $99 a year ([Apple](https://developer.apple.com/programs/)), only if you ship signed macOS installers | Yes | Yes |
| People | You: one live thread at a time | One person per live channel, so HN, Reddit and Product Hunt can run on the same day | A launch week: one announcement a day |
| Community | Stickers for contributors, $50–$100, never for stars | Part-time developer advocate, travel | Community team, booths |

Typical Tier S spend before T0 is $15–$150. **What scaling changes:** money and people buy breadth and polish, meaning more channels fired in parallel, better assets and paid reach. They do not buy the two ignition channels. HN and Reddit cannot be purchased, and the maker still has to be in the thread. For team or funded launches read [indie SaaS](02-indie-saas-or-bootstrapped-product.md), [VC-backed startup](03-vc-backed-startup.md), [AI product](04-ai-product-model-or-agent.md) and [enterprise](08-enterprise-b2b-or-large-company.md).

## Monetization and funding path

Not legal, tax or financial advice; sponsorship is normally taxable income, so check your own situation.

| Stage | When | Do | Realistic income |
|---|---|---|---|
| 0. Plumbing | T-7 | GitHub Sponsors profile and `FUNDING.yml`. Sponsorships from personal accounts carry no fee; from organisations, up to 6% ([GitHub](https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors)). One tier for individuals ($5) and one for companies ($100–$500 a month: logo, priority triage). Publish a `funding.json` | $0 |
| 1. Sponsorship | T0 → T+90 | Ask companies, not individuals: in 2022 nearly 40% of Sponsors funding came from organisations, and an organisation's sponsorship was worth almost 15 times an individual's ([GitHub](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/)). When an employee's issue is solved, point to the company tier | $0–$100 a month (heuristic) |
| 2. Services | T+90 → | Paid support, priority fixes, a fixed-price "flaky-test audit", workshops | A few engagements a year (heuristic) |
| 3. Product | Month 6 → | Flakehound Cloud (fictional): hosted history, team dashboard, alerts. Pre-sell to five to ten design partners before building; keep the CLI MIT and say so in the README | First pilots only (heuristic) |
| 4. Grants and capital | When the fit is real | Table below; investors only if you choose the company path | Lumpy |
| Throughout | | Career capital: jobs, consulting, talks | Often the largest return for a solo developer (heuristic) |

Grant programmes, verified Nov 2026:

| Programme | Status | Fit for a new solo tool |
|---|---|---|
| [NLnet](https://nlnet.nl/themes/) | NGI Zero Commons Fund is closed; its final call ended 1 June 2026 ([NLnet](https://nlnet.nl/commonsfund/)). Restack and CodeSupply fund €5,000–€50,000 with a call every two months; next deadline 3 Jan 2027. EU-supported funds need a European dimension, and proposals must be "made by humans, not AI" ([NLnet](https://nlnet.nl/propose/)) | Possible, if you are eligible and the tool serves the fund's theme |
| [Sovereign Tech Fund](https://www.sovereign.tech/programs/fund) | Work must cost more than €50,000 and concern "open digital base technologies" | No, until you are infrastructure |
| [GitHub Secure Open Source Fund](https://github.com/open-source/github-secure-open-source-fund) | $10,000 per project in three tranches; rolling applications; a three-week security programme | Later, once other projects depend on you |
| [FLOSS/fund](https://floss.fund/blog/announcing-floss-fund/) | $10,000–$100,000 per recipient from $1 million a year; apply by publishing `funding.json` | Later; publishing the file now costs nothing |
| [Open Source Pledge](https://opensourcepledge.com/) | Member companies pay at least $2,000 per employed developer per year to maintainers and foundations | Indirect: be easy to pay when members look for recipients |

**Expect little, late.** 60% of surveyed maintainers are not paid at all, and 81% would prefer a predictable monthly income to a lump sum (Tidelift 2024, reported by [Socket](https://socket.dev/blog/the-unpaid-backbone-of-open-source)). GitHub Sponsors has moved more than $100 million to over 70,000 maintainers and organisations since 2019 ([GitHub](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/)): about $1,400 per recipient over the life of the programme, and far less at the median because a few projects take most of it (inference). The money that changes outcomes is organisational, so pitch companies with the [sponsor pitch template](../11-templates/sponsor-and-investor-pitch.md). Depth: [sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md), [accelerators, programmes and credits](../07-monetization-and-funding/04-accelerators-programs-and-credits.md).

## Metrics and honest expectations

### Base rates

- **Most Show HNs get almost nothing.** Median 2 points; 2.9% reach 50 points; 1.6% reach 100 (49,635 posts, year to 25 Nov 2026, [The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). In 2025 a Show HN had about an 11% chance of passing 10 points ([Sturdy Statistics](https://blog.sturdystatistics.com/posts/show_hn/)).
- **The slot moves the odds only at the margin:** 4.1% for the best hour against 1.7% for the worst ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)).
- **Your category helps.** A self-published 2026 analysis of 73,000 Show HNs reports open-source tools as the best-performing category at a 13.9% "viral rate" (definition not verified; [author's summary](https://news.ycombinator.com/item?id=47986108)), while AI-themed posts underperformed in 2025 ([Sturdy Statistics](https://blog.sturdystatistics.com/posts/show_hn/)).
- **Stars are skewed.** 138 HN-exposed AI repositories gained a mean of 121 stars in 24 hours and 289 in a week, but "the median values run much lower"; those posts averaged 187 points and the repositories already averaged 1,247 stars ([arXiv 2511.04453](https://arxiv.org/abs/2511.04453)).
- **Survivorship.** Every success story you have read was selected for succeeding. Read the [open-source case studies](../10-case-studies/01-open-source-and-developer-tools.md) and [patterns across cases](../10-case-studies/06-patterns-across-cases.md) with that in mind.

### The funnel

Stars and installs are parallel branches from a visit, not consecutive steps. Ranges marked heuristic are planning assumptions; replace them with your own numbers after T+7.

| Stage | How to measure it | Conversion from the previous stage | Basis |
|---|---|---|---|
| Impression | Not observable on HN or Reddit; the proxy is points and time on the front page | n/a | n/a |
| Visit | GitHub traffic (unique visitors, referrers) plus site analytics | A front-page run sends roughly 1,000–30,000 visitors in 24–48 hours; a post that stays on /shownew sends tens to a few hundred (heuristic) | [Hacker News](../04-channels/launch-platforms/hacker-news.md) |
| Star | Stargazer count, daily | 1–8% of unique visitors (heuristic) | Mean of 289 stars a week after HN exposure ([arXiv 2511.04453](https://arxiv.org/abs/2511.04453)) |
| Install | Release downloads, registry downloads, container pulls; all inflated by CI and mirrors | 3–15% of visitors; many installers never star (heuristic) | "A download means someone has ... enough interest to try it out" ([Scarf](https://docs.scarf.sh/user_best_practices/)) |
| Activated user | Reproduced a flake on their own code, or the Action is still in the workflow at T+14 | 10–30% of installs (heuristic) | None published |
| Contributor | Distinct people with a merged pull request or a confirmed bug report | 1–5% of activated users (heuristic) | Contributor counts do not track user counts ([Scarf](https://about.scarf.sh/post/below-the-surface-why-open-source-needs-analytics/)) |
| Sponsor | Active sponsorships and invoices | Under 1% of activated users, mostly companies (heuristic) | Organisational share of funding ([GitHub](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/)) |

### Three outcomes for Flakehound

All ranges are heuristics for planning, not forecasts.

| First 7 days | Quiet (most likely) | Solid | Breakout |
|---|---|---|---|
| Show HN | 10 points or fewer | 50–200 points, hours on the front page | 400+ points |
| Visits | 300–1,500 | 2,000–12,000 | 15,000–40,000+ |
| Stars | 20–100 | 150–600 | 1,000–4,000 |
| Installs | 30–150 | 300–1,500 | 2,000–8,000 |
| Activated users | 5–30 | 50–300 | 300–1,500 |
| Contributors by T+90 | 0–2 | 2–10 | 10–40 |
| Sponsors by T+90 | 0 | 0–3 | 3–20 |
| Your next move | Flop protocol; compounding work; repost at T+7 | Amplify: newsletters, lists, integrations | Triage hard; find a co-maintainer; protect your time |

## Decision points and what to do if it flops

| When | Signal | If yes | If no |
|---|---|---|---|
| T-22 | Three of five beta users found a real flake | Proceed | Move T0; it is a Product truth problem |
| T-8 | First value in under five minutes; five-second test passed | Proceed | Fix first; a week's delay is free |
| T0 | The Show HN was accepted | Run the sequence | /showlim fallback: r/rust becomes the ignition |
| T0 + 2.5 h | On the front page | Stay on HN | Post to r/rust; no pleading, no deleting |
| T+7 | 50 HN points or 300 stars (heuristic) | Amplify | Flop protocol |
| T+14 | At least 10% of installs activated (heuristic) | Add reach | Stop promoting; fix onboarding |
| T+30 | Weekly usage is growing | Compounding plan | Interview ten users; narrow the beachhead |
| T+90 | Floor reached | Twelve-month plan | Maintenance mode, keeping the reputation you earned |
| Month 9 | Five teams say they would pay | Build Flakehound Cloud | Stay sponsor- and services-funded |

**Flop protocol.**

1. **Classify with data, not mood.** Reach failed if the post never left /shownew and the repository had under 500 visits: you were not judged. Resonance failed if people saw it and did not click, or bounced. Conversion failed if visits produced few stars and installs. Product truth failed if installs did not become weekly use.
2. **Reach failure** is the most common, given the base rate. Change what was weak (title, first paragraph, slot) and repost at T+7 or later: "If a story has not had significant attention in the last year or so, a small number of reposts is ok" ([HN FAQ](https://news.ycombinator.com/newsfaq.html)). Moderators also run a second-chance pool and email repost invites, so keep an address in your profile ([dang](https://news.ycombinator.com/item?id=26998308)). Do not count on it: a 2026 moderator note says they "can't respond to emails about this any more" ([HN moderator tips](https://news.ycombinator.com/item?id=22336638)).
3. **Keep the channels that do not depend on luck running:** registries, docs, problem-led articles, lists, integrations. Compounding work has no base-rate problem.
4. **Resonance failure:** rewrite the position sentence and the README's first screen; retest on five strangers.
5. **Conversion failure:** watch three people install; delete a step.
6. **Product truth failure:** hold ten user conversations, then narrow the beachhead or accept that the tool is a feature of something else.
7. **Never compensate with fake signals.** The next launch (a new runner, then 2.0) is weeks away, and your reputation carries into it.

Depth: [crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md), [failed and troubled launches](../10-case-studies/05-failed-and-troubled-launches.md).

## Pitfalls specific to this scenario

1. **Launching the repository, not the problem.** A README that opens with architecture fails the five-second test. Lead with the position sentence, the recording and one install line.
2. **Compile-to-install.** `cargo install` alone excludes everyone without a Rust toolchain (inference). Ship binaries on every registry.
3. **Mobilising friends.** Any request to upvote or comment breaks HN's rules, even a casual one in a group chat.
4. **Buying or bribing stars.** GitHub bans "automated starring" and engagement "incentivized by" give-aways ([GitHub](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)); fake stars help for less than two months and then become a liability ([He et al.](https://arxiv.org/abs/2412.13459)); buying fake indicators of social influence for commercial gain is also covered by a US FTC rule ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials); not legal advice). Star-for-sticker raffles are on the wrong side of the line.
5. **Machine-written launch copy.** HN: "Don't post generated text or AI-edited text" ([guidelines](https://news.ycombinator.com/newsguidelines.html)). This Week in Rust: "We don't accept articles written by LLMs" ([TWiR](https://github.com/rust-lang/this-week-in-rust)). Write by hand.
6. **Calling it AI.** AI-themed Show HNs underperformed in 2025 ([Sturdy Statistics](https://blog.sturdystatistics.com/posts/show_hn/)). Say "AI" only if AI does the work.
7. **Firing every channel at once.** One person can attend one live thread; left alone, "your post will fall down the page faster" ([YC launch instructions](https://news.ycombinator.com/yli.html)).
8. **Mass-filing upstream pull requests.** After the xz-utils incident, 66% of surveyed maintainers trust outside pull requests less ([Socket](https://socket.dev/blog/the-unpaid-backbone-of-open-source)). Send a few, verified by hand.
9. **Reading stars as adoption,** then monetising on that belief. Count weekly-active repositories.
10. **No boundaries.** 60% of surveyed maintainers have quit or considered quitting ([Socket](https://socket.dev/blog/the-unpaid-backbone-of-open-source)). State "best effort, no SLA", use issue templates and take days off.

## Worked example

### Flakehound's launch brief (fictional)

- **Goal ranking:** adoption, then discoverability, then attention.
- **Beachhead:** backend teams with pytest, Jest or cargo suites whose merges are blocked by intermittent failures, where one engineer owns CI.
- **Proof to collect by T-8:** three merged upstream fixes, two named quotes, one measured CI-overhead figure with its method.
- **Ignition:** Show HN on Sunday 10 Jan 2027 at 12:00 ET, then r/rust.
- **Spend:** an $18 domain; $250 held in reserve until T+30.

### Copy snippets

These are structures to adapt, not text to paste: HN bans generated or AI-edited text, so write yours by hand. Full versions: [Show HN post](../11-templates/show-hn-post.md), [Reddit posts](../11-templates/reddit-posts.md), [X thread](../11-templates/x-launch-thread.md), [LinkedIn post](../11-templates/linkedin-launch-post.md), [email sequence](../11-templates/launch-email-sequence.md), [newsletter outreach](../11-templates/influencer-and-newsletter-outreach.md), [press pitch](../11-templates/press-release-and-journalist-pitch.md), [README](../11-templates/readme-template.md), [landing page](../11-templates/landing-page-copy.md), [video script](../11-templates/launch-video-script.md), [launch blog post](../11-templates/launch-blog-post.md), [Product Hunt kit](../11-templates/product-hunt-kit.md).

**Repository description, identical on every registry**

```text
Find, reproduce and explain flaky tests. One binary for local runs and CI. MIT.
Topics: flaky-tests, testing, ci, cli, rust, pytest, jest, github-actions, developer-tools
```

**README first screen**

```text
# Flakehound
Find, reproduce and explain flaky tests, locally and in CI.

brew install flakehound/tap/flakehound   # or cargo, npx, uvx, docker
flakehound demo                           # watch it catch a flake in 60 seconds
flakehound run -- pytest                  # then run it on your own suite

[20-second terminal recording]
Why not just retry? Retries hide the bug. Flakehound gives you the command that reproduces it.
```

**Show HN** (title is 72 characters; the YC launch instructions cap titles at 80)

```text
Show HN: Flakehound – find, reproduce and explain flaky tests (Rust CLI)

I lost most of a week last year to a test that failed about one run in forty. Re-running hid it and the logs explained nothing, so I started recording what was different about the runs that failed.

Flakehound is what came out of that. It runs your suite repeatedly while recording test order, random seeds and timing. When a test fails intermittently it replays that schedule until the failure reproduces, says which cause is most likely (order dependency, shared state, clock, concurrency or network) and prints the command that reproduces it.

It is one Rust binary, MIT-licensed, no account, nothing uploaded. Today it works with pytest, Jest and cargo test. It does not support Go or Java yet, and network-timing flakes reproduce only some of the time.

On [N] public repositories it found [M] flaky tests; the merged fixes are linked in the README.

I would most like to hear where the cause classification is wrong, and which runner you need next.
```

**r/rust**

```text
Title: Flakehound: a CLI that records and replays flaky test runs (and what building it taught me about determinism)
Body: three paragraphs on the hard parts (controlling test order, capturing seeds, replaying a schedule), what did not work, the crates used; then the repository link and a request for criticism of the design.
```

**X and Bluesky**

```text
Your CI isn't flaky. One test is.

flakehound run -- pytest

records the failing run and hands you the command that reproduces it. One binary, open source, nothing uploaded.
[20–60 s screen recording] [install line] [repository link]
```

**LinkedIn**

```text
We used to hit re-run and hope. For the last year I have been building the alternative: a small open-source tool that reproduces an intermittent test failure and explains its cause. Version 1.0 is out today. If flaky tests block your team's merges, here is a 60-second demo and the install line: [link]
```

**Newsletter pitch**

```text
Subject: Flakehound 1.0: open-source CLI that reproduces flaky tests

Hi [name], I maintain Flakehound, an MIT-licensed Rust CLI that finds, reproduces and explains flaky tests locally and in CI (pytest, Jest, cargo test). It launched this week. [One line of real proof: fixes merged in X and Y.] Repository: [link]; a 20-second recording is at the top of the README. Happy to answer anything.
```

**Email to beta users**

```text
Subject: Flakehound 1.0 is out, with your fixes in it

Thank you for testing. 1.0 adds [the three things you asked for]. Release notes and install lines: [link]. If it breaks on your suite, reply to this email; I am reading everything today.
```

**Company sponsor ask, after solving an employee's issue**

```text
Glad that fixed it. If Flakehound is saving your team CI time, the company tier funds the [runner] support on the roadmap and puts your issues first in the queue: [link].
```

## Related

- **Start here:** [README](../README.md) · [PLAYBOOK](../PLAYBOOK.md) · [SOURCES](../SOURCES.md) · intent: [first principles](../00-intent/01-intent-from-first-principles.md), [rewritten brief](../00-intent/02-rewritten-brief.md), [assumptions and open questions](../00-intent/03-assumptions-and-open-questions.md)
- **Execute with:** [master launch checklist](../12-checklists/master-launch-checklist.md) · [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) · [templates](../11-templates/README.md) · [channel map](../04-channels/00-channel-map-and-prioritization.md)
- **Other scenarios:** [indie SaaS](02-indie-saas-or-bootstrapped-product.md) · [VC-backed startup](03-vc-backed-startup.md) · [AI product, model or agent](04-ai-product-model-or-agent.md) · [research breakthrough](05-research-breakthrough-or-paper.md) · [consumer mobile app](06-consumer-mobile-app.md) · [hardware](07-hardware-or-physical-product.md) · [enterprise](08-enterprise-b2b-or-large-company.md) · [creator](09-creator-content-book-or-course.md) · [games](10-games.md)
- **Evidence:** [case studies](../10-case-studies/README.md) · [open source and developer tools](../10-case-studies/01-open-source-and-developer-tools.md) · [startups and SaaS](../10-case-studies/02-startups-and-saas.md) · [AI launches](../10-case-studies/03-ai-launches.md) · [consumer, hardware and crowdfunding](../10-case-studies/04-consumer-hardware-and-crowdfunding.md) · [failed launches](../10-case-studies/05-failed-and-troubled-launches.md) · [patterns](../10-case-studies/06-patterns-across-cases.md)

## Sources

- [The Growth List: Best time to post on Hacker News](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) — Show HN base rates, hours, days and link types for the year to 25 Nov 2026
- [Hacker News: Show HN rules](https://news.ycombinator.com/showhn.html) — what qualifies; no asking friends; no quickly-generated one-offs
- [Hacker News: guidelines](https://news.ycombinator.com/newsguidelines.html) — no soliciting votes, comments or submissions; no generated or AI-edited text
- [Hacker News: FAQ](https://news.ycombinator.com/newsfaq.html) — reposts; no delete-and-repost
- [Hacker News: Update re Show HNs (/showlim)](https://news.ycombinator.com/showlim) — the restriction notice for accounts new to the site
- [dang: Show HN tips, edited 2026-03-28](https://news.ycombinator.com/item?id=22336638) — backstory text, hand-written text, repeat Show HNs, the note about emails
- [Y Combinator: launch instructions](https://news.ycombinator.com/yli.html) — thread behaviour, booster comments, 80-character titles
- [dang: Second-Chance Pool](https://news.ycombinator.com/item?id=26998308) — the pool and repost invites
- [HN thread: analysis of 73k Show HN posts](https://news.ycombinator.com/item?id=47986108) — author's summary of category performance
- [Sturdy Statistics: State of Show HN 2025](https://blog.sturdystatistics.com/posts/show_hn/) — 11% chance of passing 10 points; AI topics underperform
- [snubi: The percentage of Show HN posts is increasing](https://snubi.net/posts/Show-HN/) — Show HN share of stories and average scores
- [Launch-Day Diffusion (arXiv 2511.04453)](https://arxiv.org/abs/2511.04453) — star gains after HN exposure; 12–17 UTC window
- [Scarf: Why open source needs analytics](https://about.scarf.sh/post/below-the-surface-why-open-source-needs-analytics/) — stars and contributor counts are shallow metrics
- [Scarf docs: best practices](https://docs.scarf.sh/user_best_practices/) — downloads as the signal of trying
- [GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) — fake and incentivised engagement banned
- [He et al.: Six Million (Suspected) Fake Stars in GitHub](https://arxiv.org/abs/2412.13459) — fake stars become a liability
- [FTC: final rule banning fake reviews and testimonials](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials) — fake indicators of social media influence
- [Socket: The Unpaid Backbone of Open Source](https://socket.dev/blog/the-unpaid-backbone-of-open-source) — Tidelift 2024 maintainer survey figures
- [GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) — more than 230 new repositories a minute
- [GitHub Octoverse 2026](https://github.blog/news-insights/octoverse/octoverse-commits-pushes-reach-new-highs-in-2026-as-developers-build-with-agents/) — 225 million developers; agents start over 40% of pull requests
- [GitHub: $100 million for open source](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/) — Sponsors totals; organisational share
- [GitHub Docs: About GitHub Sponsors](https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors) — fees
- [GitHub Docs: Viewing traffic to a repository](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository) — 14-day window
- [GitHub Docs: Social media preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) — image size
- [GitHub Docs: Topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) — 20-topic limit
- [GitHub Docs: Publishing actions in GitHub Marketplace](https://docs.github.com/en/actions/how-tos/create-and-publish-actions/publish-in-github-marketplace) — listing requirements
- [GitHub Docs: Sponsor button](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository) — FUNDING.yml
- [GitHub Docs: Good first issue label](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels) — how issues are surfaced
- [This Week in Rust: issue 8575](https://github.com/rust-lang/this-week-in-rust/issues/8575) — Projects/Tooling links now come only from r/rust
- [This Week in Rust: repository](https://github.com/rust-lang/this-week-in-rust) — submission rules; human-written articles
- [Lobsters: About](https://lobste.rs/about) — invitations and self-promotion limits
- [Console: selection criteria](https://console.dev/selection-criteria) — how tools are chosen and submitted
- [Changelog News: submit](https://changelog.com/news/submit) — submission form
- [PyCoder's Weekly: submit a link](https://pycoders.com/submissions) — submission page
- [Software Testing Weekly](https://softwaretestingweekly.com/) — testing newsletter
- [DevOps Weekly](https://www.devopsweekly.com/) — DevOps newsletter
- [Rust forum: announcements](https://users.rust-lang.org/c/announcements/6) — crate announcements category
- [awesome-rust: contributing](https://github.com/rust-unofficial/awesome-rust/blob/main/CONTRIBUTING.md) — entry thresholds
- [awesome-cli-apps: contributing](https://github.com/agarrharr/awesome-cli-apps/blob/master/contributing.md) — entry thresholds
- [DevHunt](https://devhunt.org/) — weekly developer-tool launches
- [The Cargo Book: publishing](https://doc.rust-lang.org/cargo/reference/publishing.html) — permanent publishes; first-come names
- [Homebrew: How to create and maintain a tap](https://docs.brew.sh/How-to-Create-and-Maintain-a-Tap) — tap naming
- [Homebrew: Package acceptance policy](https://docs.brew.sh/Package-Acceptance-Policy) — notability thresholds and repository age
- [Maturin: bindings](https://www.maturin.rs/bindings) — `bin` bindings
- [cargo-binstall](https://github.com/cargo-bins/cargo-binstall) — binary installs from release assets
- [MCP blog: Introducing the MCP Registry](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/) — registry preview
- [Buttondown: pricing](https://buttondown.com/pricing) — free for the first 100 subscribers
- [Apple Developer Program](https://developer.apple.com/programs/) — $99 annual membership
- [FOSDEM 2027](https://fosdem.org/2027/) — dates and place
- [NLnet: thematic funds](https://nlnet.nl/themes/) — Restack and CodeSupply amounts and cadence
- [NLnet: NGI Zero Commons Fund](https://nlnet.nl/commonsfund/) — fund closed after its final call
- [NLnet: proposal form](https://nlnet.nl/propose/) — next deadline, first-grant range, human-authorship rule
- [Sovereign Tech Fund](https://www.sovereign.tech/programs/fund) — minimum cost and scope
- [GitHub Secure Open Source Fund](https://github.com/open-source/github-secure-open-source-fund) — amount, tranches, rolling applications
- [FLOSS/fund: announcement](https://floss.fund/blog/announcing-floss-fund/) — grant sizes; funding.json
- [Open Source Pledge](https://opensourcepledge.com/) — per-developer payment by member companies
