# Relaunching and Continuous Launching

> **Phase:** P4 (and every later P1–P3 cycle) · **Outcomes:** O1, O2, O3, O8, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- One launch is one draw from a heavy-tailed distribution. Treat every meaningful release as a launch so that you get many draws, and so that each draw adds owned assets (subscribers, stars, docs pages, integrations) that make the next one bigger.
- Tier your releases. A **Tier 1** launch (new product, major version, new audience) gets the full cascade; **Tier 2** (significant feature) gets owned channels plus one or two borrowed ones; **Tier 3** (improvements) gets a changelog entry and a mention in the next digest. Most teams run one Tier 1 every two to four quarters `(heuristic)`.
- A **launch week** bundles several Tier 2 releases into five consecutive days with one theme, one landing page and one announcement per day. Supabase popularised the format for developer tools; it works when you have five things worth announcing and an audience that already watches you.
- Platform rules on relaunching are the binding constraint. Hacker News tolerates a repost of something that got no attention and welcomes a new Show HN only for a substantially new thing; Product Hunt requires a significant update and a waiting period whose length is currently disputed. Follow the canonical files: [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Reddit](../04-channels/launch-platforms/reddit.md).
- Never relaunch the same thing with a new coat of paint. A relaunch needs a new reason: new capability, new audience, new form (hosted, mobile, plugin), new proof, or a milestone (1.0, 10k users, open-sourcing).
- Plan a year-one calendar on day one: initial launch, a 1.0 or "v2" moment, one launch week, two or three milestone posts, and an annual recap. Put dates on it and protect them.

## Why continuous launching wins

The Launch Equation is multiplicative and luck-heavy (see [the Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md) and [first principles](../01-foundations/01-first-principles-of-launch.md)). Three effects make repeated launching stronger than one perfect launch:

1. **More draws.** If any single launch has a modest chance of breaking out, five launches a year give you five chances. The quiet ones still leave assets behind.
2. **Compounding owned audience.** Every launch captures some subscribers and followers. The next launch starts from a larger owned base, which is the one allocator you control (see [email and owned audience](../04-channels/amplification/email-and-owned-audience.md)).
3. **Visible momentum is itself a message.** Regular, substantial shipping signals that the project is alive, which matters to adopters choosing a dependency, to sponsors and to investors (inference).

The cost is fatigue: your audience's and yours. Tiering exists to spend loud channels only on releases that deserve them.

## Launch tiering

Product-marketing teams in software commonly sort releases into three or four tiers and attach a standard package of activities to each. The exact names vary by company; the structure below is a typical composite `(heuristic)`.

| Tier | What qualifies | Typical frequency | Channels and assets | Lead time |
|---|---|---|---|---|
| **Tier 1 — Major launch** | New product; major version (1.0, 2.0); entry into a new market or audience; pricing model change; open-sourcing | 1–2 a year | Full cascade: spike channels (Show HN, Product Hunt, relevant subreddits), launch post, video, press or analyst briefings (Tier L), newsletter pitches, partner co-marketing, email to whole list, landing page | 6–12 weeks |
| **Tier 2 — Feature launch** | A significant capability users will notice and talk about; a major integration; a new platform target | Monthly to quarterly, or bundled into a launch week | Blog post, changelog, email to list, social thread with demo video, community announcement, one borrowed channel (newsletter, partner, relevant subreddit if rules allow) | 2–4 weeks |
| **Tier 3 — Update** | Improvements, performance, smaller features, fixes | Weekly to monthly | Changelog, release notes, short social post, digest email | Days |
| **Tier 4 — Silent** (optional) | Internal changes, fixes, experiments | Continuous | Release notes only | None |

### Scoring a release into a tier

Score each candidate 0–2 on five questions and add them up `(heuristic)`:

1. Does it change who can use the product (new audience, platform or price)?
2. Would an existing user tell a colleague about it unprompted?
3. Can it be demonstrated in 30 seconds?
4. Does it give an outside channel (editor, moderator, journalist) a story their audience cares about?
5. Is it strategically important to an objective you set in [the outcome map](../01-foundations/03-objectives-and-outcome-map.md)?

8–10: Tier 1. 5–7: Tier 2 (or a launch-week day). 0–4: Tier 3. When in doubt, go one tier lower; under-promising preserves channel credibility.

### Flakehound example (fictional)

| Release | Score | Tier |
|---|---|---|
| Flakehound 0.1, first public release | 9 | Tier 1 |
| GitHub Action with PR annotations | 7 | Tier 2 |
| 30% faster reruns | 3 | Tier 3 |
| Flakehound 1.0 with stable config format | 8 | Tier 1 |
| Flakehound Cloud team dashboard (paid) | 10 | Tier 1 |

## Launch weeks

### What they are

A launch week ships one announcement per day for five consecutive working days under one banner. Supabase is the best-known example in developer tools: it has run numbered "Launch Week" events several times a year since around 2021, with a daily feature, a central page, live streams and community hackathons around them. Other developer-tool companies have copied the format. Check Supabase's own blog for the history and current shape of its launch weeks before citing details; the counts and dates are not verified here.

### Why it works

- **Concentration.** Five Tier 2 releases spread over five months each get a little attention. Five in five days create one event that newsletters, podcasts and followers treat as news (inference).
- **Daily reasons to return.** Followers check back each day; each day's post can cite the previous days.
- **Internal forcing function.** A fixed date makes the team finish things.

### When not to run one

- You have fewer than four genuinely notable releases. Padding with Tier 3 items cheapens the banner.
- Your owned audience is too small to notice (a few hundred followers). Run single launches until it grows `(heuristic)`.
- You are a solo maker without slack. A launch week is five launch days in a row; consider a "launch fortnight" with three drops instead.

### Launch-week runbook

| When | Do |
|---|---|
| T-8 weeks | Pick a theme and the five releases; freeze scope. Book a date that avoids major industry conferences and holidays in your audience's regions. |
| T-4 weeks | Build the hub page (daily reveals, email capture). Write all five posts and record all five demos. Line up partners for any integration day. |
| T-2 weeks | Announce the week (date, theme, not contents) to your list and community. Brief newsletter writers who already know you. |
| T-1 week | Final QA of every feature under load. Schedule posts. Prepare a daily recap template. |
| Day 1 | Lead with the strongest release; it sets the tone and gets shared most. Fire your single spike channel for the week here if the release qualifies on that platform's rules. |
| Days 2–4 | One release per day at a fixed time. Each post links the hub and the previous days. Answer every comment. |
| Day 5 | Strong closer plus a recap of the week. Optional: a live stream, a community hackathon or a "one more thing". |
| T+7 | Recap email to the whole list; retro using [the retro template](03-launch-week-and-first-30-days.md#retro-template). |

Do **not** submit five separate Show HN or Product Hunt posts in one week. Platforms see that as self-promotion spam; pick at most one day's release for each spike channel, and only if it independently meets that channel's rules.

## Milestone launches

A milestone is a launch whose news is a fact about adoption or maturity rather than a new feature. Good milestones:

- **1.0 / stable API.** Tells cautious adopters it is safe to depend on you. Often the strongest relaunch an open-source tool has.
- **Open-sourcing** a previously closed product, or a **licence change** towards permissive (handle the reverse with care; see [crisis and recovery](04-crisis-and-failure-recovery.md)).
- **Adoption thresholds** (1k/10k stars, first 100 paying teams, a notable adopter who agreed to be named).
- **New form factor:** hosted version, VS Code extension, mobile app, API.
- **Anniversary or "year in review"**, with real numbers and a roadmap.

A milestone post needs a story beyond the number: what you learned, what users built, what is next. Numbers alone are a brag; numbers with lessons are content that newsletters reuse (heuristic).

## Platform rules on reposting and relaunching

Summarised from the canonical channel files and from knowledge; the channel files win where they differ. Check each platform's official page before acting.

| Platform | Repost of something that got no attention | Relaunch of the same product | Source of truth |
|---|---|---|---|
| **Hacker News** | Allowed in moderation: the FAQ says a small number of reposts is fine if a story has not had significant attention. Moderators sometimes invite overlooked posts into a second-chance pool. | A new Show HN is for something substantially new. A major version or significant new capability can qualify; a cosmetic update does not. Moderators may treat repeated self-promotion as abuse. | [Hacker News file](../04-channels/launch-platforms/hacker-news.md); [HN FAQ](https://news.ycombinator.com/newsfaq.html); [Show HN guidelines](https://news.ycombinator.com/showhn.html) |
| **Product Hunt** | A launch that went live counts as a launch even if it was quiet. | Allowed after a significant update and a waiting period: six months historically, reportedly cut to two months in October 2026 (unverified in the canonical file). | [Product Hunt file](../04-channels/launch-platforms/product-hunt.md) |
| **Reddit** | Depends on each subreddit's rules; many forbid reposts within a window and limit self-promotion. | Treat a new version as a new post only where the subreddit's rules and the ratio of your contributions allow. | [Reddit file](../04-channels/launch-platforms/reddit.md) |
| **Lobsters and other aggregators** | Generally a dupe is merged or removed. | Post major releases with a release-notes link if community norms permit. | [Lobsters and tech aggregators](../04-channels/launch-platforms/lobsters-and-tech-aggregators.md) |
| **Newsletters and awesome lists** | Not applicable. | Pitch editors again only with real news; update your list entry when the description changes. | [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md); [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) |
| **Your own channels** | Always yours to use; respect frequency so people do not unsubscribe. | Every Tier 1 and Tier 2 release. | [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md) |

Rules of thumb:

- Space spike-channel launches by months, not weeks `(heuristic)`.
- Each relaunch post should say plainly what is new since last time. Moderators and readers forgive a relaunch that is honest about being one.
- Never create a new account or product page to evade a waiting period. It is detectable, against the rules and remembered.

## Relaunch angles that earn a second hearing

| Angle | Why it works | Example (fictional Flakehound) |
|---|---|---|
| Major version | Readers who dismissed v0 reconsider when the gaps are closed | "Flakehound 1.0: stable config, Windows support, 3× faster" |
| New audience | Same core, new room | A Python-first quickstart and `uvx` install, posted to Python communities |
| New form | New way to try it | The GitHub Action, posted to GitHub Marketplace and CI-focused newsletters |
| Technical deep dive | Earns attention through craft, not promotion | "How we reproduce flaky tests deterministically with record-replay" |
| Data story | Original data is citable | "We analysed 10,000 flaky test runs from volunteers: here is what causes them" (only with real data) |
| Open-sourcing or free tier | Lowers conversion friction | Opening a previously paid feature |

The technical write-up is often the most reliable second Hacker News appearance, because it is content rather than a product post (heuristic; check the [Hacker News file](../04-channels/launch-platforms/hacker-news.md) for what qualifies as Show HN versus a normal submission).

## Year-one launch calendar

A template for a product launched in month 1. Shift the months; keep the spacing.

| Month | Launch | Tier | Main channels | Purpose |
|---|---|---|---|---|
| 1 | Public launch (v0.x) | 1 | Show HN or Product Hunt (one first), Reddit, X, LinkedIn, newsletters | Ignite; capture the first owned audience |
| 1–2 | Second wave | — | Newsletters, podcasts, awesome lists, follow-up posts | See [launch week and first 30 days](03-launch-week-and-first-30-days.md) |
| 2 | Tier 2 feature (top request from launch feedback) | 2 | Blog, email, social, community | Show you listen; visible momentum |
| 3 | Technical deep dive | 2 | HN as a normal submission, dev blogs, newsletters | Craft reputation; backlinks |
| 4 | Integration with a larger platform | 2 | Partner channels, marketplace listing | Borrowed reach; compounding discovery |
| 5–6 | 1.0 / stable | 1 | Second spike channel (the one not used in month 1), press for Tier L, full email | Relaunch for cautious adopters |
| 7 | Case study with a named user | 3 | Blog, LinkedIn, sales collateral | Proof |
| 8–9 | Launch week (if four or more Tier 2 items) or a new-form launch | 1–2 | Hub page, daily posts, one spike channel | Concentrated attention |
| 10 | Monetisation launch (paid plan, sponsorship tiers) | 1–2 | Email, existing users, Product Hunt if eligible again | Revenue; see [monetisation models](../07-monetization-and-funding/01-monetization-models.md) |
| 11 | Data or community story | 2–3 | Newsletters, social | Citable content |
| 12 | Year in review + roadmap | 2 | Email, blog, all socials | Recap, thank contributors, set next year's dates |

Constraints to check while filling it in:

- No two spike-channel launches closer than the platforms allow; see the table above.
- No launch in a week when your audience is away (regional holidays, major conferences in your field), unless you are launching *at* that conference (see [events](../04-channels/amplification/events-conferences-and-talks.md)).
- At least one release per month visible in the changelog, so the project never looks abandoned.

## Operating the machine

1. **Keep a launch backlog.** Every shipped item gets a tier tag in the issue tracker or release notes.
2. **Reuse assets.** Each Tier 1 launch updates the landing page, README, docs, press kit and comparison pages; these are the compounding assets (see [converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).
3. **Public changelog.** A dated changelog page and release notes in the repository. It is the cheapest proof of momentum and feeds AI answer engines fresh facts (inference; see [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).
4. **Retro every Tier 1 and Tier 2 launch** and carry the lessons forward.
5. **Protect the team.** Launch cadence should follow shipping, not the reverse. If you are inventing releases to fill a calendar, drop a tier.

## Mistakes

- Relaunching the same product unchanged on the same platform. It wastes goodwill and risks penalties.
- Making every release "huge". Readers learn to ignore you.
- Running a launch week with three real items and two fillers.
- Spending all the loud channels in month one and having nothing left for 1.0.
- Letting the changelog go silent for months between launches.

## Related

- [Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)
- [Master timeline](01-master-timeline.md) · [Launch-day runbook](02-launch-day-runbook.md) · [Launch week and first 30 days](03-launch-week-and-first-30-days.md) · [Crisis and failure recovery](04-crisis-and-failure-recovery.md)
- [Channel map](../04-channels/00-channel-map-and-prioritization.md)
- [Case studies: open source and developer tools](../10-case-studies/01-open-source-and-developer-tools.md)
- [Solo developer scenario](../09-scenarios/01-solo-developer-open-source-tool.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md), [PLAYBOOK](../PLAYBOOK.md). Official pages named: [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html), [Show HN guidelines](https://news.ycombinator.com/showhn.html), [Supabase](https://supabase.com/) (blog, for launch-week history). The tier model is a composite of common product-marketing practice, not a single published standard.

**Verify before relying on this:**

- That the HN FAQ still permits a small number of reposts of stories that got no significant attention, and how the second-chance pool works — [HN FAQ](https://news.ycombinator.com/newsfaq.html).
- What counts as "substantially new" for a second Show HN of the same product — [Show HN guidelines](https://news.ycombinator.com/showhn.html).
- Product Hunt's current relaunch waiting period (six months versus the reported two months from October 2026) and the definition of a significant update — Product Hunt's launch guide in its help centre.
- Supabase's launch-week history: when it started, how many it has run and its current format — the Supabase blog at [supabase.com](https://supabase.com/).
- Repost and self-promotion rules of each target subreddit — that subreddit's sidebar and wiki rules.
