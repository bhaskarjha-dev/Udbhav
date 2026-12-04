# Channel Map and Prioritization

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Evidence basis:** lead synthesis of the channel files in this folder, written 2026-11-28. Every rating is editorial judgment. Rows marked `R` rest on web-researched files; rows marked `K` rest on files written from the authors' knowledge without web verification.

## TL;DR

- **Choose channels by where your first audience already is, not by how famous the channel is.** Three questions decide it: is the audience there, can you make the piece that room wants, and can you be present to respond?
- **Build a stack, not a list:** one to three ignition channels, a second wave that prefers proven things, a compounding base, and a capture step on every piece.
- **Lead time is the hidden constraint.** The best free channels require standing that takes weeks to earn: account history on Hacker News, and 60 to 90 days of participation on Reddit, X, LinkedIn and maker communities. Start those clocks first.
- **Sequence in the order that proof is created:** owned assets and shelves, then one ignition post by the maker, then your own audience pointed at your own URL, then amplifiers once there is a result to cite, then paid, last and only if the funnel converts.
- **Never solicit votes, and never route supporters to a ranked thread.** Every ranked platform covered here forbids it, and it is detected.
- **Re-rank after every launch from what you measured.** Test a few channels cheaply, then concentrate on the one that works.

## 1. The whole map at a glance

Allocators are numbered as in [STRUCTURE.md](../STRUCTURE.md): 1 ranking algorithms, 2 human gatekeepers, 3 social graphs and dark social, 4 owned audiences, 5 paid placement, 6 platforms and ecosystems, 7 AI answer engines and agents. `S` is a spike channel, `C` a compounding one. Impact and effort run from 1 to 5 and describe the channel at its best fit. Where a researched channel file has its own scorecard, the numbers below follow it.

| Channel | Allocators | S / C | Impact at best fit | Effort | Lead time before T0 | Basis | Detail |
|---|---|---|---|---|---|---|---|
| **Owned base** | | | | | | | |
| Repository and README | 6, 1, 7 | C | 5 for developer tools | 2 | 2 weeks | R | [link](../03-assets/03-github-repo-and-readme.md) |
| Website and landing page | 1, 4 | C | 4 | 2–3 | 2–4 weeks | R | [link](../03-assets/01-website-and-landing-page.md) |
| Docs and quickstart | 1, 7 | C | 5 | 3 | 2–4 weeks | R | [link](../03-assets/04-docs-quickstart-and-onboarding.md) |
| Own blog (the canonical launch post) | 1, 7, 4 | C | 5 | 3 | 1 week | R | [link](developer-ecosystem/developer-blogging-platforms.md) |
| Email list | 4 | C | 5 once it exists | 2 | Start at T-90 | K | [link](amplification/email-and-owned-audience.md) |
| **Launch platforms** | | | | | | | |
| Hacker News | 1, 2 | S | 5 for developer tools, open source, infrastructure; 2 for non-technical products | 3 | Weeks of genuine participation | R | [link](launch-platforms/hacker-news.md) |
| Product Hunt | 2, 1, 4 | S | 3 with an audience of your own; 1–2 without | 4 | Personal account well ahead; schedule up to 30 days ahead | R | [link](launch-platforms/product-hunt.md) |
| Reddit | 2, 1, 7 | S and C | 4 for developer tools, self-hosted software, AI tools, games, niche consumer | 4 | 60–90 days of participation | R | [link](launch-platforms/reddit.md) |
| Maker and indie communities | 3, 2 | C | 2 for reach; 4 for feedback and allies | 3 | 60–90 days | R | [link](launch-platforms/maker-and-indie-communities.md) |
| Lobsters and tech aggregators | 2, 1 | S | 2–3 for deeply technical work | 2 | An invitation or existing standing | K | [link](launch-platforms/lobsters-and-tech-aggregators.md) |
| Launch directories and listing sites | 6, 1 | C | 2 | 2, as one batch | None; submit in week two | K | [link](launch-platforms/launch-directories-and-listing-sites.md) |
| **Social** | | | | | | | |
| X | 1, 3, 4 | S | 4 for AI, developer tools, startups, research; 2 otherwise | 2 on the day; 4 for the presence behind it | 60–90 days of presence | R | [link](social/x-twitter.md) |
| LinkedIn | 1, 3, 4, 5 | S | 4–5 for B2B and funded startups; 1 for consumer and bottom-up developer tools | 2 per post; 3–4 for presence | 60 days or more of founder presence | R | [link](social/linkedin.md) |
| YouTube | 1, 4 | C | 3–4 | 4 | Video finished by T-7 | K | [link](social/youtube.md) |
| Short-form video | 1 | S | 4 for consumer and visual products; 1–2 for developer tools | 3–4 | 2–4 weeks of posting | K | [link](social/short-form-video.md) |
| Bluesky, Mastodon, Threads | 3, 1 | S | 2; 3 in open-source and academic circles | 2 | Weeks | K | [link](social/bluesky-mastodon-threads.md) |
| Discord, Slack and Telegram communities | 3, 2 | S and C | 3 | 3 | Weeks in each room | K | [link](social/discord-slack-telegram-communities.md) |
| **Developer ecosystem** | | | | | | | |
| GitHub Trending, topics and search | 1, 6, 3 | S and C | 5 for open source; 1 with no code artefact | 2–3 | Repository polished by T-7 | R | [link](developer-ecosystem/github-discovery-and-trending.md) |
| Package registries and marketplaces | 6, 7, 1 | C | 5 for libraries and CLIs; 5 for mobile app stores | 1–4 | Published by T-7; some reviews take weeks | R | [link](developer-ecosystem/package-registries-and-marketplaces.md) |
| Developer newsletters | 2, 4, 5 | S with a tail | 3; 4 for the ecosystem's main weekly | 2 | Pitch 1–2 weeks ahead; paid slots 1–3 months | R | [link](developer-ecosystem/developer-newsletters.md) |
| Awesome lists and curated collections | 2, 6 | C | 3; 4 where one list is the default reference | 2–3 | After launch; many lists have age or star gates | R | [link](developer-ecosystem/awesome-lists-and-curated-collections.md) |
| Developer blogging platforms | 1, 2 | C | 2–3 for cross-posts; 3–4 for edited publications | 1–4 | Days to six weeks | R | [link](developer-ecosystem/developer-blogging-platforms.md) |
| AI answer engines and agents | 7, 1, 2, 6 | C | 3 today; 4–5 if the tool becomes an agent default | 2 for hygiene; 4 sustained | Days to weeks for retrieval | R | [link](developer-ecosystem/ai-and-llm-discovery.md) |
| **International** | | | | | | | |
| Regional communities and platforms | 1, 2, 3 | S and C | 2–4, by market | 3–4 | Time to localise | K | [link](international/global-and-regional-channels.md) |
| **Amplification** | | | | | | | |
| Press and media | 2 | S | 4 with a real hook; 1 without | 4 | Pitch at T-14 to T-7 | K | [link](amplification/press-and-media-relations.md) |
| Creators and influencers | 2, 5 | S | 4 at good fit | 3 | 2–4 weeks | K | [link](amplification/influencers-and-creators.md) |
| Podcasts and interviews | 2 | C | 2–3 | 3 | 4–8 weeks | K | [link](amplification/podcasts-and-interviews.md) |
| Events, conferences and talks | 2, 3 | S and C | 3; 4 for B2B and hardware | 4–5 | Months | K | [link](amplification/events-conferences-and-talks.md) |
| Paid ads and sponsorships | 5 | S | 2–3 at launch | 3 | 1–3 months for booked slots | K | [link](amplification/paid-advertising-and-sponsorships.md) |
| SEO and content | 1, 7 | C | 4 over a year; 1 on launch day | 4 | Months | K | [link](amplification/seo-and-content-marketing.md) |
| Partnerships and integrations | 6, 2 | C | 4 | 4 | Weeks to months | K | [link](amplification/partnerships-integrations-and-comarketing.md) |
| **Embedded** | | | | | | | |
| Loops built into the product | 6, 3 | C | 4–5 | 3–4 | Built before launch | K | [link](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md) |

Lead times on `K` rows are heuristics.

## 2. How to choose

### Three gate questions

A channel enters your plan only if all three answers are yes.

1. **Is your first audience really there,** weekly, in a place you can name (a subreddit, a newsletter, a tag, a Discord)?
2. **Can you make the piece that room wants?** A Show HN that can be tried, a post with native video, a two-line pitch with proof, a listing with complete metadata.
3. **Can you be present when it fires?** A ranked thread with an absent author dies. If you cannot attend, move the channel to another day.

### A five-question score

Score each surviving candidate from 0 to 2 on each line `(heuristic)`.

| Question | 0 | 1 | 2 |
|---|---|---|---|
| Concentration: how much of your first audience uses it weekly? | Almost none | Some | Most |
| Fit: does your product match what the room rewards? | Listed as a poor fit | Neutral | Listed as a best fit |
| Standing: do you already have the history, karma, followers or relationships it requires? | None | Partial | Yes |
| Presence: can you attend it fully? | No | For an hour | For the whole window |
| Capture: is there a clean path from the piece to something you own? | No | Indirect | One click |

A total of 8 to 10 makes an ignition candidate. A total of 5 to 7 belongs in the second wave. Below 5, leave the channel out of this launch and, if it matters, start earning standing for the next one.

### Test, then concentrate

The Bullseye method from Weinberg and Mares's *Traction* is the right discipline: consider every channel, test the few most promising cheaply, then put your effort into the one that proves itself ([book notes](https://www.nateliason.com/notes/traction-gabriel-weinberg-justin-mares)). A launch is one round of that test. Afterwards, re-score each channel with what you measured ([metrics](../08-measurement/01-metrics-and-kpis.md)) and move effort accordingly.

## 3. Stacks by scenario

| Scenario | Ignition | Second wave | Compounding base | Usually skip |
|---|---|---|---|---|
| [Solo open-source tool](../09-scenarios/01-solo-developer-open-source-tool.md) | Show HN; one or two niche subreddits; X | Newsletters, curated lists, cross-posts, niche communities, directories | README, docs, registries, frequent releases, AI-engine hygiene | Paid ads; press without a hook |
| [Indie SaaS](../09-scenarios/02-indie-saas-or-bootstrapped-product.md) | Product Hunt; indie communities; X | Directories, newsletters, niche subreddits, creators | Search pages, comparison pages, email list | Events; broad press |
| [VC-backed startup](../09-scenarios/03-vc-backed-startup.md) | Embargoed press; Hacker News or Product Hunt; LinkedIn and X | Newsletters, podcasts, creators, a launch week | Content, integrations, customer stories | Low-value directories |
| [AI product, model or agent](../09-scenarios/04-ai-product-model-or-agent.md) | A live demo on X; a model hub or registry listing; Hacker News | AI newsletters, video creators, AI subreddits, benchmarks | Docs, agent ecosystems, AI discovery | Any room where the demo cannot be shown |
| [Research breakthrough](../09-scenarios/05-research-breakthrough-or-paper.md) | Preprint, project page and code; a paper thread; the press office | Science journalists, talks, newsletters | Code repository, project page, citations | Product Hunt; paid |
| [Consumer mobile app](../09-scenarios/06-consumer-mobile-app.md) | Store featuring request; short-form video and creators; a referral loop | Press, niche subreddits, paid acquisition | Store optimisation, ratings, email and push | Hacker News, unless the story is technical |
| [Hardware](../09-scenarios/07-hardware-or-physical-product.md) | Crowdfunding or reservations; review units to creators; a trade show | Press, video reviews, retail | Community, email list, support content | Most developer channels |
| [Enterprise B2B](../09-scenarios/08-enterprise-b2b-or-large-company.md) | Lighthouse customers; analyst briefings; a keynote; LinkedIn | Trade press, webinars, partners and marketplaces | Sales enablement, case studies, search | Product Hunt; consumer social |
| [Book, course or content](../09-scenarios/09-creator-content-book-or-course.md) | Your own email list; pre-orders and a launch team; a podcast tour | Newsletter swaps, creators, affiliates | Evergreen content, search, back catalogue | Hacker News; directories |
| [Games](../09-scenarios/10-games.md) | Wishlists; a demo in a festival; streamers | Press and curators, Reddit, Discord, short-form video | Store page, community, updates | LinkedIn; Product Hunt |

## 4. Channels by objective

| Objective | Strongest channels |
|---|---|
| O1 Attention | Hacker News, Product Hunt, X, short-form video, press, creators |
| O2 Adoption | Registries and marketplaces, docs, GitHub, niche communities, newsletters |
| O3 Advocacy | Loops in the product, your own community, X, creators |
| O4 Revenue | Email, LinkedIn for B2B, search, partnerships, Product Hunt for indie SaaS |
| O5 Investment and grants | Hacker News, X, press, visible GitHub traction, warm introductions |
| O6 Media | Press relations, newsletters, a visible result on Hacker News or X |
| O7 Reputation | Your own blog, talks, podcasts, Hacker News, GitHub |
| O8 Community | Discord or Discussions, Reddit, maker communities, events |
| O9 Partnerships | Integrations, marketplaces, events |
| O10 Durable discoverability | Docs, search, registries, curated lists, Reddit threads, AI answer engines |

## 5. Lead times: start the slowest clocks first

Most launch plans fail here. The channel is free, but the standing it requires is not.

| Channel | What must exist before T0 | Start by |
|---|---|---|
| Hacker News | A genuine account history. Since March 2026 many accounts without much history cannot post a Show HN ([notice](https://news.ycombinator.com/showlim)) | T-60 or earlier |
| Reddit | 60–90 days of real participation in the specific subreddits | T-90 |
| X and LinkedIn | 60–90 days of presence in the conversation | T-90 |
| Maker communities | Allies, who take 60–90 days to make | T-90 |
| Email list | Subscribers | T-90 |
| Podcasts and events | Bookings and accepted talks | T-90 or earlier |
| Product Hunt | A personal account created well in advance; the launch scheduled up to 30 days ahead | T-30 |
| Press | A hook, a kit and a short list of the right journalists `(heuristic)` | T-21 |
| Registries with human review | Approval. Launch with what you control (your own tap or repository) and apply to curated repositories once you meet their thresholds | T-21 |
| Newsletters | A two-line pitch to the editor 1–2 weeks before the issue; paid slots 1–3 months ahead | T-14 |
| Curated lists | The age and star thresholds many lists require | T+14 and later |

## 6. Sequencing rules

1. **Owned assets and shelves first.** Site, repository, docs, registries and capture are live and tested the day before.
2. **One ignition post, by the maker, per day you can attend.** A solo launcher fires one spike channel a day. A team can stack channels if each thread has its own owner.
3. **Your own audience next, pointed at your own URL.** The email list, followers and allies go to your site or repository, never to a ranked thread.
4. **Amplifiers once there is proof.** Editors, creators and journalists respond to a result they can cite.
5. **The second wave over days 2 to 14,** one native piece per room.
6. **Paid last,** and only where the unpaid funnel already converts.
7. **Compounding work never stops:** docs, search pages, listings, integrations, releases.

The hour-by-hour version is the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md); the weeks around it are in the [master timeline](../05-launch-execution/01-master-timeline.md).

## 7. Rules that hold in every room

- **No vote or comment solicitation,** in public or in private. Hacker News bans both in its [Show HN guidelines](https://news.ycombinator.com/showhn.html) and [FAQ](https://news.ycombinator.com/newsfaq.html); Product Hunt bans asking for upvotes; Reddit and GitHub ban manipulation.
- **No bought signals.** Purchased GitHub stars help for less than two months and then become a liability ([He et al.](https://arxiv.org/abs/2412.13459)).
- **One native piece per room,** written for that room's norms. On Hacker News, write it by hand: generated or AI-edited text is not accepted there.
- **Disclose anything paid.**
- **Every piece has one next step** into something you own.

Detail: [ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## 8. What changed recently

Recorded by the web-researched channel files in November 2026. Each file gives the source and the caveats.

| Channel | Change | Consequence |
|---|---|---|
| [Hacker News](launch-platforms/hacker-news.md) | Show HN is restricted for accounts without much history; generated or AI-edited text is not accepted | Earn the account early; write by hand |
| [Hacker News](launch-platforms/hacker-news.md) | Of 49,635 Show HN posts in the year to 25 November 2026, half finished with two points or fewer (reported by [The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)) | Plan for a quiet day and a second attempt |
| [X](social/x-twitter.md) | X's leadership said in July 2026 that link posts are not penalised, and the [published ranking code](https://github.com/xai-org/x-algorithm) shows no link penalty; Communities were shut down in May 2026 | Put the link in the launch post; do not plan around Communities |
| [Product Hunt](launch-platforms/product-hunt.md) | Featuring is selective, and teaser pages were removed around August 2025 (from third-party guides; Product Hunt's own pages could not be read) | Bring your own audience; do not rely on a teaser page |
| [GitHub](developer-ecosystem/github-discovery-and-trending.md) | Release Radar no longer takes submissions; fake stars are banned and detectable | Rely on releases, topics and real usage |
| [AI discovery](developer-ecosystem/ai-and-llm-discovery.md) | No major AI search engine is confirmed to use `llms.txt` | Treat it as a help for coding agents, not as search optimisation |
| [Registries](developer-ecosystem/package-registries-and-marketplaces.md) | AI plugin and agent directories are in flux; the file records, among other changes, the retirement of the GPT Store | Check each AI directory before you build for it |

## 9. Worked selection: Flakehound

For the fictional open-source tool used across this knowledge base, the first audience is backend engineers with unreliable CI. Hacker News scores 9 (concentrated audience, best fit, the developer has an account with history, a free day, a repository to land on). The Rust subreddit scores 9 for the same reasons. X scores 7, because the developer has only a small following, so it carries the demo video and feeds the second wave. Product Hunt scores 4: the audience is thin there and the developer has nobody to bring. The plan therefore ignites on Hacker News, follows with the subreddit and X, pitches two newsletters with the result, and leaves Product Hunt for a later release. The full plan is the [flagship scenario](../09-scenarios/01-solo-developer-open-source-tool.md).

## Related

- [Udbhav — The Ultimate Launch Playbook](../PLAYBOOK.md), sections 3, 6 and 8
- [The Launch Equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md)
- [Audience, ICP and beachhead](../01-foundations/04-audience-icp-and-beachhead.md)
- [Channel submission tracker](../12-checklists/channel-submission-tracker.md)
- [Converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)

## Sources and verification

This page is a synthesis. Its ratings are editorial judgment, and its platform facts are taken from the channel files it links to, not researched separately.

- Web-researched channel files (27–28 November 2026), which carry their own sources: Hacker News, Product Hunt, Reddit, maker and indie communities, X, LinkedIn, GitHub discovery, package registries, developer blogging platforms, awesome lists, developer newsletters, AI and LLM discovery, plus the repository, website and docs files under `03-assets/`.
- Knowledge-based channel files, not web-verified: the remaining files in this folder. Rows marked `K` inherit that status, and their lead times and ratings should be read as heuristics.
- [Show HN guidelines](https://news.ycombinator.com/showhn.html), [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html) and the [Show HN restriction notice](https://news.ycombinator.com/showlim) — the rules on what qualifies, on asking for votes or comments, and on accounts without history.
- [The Growth List, best time to post on Hacker News](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) — Show HN base rates (a vendor dataset), as cited in the Hacker News file.
- [X's published ranking code](https://github.com/xai-org/x-algorithm) — as read by the X file on 2026-11-28.
- [He et al., "Six Million (Suspected) Fake Stars in GitHub"](https://arxiv.org/abs/2412.13459) — fake stars help only briefly and then become a liability.
- [Nat Eliason's notes on *Traction*](https://www.nateliason.com/notes/traction-gabriel-weinberg-justin-mares) — the Bullseye method (a secondary summary of the book).
