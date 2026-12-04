# Press and Media Relations

> **Phase:** P1–P3 · **Outcomes:** O6, O1, O7, O5, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Press covers news, not products.** A launch is news only if it carries a hook a reporter can defend to an editor: a new capability, a number, a conflict, a trend with you as the example, a notable person, or data nobody else has. If you cannot write the headline yourself in one line, you do not have a story yet.
- **Coverage is won one journalist at a time.** Build a list of 15–40 named reporters who covered your exact topic in the last six months, read their work, and send short personal pitches. Mass blasts to bought lists fail and burn your name.
- **Choose between an exclusive and an embargo deliberately.** An exclusive gives one outlet the story first (best when you have one perfect fit); an embargo gives several outlets the story early on condition they publish at the same time (best for genuinely big news). Never offer both at once to different people.
- **Wire releases buy distribution, not coverage.** For most Tier S and M launches a paid wire release produces syndicated copies on low-traffic pages and almost no journalist attention. Pay only for disclosure duties, regulated or financial news, or local and trade reach.
- **Newsletters, independent writers and podcasts are now much of "the press"** for developer, AI and B2B products. Treat them with the same discipline: see [developer-newsletters.md](../developer-ecosystem/developer-newsletters.md).
- **The journalist-request landscape changed.** HARO became Connectively under Cision and was shut down at the end of 2024; the HARO name was later revived by a different owner, and alternatives such as Qwoted, Featured and Source of Sources exist. Verify which are live before you rely on any.
- **Wikipedia is not a launch channel.** You qualify only once independent, reliable sources have covered you in depth; writing your own article is a conflict of interest and paid editing must be disclosed.

## Scorecard

*Editorial judgment.*

| Factor | Rating |
|---|---|
| Allocators | 2 Human gatekeepers (primary), 1 ranking (Google News, aggregators), 7 AI answer engines (press is heavily cited) |
| Class | Earned (paid wires are Paid) |
| Spike or compounding | Spike for traffic; compounding for credibility, backlinks, AI-engine citations and future coverage |
| Impact 1–5 | 4–5 for funded startups, consumer, hardware, AI labs, research; 2–3 for developer tools (trade press and newsletters matter more than mainstream) |
| Effort 1–5 | 4 |
| Cost | Tier S: time only. Tier M: optional freelancer or project PR. Tier L: agency retainer (see below) |
| Time-to-result | 2–8 weeks of preparation; coverage lands on T0 if embargoed |
| Best for | Fundraises, data-led stories, consumer and hardware, AI breakthroughs, research, notable founders, category-defining launches |
| Poor fit | Incremental features, unlaunched ideas, products without users or numbers, "we built X but for Y" |

## How it really works

### What is newsworthy

Reporters must pitch your story to an editor and their readers. Give them a reason that survives that conversation. The durable news values:

| Hook | Example (Flakehound, fictional) | Strength |
|---|---|---|
| **Data nobody else has** | "We analysed 1.2M CI runs across 3,000 open-source repos: 1 in 7 failures is a flake" (only if you really ran it) | Strongest for Tier S: data stories get covered without a famous name |
| **Trend with you as evidence** | "AI coding agents are making flaky tests worse" with your tool as one example among several | Strong; you are a source, not an advert |
| **Genuinely new capability** | First tool to reproduce a flaky test deterministically from a CI log | Strong only if demonstrably true |
| **Milestone or money** | Funding round, 10k users, acquisition | Strong for trade and startup press; weak elsewhere |
| **Conflict or stakes** | Security flaw, cost to industry, regulation | Strong; handle ethically |
| **People** | Notable founder, unusual background, human story | Medium to strong |
| **Local or niche angle** | Local founder for city press; specific language community for trade press | Reliable, often overlooked |

A "launch" with none of these is an announcement. Announcements belong on your blog, your list and the channels in [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md), not in a reporter's inbox.

### Outlet tiers

| Tier | Examples of type | What it does for you | How to reach |
|---|---|---|---|
| **National and global general** | Major newspapers, wire agencies, broadcast | Mass awareness, credibility with non-technical buyers and investors | Rarely reachable for a Tier S launch without a big hook; usually via a story already proven in tier 2 |
| **Tech and business press** | Tech news sites, business magazines | Investor and industry attention, backlinks, AI citations | Named beat reporter, exclusive or embargo |
| **Trade and vertical press** | Publications for a profession or stack (DevOps, data, security, healthcare IT) | Buyers who actually adopt | Most reachable; editors want contributed expertise and data |
| **Newsletters and independent writers** | Paid and free newsletters, Substack-style writers, analysts with audiences | Highly targeted, high trust, high click-through | Like journalists, but more personal; see [developer-newsletters.md](../developer-ecosystem/developer-newsletters.md) |
| **Podcasts and video** | Interview shows, YouTube reviewers | Depth and long tail | See [podcasts-and-interviews.md](podcasts-and-interviews.md) and [influencers-and-creators.md](influencers-and-creators.md) |
| **Local and university press** | City business journals, alumni magazines | Easy wins, credibility, links | Simple pitch to the local business or tech reporter |

Work bottom-up (heuristic): trade, newsletter and local coverage creates the proof that makes a tech or national reporter take the next story.

### Embargo versus exclusive

| | Exclusive | Embargo |
|---|---|---|
| What it is | One outlet gets the story first and alone | Several outlets get it early, agree to publish at a set time |
| Best when | One outlet is clearly your best audience; the news is medium-sized | The news is big enough that several outlets want it |
| Typical lead | 3–10 days before T0 (heuristic) | 3–7 days, briefing calls in between (heuristic) |
| Rules | Agree in writing what "exclusive" covers (first look? only outlet for 24 hours?) | Ask "Do you agree to the embargo?" and get a yes **before** sending details; state date, time and time zone |
| Risk | If they pass, you lose days; go to outlet two | Someone breaks it; you cannot enforce it, only stop working with them |

Never send embargoed material to someone who has not agreed. Embargoes are a gentleman's agreement, not a contract. Do not let your own blog post, Product Hunt page, App Store listing or social posts go live before the embargo time; this is the most common way founders break their own embargo. Coordinate with [02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md).

### Press releases and wires

A press release is a formatted factual statement: headline, dateline, lead paragraph answering who/what/when/where/why, a quote, details, boilerplate, media contact. Write one anyway: it is the canonical facts page for your [press kit](../../03-assets/05-brand-visuals-and-press-kit.md), and journalists copy facts from it. A paid wire (PR Newswire, Business Wire, GlobeNewswire, Accesswire, EIN Presswire and others) distributes it to databases, terminals and syndication partners.

When a wire is worth paying for:

- **Yes:** public-company disclosure; regulated or financial news; you need guaranteed placement in financial terminals; trade-specific circuits where the industry still reads the wire; a local circuit for a regional business story.
- **Usually no:** a Tier S or M product launch hoping that reporters will notice. Syndicated copies on partner sites are typically low traffic and many search engines and AI systems give them little weight (inference).

Pricing: wires price by circuit, word count, extras (multimedia, translation, targeting) and annual contracts, and quotes vary widely. Major national US circuits have historically cost from several hundred to a few thousand dollars per release, with budget wires far cheaper (heuristic; not verified). Get a written quote from each provider's pricing or sales page before budgeting. Never treat "sent to 5,000 outlets" as reach.

### Journalist-request services (state of play)

What the author is confident of, all to be verified: HARO (Help a Reporter Out), founded by Peter Shankman and acquired by Cision in 2010, was rebranded as **Connectively** in 2023; Cision closed Connectively in December 2024. In 2025 the **HARO** brand was relaunched under new ownership (reported as Featured.com). Shankman separately launched **Source of Sources**. Other services the author knows of: **Qwoted**, **Featured**, **Help a B2B Writer**, **ProfNet** (Cision), **Terkel** and journalist-request hashtags on X (`#journorequest`). Before using any, open its home page, check that it is operating, and read its pricing and rules. Answering requests suits founders who are genuine experts: reply within hours, answer the exact question in 100–200 words, give credentials, no pitch. Many requests are now flooded with AI-written replies; a specific, first-hand answer stands out (heuristic).

### DIY versus agency

| Option | Typical cost (heuristic, not verified) | Use when |
|---|---|---|
| DIY founder | Time: 20–60 hours for one launch | Tier S and M; founder voice is the story |
| Freelance PR or project fee | Low thousands to ~$15k per launch | Tier M, one important moment, need contacts |
| Agency retainer | Roughly $5k–$30k+ per month, usually 3–6 month minimum | Tier L, continuous news flow, multiple markets |
| Pay-for-placement services | Varies | Avoid: paid "guaranteed coverage" is usually undisclosed sponsored content or low-value placements |

An agency cannot create news you do not have. Before hiring, ask for three recent placements in your exact category and talk to those clients.

### Awards and lists

Industry awards, "best of" and "under 30" lists, analyst lists and startup rankings give third-party credibility and evergreen links. Rules: prefer awards judged by editors or practitioners; avoid pay-to-enter or pay-to-win schemes that sell badges after "winning"; nominate peers and yourself honestly; enter calendars months ahead (many close long before announcement). Track deadlines in your [channel submission tracker](../../12-checklists/channel-submission-tracker.md).

### Wikipedia

Wikipedia covers subjects that meet its **notability** guidelines (the general notability guideline asks for significant coverage in multiple reliable sources independent of the subject; product and company articles face specific organisation guidelines that exclude press releases, routine announcements and interviews from counting). Its **conflict-of-interest** guideline strongly discourages editing articles about yourself or your employer: propose changes on the article's talk page instead. **Paid editing** must be disclosed under the Wikimedia Foundation Terms of Use and the paid-contribution disclosure policy. Practical rules:

1. Do not create your own article. If you are notable, someone independent will, usually after sustained coverage.
2. If an article exists and contains errors, disclose your connection on the talk page and request an edit with a reliable source.
3. Never hire undisclosed "Wikipedia writers": articles get deleted, accounts banned, and the episode can itself become negative coverage.
4. Instead, make yourself easy to cite: a clear facts page, dated press releases, and independent coverage. Wikidata and good structured data on your site help AI engines too ([ai-and-llm-discovery.md](../developer-ecosystem/ai-and-llm-discovery.md)).

### Analyst relations

For enterprise B2B, industry analysts (Gartner, Forrester, IDC, RedMonk for developers, and many boutique firms) shape shortlists. Analyst briefings are usually free to request (you do not need to be a client to brief), but research inclusion follows the analysts' own criteria. Brief 4–8 weeks before T0 under embargo, bring customer evidence, and ask what they hear in the market. For Tier S and M developer tools, RedMonk-style developer analysts and well-known independent writers matter more than the large firms (heuristic). Enterprise detail is in [08-enterprise-b2b-or-large-company.md](../../09-scenarios/08-enterprise-b2b-or-large-company.md).

## Before you post

- [ ] Write the headline you want, in the outlet's style. If it is not news, change the story (add data, a customer, a trend) or skip press.
- [ ] Press kit live at a stable URL: one-page facts, founder bios, logos, screenshots, a 60–90 second demo, pricing, contact ([05-brand-visuals-and-press-kit.md](../../03-assets/05-brand-visuals-and-press-kit.md)).
- [ ] Two or three spokespeople prepared, plus a customer or user willing to talk.
- [ ] Any data you will quote: method written up, reproducible, numbers checked twice.
- [ ] Media list built (below) and a tracking sheet.
- [ ] Embargo time fixed in UTC and local time, and every owned channel scheduled to go live at that time, not before.

### Building a media list

1. Search news and newsletters for your category, competitors and the problem itself over the last 6–12 months.
2. For each relevant article, record: reporter, outlet, beat, article link, the angle they took, and how they prefer contact (many state it in their bio).
3. Score fit 1–3. Keep 15–40 names; more means you have not read their work.
4. Follow them; engage genuinely with their work for weeks before you need them (heuristic).
5. Paid databases (Cision, Muck Rack, Meltwater and others) speed this up for Tier L; for Tier S, manual research produces better fit.

## Playbook

1. **T-42 to T-28:** Decide the story and hook. Draft release, facts page and pitch. Build list.
2. **T-21:** Approach trade and newsletter writers with long lead times; brief analysts if relevant.
3. **T-14 to T-10:** Offer the exclusive to your first-choice outlet with a 48-hour reply window. If declined, move on.
4. **T-10 to T-5:** Embargo pitches to the rest of the list (if not exclusive). Book briefing calls. Send materials only after agreement.
5. **T-3:** Confirm embargo time with everyone. Send reminders with the final assets.
6. **T0 at embargo time:** Publish blog, release, site and socials simultaneously. Send non-embargoed outlets the news immediately.
7. **T0 to T+2:** Share each article, thank each writer personally, answer follow-ups within the hour.
8. **T+7:** Pitch second-day stories: early numbers, a user story, a data cut, to outlets that passed.
9. **T+30:** Add coverage to your site's "as seen in" and press page; plan the next newsworthy moment.

## Copy and format examples

Full templates: [press-release-and-journalist-pitch.md](../../11-templates/press-release-and-journalist-pitch.md).

```text
Subject: Data: 1 in 7 CI failures in open source are flaky tests (embargoed Tue 10 Mar, 14:00 UTC)

Hi Sam, you wrote about CI costs at [outlet] last month. We ran Flakehound (an open-source CLI, fictional) across [N] public repos and found [finding]. Method and raw data are public.

Would you like the dataset and a 15-minute call before the embargo lifts Tuesday 10 March at 14:00 UTC? Happy to connect you with two maintainers who use it.

[Name], maker of Flakehound · [phone] · flakehound.dev/press
```

Rules: under 150 words; reporter's own work referenced; news in the subject line; one ask; no attachments (link instead); plain text; one polite follow-up after 3–4 working days, then stop.

## After you post

- Correct factual errors politely, with a source, within hours. Do not ask for changes to opinion.
- Turn coverage into owned assets: quote it on your site, share it with your list, cite it in investor updates.
- Record each journalist's response in your tracker; relationships are the compounding asset.
- Be available: reporters who find you helpful as a source call back for trend stories.

## Metrics and realistic expectations

- Pitch response rates for well-targeted personal pitches are low; many founders see a minority reply and fewer publish (heuristic; no verified base rate here). Tier S launches with no data hook commonly get zero mainstream coverage.
- Measure: articles, outlet fit, referral visits, sign-ups attributed via UTM or referrer, backlinks gained, and later mentions in AI answers. Not "impressions" or advertising-value equivalents.
- One article in the right trade publication or newsletter often beats a national mention for adoption (heuristic).

## Mistakes that kill it

- Pitching a product instead of a story; "revolutionary", "first", "only" without proof.
- Mass BCC blasts, attachments, follow-up chains, calling to "check you got it".
- Breaking your own embargo through a scheduled post or app store release.
- Paying for guaranteed placements or undisclosed sponsored articles.
- Writing your own Wikipedia page.
- Launching on a day when a huge industry event will swallow every reporter's attention ([07-launch-types-timing-and-cadence.md](../../01-foundations/07-launch-types-timing-and-cadence.md)).

## Advanced / Tier M–L tactics

- **Annual data report:** one proprietary dataset per year creates a recurring news moment and a stream of citations (Tier M–L).
- **Founder as source:** offer comment on industry news within hours of it breaking; this builds relationships faster than pitching.
- **Multi-market embargoes:** stagger by time zone or localise releases; see [global-and-regional-channels.md](../international/global-and-regional-channels.md).
- **Crisis readiness:** holding statements for outages and security incidents; see [04-crisis-and-failure-recovery.md](../../05-launch-execution/04-crisis-and-failure-recovery.md).

## Related

- [influencers-and-creators.md](influencers-and-creators.md) · [podcasts-and-interviews.md](podcasts-and-interviews.md) · [events-conferences-and-talks.md](events-conferences-and-talks.md)
- [developer-newsletters.md](../developer-ecosystem/developer-newsletters.md) · [05-positioning-narrative-and-messaging.md](../../01-foundations/05-positioning-narrative-and-messaging.md)
- [01-master-timeline.md](../../05-launch-execution/01-master-timeline.md) · [03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md), [developer-newsletters.md](../developer-ecosystem/developer-newsletters.md), [ai-and-llm-discovery.md](../developer-ecosystem/ai-and-llm-discovery.md), [02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md).

Canonical references named: Wikipedia's notability, conflict-of-interest and paid-contribution disclosure policies; Wikimedia Foundation Terms of Use; home pages of the wire services and journalist-request services named above (for example [Qwoted](https://www.qwoted.com/), [Featured](https://featured.com/)).

**Verify before relying on this:**

- HARO → Connectively rebrand (2023), Connectively shutdown (December 2024), and HARO relaunch under new ownership in 2025 — check the current HARO site and Cision's announcements.
- Which journalist-request services (Qwoted, Featured, Source of Sources, Help a B2B Writer, ProfNet, Terkel) are operating, and their prices — each service's home page.
- Wire pricing ranges for national US circuits — PR Newswire, Business Wire and GlobeNewswire pricing or sales pages.
- Agency retainer and freelance cost ranges — current agency quotes; labelled heuristic here.
- Wikipedia notability (general and organisations/companies) and conflict-of-interest guideline wording — the guideline pages on en.wikipedia.org.
- Paid-editing disclosure requirement — Wikimedia Foundation Terms of Use and the paid-contribution disclosure policy page.
- Whether major analyst firms accept free vendor briefings from non-clients — each firm's analyst-briefing request page.
