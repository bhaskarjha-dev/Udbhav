# First Principles of Launch

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **A launch is a time-boxed bid for scarce attention**, not the birth of the product. It gives allocators and people a reason to look now, concentrates scattered interest into one visible window, and can be repeated.
- **The default outcome is silence.** GitHub alone gained [121 million new repositories in 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/), and [96.55% of web pages get no organic traffic from Google](https://ahrefs.com/blog/search-traffic-study/). Plan for silence as the base case and make each attempt cheap and informative.
- **Seven attention allocators decide who sees what**, and each has its own objective. You win a channel by serving its allocator's objective, never by asking it to serve yours.
- **Quality is necessary, not sufficient.** In the MusicLab experiment, success was ["only partly determined by quality"](https://collaborate.princeton.edu/en/publications/experimental-study-of-inequality-and-unpredictability-in-an-artif/): social influence made outcomes more unequal and less predictable. Early visible proof matters, and so does taking more than one shot.
- **Adoption spreads person to person, in sequence** (Rogers, Moore, Bass, Granovetter). Start with low-threshold people in one dense beachhead; simulations by Watts and Dodds suggest cascades depend on ["a critical mass of easily influenced individuals"](https://www.sciencedaily.com/releases/2007/11/071112133759.htm) more than on a few influentials.
- **One exposure is rarely enough.** A meta-analysis of advertising experiments found that [attitude peaks at about ten exposures](https://ucrisportal.univie.ac.at/en/publications/advertising-repetition-a-meta-analysis-on-effective-frequency-in-/). Aim for surround sound: one message from several independent sources inside a short window.
- **A launch multiplies Product truth; it cannot replace it.** When researchers faked popularity, ["the very best songs recovered"](https://pmc.ncbi.nlm.nih.gov/articles/PMC3785310/) and total downloads fell. Faked signals also break platform rules.

## 1. What a launch really is

A launch is a deliberate, time-boxed bid for attention: a reason for allocators and people to look at your work now, plus the shortest path you can build from that look to first value. Press releases, Product Hunt pages and videos are implementations of that idea. A launch does four jobs:

1. **News peg.** Feeds and editors select on newness, and "new" expires. A launch spends it on purpose.
2. **Synchronisation.** It turns scattered interest into velocity that ranking systems and people can see.
3. **Forcing function.** A date forces positioning, onboarding and proof to be finished.
4. **Experiment.** Each launch tests the terms of the [Launch Equation](02-launch-equation-and-master-framework.md) in public. Y Combinator's Kat Mañalac recommends launching on several channels because the difference in response will ["help you identify whether you're identifying the right user for what you're building"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer).

A launch is not three things. It is not a single moment: Mañalac wants to "destroy the idea that launching is just one moment in time" (same lecture). It is not a verdict: one channel's silence says little about the product (section 4). It is not a substitute for something people want: Paul Graham asks how many launches of successful startups you can remember, and concludes that ["All you need from a launch is some initial core of users"](https://paulgraham.com/ds.html).

## 2. Attention is the scarce resource

Herbert Simon stated the constraint in 1971: ["a wealth of information creates a poverty of attention"](https://en.wikipedia.org/wiki/Attention_economy). Supply has exploded since; one person's attention has not. The base rates, as far as public data shows them in Nov 2026:

| Signal | Number | Source |
|---|---|---|
| New GitHub repositories in 2025 | 121 million new, 630 million in total, more than 230 created every minute | [GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) |
| Web pages with no organic Google traffic | 96.55% | [Ahrefs, 2023 study](https://ahrefs.com/blog/search-traffic-study/) |
| New pages that reach Google's top 10 within a year | 1.74% | [Ahrefs ranking study](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/) |
| arXiv submissions | 3,269,935 in total on 27 November 2026 | [arXiv statistics](https://arxiv.org/stats/monthly_submissions) |
| Clicks that reach the open web per 1,000 US Google searches | 360 | [SparkToro and Datos, 2024](https://sparktoro.com/blog/2024-zero-click-search-study-for-every-1000-us-google-searches-only-374-clicks-go-to-the-open-web-in-the-eu-its-360/) |
| Google visits in which a traditional result is clicked | 8% when an AI summary appears, 15% when it does not; 1% click a link inside the summary | [Pew Research Center, March 2025 data](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) |

Two conclusions (inference). First, nobody is waiting. Mañalac's warning that ["if you're like most startups, you will launch something and no one will care"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) describes the base rate. Second, people increasingly spend their attention inside an allocator's own surface (a results page, a feed, an AI answer) rather than on your site, so you must persuade the allocator before you can persuade the person.

## 3. The seven attention allocators

An allocator is whoever, or whatever, decides what a person sees next. Each optimises for its own objective. The statements quoted below were read in Nov 2026.

| # | Allocator | What it optimises for | Evidence | What it rewards from you |
|---|---|---|---|---|
| 1 | **Ranking algorithms** (feeds, trending pages, search, app-store charts) | The predicted satisfaction of their own users, weighted by freshness and velocity | Hacker News ["divides points by a power of the time since a story was submitted"](https://news.ycombinator.com/newsfaq.html). Google's ranking systems ["are designed to prioritize helpful, reliable information that's created to benefit people"](https://developers.google.com/search/docs/fundamentals/creating-helpful-content). YouTube measures ["valued watchtime"](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/) through viewer surveys, not clicks alone. | Genuine early engagement, relevance to the query or community, satisfaction after the click, native format |
| 2 | **Human gatekeepers** (editors, moderators, journalists, newsletter writers, list maintainers, programme committees) | Their audience's trust and their own reputation, with few slots to give | Hacker News defines on-topic as ["anything that gratifies one's intellectual curiosity"](https://news.ycombinator.com/newsguidelines.html). Journalists select by [news values](https://en.wikipedia.org/wiki/News_values), "criteria that influence the selection and presentation of events as published news". | Relevance to their beat, real novelty, proof, good timing, low effort to cover |
| 3 | **Social graphs and dark social** (word of mouth, DMs, group chats, team Slack) | Each sender's standing with people they know: being useful, early or interesting (inference) | Largely invisible to analytics: in a SparkToro experiment, [100% of visits from TikTok, Slack, Discord, Mastodon and WhatsApp were recorded as "direct"](https://sparktoro.com/blog/new-research-dark-social-falsely-attributes-significant-percentages-of-web-traffic-as-direct/). | A one-line description people can repeat, a link worth forwarding, a remarkable result |
| 4 | **Owned audiences** (email list, followers, existing users, your community) | Each member's continued consent, policed by inbox providers | Gmail has required sender authentication since 1 February 2024, and senders of more than 5,000 messages a day [must support one-click unsubscribe](https://support.google.com/a/answer/81126). | Permission, consistent value, relevance; never a purchased list |
| 5 | **Paid placement** (ads, sponsorships, paid creators) | The seller's revenue, constrained by how the audience responds (inference) | Google's Ad Rank decides ["whether your ads are eligible to show"](https://support.google.com/google-ads/answer/1722122) and where, so money buys entry to an auction, not attention itself. | Budget plus a message and landing path already proven organically (heuristic); clear disclosure |
| 6 | **Platforms and ecosystems** (marketplaces, registries, integrations, partner channels) | The health and growth of their own ecosystem (inference) | Featuring criteria are editorial and differ by platform; the channel files document them one by one. | Native integration, complete metadata, reliability, use of the platform's newest capabilities (heuristic) |
| 7 | **AI answer engines and agents** (ChatGPT, Gemini, Claude, Perplexity, AI Overviews, coding agents that choose tools on a user's behalf) | A correct, sufficient answer or a working tool choice for the user's task (inference) | They answer in place: Pew found that users [ended their browsing session on 26% of pages with an AI summary, against 16% without](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/). | Clear, consistent, crawlable facts about you across many independent sources; docs and install paths a machine can follow |

Three consequences:

- **You choose allocators, not channels.** Every channel is a mix. Hacker News is a ranking algorithm, human moderators and a social graph of commenters at once. In Brian Balfour's words, ["The channel defines the rule of the channel"](https://brianbalfour.com/essays/product-channel-fit-for-growth).
- **Objectives conflict, so sequence them.** A ranking algorithm rewards velocity today, a journalist rewards being first, an owned audience rewards restraint. The [cascade](02-launch-equation-and-master-framework.md) is the order that satisfies each in turn.
- **Allocators watch each other.** Editors read rankings, AI engines read what editors and communities wrote, and people forward what already looks popular. That feedback loop is the subject of section 4.

Before posting anywhere, write one allocator line. Example for the fictional Flakehound CLI on Show HN: "Ranking and moderators want something technically interesting that readers can try; this post gives a one-line install, a reproducible flaky-test demo and the author answering every question." Channel mechanics are in the [channel map](../04-channels/00-channel-map-and-prioritization.md); allocator 7 is covered in [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md).

## 4. Why good products stay invisible

**The experiment.** Salganik, Dodds and Watts built an artificial music market, MusicLab, in which [14,341 participants downloaded previously unknown songs "either with or without knowledge of previous participants' choices"](https://collaborate.princeton.edu/en/publications/experimental-study-of-inequality-and-unpredictability-in-an-artif/) (*Science*, 2006; the site showed [a menu of 48 songs](https://pmc.ncbi.nlm.nih.gov/articles/PMC3785310/)). In the abstract's words:

- "Increasing the strength of social influence increased both inequality and unpredictability of success."
- "Success was also only partly determined by quality: The best songs rarely did poorly, and the worst rarely did well, but any other result was possible."

**The mechanism** is cumulative advantage, also called the [Matthew effect](https://en.wikipedia.org/wiki/Matthew_effect): success accrues in proportion to existing popularity, a pattern network scientists later described as preferential attachment. Small early differences, including random ones, are amplified by everyone who uses popularity as a shortcut for quality. The seven allocators automate that shortcut.

**What follows for a launch (inference):**

1. **Product truth sets the range; the launch decides where in the range you land.** The best rarely did poorly and the worst rarely did well.
2. **Early visible proof is an asset.** Arrive with real users, results and endorsements instead of hoping they appear ([beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)).
3. **Luck is real, so take more shots.** If the same song can finish in very different positions in parallel runs of one market, a single quiet launch is weak evidence about your product. Change the room, the angle or the timing and go again ([relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)).
4. **Do not over-learn from winners.** Case studies are survivors of the same lottery ([patterns across cases](../10-case-studies/06-patterns-across-cases.md), [anti-patterns and myths](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md)).

## 5. How adoption actually spreads

Four classic models describe one fact from different angles: adoption is social and sequential.

**Rogers: who adopts when, and what speeds it up.** Everett Rogers's *Diffusion of Innovations*, [first published in 1962](https://en.wikipedia.org/wiki/Diffusion_of_innovations), sorts adopters by timing: innovators (2.5%), early adopters (13.5%), early majority (34%), late majority (34%) and laggards (16%), [as a University of Oklahoma course page summarises Rogers](https://www.ou.edu/deptcomm/dodjcc/groups/99A2/theories.htm). He also names five perceived attributes that speed adoption. Use them as a launch checklist:

| Attribute | The adopter's question | Launch lever |
|---|---|---|
| Relative advantage | Is it clearly better than what I use now? | Lead with one measured before-and-after against the named alternative |
| Compatibility | Does it fit my stack, habits and values? | Install paths, integrations and conventions they already use |
| Complexity | Can I understand and use it quickly? | One-sentence positioning, sensible defaults, short TTFV |
| Trialability | Can I try it without committing? | No-signup demo, sample data, free tier, reversible install |
| Observability | Can I see others getting results? | Public proof, shareable outputs, visible usage |

**Moore: the early market is not the mainstream.** *Crossing the Chasm* (1991) adapts Rogers and argues, in [Wikipedia's summary](https://en.wikipedia.org/wiki/Crossing_the_Chasm), that there is a chasm between the early adopters ("the technology enthusiasts and visionaries") and the early majority ("the pragmatists"), who have very different expectations. A quote attributed to Moore there gives the prescription: "A compelling use case that will create pull, a whole product that nails the use case, and a word-of-mouth community that can communicate and reinforce the marketing message." Launch reading: the crowd that applauds a Show HN tolerates rough edges; the team lead who needs it to work on Monday does not, and wants references from peers (the standard summary of Moore; the book was not consulted first-hand). Win one narrow segment completely before widening ([audience, ICP and beachhead](04-audience-icp-and-beachhead.md)).

**Bass: push starts it, imitation carries it.** Frank Bass's 1969 model has two coefficients: `p`, "the coefficient of innovation, external influence or advertising effect", and `q`, "the coefficient of imitation, internal influence or word-of-mouth effect". With time measured in years, [the average `p` has been found to be 0.03 and the average `q` 0.38](https://en.wikipedia.org/wiki/Bass_diffusion_model). Launch reading (inference): a launch is a short pulse of `p`. It recruits the first adopters; `q` then works only through people who adopted and stayed, which is Retention × Referral in the equation. The estimates come from consumer durables, so use the model as a mental picture, not a forecast for your tool.

**Granovetter: thresholds, not averages.** In Mark Granovetter's [1978 threshold model](https://fbaum.unc.edu/teaching/articles/Granovetter_AJS_1978.pdf), a person's threshold is ["the number or proportion of others who must make one decision before a given actor does so"](https://en.wikipedia.org/wiki/Threshold_model). His illustration, [as retold by Formula in Motion](https://www.formulainmotion.com/network-science/thresholds/): 100 people have thresholds 0, 1, 2 and so on up to 99; the first acts, each next person follows, and the whole crowd joins. Change one person's threshold from 1 to 2 and the chain stops at one. Launch reading (inference): two audiences with the same average enthusiasm can produce a cascade or nothing; a gap in the chain of visible adopters stops it; and people count adopters inside their own reference group, so density in one community beats thin spread across many.

**Watts and Dodds: receptive clusters beat lone influentials.** In simulations of influence networks, ["large cascades of influence are driven not by influentials, but by a critical mass of easily influenced individuals"](https://www.sciencedaily.com/releases/2007/11/071112133759.htm) ([paper](https://pdodds.w3.uvm.edu/research/papers/others/2007/watts2007a.pdf), *Journal of Consumer Research*, 2007). The authors add that the conventional wisdom is less wrong than "insufficiently specified to be meaningful". Launch reading: do not stake the launch on one famous account. Seed many small, connected, receptive groups and treat a big endorsement as a bonus ([virality mechanics](06-virality-and-word-of-mouth-mechanics.md), [influencers and creators](../04-channels/amplification/influencers-and-creators.md)).

All four are models. Rogers's percentages are cut points on a bell curve, the chasm is practitioner theory, Bass was fitted to durables and Watts and Dodds ran simulations. Use them to decide where to start, not to predict numbers.

## 6. Effective frequency and surround sound

How many exposures does a message need? The evidence comes from advertising experiments, not launches, so read it as direction:

- Herbert Krugman's "Why Three Exposures May Be Enough" (1972) held that ["there is no such thing as a fourth exposure psychologically"](https://en.wikipedia.org/wiki/Effective_frequency).
- A 2015 meta-analysis by Schmidt and Eisend sided with the "repetitionists": in experimental settings, ["maximum attitude is reached at approximately ten exposures, while recall increases linearly and does not level off before the eighth exposure"](https://ucrisportal.univie.ac.at/en/publications/advertising-repetition-a-meta-analysis-on-effective-frequency-in-/). Spaced exposures strengthened the effect on attitude, and the effects decayed over time.
- The mere-exposure literature agrees, with a ceiling: a meta-analysis of 208 experiments found that the effect [typically peaks within 10–20 presentations and that liking can decline after longer series](https://en.wikipedia.org/wiki/Mere-exposure_effect).
- The popular claim that a buyer needs twenty sightings traces to [Thomas Smith's 1885 guide *Successful Advertising*](https://en.wikipedia.org/wiki/Effective_frequency). It is folklore, not data.

**Surround sound** is this knowledge base's term for the practical answer: the same core message reaches the same person from several independent sources within a short window, for example your email, a community thread, a newsletter mention, a colleague's DM and a search or AI answer. Rules (heuristic):

1. Plan at least three touches per target person in launch week, from different allocators.
2. Keep one message and vary the format. Repetition only accumulates if people recognise it as the same thing ([positioning and messaging](05-positioning-narrative-and-messaging.md)).
3. Independent sources count for more than repeats from you. Reposting the same link in the same room is spam, and communities treat it that way.
4. Space the touches over days and return after the launch, because the effect decays.

This is why the cascade has an Amplify stage and why Reach is defined as how many of the *right* people are exposed, "and how many times". Scheduling is in the [master timeline](../05-launch-execution/01-master-timeline.md).

## 7. A launch multiplies Product truth; it cannot replace it

- **Launch size does not predict survival.** Graham's argument is that the Big Launch ["usually doesn't work"](https://paulgraham.com/ds.html) and that results a few months later depend on how happy the first users are.
- **False momentum misleads for a while and costs everyone.** In a follow-up MusicLab experiment with 12,207 participants, researchers inverted the popularity rankings. [Most songs' false popularity "became real over time", but "the very best songs recovered their popularity in the long run", and the distortion "led to fewer overall downloads"](https://pmc.ncbi.nlm.nih.gov/articles/PMC3785310/). Social proof is strong enough to mislead, which is why platforms police it, and real quality still resurfaces.
- **Faked signals are detected and punished.** Carnegie Mellon researchers [counted six million suspected fake GitHub stars between July 2019 and December 2024](https://www.cs.cmu.edu/news/2025/fake-github-stars), and their [paper](https://arxiv.org/abs/2412.13459) reports that fake stars help promotion only in the short term. Soliciting votes breaks rules too: Hacker News says it will ["penalize or ban submissions, accounts, and sites"](https://news.ycombinator.com/newsfaq.html) that do it. Details and the clean alternatives are in [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

The practical rule (inference): reach makes a weak product fail faster and in public, and makes a strong one visible sooner. Prove Product truth first, then add reach, in the order set out in [the Launch Equation](02-launch-equation-and-master-framework.md).

## 8. From principles to practice

| Principle | What to do | Where |
|---|---|---|
| Silence is the default | Make each launch cheap, decide beforehand what silence would teach you, and date the next attempt | [Launch types, timing and cadence](07-launch-types-timing-and-cadence.md) |
| Serve the allocator | For every channel, write one line: what does its allocator want, and how does this post give it that? | [Channel map](../04-channels/00-channel-map-and-prioritization.md) |
| Product truth bounds the outcome | Pass the diagnostics before using spike channels | [Launch Equation](02-launch-equation-and-master-framework.md) |
| Early proof compounds | Seed users, quotes and results before strangers arrive | [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md) |
| Luck is real | Take several shots; never judge the product on one channel on one day | [Relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md) |
| Adoption is social and sequential | Pick one dense beachhead and start with its low-threshold members | [Audience, ICP and beachhead](04-audience-icp-and-beachhead.md) |
| Lower the adopter's risk | Work Rogers's five attributes, especially trialability and observability | [Launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md) |
| Repetition from independent sources | Plan surround sound: three or more touches, different allocators, one message | [Master timeline](../05-launch-execution/01-master-timeline.md) |
| Borrowed attention is rented | Convert every spike into owned assets | [Converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md) |
| Never fake a signal | No vote rings, fake stars or reviews, astroturfing or undisclosed paid endorsements | [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md) |

## Related

- [The Launch Equation and master framework](02-launch-equation-and-master-framework.md): these principles turned into diagnostics, phases, the cascade and a decision tree.
- [Objectives and outcome map](03-objectives-and-outcome-map.md): what the attention is for.
- [Audience, ICP and beachhead](04-audience-icp-and-beachhead.md): choosing the dense first segment that thresholds and the chasm call for.
- [Virality and word-of-mouth mechanics](06-virality-and-word-of-mouth-mechanics.md): the `q` side of diffusion in depth.
- [Channel map and prioritization](../04-channels/00-channel-map-and-prioritization.md): every channel as a mix of the seven allocators.
- [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md), [press and media relations](../04-channels/amplification/press-and-media-relations.md) and [paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md): allocators 4, 2 and 5 in practice.
- [Analytics, attribution and tooling](../08-measurement/02-analytics-attribution-and-tooling.md): measuring what dark social hides.
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md): why manufactured signals are off the table.

## Sources

- [Wikipedia, "Attention economy"](https://en.wikipedia.org/wiki/Attention_economy) — Herbert Simon's 1971 statement on information and the poverty of attention.
- [GitHub, "Octoverse: A new developer joins GitHub every second as AI leads TypeScript to #1"](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) — 2025 repository and developer counts.
- [Ahrefs, "96.55% of Content Gets No Traffic From Google"](https://ahrefs.com/blog/search-traffic-study/) — share of pages with no organic traffic (2023 research).
- [Ahrefs, "How Long Does It Take to Rank in Google?"](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/) — 1.74% of new pages reach the top 10 within a year.
- [arXiv monthly submission statistics](https://arxiv.org/stats/monthly_submissions) — total submissions as of 27 November 2026.
- [SparkToro, "2024 Zero-Click Search Study"](https://sparktoro.com/blog/2024-zero-click-search-study-for-every-1000-us-google-searches-only-374-clicks-go-to-the-open-web-in-the-eu-its-360/) — 360 open-web clicks per 1,000 US Google searches.
- [Pew Research Center, "Google users are less likely to click on links when an AI summary appears in the results"](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) — click and session-end rates with and without AI summaries (March 2025 browsing data, 900 US adults).
- [Y Combinator blog, "Startup School Week 4 Recap: Kat Mañalac and Gustaf Alströmer"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) — launching is continuous; most launches get no response; channels reveal the right users.
- [Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html) — the Big Launch usually does not work; a launch needs only an initial core of users.
- [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html) — ranking formula; rule against soliciting upvotes.
- [Hacker News Guidelines](https://news.ycombinator.com/newsguidelines.html) — definition of on-topic.
- [Google Search Central, "Creating helpful, reliable, people-first content"](https://developers.google.com/search/docs/fundamentals/creating-helpful-content) — stated objective of Google's ranking systems.
- [YouTube Official Blog, "On YouTube's recommendation system"](https://blog.youtube/inside-youtube/on-youtubes-recommendation-system/) — valued watchtime measured by surveys.
- [Wikipedia, "News values"](https://en.wikipedia.org/wiki/News_values) — how journalists select what to cover.
- [SparkToro, "Dark social falsely attributes significant percentages of web traffic as 'direct'"](https://sparktoro.com/blog/new-research-dark-social-falsely-attributes-significant-percentages-of-web-traffic-as-direct/) — referral data lost from messaging and community apps.
- [Google, "Email sender guidelines"](https://support.google.com/a/answer/81126) — authentication and one-click unsubscribe requirements since 1 February 2024.
- [Google Ads Help, "About Ad Rank"](https://support.google.com/google-ads/answer/1722122) — Ad Rank determines eligibility and position.
- [Brian Balfour, "Product Channel Fit Will Make or Break Your Growth Strategy"](https://brianbalfour.com/essays/product-channel-fit-for-growth) — channels define their own rules.
- [Salganik, Dodds and Watts (2006), "Experimental study of inequality and unpredictability in an artificial cultural market", Princeton record](https://collaborate.princeton.edu/en/publications/experimental-study-of-inequality-and-unpredictability-in-an-artif/) — abstract of the MusicLab experiment ([PubMed entry](https://pubmed.ncbi.nlm.nih.gov/16469928/)).
- [Salganik and Watts (2008), "Leading the Herd Astray"](https://pmc.ncbi.nlm.nih.gov/articles/PMC3785310/) — inverted-popularity follow-up; 48-song menu.
- [Wikipedia, "Matthew effect"](https://en.wikipedia.org/wiki/Matthew_effect) — cumulative advantage and preferential attachment.
- [ScienceDaily, "Social Change Relies More On The Easily Influenced Than The Highly Influential"](https://www.sciencedaily.com/releases/2007/11/071112133759.htm) — quotations from Watts and Dodds (2007); [paper PDF](https://pdodds.w3.uvm.edu/research/papers/others/2007/watts2007a.pdf).
- [Wikipedia, "Diffusion of innovations"](https://en.wikipedia.org/wiki/Diffusion_of_innovations) — Rogers's theory and attributes (tertiary summary).
- [University of Oklahoma course page on diffusion theory](https://www.ou.edu/deptcomm/dodjcc/groups/99A2/theories.htm) — adopter-category percentages attributed to Rogers.
- [Wikipedia, "Crossing the Chasm"](https://en.wikipedia.org/wiki/Crossing_the_Chasm) — summary of Moore's argument and the quoted prescription (tertiary; the book was not consulted).
- [Wikipedia, "Bass diffusion model"](https://en.wikipedia.org/wiki/Bass_diffusion_model) — meaning and average values of `p` and `q`.
- [Granovetter (1978), "Threshold Models of Collective Behavior"](https://fbaum.unc.edu/teaching/articles/Granovetter_AJS_1978.pdf) — original paper (PDF, located by search; not machine-read).
- [Wikipedia, "Threshold model"](https://en.wikipedia.org/wiki/Threshold_model) — definition of a threshold.
- [Formula in Motion, "Thresholds"](https://www.formulainmotion.com/network-science/thresholds/) — retelling of Granovetter's 100-person example.
- [Schmidt and Eisend (2015), "Advertising repetition: A meta-analysis on effective frequency in advertising", University of Vienna record](https://ucrisportal.univie.ac.at/en/publications/advertising-repetition-a-meta-analysis-on-effective-frequency-in-/) — abstract with the exposure findings.
- [Wikipedia, "Effective frequency"](https://en.wikipedia.org/wiki/Effective_frequency) — Krugman's three-exposure argument; Thomas Smith's 1885 list.
- [Wikipedia, "Mere-exposure effect"](https://en.wikipedia.org/wiki/Mere-exposure_effect) — meta-analysis of 208 experiments.
- [Carnegie Mellon University, "Fraudsters Use Fake Stars To Game GitHub"](https://www.cs.cmu.edu/news/2025/fake-github-stars) — six million suspected fake stars.
- [He et al., "Six Million (Suspected) Fake Stars in GitHub"](https://arxiv.org/abs/2412.13459) — the underlying study.
