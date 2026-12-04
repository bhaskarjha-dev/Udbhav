# Launch Types, Timing and Cadence

> **Phase:** P0–P4 (choose the shape in P0, climb the ladder in P1, fire in P2, repeat in P4) · **Outcomes:** O1, O2, O6 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **A launch is a ladder, not a day.** Silent launch → friends and family → private beta → public launch → relaunches. YC's Kat Mañalac: most people treat launching "as something that you get one shot at", yet "you will launch something and no one will care", so launch continuously ([YC Startup School](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer)).
- **Match the type to the risk and to the channel's rules.** Use soft and staged launches where failure is costly or you need retention data; use a hard launch once strangers reach first value unaided. A waitlist or landing page cannot be a Show HN ([Show HN guidelines](https://news.ycombinator.com/showhn.html)).
- **Day and hour matter less than folklore says.** Across 49,635 Show HN posts in the year to 25 November 2026, the best busy hour (12 PM Eastern) reached 50 points 4.1% of the time against 2.9% overall, and half of all posts finished with 2 points or fewer; the publisher itself notes this is association, not cause ([Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). Pick a slot when you can be present for hours.
- **Platform clocks beat "best days".** Know when each allocator's day starts and when its people read. Product Hunt's day reportedly opens at 12:01 a.m. Pacific; 78% of surveyed journalists prefer pitches before noon ([Media List roundup](https://medialist.com/article/206/best-time-to-pitch-journalists)). Social "best times" are vendor data that shifts from year to year.
- **Choose the season by demand and avoid collisions.** Check search seasonality, launch ahead of the peak, stay clear of holidays and events that own your audience's attention, and keep a backup date.
- **Ship when a readiness gate passes, not when it is perfect.** YC: launching "a mediocre product as soon as possible" beats waiting for the perfect one, provided it has a "quantum of utility" ([YC's essential startup advice](https://www.ycombinator.com/blog/ycs-essential-startup-advice/)).
- **Plan the first year:** one major launch every four to six months, a feature launch every four to eight weeks, something small weekly (heuristic). Supabase, which began Launch Weeks in March 2021 and reached its fifteenth by July 2025, works to "fixed timeline, flexible scope" ([Supabase](https://supabase.com/blog/supabase-how-we-launch)).

## 1. Launch types at a glance

| Type | What it is | Use it when | Watch out for |
|---|---|---|---|
| **Silent launch** | The product or a landing page is live with a one-line pitch and a call to action, and nobody is told ([Mañalac](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer)) | Always, first: it tests DNS, sign-up, analytics and the sentence | Anything public can be posted by someone else (section 3) |
| **Friends and family** | People you know use it while you watch | To find the blockers a stranger would hit | "Don't stay in this phase for too long": they may not be the ideal user (Mañalac) |
| **Private beta** | Invited strangers from the segment | To prove product truth and collect proof ([Beta, seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)) | A beta with no end date |
| **Waitlist / request access** | Demand is collected before access is given | Capacity is truly limited, or the product is weeks away ([Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)) | Hype you cannot serve; sign-up pages are off topic for Show HN |
| **Public beta** | Anyone can use it; the label lowers expectations | The core works and you need scale to learn | "Beta" for years reads as unfinished |
| **Soft launch** | Fully public in one market, store region or community, without promotion | Consumer apps and games that need retention data first ([Consumer mobile app](../09-scenarios/06-consumer-mobile-app.md), [Games](../09-scenarios/10-games.md)) | A test market unlike the real one |
| **Staged rollout** | A release reaches a growing share of users | Any risky update | Store rules, below |
| **Hard launch** | A coordinated T0 across one to three spike channels | The readiness gate has passed (section 6) | One day is fragile; plan the 30 days after it |
| **Pre-order or crowdfunding** | You sell before you ship | Hardware, books, games ([Hardware scenario](../09-scenarios/07-hardware-or-physical-product.md)) | Delivery risk becomes public |
| **Launch week** | Several announcements on consecutive days | You have three to five substantive things and an audience that returns | Stretching thin material |
| **Embargoed launch** | Journalists are briefed ahead under an agreed publication time | Real news and existing relationships | An embargo is an agreement, not a label (section 3) |
| **Event-anchored launch** | T0 is tied to a conference, demo day, keynote or season | Your segment is concentrated there ([Events, conferences and talks](../04-channels/amplification/events-conferences-and-talks.md)) | Everyone else launches there too |
| **Relaunch** | A new version, feature or segment treated as a launch | Every time users can do something new | Platform repeat rules (section 7) |

Mobile store mechanics, as of Nov 2026:

- **Apple TestFlight:** up to 100 internal testers and "up to 10,000" external testers; "You can test a build for up to 90 days" ([TestFlight](https://developer.apple.com/testflight/); [TestFlight overview](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview)).
- **Apple phased release:** an update can be released "gradually over 7 days", from 1% of users with automatic updates on day 1 to 100% on day 7, and paused for up to 30 days ([App Store Connect help](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases)).
- **Google Play:** personal developer accounts created after 13 November 2023 "must run a closed test for their app with a minimum of 12 testers who have been opted in continuously for at least 14 days" before production access ([Play Console help](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en)). Staged rollouts "can only be used for app updates, not when publishing an app for the first time" ([Play Console help](https://support.google.com/googleplay/android-developer/answer/6346149)). Put those 14 days in your timeline.

## 2. The ladder: how the types combine

Mañalac's reasons for launching continuously, and not once: you practise and refine the pitch, you see how people respond to an early version, and you find out "whether you're even talking to the right users, because you might launch on one channel and get no response, you'll launch on another channel and you'll get a huge response" ([YC Startup School](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer)). Her list of ways to launch runs from silent, friends and family, strangers and online communities to request access, social media, pre-order and new product or feature.

Both examples are fictional: Flakehound is the running example; Sproutline is a garden-planning app for first-time vegetable growers. Exit criteria are heuristics.

| Rung | Flakehound | Sproutline | Leave the rung when |
|---|---|---|---|
| Silent | Repository public, README and site live, no posts | Landing page with a waitlist; build in TestFlight | Install or sign-up works end to end and analytics record it |
| Friends and family | Five developers install it on a call | Ten gardeners use it while you watch | The top three blockers are fixed |
| Private beta | 20–30 open-source maintainers from the [beachhead](04-audience-icp-and-beachhead.md) | 50–100 first-time growers in one region; store soft launch in that region | Strangers reach first value unaided; three or more quotable proofs |
| Public launch | Show HN plus one or two other spike channels | Creators, gardening communities and Product Hunt, ahead of sowing season | The first 30 days are worked ([Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)) |
| Relaunch | Each major version or newly supported test runner | Each growing season and each new region | Repeats for the life of the product |

## 3. Choosing the shape

**Stealth or build in public?** (editorial judgment; the evidence either way is anecdotal)

| | Stealth until T0 | Build in public |
|---|---|---|
| For | One clean story; no half-formed first impressions; protects regulated or genuinely novel work | An audience, feedback and a tested message before T0; a larger seed ([Virality](06-virality-and-word-of-mouth-mechanics.md)) |
| Against | No audience and an untested message on the day | Time; early impressions stick; competitors see your direction |
| Fits | Tier L with press relationships; hardware; security-sensitive products | Tier S and M; open source; creators |

Stealth never means hiding from users: run a private beta either way. And you do not fully control the date. Supabase planned a big public launch before YC Demo Day, but "our plan was foiled however, when an early user shared our site on Hacker News"; overnight its hosted databases "increased ten-fold" and "bugs, breakages and feature requests flooded in from every angle" ([Supabase](https://supabase.com/blog/supabase-how-we-launch)). Once anything is public, be ready for traffic.

**Rules of thumb (heuristic):**

1. **Soft before hard** when failure is expensive or irreversible (payments, user data, hardware), when you need retention numbers, or when capacity is limited.
2. **Hard launch** when beta strangers reach first value unaided and the assets exist. Compressing channels into one window creates the surround-sound effect ([Launch Equation and master framework](02-launch-equation-and-master-framework.md)).
3. **Waitlist** only for a real constraint. A CLI that anyone could install today gains nothing from a gate.
4. **Launch week** needs material and a returning audience. Tier S alternative: one main launch and two or three follow-ups (deep-dive post, benchmark, integration) in the same seven days.
5. **Embargo** only with real news. Ask the journalist whether they accept the embargo before sending details; an unsolicited "EMBARGOED" email binds nobody (reported in [Muck Rack's guidance](https://muckrack.com/blog/pitching-under-embargo-examples), which refused automated fetching, so this is from search results). Details: [Press and media relations](../04-channels/amplification/press-and-media-relations.md).
6. **Event anchor** when the event already gathers your segment. A deadline you cannot move is also a forcing function: Supabase traces its launch discipline to Demo Day, whose "looming deadline forced us to deliver" ([Supabase, 2021](https://supabase.com/blog/launch-week)).

**Typical shapes by archetype (editorial judgment):**

| Archetype | Usual shape | Scenario |
|---|---|---|
| Solo open-source developer | Silent → private beta → hard launch on one or two spike channels → relaunch on major versions | [Solo developer](../09-scenarios/01-solo-developer-open-source-tool.md) |
| Indie SaaS | Waitlist and beta → hard launch → monthly feature launches | [Indie SaaS](../09-scenarios/02-indie-saas-or-bootstrapped-product.md) |
| VC-backed start-up | Private beta → embargoed press plus launch week | [VC-backed startup](../09-scenarios/03-vc-backed-startup.md) |
| Consumer app | Soft launch in one market → hard launch with creators | [Consumer mobile app](../09-scenarios/06-consumer-mobile-app.md) |
| Hardware | Pre-order or crowdfunding with a fixed campaign window | [Hardware](../09-scenarios/07-hardware-or-physical-product.md) |
| Research | Paper, code and demo together, anchored to a conference | [Research breakthrough](../09-scenarios/05-research-breakthrough-or-paper.md) |
| Enterprise | Private preview → general availability at an event | [Enterprise](../09-scenarios/08-enterprise-b2b-or-large-company.md) |

## 4. Timing: what the evidence says about days and hours

| Channel | What the data says | Evidence quality | What to do |
|---|---|---|---|
| Hacker News (Show HN) | Best busy hour 12 PM Eastern: 4.1% reach 50 points against 2.9% overall; Sunday 3.3%, Wednesday 2.6% ([Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). By replies, Show HNs posted 00:00–01:00 UTC did best, by "less than half a reply per post" ([Syften](https://syften.com/blog/best-time-to-post-on-hacker-news/)) | Observational; small effects; sources disagree on the hour | Post in a slot you can staff for six hours or more; mild preference for weekends or late morning Eastern |
| Product Hunt | The daily leaderboard reportedly runs for 24 hours from 12:01 a.m. Pacific; Product Hunt says there is no magic day: weekdays bring more traffic and more competition, weekends less of both ([Product Hunt help](https://help.producthunt.com/en/articles/17734355-3-set-your-goals-and-pick-your-launch-date)) | Platform's own guidance, but the help centre refused automated fetching, so this is from search results (unverified first-hand) | Go live at the start of the day; weekday for traffic, weekend for rank ([Product Hunt](../04-channels/launch-platforms/product-hunt.md)) |
| Journalists | 78% prefer pitches before noon; half have no preferred day; Monday is the top pick (18%) among those who do; in about 4.5 million pitch emails Monday drew 24.46% of opens and the 8 AM hour 35.86% ([Media List roundup](https://medialist.com/article/206/best-time-to-pitch-journalists)) | A survey and an email study, reported second-hand | Pitch on a weekday morning in the reporter's time zone, days ahead of T0 |
| LinkedIn | 2026: best between 3 p.m. and 8 p.m. on weekdays, Wednesday 4 p.m. strongest, Monday and Tuesday lowest; in 2025 the peak was "almost entirely confined to working hours" ([Buffer](https://buffer.com/resources/best-time-to-post-on-linkedin/)) | One vendor's 4.8 million scheduled posts; the answer moved within a year | Treat as a default; use your own analytics ([LinkedIn](../04-channels/social/linkedin.md)) |
| X | Tuesday 9 a.m. best; Wednesday, Tuesday and Thursday the best days; Saturday and Friday lowest ([Buffer](https://buffer.com/resources/best-time-to-post-on-twitter-x/)) | One vendor's 8.7 million posts, by engagement rate | Post when your followers are awake and you can reply ([X](../04-channels/social/x-twitter.md)) |
| Email, Reddit | No source checked for this file (unverified) | — | See [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md) and [Reddit](../04-channels/launch-platforms/reddit.md) |

**Reading the Hacker News numbers honestly.**

- The base rate dominates: of 49,635 Show HN posts, 2.9% reached 50 points and 1.6% reached 100; the median post got 2 points. The best busy hour is 1.4 times the average; the worst (3 AM Eastern) is 1.7%. Weekend posts reached 50 points 3.2% of the time, weekday posts 2.8% ([Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)).
- Growth List's own caveat: "A slot with a higher share does not cause a post to do well; it may reflect who is online at that hour." Who posts at each hour is not random either (inference).
- Syften's study of 216,816 submissions (March–October 2026) found 61.4% received no replies at all and advises: "For a launch, choose a day when you can be present for the discussion" ([Syften](https://syften.com/blog/best-time-to-post-on-hacker-news/)).
- User-run analyses posted to Hacker News reach different "best" slots: Sunday between midnight and 1 a.m. in one from June 2025 ([thread](https://news.ycombinator.com/item?id=44569046)), "Sunday noon UTC" in another ([thread](https://news.ycombinator.com/item?id=47986108)). The only stable finding is that weekends have less competition.
- Timing is not the only second chance. Ranking depends on points and age but also on "user flags, anti-abuse software, software which demotes overheated discussions, account or site weighting, and moderator action" ([HN FAQ](https://news.ycombinator.com/newsfaq.html)); moderators keep a pool of "links selected for a second chance at the front page" ([HN lists](https://news.ycombinator.com/lists)); and "a small number of reposts is ok" if a story "has not had significant attention in the last year or so" ([HN FAQ](https://news.ycombinator.com/newsfaq.html)).

**Bottom line (inference).** Timing can shift the odds by tens of percent; product truth, title and your presence in the thread shift them by multiples. Fix the slot around availability and time zones, then stop optimising it. Conversions: 12:01 a.m. Pacific is 08:01 UTC in winter and 07:01 UTC in summer; 12 PM Eastern is 17:00 UTC in winter and 16:00 UTC in summer. The hour-by-hour sequence across channels is in the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

## 5. Season, collisions and news-jacking

**Season (heuristic).**

1. Check demand over the year: put your category's search terms into [Google Trends](https://trends.google.com/) for the last five years. A repeating peak means a season.
2. Launch two to six weeks before the peak so that reviews, content and word of mouth exist when demand arrives. Sproutline launches in late winter, before sowing begins, not in midsummer.
3. Products with no season (Flakehound) only avoid dead zones: late December to early January, major public holidays in the main market and, for European business audiences, mid-August. For gifts and consumer goods some of these are the peak.
4. Respect your own calendar: do not launch the week before you are unavailable.

**Collisions (heuristic).** Attention is zero-sum on the day.

- Avoid the days when a platform vendor or industry event owns the conversation in your niche. In technology these typically include CES in January, Google I/O in May, Apple's WWDC in June and AWS re:Invent around the turn of November and December; check this year's dates and your own industry's equivalents.
- Major model releases from AI labs and big launches by direct competitors arrive with little notice. Scan at T-14 and T-2 and keep a backup date about a week later.
- If large news breaks before you post, wait 24–48 hours. If you have already posted, carry on and plan a follow-up.

**News-jacking.** David Meerman Scott defines it as "the art and science of injecting your ideas into a breaking news story so you and your ideas get noticed" ([newsjacking.com](https://www.newsjacking.com/)). It can pull a launch forward or give an existing product a second spike. Conditions (heuristic): you have real expertise or data on the story; you publish within hours; the piece is useful without the pitch; the story is not a tragedy. Fictional examples: a widely discussed CI outage prompts a short Flakehound analysis of which failures were flakes; an unseasonal frost warning prompts Sproutline's "what to cover tonight" guide. Forced relevance reads as opportunism ([Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).

## 6. Readiness versus perfectionism

YC's position: "The first thing we always tell founders is to launch their product right away", because that is the only way to understand customers' problems, and "launching a mediocre product as soon as possible, and then talking to customers and iterating, is much better than waiting to build the 'perfect' product. This is true as long as the product contains a 'quantum of utility'" ([YC](https://www.ycombinator.com/blog/ycs-essential-startup-advice/)). Mañalac's warning about the opposite failure: a team that spends six months perfecting a launch nobody notices "is probably going to be dead before you get another chance to launch" ([YC Startup School](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer)).

The two fit together on the ladder: put something on a low rung immediately; put it on the top rung when a gate passes.

**Public-launch gate (heuristic; the full version is the [launch-readiness scorecard](../12-checklists/launch-readiness-scorecard.md)):**

- [ ] A stranger from the segment reaches first value in minutes without your help ([Launch readiness and time to value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)) (Must · S/M/L)
- [ ] The one-liner passes the Email Test and a five-second test ([Positioning](05-positioning-narrative-and-messaging.md)) (Must · S/M/L)
- [ ] A short demo shows the core value (Must · S/M/L)
- [ ] Three to five real users have given proof you may quote (Should · S; Must · M/L)
- [ ] Capture works: email sign-up, follow, star or install is one step (Must · S/M/L)
- [ ] You are available for 48 hours, can survive ten times the normal load and can roll back (Must · S/M/L)

May be imperfect on launch day: breadth of features, visual polish, documentation beyond the quickstart. Must not be: the installer, the truth of every claim, the handling of user data, the licence.

If every gate passes, each further week of polish costs learning and risks someone else launching for you (inference). If the first gate fails, no slot or season rescues the launch. To force the decision, copy Supabase: "fixed timeline, flexible scope" ([Supabase](https://supabase.com/blog/supabase-how-we-launch)). Set T0, then cut scope to meet it.

## 7. Cadence: the first year

**Why repeat.** Each launch is another draw against long odds ([Virality, section 12](06-virality-and-word-of-mouth-mechanics.md)) and another reason to contact your owned audience. Mañalac closes on the point that launching is not "one moment in time".

**The reference case.** Supabase announced its first Launch Week on 25 March 2021, after recreating "Demo Day conditions internally" with a three-month deadline ([Supabase, 2021](https://supabase.com/blog/launch-week)). Later that year it described its "third Launch Week this year" as "a key part of a Product-Led Growth strategy" ([Supabase](https://supabase.com/blog/supabase-how-we-launch)). Launch Week 15 ran in July 2025 ([Supabase blog](https://supabase.com/blog/categories/launch-week)): about one every three to four months (inference from the dates). Supabase is a funded company with a large audience, so copy the rhythm, not the volume.

**Repeat rules on the spike channels, as of Nov 2026:**

- **Hacker News:** "New features and upgrades ('Foo 1.3.1 is out') generally aren't substantive enough to be Show HNs. A major overhaul is probably ok" ([Show HN guidelines](https://news.ycombinator.com/showhn.html)). Between major versions, submit substantive write-ups as ordinary posts.
- **Product Hunt:** makers are reportedly asked to wait about six months between launches of the same product and to show a significant update ([Product Hunt help](https://help.producthunt.com/en/articles/484934-can-i-relaunch-my-product); refused automated fetching, so unverified first-hand). Confirm the current rule in [Product Hunt](../04-channels/launch-platforms/product-hunt.md).
- Owned channels, communities where you are a member and newsletters have no such limit, only your audience's patience.

**Three sizes (heuristic):**

| Size | What qualifies | Channels | Rhythm |
|---|---|---|---|
| Large | New product, major version, new segment, pricing or business-model change | Spike channels, press, the full cascade | Every four to six months |
| Medium | A feature that lets users do something new; an integration; a benchmark | Owned audience plus one or two communities or partners | Every four to eight weeks |
| Small | Fixes, minor features, a user story | Changelog, release notes, one social post | Weekly |

**A first year (both fictional; T0 is the first hard launch):**

| When | Flakehound | Sproutline |
|---|---|---|
| T-90 to T-30 | Silent launch; weekly build-in-public posts; private beta with maintainers | Landing page and waitlist; TestFlight beta; Google Play closed test |
| T-30 to T-1 | Proof collected; assets finished; small-room read of the message | Soft launch in one region; reviews gathered; creators briefed |
| T0 to T+7 | Large: Show HN and one or two more spike channels; follow-ups all week | Large: creators, communities and Product Hunt, before sowing season |
| Months 2–3 | Medium: support for another test runner, launched in that language's community | Medium: mid-season feature; weekly "do this now" content |
| Months 4–6 | Large: 1.0 or the Flakehound Cloud beta; Product Hunt; Show HN only if it is a major overhaul | Large: autumn-planting relaunch |
| Months 7–9 | Medium: integrations; a conference talk | Medium: winter planning tools |
| Months 10–12 | Large: year-one results, next major version, second segment (startup backend teams) | Large: second spring, second region |

A relaunch must carry something new for the audience that sees it. Repeating the same announcement spends goodwill and can breach platform rules. Mechanics are in [Relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md) and the [master timeline](../05-launch-execution/01-master-timeline.md).

## 8. Mistakes that kill it

1. Treating the launch as one shot, then never launching again after a quiet first attempt.
2. Waiting for perfect while failing the first readiness gate anyway.
3. Picking the "best" day and being asleep, travelling or in meetings while the thread runs.
4. Posting a waitlist, landing page or minor update as a Show HN.
5. Launching into a holiday, a platform keynote or your own absence, with no backup date.
6. Firing every channel in the same minute with nobody to answer, instead of sequencing.
7. Sending embargoed material to journalists who never agreed to an embargo.
8. Artificial scarcity or countdowns for a product with no real constraint.
9. Forgetting store lead times: review queues, the Google Play testing period, phased-release settings.
10. Relaunching with nothing new ([Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md)).

## Related

- [The Launch Equation and master framework](02-launch-equation-and-master-framework.md) — phases P0–P4 and the cascade
- [Audience, ICP and beachhead](04-audience-icp-and-beachhead.md) — who each rung is for
- [Positioning, narrative and messaging](05-positioning-narrative-and-messaging.md) — the message each launch carries
- [Virality and word-of-mouth mechanics](06-virality-and-word-of-mouth-mechanics.md) — why repeated shots raise the odds
- [Launch readiness and time to value](../02-pre-launch/01-launch-readiness-and-time-to-value.md) · [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)
- [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Product Hunt](../04-channels/launch-platforms/product-hunt.md) · [Press and media relations](../04-channels/amplification/press-and-media-relations.md)
- [Master timeline](../05-launch-execution/01-master-timeline.md) · [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) · [Relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md) — when the date goes wrong

## Sources

- [Y Combinator — Startup School week 4 recap: Kat Mañalac, "How to Launch (Again and Again)"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) — launching repeatedly; silent, friends-and-family and other launch types
- [Y Combinator — YC's essential startup advice](https://www.ycombinator.com/blog/ycs-essential-startup-advice/) — launch right away; "quantum of utility"
- [Supabase — Launch week (25 March 2021)](https://supabase.com/blog/launch-week) — origin of Launch Week in Demo Day deadlines
- [Supabase — How we launch at Supabase](https://supabase.com/blog/supabase-how-we-launch) — accidental Hacker News launch; "fixed timeline, flexible scope"; third Launch Week in a year
- [Supabase blog — Launch Week category](https://supabase.com/blog/categories/launch-week) — dates of later Launch Weeks, including Launch Week 15 in July 2025
- [Hacker News — Show HN guidelines](https://news.ycombinator.com/showhn.html) — what can be a Show HN; updates and overhauls
- [Hacker News — FAQ](https://news.ycombinator.com/newsfaq.html) — ranking factors; repost rule
- [Hacker News — Lists](https://news.ycombinator.com/lists) — the second-chance pool
- [The Growth List — Best time to post on Hacker News](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) — 49,635 Show HN posts to 25 November 2026: base rates by day and hour, with caveats
- [Syften — Best time to post on Hacker News](https://syften.com/blog/best-time-to-post-on-hacker-news/) — 216,816 submissions, March–October 2026: replies by hour and day; share with no replies
- [Hacker News thread — analysis of posting times, June 2025](https://news.ycombinator.com/item?id=44569046) — a user analysis favouring Sunday after midnight
- [Hacker News thread — Show HN analysis](https://news.ycombinator.com/item?id=47986108) — a user analysis favouring Sunday noon UTC
- [Product Hunt Help — Set your goals and pick your launch date](https://help.producthunt.com/en/articles/17734355-3-set-your-goals-and-pick-your-launch-date) — launch-day clock and day-of-week guidance (not read first-hand)
- [Product Hunt Help — Can I relaunch my product?](https://help.producthunt.com/en/articles/484934-can-i-relaunch-my-product) — relaunch rule (not read first-hand)
- [Media List — Best time to pitch journalists](https://medialist.com/article/206/best-time-to-pitch-journalists) — roundup of journalist surveys and a 4.5-million-email study
- [Muck Rack — Pitching under embargo](https://muckrack.com/blog/pitching-under-embargo-examples) — embargo etiquette (not read first-hand)
- [Buffer — The best time to post on LinkedIn in 2026](https://buffer.com/resources/best-time-to-post-on-linkedin/) — 4.8 million posts; shift from 2025
- [Buffer — The best time to post on Twitter/X in 2026](https://buffer.com/resources/best-time-to-post-on-twitter-x/) — 8.7 million posts
- [Apple — TestFlight](https://developer.apple.com/testflight/) — internal and external tester limits
- [Apple — TestFlight overview (App Store Connect help)](https://developer.apple.com/help/app-store-connect/test-a-beta-version/testflight-overview) — 90-day build testing period
- [Apple — Release a version update in phases](https://developer.apple.com/help/app-store-connect/update-your-app/release-a-version-update-in-phases) — seven-day phased release
- [Google Play Console Help — App testing requirements for new personal developer accounts](https://support.google.com/googleplay/android-developer/answer/14151465?hl=en) — 12 testers for 14 days
- [Google Play Console Help — Release app updates with staged rollouts](https://support.google.com/googleplay/android-developer/answer/6346149) — staged rollouts for updates only
- [David Meerman Scott — Newsjacking](https://www.newsjacking.com/) — definition of news-jacking
- [Google Trends](https://trends.google.com/) — checking demand seasonality
