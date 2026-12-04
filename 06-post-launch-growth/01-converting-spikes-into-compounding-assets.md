# Converting Spikes into Compounding Assets

> **Phase:** P2–P4 (capture designed in P1, run in P2, compounded in P3–P4) · **Outcomes:** O2, O8, O10, O4 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **A spike is borrowed attention with a short half-life.** Hacker News, Product Hunt, a viral post or a press hit typically delivers most of its traffic within one to three days (heuristic). Whatever you have not captured by then is gone.
- **Every spike channel needs a named capture mechanism before launch:** an email field, a star or follow ask, an install command, a community invite, or a trial. "Visit the site" is not a capture mechanism.
- **Rank captures by how much you own them:** email list and paying customers > installed users with in-product messaging > community members > platform followers and GitHub stars (heuristic). Push every capture one step up that ladder.
- **Nurture within 24 hours and then on a schedule.** A welcome message that delivers first value, then three to five useful messages over two weeks, converts curious visitors into users far better than silence (heuristic).
- **Recycle the launch into evergreen assets:** the launch post becomes a docs page, the HN thread becomes an FAQ, the demo becomes a YouTube tutorial, objections become comparison pages. These are the compounding channels (SEO, docs, video, registries, AI-engine presence).
- **Plan the trough.** Traffic always falls back after T+3. Fill T+8 … T+90 with a release cadence, content and integrations so the baseline ends higher than it started, which is the real measure of a launch.

## 1. Why spikes decay and what that implies

Spike channels are ranked by recency. Feeds, front pages and daily leaderboards are built to replace today's items with tomorrow's, so exposure collapses when the item falls off the page, not when interest runs out. The decay shapes below are author knowledge and practitioner experience. They are given as ranges to plan around, not as measured figures. For channel-specific mechanics, rely on the web-researched channel files linked in each row.

| Spike channel | Typical useful window (heuristic) | What remains afterwards | Channel file |
|---|---|---|---|
| Hacker News front page | Hours; most traffic on day 1 | Thread stays indexed and searchable; links from people who found you | [hacker-news.md](../04-channels/launch-platforms/hacker-news.md) |
| Product Hunt launch day | One 24-hour cycle, tail for a few days | Product page, badges, reviews | [product-hunt.md](../04-channels/launch-platforms/product-hunt.md) |
| Reddit post | Hours to about a day in a subreddit | Thread is searchable and often surfaces in search engines | [reddit.md](../04-channels/launch-platforms/reddit.md) |
| X / LinkedIn post | Mostly within the first day | Followers gained | [x-twitter.md](../04-channels/social/x-twitter.md), [linkedin.md](../04-channels/social/linkedin.md) |
| GitHub Trending | Days, while star velocity lasts | Stars, watchers, forks | [github-discovery-and-trending.md](../04-channels/developer-ecosystem/github-discovery-and-trending.md) |
| Newsletter mention | One to three days after the send | Archive page link | [developer-newsletters.md](../04-channels/developer-ecosystem/developer-newsletters.md) |
| Press article | One to two days; syndication tail | Backlink and credibility quote | [press-and-media-relations.md](../04-channels/amplification/press-and-media-relations.md) |
| YouTube video | Initial burst, then can compound through search and recommendations | Evergreen discovery | [youtube.md](../04-channels/social/youtube.md) |

Three implications (inference):

1. **Capture rate matters more than peak traffic.** 20,000 visitors captured at 1% is 200 people you can reach again. 8,000 captured at 5% is 400.
2. **The second exposure is the cheap one.** Owned audiences let you re-reach people at roughly zero marginal cost for every later launch; see [email-and-owned-audience.md](../04-channels/amplification/email-and-owned-audience.md).
3. **Launch residue is an asset.** Indexed threads, backlinks and reviews keep sending a trickle for years and feed search and AI-answer engines ([ai-and-llm-discovery.md](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).

## 2. The capture ladder

Ordered from most to least owned (heuristic). Design at least one rung for every channel you fire.

| Rung | Asset | Why it matters | Typical ask |
|---|---|---|---|
| 1 | Paying customer | Revenue, highest intent, direct relationship | Trial or plan with clear upgrade path |
| 2 | Email subscriber | You control delivery; portable across platforms | "Get the release notes / the guide" |
| 3 | Active user with in-product messaging | Can be reached in context | Install, sign up, connect a repo |
| 4 | Community member | Peer retention and support | Discord / forum / Discussions invite |
| 5 | Platform follower, star, watcher | Social proof, partial reach controlled by an algorithm | "Star / follow for releases" |
| 6 | Anonymous visit | Retargetable only if consented tracking exists | none |

Rule: **never make a lower rung the only option.** A GitHub star is good social proof but does not let you email anyone. Offer a "watch releases" path *and* an email option for people who want a monthly digest.

## 3. Capture mechanisms per channel

| Channel | Where the person lands | Capture mechanism | Notes |
|---|---|---|---|
| Hacker News | Repo or site | Install command above the fold; release-watch and email for updates in README | Do not gate anything; HN readers punish sign-up walls (heuristic) |
| Product Hunt | Site | Visitor-specific welcome line, free plan or trial, email field | Follow PH's own rules on offers; see [product-hunt.md](../04-channels/launch-platforms/product-hunt.md) |
| Reddit | Post body, then repo/site | Answer comments in full; link to docs; invite to community | Self-promotion rules differ per subreddit |
| X / LinkedIn / Bluesky | Profile then site | Pinned post with link; profile link to the email page | Followers are rung 5, so push to email |
| YouTube | Video, description | Description links (docs, email), pinned comment, end screen | Evergreen; update links over time |
| Newsletters and press | Site | Landing section matching the coverage angle | Add a "As featured in" proof line once it runs |
| GitHub Trending | Repo | README: quickstart, badges, "Discussions" link, sponsor button | [github-repo-and-readme.md](../03-assets/03-github-repo-and-readme.md) |
| Conferences and talks | Slide QR code | Short URL to a talk-specific page with slides + email field | Use a dedicated UTM per talk |

Design rules for the landing surface ([website-and-landing-page.md](../03-assets/01-website-and-landing-page.md)):

1. One primary action per page: install or sign up. The email field is secondary, framed as value ("release notes, one email a month"), never "subscribe to our newsletter".
2. Per-channel tracking parameters on every link you post, so you can compute capture rate per channel; see [analytics-attribution-and-tooling.md](../08-measurement/02-analytics-attribution-and-tooling.md).
3. A post-install or post-sign-up moment that asks for one more rung: "Want a heads-up when we ship CI integration?"
4. Content upgrades: a cheat sheet, checklist or sample dataset related to the launch topic, exchanged for an email. They convert better than a bare newsletter box (heuristic).

## 4. Nurture: the first 14 days after capture

Silence after a sign-up wastes the spike. A minimal sequence (heuristic; full copy in [launch-email-sequence.md](../11-templates/launch-email-sequence.md)):

| When | Message | Goal |
|---|---|---|
| Immediately | Welcome: the one command or step that delivers first value, plus a reply-to question ("What are you hoping to use it for?") | Activation; learn the job to be done |
| Day 2 | The most common stuck point and how to get past it | Remove friction |
| Day 4–5 | A worked example or short video of the aha moment | Show value |
| Day 7–9 | Social proof: how someone like them uses it; invite to community | Retention, community |
| Day 12–14 | Ask: feedback survey, star or review, or upgrade if relevant | Referral, revenue |

Rules:

- Segment by behaviour if you can: people who already activated skip activation emails.
- Replies are gold. Read every one in the launch month and tag them for the feedback system in [activation-retention-and-feedback-loops.md](03-activation-retention-and-feedback-loops.md).
- Follow consent and anti-spam law for your audience (for example CAN-SPAM in the US, GDPR and ePrivacy in the EU and UK). This is not legal advice; see [ethics-legal-and-platform-rules.md](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## 5. Retargeting (Tier M–L, optional)

Retargeting shows ads to people who visited but did not convert. It can recover part of a spike's lost audience, at a cost.

- **Requirements:** a consent banner where the law requires one, the ad platform's pixel or tag installed *before* launch day, and a defined audience (for example, visited pricing, did not start trial).
- **Window:** run it during P3 (T+8 … T+30) while memory is fresh (heuristic).
- **Creative:** use proof from the launch ("#1 on …", user quotes) rather than repeating the original pitch.
- **Developer audiences** often block trackers and dislike ads; for Tier S open-source tools retargeting is usually not worth it (heuristic). Spend on sponsorships of relevant newsletters instead; see [paid-advertising-and-sponsorships.md](../04-channels/amplification/paid-advertising-and-sponsorships.md).
- Check each ad platform's minimum audience size and policy on its own help centre before planning; these change.

## 6. Turning launch artifacts into evergreen assets

Within T+1 … T+14, run this conversion list. Each item moves effort spent on a spike into a compounding channel.

| Launch artifact | Evergreen asset | Compounding channel |
|---|---|---|
| Launch blog post | Split into a "What is X" page, a "Why we built it" page and a getting-started guide | SEO, AI engines ([seo-and-content-marketing.md](../04-channels/amplification/seo-and-content-marketing.md)) |
| HN / Reddit / PH comment threads | FAQ page; "X vs Y" comparison pages answering the objections raised | SEO, sales enablement |
| Demo video | Chaptered YouTube tutorial; short clips for docs | YouTube search, docs |
| Questions asked on launch day | Docs pages and troubleshooting entries | Docs, support deflection |
| Testimonials and praise posts (with permission) | Wall of love, case-study page | Conversion |
| Press and newsletter coverage | "As featured in" strip; press page | Credibility |
| Launch-day metrics | Public retrospective post ("What we learned from launching X") | Second spike, backlinks |
| Install commands | Registry listings, Homebrew formula, marketplace entries | Ecosystem discovery ([package-registries-and-marketplaces.md](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)) |
| Example projects shown in demo | Templates and starter repos | Product-led loops ([growth-loops-and-product-led-distribution.md](04-growth-loops-and-product-led-distribution.md)) |
| Launch talk | Recorded video + slides page | YouTube, events |

Also submit to the slower curated surfaces once the spike proves interest: awesome lists ([awesome-lists-and-curated-collections.md](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md)) and launch directories ([launch-directories-and-listing-sites.md](../04-channels/launch-platforms/launch-directories-and-listing-sites.md)).

## 7. Avoiding the post-launch trough

The trough is the period after the spike when traffic falls to near the old baseline and the team, tired, stops shipping. The goal of P3–P4 is a **higher floor**, not a second peak.

```mermaid
flowchart LR
  A["Spike T0-T+3"] --> B["Capture: email, users, community"]
  B --> C["Nurture T+0-T+14"]
  A --> D["Artifacts to evergreen T+1-T+14"]
  C --> E["Cadence: weekly ship notes"]
  D --> F["Compounding channels: SEO, docs, registries, AI"]
  E --> G["Higher baseline by T+90"]
  F --> G
```

Procedure:

1. **Pre-commit the T+8 … T+30 calendar before launch.** At least one visible improvement per week, announced in a changelog and to the list. See [launch-week-and-first-30-days.md](../05-launch-execution/03-launch-week-and-first-30-days.md).
2. **Ship the top three requests from launch day** within two weeks and tell the people who asked. Closing the loop publicly creates small secondary spikes and loyal advocates (heuristic).
3. **Schedule secondary launches:** a major feature or integration at T+30 to T+60 can go back to channels that allow relaunches; see [relaunching-and-continuous-launching.md](../05-launch-execution/05-relaunching-and-continuous-launching.md).
4. **Pitch the slow channels:** podcasts, conference CFPs and newsletters that need weeks of lead time. Launch proof makes these pitches easier.
5. **Protect energy.** Plan rest after T+7; burnout causes more abandoned projects than bad launches (heuristic). See [community-and-contributors.md](02-community-and-contributors.md).
6. **Measure the floor, not the peak.** Compare weekly active users, organic sign-ups and list size at T-14 and T+60. A launch that lifts the floor by a lasting amount beats a bigger spike that returns to zero.

## 8. Worked example: Flakehound (fictional)

*Flakehound* is the fictional running example: an open-source Rust CLI that finds flaky tests.

- **Before T0:** README leads with `brew install flakehound` and a GitHub Action snippet; a "monthly release notes" email form on `flakehound.dev`; a Discussions board; per-channel tracking links prepared.
- **T0 (Show HN) and T+1 (Reddit, X):** the repo gets a spike of visits. Capture: stars and watchers, email sign-ups from the README link, Action installs (counted through the marketplace listing).
- **T+0 … T+14:** welcome email gives a one-line CI snippet and asks "Which CI do you use?"; replies reveal GitLab demand.
- **T+3 … T+14:** HN objections ("how is this different from rerunning tests?") become a comparison page and a FAQ; the demo GIF becomes a five-minute YouTube tutorial; two community-requested fixes ship with changelog entries crediting reporters.
- **T+30:** GitLab CI integration ships and is announced to the list and on relevant subreddits as a substantive update; a retrospective post goes out.
- **T+90 check:** the measure is weekly organic installs and list size versus T-14, not the T0 peak.

## 9. Mistakes that waste the spike

- Launching with no email capture or no release-watch path.
- A sign-up wall in front of a developer tool on HN launch day.
- Sending nothing to new sign-ups for weeks, then a sales pitch.
- Treating stars or followers as the end goal.
- Declaring the launch over at T+3 and stopping public shipping.
- Buying engagement to prolong a spike. Fake stars, votes or reviews break platform rules and damage trust ([anti-patterns-and-myths.md](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md)).

## Related

- [Launch equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md)
- [Channel map and prioritization](../04-channels/00-channel-map-and-prioritization.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [Activation, retention and feedback loops](03-activation-retention-and-feedback-loops.md)
- [Growth loops and product-led distribution](04-growth-loops-and-product-led-distribution.md)
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [Solo developer open-source tool scenario](../09-scenarios/01-solo-developer-open-source-tool.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: the channel files linked in section 1 (for channel mechanics), [website-and-landing-page.md](../03-assets/01-website-and-landing-page.md), [github-repo-and-readme.md](../03-assets/03-github-repo-and-readme.md), [master-timeline.md](../05-launch-execution/01-master-timeline.md). The decay windows in section 1 are practitioner heuristics, not measurements; no external dataset is cited.

**Verify before relying on this:**

- Decay windows for Hacker News, Product Hunt and Reddit traffic (section 1): check against your own analytics and the researched channel files; a published traffic-decay dataset would replace the heuristics.
- Product Hunt rules on offers and asking for support: check Product Hunt's official posting guidelines on producthunt.com.
- Ad-platform retargeting minimum audience sizes and consent requirements: check each platform's ads help centre (Google Ads, Meta, LinkedIn, Reddit).
- Email consent law summaries (CAN-SPAM, GDPR, ePrivacy): check the FTC's CAN-SPAM compliance guide and the EU/UK regulator pages; not legal advice.
- GitHub release-watch and Discussions behaviour: check GitHub Docs on docs.github.com.
