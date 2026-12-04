# Objectives and Outcome Map

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **A launch can serve fifteen purposes:** the ten outcome families `O1`–`O10` plus feedback, hiring, category creation, standard-setting and morale. Each needs different proof, channels and patience, so a launch aimed at all of them is optimised for none.
- **Pick one primary objective, at most two secondary ones and two to four guardrails** before you pick channels. Spotify's experimentation practice is the model: success metrics to improve, guardrail metrics that must not deteriorate, and [42% of experiments rolled back](https://confidence.spotify.com/blog/42-percent-rolled-back) when guardrails catch a regression.
- **Read leading indicators in days; expect outcomes in weeks to years.** Half of successful seed raises took 13–24 weeks in [DocSend's 2023 data](https://www.nasdaq.com/press-release/why-now:-successful-founders-display-urgency-among-market-competition-in-docsends), only [1.74% of new pages reach Google's top 10 within a year](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/), and the Model Context Protocol took about a year to go from [announcement](https://www.anthropic.com/news/model-context-protocol) to [a neutral foundation](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation).
- **Attention (`O1`) is an input, not a result.** Judge a launch by what remains at T+30, and choose metrics that are hard to fake: [six million suspected fake GitHub stars](https://www.cs.cmu.edu/news/2025/fake-github-stars) show what happens when a count becomes the target.
- **Objectives trade off:** reach against fit, revenue against community trust, press exclusivity against community timing, control against becoming a standard. Decide each trade-off on paper before launch day decides it for you.
- **Every stakeholder needs a reason to care.** Map what users, contributors, sponsors, investors, your employer and the ecosystem each get. A launch that benefits only its creator earns no help from the allocators.

## 1. The outcome map

"Outcome" is the left-hand side of the [Launch Equation](02-launch-equation-and-master-framework.md). The ten families below are fixed vocabulary. Times to result marked (heuristic) are editorial estimates; the cited figures mostly predate 2025 and are orders of magnitude, not promises.

| Outcome | Winning looks like | Main levers | Channels that drive it | Leading indicators (hours to days) | Lagging proof and time to result |
|---|---|---|---|---|---|
| `O1` Attention | The right people notice | Reach × Resonance; allocators 1–3 | Spike channels: launch platforms, social, press | Impressions, unique visitors, rank, mentions, branded searches | A higher baseline of direct and branded traffic once the spike ends. Arrives in hours, decays in days. An input to every other row ([channel map](../04-channels/00-channel-map-and-prioritization.md)). |
| `O2` Adoption | People reach first value and keep using it | Conversion, Retention, Product truth | Rooms where the beachhead gathers; docs; registries and marketplaces | Installs or signups, activation rate, TTFV, day-7 return | Week-4 and six-month retention. First users in days; retention needs four weeks or more to read. Reference points: activation averaged 34% (median 25%) in [a survey of 500+ products](https://www.lennysnewsletter.com/p/what-is-a-good-activation-rate), and six-month retention bands are in [Lenny Rachitsky's benchmarks](https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29) ([activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)). |
| `O3` Advocacy and virality | Users bring users | Referral; allocator 3 | Embedded loops, shareable outputs, community | Share of signups that name a person, unprompted mentions, invites sent, share answering "very disappointed" ([40% line](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/)) | `k` and the organic share of new users. Weeks to months. Ask at signup, because [messaging apps strip referrers](https://sparktoro.com/blog/new-research-dark-social-falsely-attributes-significant-percentages-of-web-traffic-as-direct/) ([virality mechanics](06-virality-and-word-of-mouth-mechanics.md)). |
| `O4` Revenue (sales, sponsorship) | Money arrives | Conversion on a paid path; trust | Owned list, the product itself, sales conversations, sponsor pages | Pricing-page visits, trials, checkout starts, pre-orders, demo requests, sponsor enquiries | Paying customers, recurring revenue, sponsorship income. Self-serve: days to weeks; sales-led: months (heuristic). Sponsorship is slow and thin: Tidelift's write-up of its maintainer survey is titled ["60% of maintainers are still not paid for their work"](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo) (page refused our fetch; unverified first-hand) ([monetization models](../07-monetization-and-funding/01-monetization-models.md), [sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)). |
| `O5` Investment and grants | Capital on acceptable terms | Proof of `O2` and `O3`; investors act as allocator 2 | Warm introductions, investor updates, demo days, selective press | Inbound investor emails, offers of introductions, deck opens, partner meetings | Term sheets, closed rounds, awards. Slow: in DocSend's 2023 seed data founders contacted an average of 66 investors, set 38 meetings, and [half of successful raises took 13–24 weeks](https://www.nasdaq.com/press-release/why-now:-successful-founders-display-urgency-among-market-competition-in-docsends); the median seed-to-Series-A interval was 23.7 months in [a Raiseward Ventures study of 188 startups](https://raiseward.com/researches/seed-to-series-a-2025/). Not financial advice ([fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)). |
| `O6` Media and press | Coverage in outlets your audience trusts | Resonance as news value; allocator 2 | Journalists, newsletters, podcasts | Replies, briefings booked, embargoes accepted | Published pieces, referral traffic, links. Pitch weeks ahead (heuristic). Base rate: journalists replied to 3.43% of 405,000 pitches in Q1 2024, per Propel data [reported by Instant Press](https://www.instantpress.co/blog/media-pitch-response-rates-2026). Mostly Tier M–L ([press and media relations](../04-channels/amplification/press-and-media-relations.md)). |
| `O7` Reputation and career capital | Peers know you for this work | Product truth made visible; allocators 2–3 | Talks, technical write-ups, public repositories, podcasts | Follows from respected peers, invitations, inbound job or consulting enquiries | Offers, speaking slots, citations. Months to years (heuristic) ([reputation, career and ecosystem capital](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md)). |
| `O8` Community and contributors | Others help build and support it | Retention, Referral, contribution paths | Repository, community space, docs | Community joins, first issues, first-time pull requests, questions answered by non-maintainers | Repeat contributors, new maintainers. Mike McQuaid's [contributor funnel](https://mikemcquaid.com/the-open-source-contributor-funnel-why-people-dont-contribute-to-your-open-source-project/) runs users → contributors → maintainers. Weeks to first contributors, months to maintainers (heuristic) ([community and contributors](../06-post-launch-growth/02-community-and-contributors.md)). |
| `O9` Partnerships and ecosystem position | Others integrate, bundle or recommend you | Reach through allocator 6 | Integrations, marketplaces, co-marketing | Integration requests, partner replies, listing approvals | Integrations shipped, default or recommended status. Months to a year or more: Anthropic open-sourced MCP on [25 November 2024](https://www.anthropic.com/news/model-context-protocol) and a year later reported [more than 10,000 active public MCP servers and adoption by ChatGPT, Cursor, Gemini, Microsoft Copilot and Visual Studio Code](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) ([partnerships and integrations](../04-channels/amplification/partnerships-integrations-and-comarketing.md)). |
| `O10` Durable discoverability | You are found without posting | Compounding Reach; allocators 1, 6 and 7 | SEO, docs, registries, curated lists, AI-engine presence | Pages indexed, search impressions, listings live, links earned at launch, presence in AI answers for target prompts | Rankings, organic visits, AI mentions. Months to years: [1.74% of new pages reach the top 10 within a year](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/) ([SEO and content](../04-channels/amplification/seo-and-content-marketing.md), [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)). |

### Five purposes outside O1–O10

| Purpose | Make it primary when | Leading indicators | Time to result | Watch out for |
|---|---|---|---|---|
| **Feedback and learning** | Product truth is unproven (any diagnostic score below 2) | Substantive comments, bug reports, interviews booked, which channel responded at all | Days | Politeness mistaken for demand. Mañalac's reason to launch widely: ["you might launch on one channel and get no response, you'll launch on another channel and you'll get a huge response"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) |
| **Hiring** | You need specific people more than you need users | Careers-page visits, inbound applications, "are you hiring?" messages | Weeks (heuristic) | A launch story without technical substance attracts nobody you want (heuristic) |
| **Category creation** | You have `O2` proof and the existing category describes the problem badly | Other people using your phrase unprompted; competitors positioning against it | Years (heuristic) | A new category is hard to land in five seconds. The often-cited HBR finding that category creators were 13% of a fast-growing-company sample but took 53% of revenue growth and 74% of market-value growth is from [a paywalled article](https://hbr.org/2013/03/why-it-pays-to-be-a-category-creator) (figures unverified first-hand). See [positioning](05-positioning-narrative-and-messaging.md) |
| **Standard-setting** | The thing gets more valuable with every independent implementer | Independent implementations, adoption by a rival, outside contributions to the spec | A year or more | It costs control: MCP became an industry standard partly by being [donated to the Linux Foundation's Agentic AI Foundation on 9 December 2025](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation), whose platinum members include Amazon Web Services, Google, Microsoft and OpenAI |
| **Morale** | A team or solo maker needs a finish line | The team sees real user reactions; a retro happens | Days | Celebrating vanity numbers. Amabile and Kramer's advice in ["The Power of Small Wins"](https://hbr.org/2011/05/the-power-of-small-wins) is to help people "see their own progress", which means progress that is real |

### When each signal becomes readable

- **T+1:** `O1` numbers, pitch replies, volume and quality of feedback.
- **T+7:** activation, capture rate, first contributors, first inbound from investors, partners and press.
- **T+30:** week-4 retention, self-serve revenue, owned assets gained. This is the first honest verdict ([launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)).
- **T+90:** shape of the retention curve, repeat contributors, partnerships in progress, search impressions.
- **T+365:** rankings, AI-engine presence, category language, standards, career outcomes.

## 2. Choose one primary objective plus guardrails

1. **Write the success sentence.** "By T+__, ____ (number) ____ (who) will have ____ (done what)." If you cannot fill it in, you are not ready to choose channels.
2. **Pick one primary objective.** Choose the outcome that unlocks the others at your stage (defaults in section 4). A single number focuses a team: Superhuman built its roadmap around one metric, ["an OKR where the only key result was the very disappointed percentage"](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/), and moved it from 22% to 58% in three quarters.
3. **Add at most two secondary objectives** that the same audience and channels already serve. If a secondary objective needs a different audience, it is a different launch.
4. **Set two to four guardrails:** things that must not get worse while you chase the primary. Spotify's definitions are a clean model: success metrics are "metrics that we aim to improve", guardrail metrics are those ["we don't expect to improve, but we want evidence that they're not deteriorating by more than a certain margin"](https://engineering.atspotify.com/2024/03/risk-aware-product-decisions-in-a-b-tests-with-multiple-metrics). Typical launch guardrails: retention of the launch cohort, response time to users, community sentiment, weekly hours, budget, and compliance with platform rules.
5. **Give every metric a target, a date, a data source and an owner** ([metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)).
6. **Pre-commit the decisions.** "If the primary is below X at T+30 we will ____. If a guardrail breaks we will ____."

**Choose metrics that are close to value and hard to fake.** Goodhart's law: ["When a measure becomes a target, it ceases to be a good measure"](https://en.wikipedia.org/wiki/Goodhart%27s_law). GitHub stars are the cautionary case: the Carnegie Mellon study found fake-star activity surging in 2024, and that fake stars ["only have a promotion effect in the short term (i.e., less than two months) and become a liability in the long term"](https://arxiv.org/abs/2412.13459). Prefer repeat users to stars, replies to impressions, second meetings to deck opens. Buying or trading any signal breaks platform rules: see [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

**Honest odds.** Most first launches miss their primary target; Mañalac's base case is that ["no one will care"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer). Set targets from your own beta numbers, not from case studies, which are survivors.

### Objective card

```text
LAUNCH OBJECTIVE CARD
Launch: ____________________   T0: __________   Tier: S / M / L
Success sentence: By T+__, ____ (number) ____ (who) will have ____ (done what).
Primary objective (one O-code): ____   Metric: ________   Target: ____ by T+__   Source: ________
Secondary (max two): ____ / ____       Metrics and targets: ________________
Guardrails (2-4, must not get worse): 1 ________ limit ____   2 ________ limit ____   3 ________ limit ____
Leading indicators to read at T+1 and T+7: ____________________
Not optimising for (say it out loud): ____________________
Pre-committed decisions: if primary < ____ at T+30 we will ________; if a guardrail breaks we will ________.
Stakeholder check: users get ____; contributors get ____; sponsors or investors get ____; employer gets ____; ecosystem gets ____.
```

Worked example for the fictional Flakehound CLI (all numbers invented):

```text
Launch: Flakehound 0.1 public launch   Tier: S
Success sentence: By T+30, 150 engineers outside my network will have run Flakehound on a real repository in two separate weeks.
Primary: O2 Adoption. Metric: repeat users (opt-in telemetry plus self-reports in discussions). Target: 150 by T+30.
Secondary: O8 (10 first-time contributors by T+60) / O10 (docs pages for 5 CI systems indexed by T+30).
Guardrails: median first response to issues under 24 h; at most 10 h a week of launch work after T+7; zero vote or star solicitation; install succeeds on the three main platforms.
Leading indicators: T+1 installs, install complaints, substantive comments; T+7 day-7 return, release-notes signups, first pull requests.
Not optimising for: press, investors, total stars.
Pre-committed: if repeat users < 50 at T+30, run five user interviews and relaunch around one CI system; if response time slips, pause promotion.
Stakeholders: users get flaky tests explained locally; contributors get labelled first issues; ecosystem gets a GitHub Action and registry packages; employer: side-project approval confirmed.
```

## 3. Trade-offs between objectives

| Tension | What goes wrong | How to decide |
|---|---|---|
| `O1` Attention vs `O2` Adoption | Broad reach brings people the product was not built for, so activation drops and feedback gets noisy. Rahul Vohra notes that early marketing and press attract all kinds of users; Superhuman's score rose from 22% to 33% [just by segmenting to the users it was built for](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/) | Optimise for the right people exposed, not total people. Segment every metric by beachhead fit |
| `O4` Revenue vs `O2` Adoption and `O8` Community | Gating or charging early slows adoption; changing terms later costs trust. After Redis changed its licence, the Linux Foundation [announced the Valkey fork on 28 March 2024](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community) "in response to the recent license change"; Redis has since [added AGPLv3 as an option from Redis 8](https://redis.io/legal/licenses/) | Decide the business model before launch and say it plainly. Not legal advice ([monetization models](../07-monetization-and-funding/01-monetization-models.md)) |
| `O6` Press vs community launches | Journalists want to be first; communities and ranking algorithms also reward newness. An exclusive can make a community post look like old news, and the reverse | Sequence deliberately: embargoed briefings lifting at the same hour as the community post, or community first and press on the result ([launch types and timing](07-launch-types-timing-and-cadence.md)) |
| `O5` Investment vs Product truth | A large launch staged for investors before users are retained produces a spike and a churned cohort. Graham's view is that the Big Launch ["usually doesn't work"](https://paulgraham.com/ds.html) | Let `O2` and `O3` evidence be the investor story. Raise on retention, not on launch-day traffic |
| `O9` Standard-setting vs control | Rivals adopt what they can trust not to be pulled from under them, and that trust usually requires giving up ownership | If the standard is the goal, plan neutral governance from the start, as MCP did within a year |
| `O8` Contributors vs speed | Contributors need docs, review time and stable interfaces, all of which slow a solo maker | Open contribution paths only when you can answer within a day or two (heuristic) |
| `O7` Personal reputation vs team or employer | Credit, ownership of the work and approval to publish become disputes after the fact | Agree attribution and get written approval before launch. Not legal advice |
| `O10` Durable discoverability vs the spike | Effort goes into launch-day polish while evergreen pages and listings stay unwritten | Attach a compounding asset to every spike ([Launch Equation, section 5](02-launch-equation-and-master-framework.md)) |
| Category creation vs Resonance today | A new name takes longer than five seconds to grasp | Anchor to a known category now; introduce the new term once you have users to quote (heuristic) |

## 4. Default objectives by archetype

Editorial judgment. Use it as a starting point, then check it against your diagnostics.

| Archetype | Default primary | Usual secondary | Guardrail that matters most | Scenario |
|---|---|---|---|---|
| Solo OSS developer | `O2` repeat users | `O8`, `O10` | Maintainer hours and response time | [Solo developer OSS tool](../09-scenarios/01-solo-developer-open-source-tool.md) |
| Indie or bootstrapped SaaS | `O4` first paying customers | `O2`, `O10` | Churn and support load | [Indie SaaS](../09-scenarios/02-indie-saas-or-bootstrapped-product.md) |
| VC-backed startup | `O2` inside the ICP, as evidence for `O5` | `O5`, `O6` | Retention of the launch cohort; burn | [VC-backed startup](../09-scenarios/03-vc-backed-startup.md) |
| AI product or model lab | `O2` use beyond the first demo | `O1`, `O9` | Capacity, cost per user, safety incidents | [AI product, model or agent](../09-scenarios/04-ai-product-model-or-agent.md) |
| Researcher or academic | `O7` citations and replications | `O2` of code and data, `O5` grants | Accuracy and reproducibility of every claim | [Research breakthrough or paper](../09-scenarios/05-research-breakthrough-or-paper.md) |
| Consumer app | `O2` measured by retention | `O3` | Store rating | [Consumer mobile app](../09-scenarios/06-consumer-mobile-app.md) |
| Hardware | `O4` pre-orders | `O6`, `O8` | Delivery date and unit economics | [Hardware or physical product](../09-scenarios/07-hardware-or-physical-product.md) |
| Enterprise or large company | `O4` qualified pipeline | `O9`, `O6` | Existing customers' trust; legal and brand review | [Enterprise B2B or large company](../09-scenarios/08-enterprise-b2b-or-large-company.md) |
| Creator (book, course, content) | `O4` sales through the owned audience | `O7` | Refund rate and audience trust | [Creator content, book or course](../09-scenarios/09-creator-content-book-or-course.md) |
| Game studio | `O4` sales via pre-launch interest | `O3`, `O8` | Review score | [Games](../09-scenarios/10-games.md) |

Before Product truth is proven, every archetype's real primary is feedback and learning, with `O2` as the first thing to learn about.

## 5. Stakeholder benefit map

Allocators route attention to things that benefit their own audience ([first principles](01-first-principles-of-launch.md)). Write down, before launch, what each party gets.

| Stakeholder | What they want from your launch | What to give them | How you know it worked |
|---|---|---|---|
| **Creator (you)** | The primary objective, learning, and the energy to continue | A defined finish line and a retro | The objective card is met, or you have a clear diagnosis |
| **Users** | A real problem solved quickly, at low risk | Short TTFV, honest limits, a way to get help | Activation and retention |
| **Contributors** | Meaningful work, credit, a responsive maintainer | Labelled first issues, a contribution guide, fast review, public thanks | First-time and repeat pull requests |
| **Sponsors** | Visibility to a relevant audience, or the reliability of something they depend on | Clear tiers, honest audience numbers, disclosed recognition | Enquiries and renewals |
| **Investors** | Evidence of demand and of a founder who can distribute | Retention and growth data rather than vanity counts | Inbound interest and second meetings |
| **Employer** | Reputation and hiring pull without legal or brand risk | Prior approval on IP and messaging; shared credit | Approval in writing; reuse inside the company |
| **Ecosystem** (platforms, partners, community hosts, gatekeepers) | Tools and content that leave their platform or audience better off | Native integrations, posts that fit each community's rules, something worth featuring | Listings approved, features, invitations back |

If a row is empty, that party has no reason to help, and you should not expect it to. If a row can only be filled by overstating what the product does, fix the product or drop the claim.

## Related

- [First principles of launch](01-first-principles-of-launch.md): why allocators help only what serves their audience.
- [The Launch Equation and master framework](02-launch-equation-and-master-framework.md): the terms that produce each outcome, and the launch shape each objective implies.
- [Audience, ICP and beachhead](04-audience-icp-and-beachhead.md): who the success sentence is about.
- [Launch types, timing and cadence](07-launch-types-timing-and-cadence.md): sequencing press, community and owned channels.
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md) and [analytics, attribution and tooling](../08-measurement/02-analytics-attribution-and-tooling.md): definitions and instrumentation for every indicator above.
- [Monetization models](../07-monetization-and-funding/01-monetization-models.md), [fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md) and [reputation, career and ecosystem capital](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md): `O4`, `O5` and `O7` in depth.
- [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md): what an unchosen objective looks like afterwards.
- [PLAYBOOK](../PLAYBOOK.md): the whole answer in one document.

## Sources

- [Spotify Engineering, "Risk-Aware Product Decisions in A/B Tests with Multiple Metrics"](https://engineering.atspotify.com/2024/03/risk-aware-product-decisions-in-a-b-tests-with-multiple-metrics) — definitions of success and guardrail metrics.
- [Spotify Confidence, "42% of Spotify experiments get rolled back. That's the point."](https://confidence.spotify.com/blog/42-percent-rolled-back) — share of experiments rolled back after guardrails detect regressions.
- [Wikipedia, "Goodhart's law"](https://en.wikipedia.org/wiki/Goodhart%27s_law) — wording and origin of the adage.
- [Carnegie Mellon University, "Fraudsters Use Fake Stars To Game GitHub"](https://www.cs.cmu.edu/news/2025/fake-github-stars) — six million suspected fake stars, July 2019 to December 2024.
- [He et al., "Six Million (Suspected) Fake Stars in GitHub"](https://arxiv.org/abs/2412.13459) — fake stars help only in the short term and become a liability.
- [First Round Review, "How Superhuman Built an Engine to Find Product-Market Fit"](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/) — the 40% benchmark, a single-metric OKR, 22% → 33% → 58%.
- [Lenny Rachitsky and Yuriy Timen, "What is a good activation rate"](https://www.lennysnewsletter.com/p/what-is-a-good-activation-rate) — activation benchmarks.
- [Lenny Rachitsky, "What is good retention"](https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29) — retention benchmarks.
- [SparkToro, "Dark social falsely attributes significant percentages of web traffic as 'direct'"](https://sparktoro.com/blog/new-research-dark-social-falsely-attributes-significant-percentages-of-web-traffic-as-direct/) — why referral sources must be asked for.
- [DocSend press release hosted by Nasdaq, 7 December 2023](https://www.nasdaq.com/press-release/why-now:-successful-founders-display-urgency-among-market-competition-in-docsends) — investors contacted, meetings set and weeks to close a seed round (2023 data, 170 decks).
- [Raiseward Ventures, "Median time from seed to Series A increased by 1.3 months in 2025"](https://raiseward.com/researches/seed-to-series-a-2025/) — 23.7-month median interval in a 188-startup study (one firm's analysis of a public funding database).
- [Instant Press, "Media Pitch Response Rates (2026): The 3.4% Benchmark"](https://www.instantpress.co/blog/media-pitch-response-rates-2026) — secondary report of Propel's Q1 2024 response-rate data.
- [Tidelift on DEV, "60% of maintainers are still not paid for their work"](https://dev.to/tidelift/60-of-maintainers-are-still-not-paid-for-their-work-35jo) — located by search; the page refused our fetch, so only the title is relied on.
- [Mike McQuaid, "The Open Source Contributor Funnel"](https://mikemcquaid.com/the-open-source-contributor-funnel-why-people-dont-contribute-to-your-open-source-project/) — users, contributors and maintainers as a funnel.
- [Anthropic, "Introducing the Model Context Protocol"](https://www.anthropic.com/news/model-context-protocol) — open-sourced on 25 November 2024.
- [Anthropic, "Donating the Model Context Protocol and establishing the Agentic AI Foundation"](https://www.anthropic.com/news/donating-the-model-context-protocol-and-establishing-of-the-agentic-ai-foundation) — adoption figures one year on.
- [Linux Foundation, "Linux Foundation Announces the Formation of the Agentic AI Foundation"](https://www.linuxfoundation.org/press/linux-foundation-announces-the-formation-of-the-agentic-ai-foundation) — 9 December 2025 announcement and platinum members.
- [Ahrefs, "How Long Does It Take to Rank in Google?"](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/) — 1.74% of new pages reach the top 10 within a year.
- [Harvard Business Review, "Why It Pays to Be a Category Creator"](https://hbr.org/2013/03/why-it-pays-to-be-a-category-creator) — article by Eddie Yoon and Linda Deeken; body paywalled, figures unverified first-hand.
- [Harvard Business Review, "The Power of Small Wins"](https://hbr.org/2011/05/the-power-of-small-wins) — Amabile and Kramer on visible progress.
- [Linux Foundation, "Linux Foundation Launches Open Source Valkey Community"](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community) — Valkey fork announced 28 March 2024 in response to Redis's licence change.
- [Redis, "Licenses"](https://redis.io/legal/licenses/) — AGPLv3 offered as an option from Redis 8.
- [Y Combinator blog, "Startup School Week 4 Recap: Kat Mañalac and Gustaf Alströmer"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) — launching to learn which channel and user respond.
- [Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html) — the Big Launch usually does not work.
