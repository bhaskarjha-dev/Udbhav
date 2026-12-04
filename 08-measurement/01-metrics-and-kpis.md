# Metrics and KPIs

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Choose one north-star metric that counts value delivered, not attention received.** For a developer tool that is usually "weekly active users who completed the core action"; for SaaS, "weekly active accounts doing the value action" or net revenue. Stars, upvotes and visits are inputs.
- **Build a metric tree, not a metric list.** The north star breaks into Reach → Resonance → Conversion → Retention → Referral, matching the [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md). Each phase (P1–P4) watches a different layer of the tree.
- **Every metric needs a decision attached.** If no value of a number would change what you do this week, it is vanity. Write the decision next to the metric in the scorecard.
- **Open-source counts all mislead in different ways:** stars measure bookmarks, clones are dominated by CI, downloads are inflated by mirrors and pipelines, and true active users are invisible without opt-in telemetry. Triangulate at least three.
- **Judge the launch at T+30, not T+1.** Score what remains: retained users, list subscribers, contributors, revenue, links and AI presence, following the guidance in [objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md).
- **All target ranges in this file are heuristics.** Replace them with your own baseline after your first launch.

## 1. The north-star metric

A north-star metric (NSM) is the single number that best captures value delivered to users and leads revenue or impact. Test a candidate against five questions (heuristic):

1. Does it rise only when a user gets real value? (Signups fail; "ran first successful scan" passes.)
2. Is it a leading indicator of the primary outcome you chose in [objectives](../01-foundations/03-objectives-and-outcome-map.md)?
3. Can the team move it within weeks?
4. Is it hard to fake or game?
5. Can you measure it reliably today?

| Archetype | Candidate north star | Why |
|---|---|---|
| Solo OSS CLI | Weekly active installs that ran the core command (opt-in telemetry) or weekly unique CI repos using the Action | Measures use, not interest |
| Indie / VC SaaS | Weekly active accounts performing the value action | Precedes retention and revenue |
| AI product or model | Weekly users with ≥ N successful tasks; API tokens from retained keys | Excludes one-off curiosity |
| Consumer app | Day-7 retained users per weekly cohort | Install counts collapse fast |
| Research / paper | Independent reuses (citations, forks of code, reproductions) | Reputation follows reuse |
| Creator (book, course) | Completions or active readers, plus list size | Sales without completion do not compound |

**Flakehound (fictional) example:** NSM = weekly unique repositories in which the Flakehound GitHub Action or CLI reported at least one analysed test run (counted from opt-in, anonymous telemetry, plus public dependents of the Action). Stars are tracked but are not the NSM.

Pair the NSM with **two to four guardrails** that must not deteriorate: error rate, support load per user, unsubscribe rate, maintainer hours per week, community code-of-conduct incidents.

## 2. The metric tree by phase

```mermaid
flowchart TD
  NSM["North star: weekly active users doing the core action"]
  NSM --> R["Reach: impressions, unique visitors, rank"]
  NSM --> Res["Resonance: CTR, time on page, comment sentiment"]
  NSM --> C["Conversion: install or signup, activation, TTFV"]
  NSM --> Ret["Retention: day-7, week-4 return, cohorts"]
  NSM --> Ref["Referral: share of signups naming a person, invites, mentions"]
```

| Phase | Primary layer | Leading metrics to watch | Decision they drive |
|---|---|---|---|
| `P1` Pre-launch (T-90 … T-1) | Resonance, early Conversion | Waitlist signups and source mix, landing-page conversion, beta activation rate, beta day-7 return, message-test click-through | Fix positioning or TTFV before firing spike channels; delay launch if beta activation is weak |
| `P2` Launch (T0 … T+7) | Reach, Conversion | Unique visitors per channel by hour, rank/position, visit → install/signup, activation within first session, errors, support tickets | Where to spend live-engagement time; whether to hotfix onboarding; which channel to amplify next |
| `P3` Sustain (T+8 … T+30) | Retention, Capture | Day-7 and week-2 return of launch cohort, email list growth, community joins, first issues/PRs, branded search | Which channels produced retained users; what to fix in activation; which content to make evergreen |
| `P4` Compound (T+31 →) | Retention, Referral, durable Reach | NSM trend, week-4/12 cohort retention, organic and direct share, referral share, revenue, repeat contributors, AI-answer presence | Where to invest: loops, SEO, integrations, next launch |

### Metrics by outcome family

| Outcome | Leading (days) | Lagging (weeks–years) | Hardest-to-fake proof |
|---|---|---|---|
| `O1` Attention | Impressions, visitors, rank, mentions | Baseline direct and branded traffic after the spike | Branded search baseline at T+30 |
| `O2` Adoption | Installs, signups, activation, TTFV | Week-4 and six-month retention | Retained active users |
| `O3` Advocacy | Unprompted mentions, invites sent | Organic share of new users, referral share | "How did you hear" answers naming a person |
| `O4` Revenue | Pricing-page visits, trials, checkout starts | MRR, paying accounts, sponsorship income | Cash collected |
| `O5` Investment | Inbound investor emails, intro offers | Meetings, term sheets | Signed terms |
| `O6` Media | Replies, briefings booked | Published pieces, referral traffic, links | Coverage in outlets your ICP reads |
| `O7` Reputation | Follows from respected peers, invitations | Talks, offers, citations | Unsolicited invitations |
| `O8` Community | Joins, first-time issues and PRs | Repeat contributors, new maintainers | Second PR from the same person |
| `O9` Partnerships | Integration requests, partner replies | Integrations shipped, listings | Partner ships your integration themselves |
| `O10` Discoverability | Pages indexed, listings live, backlinks | Organic visits, rankings, AI mentions | Presence in AI answers for target prompts |

## 3. Per-channel metrics

Measure each channel on the same chain: **exposure → visit → activation → retention**, with a UTM per channel ([analytics and attribution](02-analytics-attribution-and-tooling.md)).

| Channel | Exposure metric | Engagement metric | Downstream metric that matters | Notes |
|---|---|---|---|---|
| [Hacker News](../04-channels/launch-platforms/hacker-news.md) | Front-page time and peak position | Comments, quality of objections | Visitors → installs → day-7 return; stars gained in 48 h | Referrer often appears as `news.ycombinator.com`; spike decays within a day (heuristic) |
| [Product Hunt](../04-channels/launch-platforms/product-hunt.md) | Daily rank, upvotes | Comments, follows | Signups from `producthunt.com`, activation of those signups | Upvotes correlate weakly with retained users (heuristic) |
| [Reddit](../04-channels/launch-platforms/reddit.md) | Upvotes, post position per subreddit | Comment depth, saves | Visits and activation per subreddit | Mobile apps often strip referrers |
| [X](../04-channels/social/x-twitter.md), [LinkedIn](../04-channels/social/linkedin.md) | Impressions | Engagement rate, profile visits, reposts by ICP accounts | Link clicks → signups; follower growth | Platforms down-rank external links (check each channel file) |
| [YouTube](../04-channels/social/youtube.md), [short-form video](../04-channels/social/short-form-video.md) | Views, impressions CTR | Average view duration, retention curve | Description-link clicks, branded search lift | Long tail: measure at T+30 and T+90 |
| [Newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) | Issue reach (reported) | Clicks | Activation of clicked visitors | Ask the editor for click counts; use a UTM per issue |
| [Package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) | Search impressions where available | Downloads | Retained active installs | Downloads are inflated by CI (section 4) |
| [GitHub](../04-channels/developer-ecosystem/github-discovery-and-trending.md) | Trending position, traffic views | Stars, forks, watchers | Issues from real users, dependents, PRs | Traffic data expires quickly; archive it |
| Email list ([owned audience](../04-channels/amplification/email-and-owned-audience.md)) | Delivered | Open rate (unreliable since Apple Mail privacy protection), click rate | Activation and revenue per send | Prefer clicks over opens |
| Press ([media relations](../04-channels/amplification/press-and-media-relations.md)) | Pieces published | Referral visits | Links earned, branded search, signups | Often weak in direct traffic, strong in links |
| [AI answer engines](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) | Share of target prompts that mention you | Correct description | Visits from AI referrers, "how did you hear" = AI | Re-run a fixed prompt set monthly |

## 4. Open-source specifics: what each count really means

| Count | What it measures | Why it misleads | Use it for |
|---|---|---|---|
| **Stars** | A bookmark or applause click by a GitHub user | Cheap, one-time, driven by spikes and Trending; purchasable (see fake-star warning in [objectives](../01-foundations/03-objectives-and-outcome-map.md)); no link to usage | Social proof and spike size; star velocity during P2 |
| **Forks** | Copies, often for PRs or experiments | Many forks are abandoned or tutorial clicks | Rough signal of intent to modify |
| **Clones** (GitHub traffic) | Git clones over the retention window | CI systems, mirrors and bots clone repeatedly; one user can produce hundreds | Trend only; unique cloners is somewhat better |
| **Views / unique visitors** (GitHub traffic) | Page traffic to the repository | Includes passers-by from Trending; short retention window | Referrer mix during launch |
| **Registry downloads** (npm, PyPI, crates.io, Docker pulls, Homebrew installs) | Package fetches | CI re-downloads on every build, mirrors and caches distort counts, transitive dependencies inflate them, some registries count differently | Week-over-week trend after the spike; compare against peers measured the same way |
| **Dependents** ("Used by", reverse dependencies) | Public projects that declare you | Misses private repos; lags | Durable adoption signal, especially for libraries and Actions |
| **Issues and discussions from new people** | Real users hitting real problems | Can also mean bugs | Strong evidence of use |
| **Active users (opt-in telemetry)** | Actual usage | Opt-in rates are low and biased; must be disclosed and easy to disable | The closest thing to the NSM |
| **Contributors** | People who merged something | Typo PRs inflate; bots count | Count repeat contributors, not first-timers only |

**Rules:** report stars with usage evidence next to them; never quote downloads as "users"; plot downloads as a 7-day or 28-day rolling series; for telemetry, follow your ecosystem's norms (opt-in or clearly documented opt-out with an environment variable) and say so in the README ([GitHub repo and README](../03-assets/03-github-repo-and-readme.md)).

## 5. SaaS specifics

| Metric | Definition | Typical use |
|---|---|---|
| Visit → signup | Signups / unique visitors, per channel | Landing-page and channel fit ([website](../03-assets/01-website-and-landing-page.md)) |
| Activation rate | Share of signups reaching the aha action within N days | Onboarding quality ([activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)) |
| TTFV | Median time from signup to first value | Conversion term of the equation |
| Day-1 / day-7 / week-4 retention | Share of cohort active in the period | Product truth |
| Trial → paid | Paying accounts / trials started | Pricing and value ([monetization](../07-monetization-and-funding/01-monetization-models.md)) |
| MRR, net new MRR | New + expansion − contraction − churn | Revenue trajectory |
| Logo and revenue churn | Monthly share of accounts / revenue lost | Retention for paid |
| Net revenue retention | Revenue this period from last period's cohort, including expansion | Durable growth |
| CAC and payback | Spend per new paying customer; months to recover it | Only meaningful once you spend on acquisition (Tier M–L) |
| Sean Ellis "very disappointed" share | Answer to "How would you feel if you could no longer use…?" | PMF signal; the 40% line is used by Superhuman ([objectives](../01-foundations/03-objectives-and-outcome-map.md)) |

**Launch-cohort rule (heuristic):** tag every account created T0…T+7 as the launch cohort and compare its retention with organic cohorts. Launch cohorts usually retain worse because curiosity traffic is less qualified; if yours retains equally well, the channel mix fit your ICP.

## 6. Vanity versus actionable

| Vanity version | Actionable version | Decision it enables |
|---|---|---|
| Total stars | Stars per day during P2 vs. installs per day | Whether attention is converting |
| Total signups | Activated signups by channel | Which channel to repeat |
| Page views | Visit → activation by landing page | Which page to fix |
| Followers | Clicks per post from ICP accounts | Which message resonates |
| Downloads all-time | 28-day rolling downloads, CI-adjusted trend | Whether adoption is growing |
| "Trending #1" | Retained users from Trending visitors at T+30 | Whether to chase Trending again |
| Press mentions | Links and branded-search lift | Whether PR is worth the effort |
| Discord members | Weekly active posters; questions answered by non-maintainers | Community health |

Test: write the metric, then "if it is above X we will…, below Y we will…". If you cannot fill in both, demote it to context.

## 7. The one-page launch scorecard

Fill in before T0 (targets) and at T+7 and T+30 (actuals). All target ranges are **heuristics for a Tier S developer-tool launch**; scale them to your baseline and audience.

| # | Metric | Layer | Target T+7 (heuristic) | Target T+30 (heuristic) | Actual T+7 | Actual T+30 | Decision if below |
|---|---|---|---|---|---|---|---|
| 1 | North star (weekly active doing core action) | Retention | — | 10–30% of activated launch users still active | | | Fix activation and first-week experience before next launch |
| 2 | Unique visitors | Reach | 2k–20k depending on spike channels landed | Baseline 2–5× pre-launch | | | Revisit channel choice and timing |
| 3 | Visit → install/signup | Conversion | 5–15% | — | | | Rewrite hero, shorten quickstart |
| 4 | Activation (first successful core action) | Conversion | 30–60% of installers/signups | — | | | Reduce TTFV |
| 5 | Day-7 return of launch cohort | Retention | — | 15–35% | | | Investigate drop-off step |
| 6 | Email / list subscribers gained | Capture | 3–10% of unique visitors | — | | | Add capture points to docs, README, product |
| 7 | Stars gained (OSS) | Attention | Context only | Context only | | | None by itself |
| 8 | New issues / discussions from outsiders | Adoption | 5–30 | — | | | Check that people actually ran it |
| 9 | First-time contributors | Community | 0–5 | 2–10 | | | Label good first issues, write CONTRIBUTING |
| 10 | Revenue or sponsorship events | Revenue | Any | Trend | | | Check paid path visibility |
| 11 | Links earned / listings live | Discoverability | 5–20 | 10–40 | | | Follow up curators, write evergreen post |
| 12 | Guardrails: error rate, maintainer hours, incidents | Guardrail | Within limits | Within limits | | | Slow down, triage, ask for help |

Score each row green / amber / red and write one line on why. A full readiness scorecard for before launch lives in [launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md); case-study numbers for calibration are in [open source and developer tool cases](../10-case-studies/01-open-source-and-developer-tools.md) and [startups and SaaS cases](../10-case-studies/02-startups-and-saas.md).

## 8. Measurement mistakes that kill learning

1. **No baseline.** Record two to four weeks of pre-launch traffic, stars, downloads and branded search so you can see the lift.
2. **Declaring victory at T+1.** Spikes decay in days; retention takes four weeks to read.
3. **Mixing cohorts.** Analyse launch-week users separately.
4. **Counting bots and CI as people.** Filter known CI user agents in your own telemetry; treat registry counts as trends.
5. **Changing definitions mid-launch.** Freeze metric definitions in the launch log ([analytics and tooling](02-analytics-attribution-and-tooling.md)).
6. **Gaming the number.** Buying stars, upvotes or reviews breaks platform rules and destroys the signal ([ethics and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).

## Related

- [Analytics, attribution and tooling](02-analytics-attribution-and-tooling.md)
- [Objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md)
- [Launch Equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md)
- [Activation, retention and feedback loops](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)
- [Converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

- Repository files relied on: [objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md) (activation and retention reference points, fake-star research, Superhuman 40% line), [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md), channel files linked in section 3.
- Canonical references named: the Sean Ellis PMF survey question; the north-star metric concept as popularised in growth practice; Apple Mail Privacy Protection's effect on open rates.
- All scorecard targets are heuristics, not sourced benchmarks.

**Verify before relying on this:**

- GitHub repository traffic (views, clones, referrers) is kept only for a short rolling window (believed to be 14 days) — check GitHub Docs, "Viewing traffic to a repository".
- Apple Mail Privacy Protection makes email open rates unreliable — check Apple's support page on Mail Privacy Protection.
- How each registry counts downloads (npm, PyPI, crates.io, Docker Hub, Homebrew) and whether CI is included — check each registry's official documentation, summarised in [analytics and tooling](02-analytics-attribution-and-tooling.md).
- The Superhuman 40% "very disappointed" threshold — check the First Round Review article linked from [objectives](../01-foundations/03-objectives-and-outcome-map.md).
- Scorecard target ranges in section 7 — calibrate against your own baseline and against the case studies in `10-case-studies/`.
