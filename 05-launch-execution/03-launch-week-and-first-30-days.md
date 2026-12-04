# Launch Week and the First 30 Days

> **Phase:** P2–P3 (T0 … T+30) · **Outcomes:** O1, O2, O3, O8, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Launch day is the ignition, not the launch. Most durable results (subscribers, list entries, newsletter mentions, the first case study, fixed onboarding) come in the 30 days after it. Plan them before T0.
- Days T+1 to T+7: answer everything, ship fixes daily and say so publicly, publish a "what we learned" follow-up, and fire second-wave channels that cite the first result (newsletters, awesome lists, podcasts, other communities).
- Days T+8 to T+30: turn early users into proof (quotes, case studies, showcases), close the loop with everyone who reported an issue, push the evergreen assets (docs, comparison pages, registries), and write the retro.
- Visible shipping momentum is the cheapest amplifier you have: a public changelog with several real releases in the first two weeks tells late arrivals the project is alive (inference).
- Use one traffic window per channel. Do not re-post the launch to the same room; post *new* content (a deep dive, a data post, a fix-everything release) instead.
- End the 30 days with a retro using the template below and a date for the next launch (see [relaunching](05-relaunching-and-continuous-launching.md)).

## The 30-day shape

| Window | Goal | Main work |
|---|---|---|
| T+1 – T+2 | Keep the spike useful | Answer every comment and issue; hotfix the top three frictions; thank people publicly; capture traffic data before platforms expire it |
| T+3 – T+7 | Amplify | Second-wave channels; follow-up post; first momentum release; personal follow-ups with interested users |
| T+8 – T+14 | Convert attention into proof | Interviews with active users; first testimonials; showcase page; close-the-loop messages |
| T+15 – T+30 | Compound | Docs and comparison pages; registries and lists updated; podcast and guest posts; retro; next launch dated |

The detailed day-by-day plan for T-90 to T+90 lives in the [master timeline](01-master-timeline.md); the hour-by-hour day itself in the [launch-day runbook](02-launch-day-runbook.md). This file covers what to do in the 30 days after.

## T+1 to T+2: keep the spike useful

1. **Answer the backlog.** Every comment, issue, email and DM within 24 hours. Late answers still help: they are read by everyone who arrives through aggregators and newsletters over the next week (heuristic).
2. **Triage feedback into three buckets:** blocks first value (fix today), confuses the message (rewrite copy today), feature requests (log, tag with requester, reply with honest status).
3. **Ship a fix release within 48 hours** and mention it in the threads where the bug was reported ("fixed in 0.1.2, thanks @name"). This is the single strongest signal that the maker is present (heuristic).
4. **Export the data.** Some platform analytics are kept only briefly; GitHub's traffic views, for example, cover a recent window only (see [GitHub discovery](../04-channels/developer-ecosystem/github-discovery-and-trending.md)). Save referrers, visitor counts, sign-ups, stars and installs by day.
5. **Thank people in public**, by name only where they posted publicly and would welcome it.
6. **Rest.** Sleep after day one. The second-wave work is more valuable than another hour of refreshing the rank page (see maker wellbeing in [crisis and recovery](04-crisis-and-failure-recovery.md#maker-wellbeing)).

## T+3 to T+7: the second wave

The second wave works because the first result is now proof: "front page of Hacker News", "1,500 stars in three days", "#3 Product of the Day". Use it honestly and only once per audience.

### Second-wave channels

| Channel | What to send | Timing | Canonical file |
|---|---|---|---|
| Developer newsletters | Two-line pitch with the result and the one-liner; many editors pick from HN, GitHub Trending and Reddit anyway | T+1 to T+10 | [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) |
| Awesome lists and curated collections | Pull request following each list's contribution rules | T+3 onward | [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) |
| Other communities not yet used | A post written natively for each room (a different subreddit, Lobsters if you have an invite, a Discord or Slack you belong to) | Spread over T+3 to T+21; one room per day or two | [Reddit](../04-channels/launch-platforms/reddit.md), [Lobsters and aggregators](../04-channels/launch-platforms/lobsters-and-tech-aggregators.md), [Communities](../04-channels/social/discord-slack-telegram-communities.md) |
| Developer blogging platforms | Cross-post or adapt the launch post with a canonical link | T+3 to T+7 | [Developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md) |
| Podcasts | Pitch the story (why you built it, what launch taught you), not the product | T+5 onward; recordings land weeks later | [Podcasts](../04-channels/amplification/podcasts-and-interviews.md) |
| Creators and influencers | Short note with the result and a demo, no ask for coverage beyond "thought you might find it useful"; disclose any payment | T+5 onward | [Influencers and creators](../04-channels/amplification/influencers-and-creators.md) |
| Press (Tier M–L, or a genuinely newsworthy Tier S result) | Pitch with traction data and a user story | T+3 to T+14 | [Press](../04-channels/amplification/press-and-media-relations.md) |
| International channels | Localised post where you have a native speaker | T+7 onward | [Global and regional channels](../04-channels/international/global-and-regional-channels.md) |
| Product Hunt (if you started on HN) or vice versa | Only if the product meets that platform's bar on its own; many teams separate them by weeks | Decide by fit, not by schedule | [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md) |

Ordering rule: highest-fit audiences first; never two spike channels on the same day after T0 unless you have a team to staff both (heuristic).

### Follow-up content

Plan two or three pieces before T0 so they are ready to publish. Options, in order of usual yield (heuristic):

1. **"What happened when we launched"** — real numbers, what broke, what people asked for. Indie and maker audiences reward transparency; it also gives newsletters a second hook. Publish T+5 to T+10.
2. **Technical deep dive** on the most-asked question from the launch threads. It can be submitted to HN as a normal story (not a Show HN) and to dev blogging platforms.
3. **"You asked, we shipped"** — a release post covering the top fixes and requests, crediting the people who raised them.
4. **Comparison or "when not to use this"** page answering the "how is this different from X?" comments. Honest comparison pages are also strong for search and AI answers (see [SEO and content](../04-channels/amplification/seo-and-content-marketing.md), [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).
5. **Short demo videos** for the three features people liked most (see [short-form video](../04-channels/social/short-form-video.md), [YouTube](../04-channels/social/youtube.md)).

### Visible shipping momentum

- **Ship small and often in the first two weeks:** for example 0.1.1, 0.1.2, 0.2.0. Each release with notes that credit reporters.
- **Public changelog and release notes** linked from the README and site header.
- **Close issues visibly**, with a comment explaining the fix.
- **A short weekly update** (social thread or email) for the first four weeks: shipped, learned, next.
- **Keep a "launch feedback" milestone or label** in the tracker so new visitors can see requests being handled.

Do not fake momentum (empty releases, bot activity, staged issues). It is visible to anyone who reads the diff, and it breaks platform rules where stars or activity are inflated (see [ethics](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).

## T+8 to T+14: turning users into proof

Proof sells the next audience better than anything you write. Collect it deliberately.

1. **Find your active users.** Sign-ups who returned, repositories using the GitHub Action, people who opened issues, people who wrote about you. Make a list of 20.
2. **Ask for 15-minute calls** with five to ten of them: what problem, what they tried before, what moment it clicked, what nearly made them quit. This also feeds retention work (see [activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)).
3. **Ask permission explicitly** before quoting anyone or showing a logo. Offer to draft the quote from their own words and let them edit it.
4. **Publish proof in three formats:**
   - quotes on the landing page and README (see [website](../03-assets/01-website-and-landing-page.md), [README](../03-assets/03-github-repo-and-readme.md));
   - a "used by" or showcase page, with consent;
   - one short case study (problem → setup → result with a number the user is happy to share).
5. **Repost public praise** with thanks (quote-post or share), never edited or out of context.
6. **Give users something to show:** a badge, a shareable report or a "made with" link where it fits the product (see [growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)).
7. **Close the loop** with everyone who reported a bug or requested a feature: "you asked for X on launch day; it shipped in 0.2". Those people become advocates more often than anyone else (heuristic).

Never offer payment or rewards for reviews, stars or votes; ask for honest feedback only (see [virality and word of mouth](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)).

## T+15 to T+30: the long tail

- **Docs:** turn every repeated launch-thread question into a docs page or FAQ entry (see [docs and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)).
- **Registries and marketplaces:** check descriptions, keywords and links everywhere you are listed; add any you missed (see [package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)).
- **Directories:** submit to the relevant listing sites at a steady pace (see [launch directories](../04-channels/launch-platforms/launch-directories-and-listing-sites.md)).
- **Integrations and partners:** approach the platforms your users already combine you with (see [partnerships](../04-channels/amplification/partnerships-integrations-and-comarketing.md)).
- **Email:** send the first proper newsletter to everyone captured during launch: what shipped, what is next, one ask (try feature X, reply with feedback).
- **Monetisation and sponsorship surfaces:** make sure sponsor links or a pricing page exist before attention fades (see [sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)).
- **Spike-to-asset conversion:** the full method is in [converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md).
- **Retro and next date.** Write the retro (below) and put the next Tier 1 or Tier 2 launch on the calendar.

## Worked example: Flakehound's 30 days (fictional)

| Day | Action |
|---|---|
| T0 | Show HN; X thread; LinkedIn post; email to 300 waitlist subscribers |
| T+1 | Answers 120 comments and 18 issues; ships 0.1.1 fixing the Windows install and credits the reporters in the HN thread |
| T+2 | Exports GitHub traffic and referrers; rewrites the README one-liner after repeated "is this a test runner?" questions |
| T+3 | PRs to two awesome lists for Rust and testing tools, following their contributing guides |
| T+4 | Pitches three developer newsletters with the HN result and a 20-second GIF |
| T+6 | Posts natively to a testing-focused subreddit whose rules permit tool posts, framed around the reproduction technique |
| T+8 | Publishes "How Flakehound replays a flaky test deterministically" (deep dive) |
| T+10 | Ships 0.2 with the top three requests; "you asked, we shipped" post |
| T+12 | Five user calls; two agree to be quoted; one becomes a case study |
| T+16 | Comparison page vs re-run plugins; FAQ from launch questions |
| T+20 | GitHub Action listed on GitHub Marketplace; announced as a Tier 2 release |
| T+25 | First newsletter to 1,100 subscribers (waitlist plus launch captures) |
| T+30 | Retro written; 1.0 scheduled for month five |

All numbers in this example are fictional illustrations, not benchmarks.

## Retro template

Copy into your notes at T+30 (and a short version at T+7).

```markdown
# Launch retro — <product> <version> — T0 = <date>

## 1. Objective and result
- Primary objective (from outcome map): <O2 Adoption: 500 weekly active users by T+30>
- Result: <number> — hit / missed / exceeded
- Guardrail metrics: <e.g. support load, error rate, unsubscribes>

## 2. Numbers by channel (T0–T+30)
| Channel | Date | Visits | Sign-ups / installs / stars | Captured (email, follows) | Notes |
|---|---|---|---|---|---|
| | | | | | |

## 3. Launch Equation diagnosis
| Term | Evidence | Score 1–5 | Biggest fix |
|---|---|---|---|
| Product truth | | | |
| Reach | | | |
| Resonance | | | |
| Conversion (TTFV) | | | |
| Retention | | | |
| Referral | | | |
Weakest term: <term> → next quarter's focus.

## 4. What worked (keep)
-
## 5. What did not (stop or change)
-
## 6. Surprises (who showed up, what they asked)
-
## 7. Proof collected
- Quotes (with consent): <n>; case studies: <n>; showcase entries: <n>
## 8. Assets created that will compound
- Docs pages, comparison pages, list entries, registry listings, integrations, subscribers
## 9. Process and wellbeing
- What was stressful; what to delegate or automate next time
## 10. Next launch
- Tier: <1/2>; date: <date>; angle: <major version / new audience / launch week>
- Platform waiting periods checked: <yes/no, links>
```

## Mistakes that waste the 30 days

- Treating launch day as the finish line and going silent from T+2.
- Re-posting the launch link to rooms that already saw it.
- Pitching newsletters and press weeks later, after the result has gone stale (heuristic: within about two weeks).
- Leaving issues from launch day unanswered; they are the first thing late visitors read.
- Collecting praise without asking permission, or editing quotes.
- Skipping the retro, so the next launch repeats the same bottleneck.

## Related

- [Master timeline](01-master-timeline.md) · [Launch-day runbook](02-launch-day-runbook.md) · [Crisis and failure recovery](04-crisis-and-failure-recovery.md) · [Relaunching](05-relaunching-and-continuous-launching.md)
- [Launch-day checklist](../12-checklists/launch-day-checklist.md) · [Master launch checklist](../12-checklists/master-launch-checklist.md)
- [Channel map](../04-channels/00-channel-map-and-prioritization.md)
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [PLAYBOOK](../PLAYBOOK.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [GitHub discovery](../04-channels/developer-ecosystem/github-discovery-and-trending.md), [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md), [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md). Official pages named: [GitHub Docs](https://docs.github.com/), [Hacker News guidelines](https://news.ycombinator.com/newsguidelines.html). The timings in this file are practitioner heuristics, not measured results.

**Verify before relying on this:**

- How long GitHub keeps repository traffic data (views, clones, referrers) and therefore how soon to export it — GitHub Docs page on viewing repository traffic at [docs.github.com](https://docs.github.com/).
- That a technical write-up about your own product may be submitted to HN as a normal story and how often self-submissions are acceptable — [HN guidelines](https://news.ycombinator.com/newsguidelines.html) and [HN FAQ](https://news.ycombinator.com/newsfaq.html).
- Product Hunt eligibility for a product already launched elsewhere, and its rules on asking for support — Product Hunt's launch guide in its help centre.
- Contribution rules (age, star thresholds, format) of each awesome list you target — each list's CONTRIBUTING file on GitHub.
- GitHub Marketplace listing requirements for Actions — GitHub Docs on publishing actions in GitHub Marketplace.
- The heuristic that newsletter and press pitches lose value after about two weeks — test against your own reply rates; no official source.
