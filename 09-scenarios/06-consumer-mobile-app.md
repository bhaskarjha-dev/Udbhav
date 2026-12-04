# Scenario: Launching a Consumer Mobile App

> **Phase:** P0–P4 (T-90 → T+365) · **Outcomes:** O2, O3, O4, O1, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

This is the plan for an indie developer, small studio or funded team releasing a consumer app on the Apple App Store and Google Play. The stores are the shelf, the checkout and a ranking system at once; short-form video is the main free reach; retention decides whether anything you buy pays back. The worked example, *Pebblepal*, is **fictional**. Store rules change often: every limit below is the author's understanding and must be checked on the official page named in the last section.

## TL;DR

- **Retention first, launch second.** A consumer launch amplifies whatever retention you already have. If fewer than roughly a quarter of new users return the next day, fix the product before buying or chasing attention (heuristic; benchmarks vary widely by category).
- **The store listing is your landing page.** Name, subtitle or short description, icon, the first three screenshots and the preview video decide conversion. Test them with the stores' own tools (Apple's product page optimization and custom product pages; Google Play's store listing experiments and custom store listings).
- **Ask both stores for featuring, officially, early.** Apple accepts featuring nominations in App Store Connect; Google Play has its own route through the Play Console and its editorial team. Nominate weeks ahead, with a story, not a feature list.
- **Short-form video is the reach engine.** Founder-led and creator videos showing the app's result in two seconds; see [short-form video](../04-channels/social/short-form-video.md). Pay creators only once organic formats work, and disclose every paid relationship.
- **Use pre-orders and pre-registration as your waitlist**, plus an email list you own. Referral loops work when the product is better with friends; rewarding installs or reviews is against store rules.
- **Ask for ratings only through the official APIs**, at a happy moment, never in exchange for anything, and never filtered to send only happy users to the store.
- **Paid acquisition amplifies; it does not rescue.** Start with Apple Ads search on your own brand and category terms and small creator-ad tests, with a hard cap, after you know your day-7 retention.

## Who this is for and what winning looks like

You have a working iOS and/or Android app aimed at ordinary people: habits, health, photo, social, productivity, utilities, finance, education. Tier S is one or two people with under $500; Tier M a small team with a few thousand to tens of thousands; Tier L a funded company with a growth team.

| Rank | Outcome | Winning at T+90 (heuristic) | Winning at T+365 |
|---|---|---|---|
| 1 | O2 Adoption | A cohort of users still active at day 30 that grows each week | Organic installs exceed paid installs |
| 2 | O3 Advocacy and virality | A measurable share of installs from invites, shares and word of mouth | A loop that brings each cohort's successors |
| 3 | O4 Revenue | Subscription or purchase conversion above your break-even for paid tests | Payback on paid acquisition inside your cash runway |
| 4 | O1 Attention | One feature, one video over 100k views or one press story | A recurring content engine |
| 5 | O10 Durable discoverability | Ranking for your core search terms in both stores; 4.5+ average rating | Category top-chart presence in your key countries |
| 6 | O6 Media | One accurate review in an outlet your users read | Annual "best of" lists |
| 7 | O5 Investment | Retention and growth curves an investor would ask about | A round, if wanted |

## Launch Equation diagnosis

- **Retention** is the usual bottleneck. Most consumer apps lose most installers in the first week (heuristic). Find the activation moment (the action after which users stay) and get new users to it in the first session. See [activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md).
- **Conversion** is the second: listing-view to install, then install to account, then account to activation. Every permission prompt, sign-up wall and onboarding screen loses people. Let people experience value before you ask for an account or notification permission (heuristic).
- **Resonance** lives in the icon, the first screenshot and the first two seconds of video.
- **Reach** is cheap to buy and hard to earn; it is only worth buying after the first three are healthy.
- **Referral** has to be designed into the product (shared objects, invitations, group features), as covered in [virality mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md).

## Channel stack

| Priority | Channel | Role | Detail |
|---|---|---|---|
| Must | App Store and Google Play listings (ASO) | Search, browse, conversion | Below |
| Must | Featuring nominations to both stores | Human gatekeepers | Below |
| Must | Short-form video (TikTok, Reels, Shorts) | Primary organic reach | [Short-form video](../04-channels/social/short-form-video.md) |
| Must | Email list and pre-orders or pre-registration | Capture before launch | [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md), [Email](../04-channels/amplification/email-and-owned-audience.md) |
| Must | In-app rating prompt and review replies | Rating, ranking, conversion | Below |
| Should | Creators and UGC creators | Borrowed reach, ad creative | [Influencers and creators](../04-channels/amplification/influencers-and-creators.md) |
| Should | Referral and sharing loop | Compounding growth | [Growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md) |
| Should | Apple Ads, Google App campaigns, Meta and TikTok app-install ads | Paid amplification | [Paid advertising](../04-channels/amplification/paid-advertising-and-sponsorships.md) |
| Should | Reddit and niche communities where your users gather | Seed and feedback | [Reddit](../04-channels/launch-platforms/reddit.md) |
| Could | Product Hunt | Tech-curious early adopters; usually not your core user | [Product Hunt](../04-channels/launch-platforms/product-hunt.md) |
| Could | Press and app review sites | Credibility, featuring support | [Press and media relations](../04-channels/amplification/press-and-media-relations.md) |
| Could | Localization for regional stores | Reach in non-English markets | [Global and regional channels](../04-channels/international/global-and-regional-channels.md) |

### Store optimisation (ASO)

Field limits as the author knows them; confirm in App Store Connect Help and Play Console Help.

| Element | App Store | Google Play |
|---|---|---|
| Name / title | 30 characters, indexed for search | 30 characters, indexed |
| Second line | Subtitle, 30 characters, indexed | Short description, 80 characters, indexed |
| Keywords | Hidden keyword field, 100 characters, comma-separated | No keyword field; the full description (up to 4,000 characters) is indexed |
| Long description | Not indexed for search, to the author's knowledge; written for humans | Indexed; write naturally, no keyword stuffing (policy prohibits it) |
| Visuals | Up to 10 screenshots, up to 3 app previews per localization | Feature graphic, screenshots, optional YouTube video |
| Testing | Product page optimization (A/B test of icon, screenshots, previews); custom product pages with their own URLs for ads and campaigns | Store listing experiments; custom store listings by country or campaign |
| Pre-launch | Pre-orders (Apple allows up to about 180 days ahead) | Pre-registration, with optional rewards and auto-install on launch for registrants who opt in |

Procedure:

1. **Pick terms users actually type.** List 30–50 candidate phrases from user interviews, competitor listings and the stores' search suggestions. Choose terms where you can realistically rank: specific and moderately popular beats broad and saturated (heuristic).
2. **Put the most important term in the name or title**, the next in the subtitle or short description; do not repeat words across Apple's name, subtitle and keyword field (repetition wastes characters, to the author's understanding).
3. **Screenshots tell a story** in the first three frames: the outcome, the core action, the proof. Large captions readable at thumbnail size. Most store visitors never scroll past the first frames (heuristic).
4. **Localize** the listing for your top five countries even before localizing the app.
5. **Iterate monthly** with the stores' native tests; change one element at a time.

### Featuring on the App Store and Google Play

- **Apple.** The App Store's editors pick apps for the Today tab, collections and in-app events. Apple provides an official featuring nomination form in App Store Connect where you describe a new app, a major update or an in-app event. To the author's knowledge Apple asks for nominations well in advance, with several weeks for launches and up to about three months for major releases; check the "Getting featured" page on [Apple Developer](https://developer.apple.com/). Editors look for great design, accessibility, localization, use of current Apple technologies, and a story worth telling. **In-app events** (shown on the product page and in search) and **promotional in-app purchases** are additional free surfaces.
- **Google Play.** Editorial picks, collections and LiveOps-style promotional content. Google provides official guidance and a route to submit your app or game for featuring consideration through Google Play's developer channels and the Play Console (**Promotional content**, formerly LiveOps, for events and offers). Exact eligibility and forms change; check Play Console Help and the [Android Developers](https://developer.android.com/) site.
- **What helps either:** an app that meets each platform's design guidance (Human Interface Guidelines; Material Design), works well on tablets, supports accessibility, has a low crash rate (Google Play's Android vitals thresholds affect visibility), good ratings and a clear human story (who made it and why). Featuring is never guaranteed and no one can sell it to you; ignore anyone who claims otherwise.

### Waitlists, pre-orders and pre-registration

- Run a landing page with an email sign-up and a TestFlight (iOS) or closed test track (Android) beta for the most engaged; see [landing pages](../03-assets/01-website-and-landing-page.md).
- Open App Store pre-orders and Google Play pre-registration two to six weeks before launch (heuristic): install day then concentrates installs, which helps chart rank. Pre-order rules may limit how often you can move the date; check before committing.
- Google Play's new-developer testing requirement: personal developer accounts created after a 2023 change must run a closed test with a minimum number of testers for a minimum period before production access (the author recalls 12 testers for 14 days, previously 20); check Play Console Help. Plan it into the timeline.

### Referral loops

- **Product-native loops beat incentives:** shared lists, multiplayer, invitations to a group, exported images with a subtle app mark. Each use should create an invitation that is useful to the recipient.
- **Incentivised referrals** (both sides get premium days) can work. Apple and Google prohibit rewarding users for rating or reviewing, and Apple's guidelines restrict incentives tied to other actions such as downloading other apps; read App Review Guideline sections on ratings, reviews and incentives and Google Play's policies before designing rewards.
- **Measure the viral factor** as invitations sent per user × acceptance rate; a value well below 1 is normal and still lowers acquisition cost (heuristic).
- Use deep links (Universal Links, Android App Links) so an invite opens the right screen after install; a deferred deep-link provider handles the install gap.

### Ratings and review rules

1. **iOS:** request a rating only with the system prompt (`SKStoreReviewController` / `requestReview`). The system decides whether to show it and limits it to three times per user in a 365-day period, to the author's knowledge. Custom prompts that ask for a rating are not allowed by App Review guidelines.
2. **Android:** use the Google Play In-App Review API; Google applies an undisclosed quota, so do not attach it to a button.
3. **Never** pay, reward, or condition anything on a rating; never filter ("Do you love us? Yes → store; No → feedback form") in a way that suppresses negative reviews. Both stores can remove reviews and penalise apps; the FTC's 2024 rule on fake reviews and testimonials adds legal risk in the US (not legal advice).
4. **Prompt after a success moment** (a completed goal, a streak), not at launch or after an error.
5. **Reply to reviews** in App Store Connect and the Play Console, especially negative ones that a fix resolves; users can update their rating.
6. Apple lets you reset the summary rating when you release a new version; use it rarely and only after a real fix.

### Paid acquisition and store ads

- **Apple Ads** (renamed from Apple Search Ads in 2025, to the author's knowledge): search results ads on the App Store, plus Today tab and product page placements. Bid on your brand (competitors will) and exact category terms first.
- **Google App campaigns** run across Search, Play, YouTube and the Display network from a few assets and a target cost per install or action.
- **Meta and TikTok app-install ads:** creative is the targeting; feed them your best organic videos and UGC (Spark Ads on TikTok boost existing posts).
- **iOS measurement** runs through App Tracking Transparency (users must opt in to tracking) and SKAdNetwork / AdAttributionKit; expect less precise attribution than on web. Use a mobile measurement partner at Tier M–L; see [analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md).
- **Rule:** spend only after day-7 retention is stable; cap the test budget; judge by cohort payback, not cost per install.

## Timeline

| When | Action |
|---|---|
| T-90 | Define activation moment and retention target. Landing page and email capture live. Start short-form video account; post three times a week. |
| T-75 | TestFlight and closed testing with 50–200 users from communities and the email list. Google Play closed-test requirement started if applicable. |
| T-60 | Fix the top onboarding drop-offs. Build referral and sharing features. Implement rating prompt and analytics. |
| T-45 | Store listings drafted and localized; screenshots and preview video made. Featuring nominations submitted to Apple and Google with the launch date. |
| T-30 | Open pre-orders and pre-registration. Brief 10–30 small creators; send TestFlight or promo access with no obligation to post. Press list built. |
| T-14 | Submit the build for review early (review is usually fast but can be rejected; leave time). Prepare in-app event. Press embargo pitches. |
| T-7 | Final metadata; set up Apple Ads brand campaign; creator videos scheduled with disclosure. |
| T0 | Release in both stores; email list, community posts, founder video, creators post. |
| T+1 to T+7 | Watch crashes, reviews and day-1 retention hourly; ship a fix build within days; reply to every review. |
| T+8 to T+30 | Double down on the best-performing video formats; start paid tests with winning creative; first listing experiment. |
| T+31 to T+90 | Monthly updates, each with a fresh in-app event and featuring nomination; referral optimization; localization of the app. |
| T+90 to T+365 | Seasonal moments (New Year for habit apps, back to school), platform-feature adoption (widgets, new OS features at launch time), relaunch of major versions. |

General calendar: [master timeline](../05-launch-execution/01-master-timeline.md).

## Launch-day sequence

1. **00:00 in your main market:** confirm the app is live in both stores and every country selected; pre-orders converted; deep links work on fresh devices.
2. **07:00:** email the list with a direct store link (smart link that sends iOS and Android users to the right store); post the founder video natively on TikTok, Reels and Shorts.
3. **08:00–12:00:** creators publish over the day rather than all at once (heuristic); community posts in two or three relevant rooms with their rules followed.
4. **All day:** crash dashboard (Xcode Organizer, Firebase Crashlytics, Android vitals), reviews, support inbox; triage bugs into a hotfix branch.
5. **Evening:** record day-0 numbers: store page views, conversion rate, installs by source, day-0 activation. Thank users publicly.

See the general [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

## Budget by tier

| Tier | Spend | Allocation (heuristic) |
|---|---|---|
| S | $100–$500 | Apple Developer Program fee (annual) and Google Play one-time registration fee; phone and free editor for video; small brand-term Apple Ads budget |
| M | $5k–$50k | UGC creators and micro-creators; paid tests on two networks; ASO tool subscription; localization |
| L | $50k+ | Creator programme, always-on paid acquisition with a measurement partner, PR agency, brand campaigns |

Check current developer-programme fees on Apple Developer and Play Console Help; store commission rates (including Apple's Small Business Program and Google's reduced rate on the first revenue tier and on subscriptions) on the same sites.

## Monetization and funding path

- **Freemium with subscription** is the default for utilities and productivity; show the paywall after the user has seen value; offer a free trial; test annual versus monthly framing. See [monetization models](../07-monetization-and-funding/01-monetization-models.md).
- **One-time purchase** suits simple tools and beloved niches; it reduces review complaints about subscriptions but limits revenue.
- **Ads** suit high-frequency, low-intent apps; they hurt retention when overdone (heuristic).
- **Store rules:** digital goods sold inside the app generally must use the store's billing; rules on linking to external purchase differ by country and have changed with court rulings and the EU Digital Markets Act. Check App Review Guidelines and Google Play's payments policy for each market.
- **Funding:** consumer investors look at retention curves, organic share of installs and payback; see [fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md).

## Metrics and honest expectations

| Metric | Why | Note |
|---|---|---|
| Product page conversion rate | Listing quality | Compare against the benchmarks App Store Connect and Play Console show for your category |
| Day 1 / 7 / 30 retention | Product truth | The single most important launch number |
| Activation rate | Onboarding | Define one action |
| Organic vs paid installs | Durability | Organic share should rise over time |
| Share or invite rate | Referral | Per active user per week |
| Rating average and volume | Ranking and conversion | 4.5+ is a common target (heuristic) |
| Trial-to-paid and payback | Revenue | Judge cohorts, not days |

Most consumer apps never find an audience; launch-day spikes usually decay to a fraction within a week (heuristic). A good launch buys you a clean read of retention and a set of users to learn from. Plan for several relaunch moments, not one.

## Pitfalls specific to this scenario

- **Buying installs before retention works**: the money disappears into users who leave.
- **Review manipulation**: incentivised or fake reviews, review-gating, or install farms; removal and account termination risk.
- **Rejected at review on launch week**: submit early, read the App Review Guidelines and Google Play policies, test sign-in, account deletion (required in-app for apps with account creation on both stores) and privacy labels.
- **Missing privacy and data-safety details**: Apple's privacy nutrition labels and Google Play's Data safety form must match your SDKs' behaviour.
- **Undisclosed creator deals**: use each platform's paid-partnership label and clear "#ad" disclosure.
- **Launching on one platform's audience with the other platform's store**: TikTok audiences skew differently by country; check where your users are.
- **Crash spike on launch day**: low-end Android devices in particular; test on a range.

## Worked example (fictional)

*Pebblepal* is a **fictional** habit app for people with ADHD, by a two-person studio (Tier S/M, $3,000 budget). Every name and number is invented.

1. **Retention first.** A 150-person TestFlight beta shows 31% day-1 and 12% day-30 retention. Interviews reveal the four-screen onboarding loses people; the team cuts it to one screen that creates the first habit. Day-1 rises to 42%.
2. **Listing.** Name "Pebblepal: ADHD Habit Tracker"; subtitle "Tiny daily wins, no guilt"; first screenshot shows a full jar of pebbles after a week. Localized for the US, UK, Germany, Brazil and Japan.
3. **Featuring.** Six weeks ahead the team submits Apple's featuring nomination and contacts Google Play through the Play Console route, with the story: built by a founder with ADHD, accessible design, Dynamic Type and VoiceOver support, a home-screen widget.
4. **Waitlist.** 2,400 emails from a landing page and Reddit posts in communities that allow them; pre-orders and pre-registration opened at T-30.
5. **Video.** The founder posts 40 short videos over ten weeks. One format ("things my ADHD brain does, and the tiny pebble that fixes it") reaches 600k views; the next five in that format carry most installs.
6. **Creators.** Twelve micro-creators receive free premium access; five post voluntarily. Two are later paid, with paid-partnership labels, and their videos become Spark Ads.
7. **Launch.** 9,000 installs in week one; reviews requested after the third completed day; 4.7 average. No Apple feature on launch day, but an in-app event in month two is picked up in a regional collection.
8. **Paid.** At T+30, with day-7 retention stable at 24%, $1,500 goes into Apple Ads brand and "adhd planner" terms plus Spark Ads; cohort payback is estimated at five months, so the team holds spend flat and works on the share-a-jar feature.

## Related

- [Short-form video](../04-channels/social/short-form-video.md)
- [Virality and word-of-mouth mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)
- [Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)
- [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [Launch video and demos](../03-assets/02-launch-video-and-demos.md)
- [Influencer and newsletter outreach template](../11-templates/influencer-and-newsletter-outreach.md)
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [Startups and SaaS case studies](../10-case-studies/02-startups-and-saas.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Games scenario](10-games.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [short-form video](../04-channels/social/short-form-video.md), [launch equation](../01-foundations/02-launch-equation-and-master-framework.md), [channel map](../04-channels/00-channel-map-and-prioritization.md), [master timeline](../05-launch-execution/01-master-timeline.md), [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

Canonical references named in the text: [Apple Developer](https://developer.apple.com/) (App Store Connect Help, App Review Guidelines, Human Interface Guidelines, "Getting featured", Apple Ads); [Android Developers](https://developer.android.com/) and Play Console Help (store listing experiments, custom store listings, pre-registration, In-App Review API, Android vitals, Developer Program Policies); the US FTC rule on fake reviews and testimonials ([ftc.gov](https://www.ftc.gov/)).

**Verify before relying on this:**

- App Store field limits (30-character name and subtitle, 100-character keyword field, 10 screenshots, 3 previews) and that the description is not indexed: App Store Connect Help at [developer.apple.com](https://developer.apple.com/).
- Google Play limits (30-character title, 80-character short description, 4,000-character description): Play Console Help.
- Apple featuring nomination form and recommended lead times: "Getting featured" on [developer.apple.com](https://developer.apple.com/).
- Google Play's route for featuring requests and Promotional content eligibility: Play Console Help and [developer.android.com](https://developer.android.com/).
- iOS rating prompt limit of three per user per 365 days and ban on custom rating prompts: App Review Guidelines and `SKStoreReviewController` documentation.
- Google Play closed-testing requirement for new personal accounts (testers and days): Play Console Help.
- Apple pre-order window (about 180 days) and the Apple Search Ads to Apple Ads rename: App Store Connect Help and Apple Ads pages on [developer.apple.com](https://developer.apple.com/).
- FTC 2024 rule on fake reviews and testimonials: [ftc.gov](https://www.ftc.gov/).
