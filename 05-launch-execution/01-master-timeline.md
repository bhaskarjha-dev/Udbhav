# Master Timeline: T-90 to T+90

> **Phase:** P1–P4 (T-90 → T+90) · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **A launch is a 180-day project with a one-day peak.** T0 sits in the middle, and nine workstreams run in parallel: product, proof, assets, audience, channels, press, operations, measurement and monetisation. The hour-by-hour day is in [02-launch-day-runbook.md](02-launch-day-runbook.md).
- **The critical path is made of things effort cannot compress:** account history (HN restricts Show HNs from accounts without it, Lobsters bars self-promotion for a new user's first 70 days, Reddit rooms gate by age and karma), platform reviews (Google Play's 14-day closed test, Chrome Web Store reviews of days to weeks), the beta → proof → assets chain, email sending reputation and press pre-briefs.
- **Choose the variant by what you already have, not by ambition.** Twelve weeks if you lack audience and account history; six if a beta and some standing exist; two if the product already works for strangers and you have standing on one channel. The 7-day minimum viable launch is a seed-stage launch, not a shortcut to a big one.
- **Lock in this order:** positioning (T-60) → launch scope (T-21) → code (T-7) → copy (T-3) → everything (T-1). Each lock depends on the one before.
- **Much of the result arrives after T0.** Across 138 AI-repository launches on HN, the average gain was 121 stars in 24 hours and 289 in a week ([Kraishan, 2025](https://arxiv.org/abs/2511.04453)); awesome lists want weeks to months of project history; search changes take weeks to months. Schedule T+1 to T+90 before you launch.
- **Honest odds:** the plan raises the floor, not the ceiling. Half of Show HNs end with two points or fewer ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)), and YC's launch advice starts from the assumption that "you will launch something and no one will care" ([YC Startup School](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer)). Build the calendar so that a flop costs a week, not the project.

## How to read this timeline

- **T is launch day**, the first ignition day if you stagger spikes. T-30 is thirty days before it.
- **Dates are latest starts.** Begin earlier whenever you can; nothing here is harmed by being early except the freezes.
- **Phases:** P1 is T-90 to T-1, P2 is T0 to T+7, P3 is T+8 to T+30, P4 is T+31 to T+90.
- **Tiers:** unmarked tasks apply to everyone; (M/L) marks team-only work. Solo cuts are listed under "Solo versus team".
- **Each cell names the task.** The linked file explains how; platform rules live in the channel files under `04-channels/`, which override anything summarised here.

## Critical path: what cannot be compressed

| Long pole | Latest start | Why it cannot be rushed (as of Nov 2026) |
|---|---|---|
| Hacker News account history | T-90 | HN is "temporarily restricting Show HNs because of a massive influx, mostly by users who aren't yet familiar with the site or its culture" ([HN notice](https://news.ycombinator.com/showlim)). The criteria are unpublished: be a real participant for weeks ([hacker-news.md](../04-channels/launch-platforms/hacker-news.md)). |
| Reddit standing | T-90 | An account 90+ days old with 300+ karma and real comments inside each target subreddit clears nearly every written gate; unwritten filters sit on top ([reddit.md](../04-channels/launch-platforms/reddit.md)). |
| Lobsters | T-75, with an invitation | The site uses "a user invitation tree" and states: "New users (first 70 days) are not allowed to submit self-promo." Self-promotion should also stay under a quarter of your activity ([Lobsters](https://lobste.rs/about)). If you are not already a member, leave it out of the plan. |
| X and LinkedIn presence | T-90 to T-60 | Launch-day reach rides on relationships built beforehand; the channel file rates the 60–90 days of prior presence as the real effort ([x-twitter.md](../04-channels/social/x-twitter.md)). |
| Beta → proof → assets | T-45 | Quotes and numbers must exist before copy, video and pitches can cite them. Allow two to three weeks of real use (heuristic) ([beta and proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)). |
| Google Play, personal accounts created after 13 Nov 2023 | T-45 | You "must run a closed test … with a minimum of 12 testers who have been opted in continuously for at least 14 days" before applying for production access ([Google Play](https://support.google.com/googleplay/android-developer/answer/14151465)); some accounts then face reviews of "up to seven days or longer in exceptional cases" ([Google Play](https://support.google.com/googleplay/android-developer/answer/9859751)). |
| Chrome Web Store | T-21 | "For most extensions, review is completed within a few days, but it can take up to a few weeks" ([Chrome](https://developer.chrome.com/docs/webstore/review-process)). |
| Apple App Store | T-10 | App Review reports "typically reviewing at least 50% of submissions in less than 24 hours and 90% in less than 48 hours" ([Apple](https://developer.apple.com/distribute/app-review/)). Leave room for one rejection and resubmission (heuristic). |
| Email sending reputation | T-30 | Gmail requires SPF or DKIM from every sender; above 5,000 messages a day it requires SPF, DKIM, DMARC and one-click unsubscribe; spam rates must stay below 0.3%; and it tells senders to "Increase sending volume slowly" ([Google](https://support.google.com/mail/answer/81126)). Send regularly before T0 so the launch email is not a sudden jump (inference). |
| Product Hunt slot | T-30 to T-7 | Launches can be scheduled from the next day up to 30 days ahead ([Science of Apps](https://scienceofapps.com/blog/best-time-to-launch-product-hunt/), reading Product Hunt's help centre). Coming Soon pages are gone and the personal account should predate the launch ([product-hunt.md](../04-channels/launch-platforms/product-hunt.md)). |
| Press pre-briefs (M/L) | T-14 | A journalist needs days to interview, verify and write under embargo (heuristic) ([press](../04-channels/amplification/press-and-media-relations.md)). |
| Sponsored newsletters, podcasts, creators (M/L) | T-45 to T-30 | Slots are booked ahead and recorded formats publish weeks after recording (heuristic) ([paid](../04-channels/amplification/paid-advertising-and-sponsorships.md), [podcasts](../04-channels/amplification/podcasts-and-interviews.md)). |
| Payments | T-21 | After your first live payment, Stripe "typically schedules your initial payout to complete within 7–14 days" ([Stripe](https://docs.stripe.com/payouts)). Run a real transaction early. |
| GitHub Sponsors | T-30 | GitHub reviews each application before the profile can go live and publishes no turnaround ([GitHub](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account)). |
| Search and AI discovery | T-30 | Google: "Some changes might take effect in a few hours, others could take several months" ([SEO Starter Guide](https://developers.google.com/search/docs/fundamentals/seo-starter-guide)). AI search can cite a page days to weeks after indexing; model memory lags by a model generation ([ai-and-llm-discovery.md](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)). |
| Awesome lists | T+14 to T+150 | Serious lists require 14 days to 5 months of history and 20 to 100 stars or download evidence ([awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md)). This is post-launch work by rule. |

```mermaid
flowchart LR
  A["Positioning locked: T-60"] --> B["Landing page and README v1"]
  A --> C["Beta live: T-45"]
  C --> D["Time-to-first-value fixed"]
  C --> E["Proof in hand: T-21"]
  D --> F["Scope freeze: T-21"]
  F --> G["Demo video and screenshots"]
  E --> H["Channel copy and press pitch"]
  B --> H
  G --> H
  H --> I["Pre-briefs sent, Product Hunt scheduled"]
  I --> J["Rehearsal: T-10"]
  J --> K["Go or no-go: T-1"]
  L["Account history, store reviews, email reputation"] --> K
  K --> M["T0"]
```

Three rules follow from the table:

1. **Start the unbuyable clocks in week one:** accounts, the email list, store tests. They cost minutes to start and cannot be started late.
2. **The longest dependent chain is beta → proof → assets**, about 45 days. If a date must slip, this chain is usually why.
3. **Everything not on the table can be compressed by cutting scope.** That is how the shorter variants work.

For Flakehound (fictional), a solo-built CLI, the long poles are an HN account with history, standing in two or three programming subreddits and package names claimed on every registry. Nothing else on its path takes more than a week.

## Integrated timeline, T-90 to T-1

| Workstream | T-90 … T-61 | T-60 … T-31 | T-30 … T-15 | T-14 … T-8 | T-7 … T-1 |
|---|---|---|---|---|---|
| **Product** ([readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md)) | Define first value. Measure time-to-first-value (TTFV) by watching five outsiders. List every install or signup path. | Private beta by T-45. Fix the top three TTFV blockers each week. | Launch scope frozen at T-21. Capture hooks built: star prompt, email opt-in, share or invite. | Clean-machine test of every path. Load test. Error and empty states. | Code freeze at T-7 except fixes. Release candidate T-3. Tag at T-1. |
| **Proof** ([beta and proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)) | Decide what proof the claim needs: a benchmark, a before-and-after number, named users, a reproducible demo. | Instrument the beta. Record baselines. Ask every active user one question a week. | By T-21: three quotes with permission and one hard number. (M/L) logos and a case study. | Place proof in site, README, launch pages and pitch. Reproduce every claim once more. | Refresh numbers. Keep an evidence folder. |
| **Assets** ([landing page](../03-assets/01-website-and-landing-page.md), [README](../03-assets/03-github-repo-and-readme.md), [content inventory](../03-assets/06-launch-content-inventory.md)) | Positioning and one-sentence description locked by T-60 ([positioning](../01-foundations/05-positioning-narrative-and-messaging.md)). Name, domain, handles and package names claimed. | Landing page v1 with email capture. README v1. Quickstart skeleton. | Docs for the top three use cases. Comparison page. AI-discovery hygiene. Demo script. Press kit. | Record the demo after the scope freeze ([video](../03-assets/02-launch-video-and-demos.md)). Draft the launch post and all channel copy from [templates](../11-templates/README.md). | Copy freeze at T-3. Link check. Preview images tested. Static fallback page. |
| **Audience** ([audience building](../02-pre-launch/02-audience-building-and-waitlists.md)) | Open the email list. Post useful work weekly on one or two networks. Join three to five rooms where your users are, and help. | Waitlist or notify-me page live. One useful artefact a week. Real relationships with 20–50 peers (heuristic). | Segment supporters: beta users, allies, press, partners ([mobilisation](../02-pre-launch/04-supporter-and-relationship-mobilization.md)). | Preview to the list. Keep sending on a regular rhythm. | Date notice at T-3 and T-1, with the rule: honest feedback, no vote requests. |
| **Channels** ([channel map](../04-channels/00-channel-map-and-prioritization.md)) | Choose one ignition and two to four supporting channels. Create accounts and start participating: HN, Reddit, Product Hunt. | Read every target community's rules. Start store tests (Google Play by T-45). Submit talks ([events](../04-channels/amplification/events-conferences-and-talks.md)). | Schedule Product Hunt. Submit the Chrome extension by T-21. Publish pre-release packages ([registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)). Fill the [tracker](../12-checklists/channel-submission-tracker.md). | Draft the Show HN, Product Hunt page, one post per subreddit, X thread. Apple submission by T-10. Choose day and hour. | Stage every post. Schedule nothing except Product Hunt. |
| **Press** ([press](../04-channels/amplification/press-and-media-relations.md)) | Decide honestly whether you have news. If not, plan a results pitch after launch and skip embargoes. | List 10–30 writers, newsletter editors, podcasters and creators who cover exactly this ([creators](../04-channels/amplification/influencers-and-creators.md)). | (M/L) Book sponsor slots. Record podcasts and creator pieces due at T0 to T+14. | (M/L) Embargoed pre-briefs from T-14 to T-7, one exclusive at most, time in UTC and in writing. | Final assets to press at T-2. After that, only "live now" notes on T0. |
| **Operations** | Pick the launch window and check the calendar ([timing](../01-foundations/07-launch-types-timing-and-cadence.md)). Name the launch lead. Set the budget. | Support inbox, community space, status page, security contact. Licence, privacy policy and terms (not professional advice: [legal](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)). | Capacity for the visitor range in the runbook. Spend caps and quota increases. On-call rota. Incident templates. | Dress rehearsal at T-10: walk the runbook end to end. | Go/no-go at T-1. War room. Run-of-show with names. |
| **Measurement** ([KPIs](../08-measurement/01-metrics-and-kpis.md)) | One primary outcome from O1–O10 ([objectives](../01-foundations/03-objectives-and-outcome-map.md)), three to five KPIs, and written thresholds for success, base case and flop. | Analytics plus server logs. Events for first value and activation. Link-tagging convention ([tooling](../08-measurement/02-analytics-attribution-and-tooling.md)). | Dashboard. Beta baseline for visitor → signup → activation. Baseline of AI-answer prompts. | Test every tagged link and event. Launch-log template. | Baseline snapshot at T-1: stars, subscribers, followers, installs. |
| **Monetisation** ([models](../07-monetization-and-funding/01-monetization-models.md)) | Choose the model and what stays free. Decide whether revenue is a launch goal or a later one. | Test the price with five to ten beta users. Open and verify the payment account. Apply to [sponsorship programmes](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md) and [credits](../07-monetization-and-funding/04-accelerators-programs-and-credits.md). | Pricing page. Live checkout test by T-21. Sponsor tiers. Investor list if O5 ([fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)). | Decide any launch offer and its end date. Refund terms. Tax basics (not professional advice). | Production purchase test end to end: receipt, licence, access. |

## Integrated timeline, T0 to T+90

| Workstream | T0 | T+1 … T+7 | T+8 … T+30 | T+31 … T+90 |
|---|---|---|---|---|
| **Product** | Fixes only. Patch release the same day. | Fix the five most-reported problems. Ship one visible improvement people asked for. | Weekly tagged releases. Activation fixes from funnel data ([activation](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)). | Roadmap from retained users. Scope the next launch-worthy release. |
| **Proof** | Timestamped screenshots and quotes. | Publish the honest numbers. Ask ten new users for a sentence each. | First case study. Refreshed benchmarks. | Usage replaces launch-day numbers as proof: installs, dependents, retained users. |
| **Assets** | Site banner, changelog. | FAQ and comparison sections written from the objections you heard. | One tutorial and two evergreen articles. Short cuts of the demo. | Long-tail docs and search pages ([SEO](../04-channels/amplification/seo-and-content-marketing.md)). |
| **Audience** | Owned wave. Welcome sequence live ([email](../04-channels/amplification/email-and-owned-audience.md)). | Thank-you email listing what you fixed. Welcome ritual in the community. | Regular update on a fixed day. First call or AMA ([community](../06-post-launch-growth/02-community-and-contributors.md)). | Monthly newsletter. Recognise contributors and advocates. |
| **Channels** | Ignition, per the runbook. | Second wave: the staggered spike you held back, one community a day, developer platforms, regional channels. | Newsletter editors with proof ([newsletters](../04-channels/developer-ecosystem/developer-newsletters.md)). Directories ([listing sites](../04-channels/launch-platforms/launch-directories-and-listing-sites.md)). First awesome-list requests where age rules allow. | Lists that need 30+ days or 100 stars. Integrations and marketplaces ([partnerships](../04-channels/amplification/partnerships-integrations-and-comarketing.md)). Talks. |
| **Press** | Embargo lifts. "Live now" notes. | Results pitch to writers you did not pre-brief. Thank and correct. | Podcasts and contributed pieces land. | Milestone pitch: a round, a user count, a 1.0. |
| **Operations** | Run the runbook. | War room stands down at T+3. One rest day. Retro at T+7 ([launch week](03-launch-week-and-first-30-days.md)). | Normal support targets. Contributor guide. Triage rota. | 90-day review. Set the next launch date ([relaunching](05-relaunching-and-continuous-launching.md)). |
| **Measurement** | Three snapshots. | Daily numbers. Source attribution. Day-1 and day-7 retention of the launch cohort. | Weekly numbers. Day-30 retention. Result per channel against effort. | Monthly: AI-prompt check, search impressions, share of traffic from compounding sources. |
| **Monetisation** | Watch checkout. Change no prices. | Answer every buyer and sponsor personally. End any offer when you said you would. | First pricing review from real objections. Sponsor outreach with proof. Investor update if O5. | Paid tier or waitlist moves to beta. Grant and programme applications citing launch proof. |

Why the right-hand half matters: the HN study above implies that only about 42% of week-one stars arrived in the first 24 hours (121 of 289) and 65% within 48 hours (189 of 289). Those are averages over repositories that did get HN exposure, in one category, so treat them as an upper-range illustration, not a forecast. Turning the spike into owned assets is covered in [01-converting-spikes-into-compounding-assets.md](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md).

## Gates

| Gate | When | Pass if | If not |
|---|---|---|---|
| G1 Positioning lock | T-60 | Five target users can repeat your one sentence back correctly; ICP and primary outcome are written down | Build no assets. Test the message again ([validation](../02-pre-launch/05-validation-and-message-testing.md)). |
| G2 Beta live | T-45 | Ten or more outsiders use it weekly; TTFV is measured; account, list and store clocks are running | Slip T0 by the same number of days. |
| G3 Proof and scope | T-21 | Three quotes with permission, one hard number, scope frozen | Slip, or downgrade to a soft launch that exists to find users. |
| G4 Freeze | T-7 | Every path passes on a clean machine; assets final; store reviews approved | Cut the failing path or channel and keep the date. |
| G5 Go/no-go | T-1, and 30 minutes before ignition | The runbook's go/no-go list holds | Slip 24 hours. |
| G6 Retro | T+7 | Numbers compared with the thresholds you wrote at T-90; a diagnosis in writing | Use [04-crisis-and-failure-recovery.md](04-crisis-and-failure-recovery.md). |
| G7 Review | T+30 | Retention, capture counts and a per-channel table exist | Fix activation before buying reach. |
| G8 Review | T+90 | You know which sources still send users without effort; the next launch is chosen | Plan it with [05-relaunching-and-continuous-launching.md](05-relaunching-and-continuous-launching.md). |

## Variants: 12 weeks, 6 weeks, 2 weeks

| | 12-week (start T-84) | 6-week (start T-42) | 2-week (start T-14) |
|---|---|---|---|
| Use when | No audience, new accounts, product still changing | Product in beta, some audience, accounts that already have history | Product works for strangers, proof exists, you have standing on at least one channel |
| Channels you can really use | All of them; Lobsters only with an invitation in week one | Owned channels; communities where you already have history; Product Hunt; store reviews other than Google Play's closed test unless it starts on day one; pre-briefed press | Owned channels plus one ignition where you already qualify |
| What is cut | Nothing. The risk is over-preparing | Audience from zero, long-lead sponsorships and podcasts (they land after launch), communities where you are a stranger | Produced video, embargoed press, new paid bookings, multi-channel stacks, any store with a long review |
| Main risk | Lost momentum and a launch nobody notices after months of polish | Thin proof | Thin reach: only the standing you already have |

**12-week schedule**

1. **Weeks 12–10 (T-84 … T-64):** primary outcome and thresholds; ICP and draft positioning; accounts created and active; email list open; TTFV measured.
2. **Weeks 9–7 (T-63 … T-43):** positioning locked at T-60; landing page and README v1; beta opens at T-45; Google Play closed test starts; one public artefact a week.
3. **Weeks 6–5 (T-42 … T-29):** beta fixes; analytics; price test; press and creator list; sponsor slots booked (M/L); sending domain authenticated.
4. **Weeks 4–3 (T-28 … T-15):** proof and scope gate at T-21; docs and comparison page; Product Hunt scheduled; Chrome submission; live checkout test.
5. **Week 2 (T-14 … T-8):** demo recorded; all copy drafted; embargoed pre-briefs (M/L); Apple submission and dress rehearsal at T-10.
6. **Week 1 (T-7 … T-1):** code freeze; copy freeze at T-3; date notices at T-3 and T-1; go/no-go.

**6-week schedule**

1. **Week 6 (T-42 … T-36):** lock positioning in three days; open the beta at once with people you already know; analytics; sending domain authenticated; start any store test today.
2. **Week 5 (T-35 … T-29):** landing page and README v1; take part only where your accounts already have history; press list.
3. **Week 4 (T-28 … T-22):** TTFV fixes; Product Hunt scheduled; live checkout test; AI-discovery hygiene.
4. **Week 3 (T-21 … T-15):** proof and scope gate; docs; Chrome submission.
5. **Weeks 2 and 1:** as in the 12-week schedule.

**2-week schedule**

1. **T-14 … T-11:** one-sentence positioning; TTFV watched with five outsiders; one ignition channel you already qualify for; analytics.
2. **T-10 … T-8:** README or landing page final; three quotes from existing users; a 60–90 second screen recording; Apple submission if needed.
3. **T-7 … T-4:** clean-machine tests; all copy; date notice to supporters; capacity check and fallback page.
4. **T-3 … T-1:** freeze; rehearsal; go/no-go.
5. **Afterwards:** fire the channels you skipped as later spikes once you qualify, using the multi-day pattern in the runbook. Product Hunt at T+14 to T+30 fits well: it can be scheduled up to 30 days ahead from a personal account you already hold ([product-hunt.md](../04-channels/launch-platforms/product-hunt.md)).

## The 7-day minimum viable launch

Use it for a first public release whose goal is the first 10–100 real users and blunt feedback (O2), on the YC logic that launching is "something you continually do" and not "one moment in time" ([YC Startup School](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer)). It assumes the thing already works on your machine.

| Day | Do | Done when |
|---|---|---|
| T-7 | Choose one person, one problem, one sentence. Choose one ignition channel where you already have standing, plus your own audience. Write one number that means success. | A stranger can repeat the sentence. |
| T-6 | Watch three to five outsiders install or sign up without help. Fix what stopped them. | TTFV under five minutes for a new user (heuristic). |
| T-5 | README or landing page: headline, demo image, install or try command, one capture action. | A cold reader knows what it is in five seconds. |
| T-4 | Record a 60–90 second screen demo. Collect three quotes or one number from real users; if you have none, say "early" plainly. | Demo and proof are on the page. |
| T-3 | Analytics plus server logs, tagged links, capture form tested, static fallback page. | A test visit shows up end to end. |
| T-2 | Write the ignition post and first comment, the launch email and two social posts from [templates](../11-templates/README.md). Tell allies the date, with no vote requests. | Everything is staged, nothing scheduled. |
| T-1 | Freeze. Clean-machine test. Go/no-go. | The runbook's list holds. |
| T0 | Run the solo runbook. | Every comment answered. |
| T+1 … T+7 | Reply to everything. Ship fixes daily. Add one second channel around T+2. Write "what we learned". Retro at T+7. | Thresholds checked; next launch dated. |

What it leaves out on purpose: press, paid, produced video, Product Hunt and Hacker News in the same week, and any community where you have no history. Expect a modest result. The median Show HN finishes on 2 points and 2.9% reach 50 ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)); success here means users and learning, and a dated plan for the larger launch.

## Solo versus team responsibilities

| Workstream | Tier S does | Tier S defers | Tier M/L owner | Tier M/L adds |
|---|---|---|---|---|
| Product | TTFV, clean installs, freezes | Secondary platforms | Engineering lead | Load tests, staged rollout |
| Proof | Three quotes, one number | Case studies | Founder or product marketer | Logos, case study, reference customers |
| Assets | README or landing page, one screen recording | Produced film, press kit | Marketing and design | Launch film, press kit, comparison pages |
| Audience | One network and an email list | Presence on every network | Founder plus marketer | Community manager, advocate programme |
| Channels | One ignition, two supporting, staggered | Stacked days, paid | One owner per thread | Stacked day with shifts |
| Press | A results pitch after launch | Embargoes and exclusives | Communications lead or agency | Pre-briefs, one exclusive |
| Operations | Solo runbook, fallback page | 24-hour coverage | Launch lead and on-call engineer | War room, shifts, incident roles |
| Measurement | Three to five KPIs, three snapshots | Attribution models | Growth or analytics | Dashboards, cohort analysis |
| Monetisation | Sponsor link or simple checkout | A sales motion | Founder or revenue lead | Follow-up targets, investor update |

Time budget (heuristic): a solo maker needs roughly five to eight hours a week from T-84, two full days in the final week, all of T0 and two to three hours a day through T+7. If you cannot give T0 a whole day, move T0. The tick-box version of this file is [master-launch-checklist.md](../12-checklists/master-launch-checklist.md); score readiness with [launch-readiness-scorecard.md](../12-checklists/launch-readiness-scorecard.md).

## When to move the date

- **Move it** when G2, G3 or G5 fails, when a store review is still pending at T-3, or when the maker cannot be present on T0.
- **Do not move it** for polish, for one more feature or for a channel you can fire later as a second spike.
- **Announce the date late:** to supporters at T-3, publicly on T0. A date you have not announced costs nothing to move.
- **Count the cost before moving:** an agreed embargo is the most expensive thing to change, and a booked sponsor slot the second (heuristic). Product Hunt lets you pick the date within its 30-day window; confirm the current rescheduling rule in [product-hunt.md](../04-channels/launch-platforms/product-hunt.md).
- **A flop is not final.** HN accepts "a small number of reposts" when a story "has not had significant attention" ([HN FAQ](https://news.ycombinator.com/newsfaq.html)), and every later release is a new launch ([relaunching](05-relaunching-and-continuous-launching.md)).

## Related

- [02-launch-day-runbook.md](02-launch-day-runbook.md) — T0 hour by hour, including the multi-day stagger.
- [03-launch-week-and-first-30-days.md](03-launch-week-and-first-30-days.md) — detail for T+1 to T+30.
- [04-crisis-and-failure-recovery.md](04-crisis-and-failure-recovery.md) — when a gate fails or the launch flops.
- [05-relaunching-and-continuous-launching.md](05-relaunching-and-continuous-launching.md) — the next T0.
- [07-launch-types-timing-and-cadence.md](../01-foundations/07-launch-types-timing-and-cadence.md) — choosing the launch type and calendar window.
- [04-audience-icp-and-beachhead.md](../01-foundations/04-audience-icp-and-beachhead.md) — who the first users are.
- [00-channel-map-and-prioritization.md](../04-channels/00-channel-map-and-prioritization.md) — choosing ignition and supporting channels.
- [04-docs-quickstart-and-onboarding.md](../03-assets/04-docs-quickstart-and-onboarding.md), [05-brand-visuals-and-press-kit.md](../03-assets/05-brand-visuals-and-press-kit.md) — assets named in the tables.
- [github-discovery-and-trending.md](../04-channels/developer-ecosystem/github-discovery-and-trending.md) — release cadence after launch.
- [01-solo-developer-open-source-tool.md](../09-scenarios/01-solo-developer-open-source-tool.md) — this timeline applied to Flakehound (fictional).

## Sources

- [Update re Show HNs — Hacker News](https://news.ycombinator.com/showlim) — the Show HN restriction for accounts without site history, read Nov 2026.
- [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html) — reposts are acceptable when a story has had no significant attention.
- [About — Lobsters](https://lobste.rs/about) — invitation tree, 70-day new-user period, self-promotion limits.
- [App testing requirements for new personal developer accounts — Google Play Console Help](https://support.google.com/googleplay/android-developer/answer/14151465) — 12 testers for 14 continuous days before production access.
- [Publishing status and review times — Google Play Console Help](https://support.google.com/googleplay/android-developer/answer/9859751) — reviews of up to seven days or longer for certain accounts.
- [App Review — Apple Developer](https://developer.apple.com/distribute/app-review/) — share of submissions reviewed within 24 and 48 hours.
- [Chrome Web Store review process — Chrome for Developers](https://developer.chrome.com/docs/webstore/review-process) — review usually takes days and can take weeks.
- [Email sender guidelines — Google](https://support.google.com/mail/answer/81126) — authentication, 5,000-message threshold, spam-rate limit, increasing volume slowly.
- [Payouts — Stripe documentation](https://docs.stripe.com/payouts) — initial payout timing of 7–14 days.
- [Setting up GitHub Sponsors for your personal account — GitHub Docs](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/setting-up-github-sponsors-for-your-personal-account) — applications are reviewed before a profile goes live.
- [SEO Starter Guide — Google Search Central](https://developers.google.com/search/docs/fundamentals/seo-starter-guide) — how long search changes take to show.
- [Launch-Day Diffusion: Tracking Hacker News Impact on GitHub Stars for AI Tools — Kraishan, arXiv 2511.04453](https://arxiv.org/abs/2511.04453) — average star gains at 24 hours, 48 hours and one week across 138 launches.
- [Startup School week 4 recap: Kat Mañalac, How to Launch (Again and Again) — Y Combinator](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) — launching as a repeated activity; "no one will care".
- [The best day and time to launch on Product Hunt — Science of Apps](https://scienceofapps.com/blog/best-time-to-launch-product-hunt/) — scheduling up to 30 days ahead, as read from Product Hunt's help centre (secondary, Nov 2026).
- [Best time to post on Hacker News, from every Show HN of the last year — The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) — Show HN base rates for the year to 25 Nov 2026.
