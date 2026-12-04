# Launch-Day Runbook

> **Phase:** P2 (T-1 evening → T+1 morning) · **Outcomes:** O1, O2, O3, O8 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **Run one clock, in Pacific time.** A Product Hunt day starts at 00:01 PT ([reported](https://scienceofapps.com/blog/best-time-to-launch-product-hunt/)), and the best-evidenced Show HN window is 07:00–10:00 PT; this file defaults to 08:00 PT (16:00 UTC in winter, 15:00 UTC in summer). Timing is a small edge. Being present all day is the large one.
- **Order:** owned assets live and smoke-tested at T-1 → one ignition post by the maker → your own audience, pointed at your own URL → amplifiers only once there is proof to cite → paid last, and only if the funnel converts.
- **Never solicit, never cross-link.** No vote or comment requests, no thread URLs in emails or group chats, no praise from friends or staff. [Hacker News](https://news.ycombinator.com/showhn.html), [Reddit](https://redditinc.com/policies/reddit-rules) and [GitHub](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) forbid manipulation in writing; getting caught costs the whole launch.
- **Your job on the day is replying and fixing.** Targets (heuristic): every ignition-thread comment answered within 15 minutes for the first three hours, outages acknowledged publicly within 15 minutes, install-breaking bugs worked around within an hour.
- **Size for tens of thousands of visitors and plan for almost none.** Two documented front-page runs brought about [15k](https://harrisonbroadbent.com/blog/hacker-news-traffic-spike-anatomy/) and [30k](https://news.ycombinator.com/item?id=41808941) unique visitors, yet half of the 49,635 Show HNs posted in the year to 25 November 2026 finished with two points or fewer and only 2.9% reached 50 ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)).
- **Stagger by default; stack only with one owner per thread.** Solo: one spike channel per day. Teams can fire Product Hunt, press and HN in one day. The multi-day variant gives up peak concurrency and gains presence, proof carry-over and uncorrelated failure.

## Ground rules for the day

1. **One run-of-show, one launch log, one war room.** The run-of-show is one of the tables below with names in it. The log is a running list of `time (UTC) · event · number`. A solo maker keeps both in one text file.
2. **Freeze at T-1.** Launch day ships fixes, never features.
3. **The maker posts and the maker replies.** Show HN is for work "you've worked on personally and which you're around to discuss" ([Show HN guidelines](https://news.ycombinator.com/showhn.html)). Write every reply yourself: an early-2026 HN discussion that moderator dang took part in was titled "Don't post generated/AI-edited comments" ([HN](https://news.ycombinator.com/item?id=47346735)).
4. **Stage, don't schedule.** Apart from Product Hunt, which goes live by itself, send every post by hand so that you can stop it.
5. **One capture action per outbound post** (star, subscribe, install or join): see [01-converting-spikes-into-compounding-assets.md](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md).
6. **Go/no-go twice:** at T-1 and 30 minutes before ignition. Slip 24 hours if any line is false.
   - Every install or signup path works from the public URL on a clean machine ([readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md)).
   - No open SEV1 or SEV2 (defined under "Outages and bugs, live").
   - Status pages of your host, CDN, auth, payments, registries and the launch platform are green. Platform outages do land on launch days: in October 2025 a founder's planned Reddit post died because "Reddit was down"; he submitted to HN instead and stayed on the front page for 26 hours ([post-mortem](https://blog.abdellatif.io/hackernews-front-page-26-hours-traffic)). Keep a second ignition channel ready.
   - The maker has three to four uninterrupted hours and is reachable until evening.
   - Nothing is about to swallow your audience's attention: a major keynote or model release in your field, a large outage, a public holiday (heuristic).
   - Accounts are logged in with 2FA devices at hand. For HN the account must be an established one: as of Nov 2026 the site is "temporarily restricting Show HNs because of a massive influx, mostly by users who aren't yet familiar with the site or its culture" ([HN notice](https://news.ycombinator.com/showlim)), a measure moderator dang announced in early 2026 ([thread](https://news.ycombinator.com/item?id=47300329)). The criteria are unpublished. If you are new there, pick another ignition channel rather than borrow an account (inference).

## The launch clock: PT, UTC and your zone

Times are written `PT (UTC winter / UTC summer)`. Winter is US standard time (PST, UTC−8), from the first Sunday of November to the second Sunday of March; summer is daylight time (PDT, UTC−7) ([NIST](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst)). `+1` is the next calendar day.

| PT | UTC winter | UTC summer | ET | CET/CEST | IST winter | IST summer | Why the row matters |
|---|---|---|---|---|---|---|---|
| 00:01 | 08:01 | 07:01 | 03:01 | 09:01 | 13:31 | 12:31 | Product Hunt day starts |
| 04:00 | 12:00 | 11:00 | 07:00 | 13:00 | 17:30 | 16:30 | First checkpoint of a Product Hunt day |
| 06:00 | 14:00 | 13:00 | 09:00 | 15:00 | 19:30 | 18:30 | US East Coast starts work: email, press, LinkedIn |
| 07:00 | 15:00 | 14:00 | 10:00 | 16:00 | 20:30 | 19:30 | Show HN window opens |
| 08:00 | 16:00 | 15:00 | 11:00 | 17:00 | 21:30 | 20:30 | Default Show HN slot |
| 09:00 | 17:00 | 16:00 | 12:00 | 18:00 | 22:30 | 21:30 | Best single Show HN hour in the 2026 data |
| 10:00 | 18:00 | 17:00 | 13:00 | 19:00 | 23:30 | 22:30 | Show HN window closes |
| 12:00 | 20:00 | 19:00 | 15:00 | 21:00 | 01:30 +1 | 00:30 +1 | First snapshot; Europe ends its day |
| 15:00 | 23:00 | 22:00 | 18:00 | 00:00 +1 | 04:30 +1 | 03:30 +1 | Second snapshot; patch release |
| 17:00 | 01:00 +1 | 00:00 +1 | 20:00 | 02:00 +1 | 06:30 +1 | 05:30 +1 | Asia-Pacific morning |
| 21:00 | 05:00 +1 | 04:00 +1 | 00:00 +1 | 06:00 +1 | 10:30 +1 | 09:30 +1 | Close-out |
| 23:59 | 07:59 +1 | 06:59 +1 | 02:59 +1 | 08:59 +1 | 13:29 +1 | 12:29 +1 | Product Hunt day ends |

- **Conversion rules.** ET is always PT + 3 h. Central Europe is PT + 9 h, except in the weeks when the US has changed its clocks and the EU has not: the EU switches on the last Sundays of March and October at 01:00 UTC ([IANA tz database](https://data.iana.org/time-zones/tzdb/europe)), so in 2027 Central Europe is PT + 8 h from 14 to 28 March and from 31 October to 7 November (dates computed from the tz database; use the summer UTC column then). IST is UTC+5:30 all year. The UK, Ireland and Portugal are CET − 1 h.
- **Write UTC** in every calendar invite, embargo email and partner brief, and PT in your own run-of-show.
- **Which day.** The data favour no weekday strongly. In the year to 25 November 2026, Show HNs posted on Sunday reached 50 points most often (3.3%) and on Wednesday least (2.6%); weekends 3.2% against weekdays 2.8%; Tuesday was the most crowded day with 9,069 posts ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). A reply-count analysis of 216,816 submissions from March to October 2026 also ranks Sunday first and adds the advice that matters most: "choose a day when you can be present for the discussion" ([Syften](https://syften.com/blog/best-time-to-post-on-hacker-news/), a vendor of HN monitoring). Product Hunt is reported to say the same: the best day is the one you are most prepared for ([Science of Apps](https://scienceofapps.com/blog/best-time-to-launch-product-hunt/)). Choose Tuesday to Thursday when you also need press, LinkedIn or business buyers that day (heuristic); otherwise take the day you can give entirely to the thread. Calendar strategy: [07-launch-types-timing-and-cadence.md](../01-foundations/07-launch-types-timing-and-cadence.md).
- **Which hour for Show HN.** Posts made at 12:00–13:00 ET (09:00–10:00 PT) reached 50 points most often, 4.1% against 2.9% overall, and those at 03:00 ET least, 1.7% ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). By replies, 15:00–16:00 UTC was the best hour across all submissions, while Show HNs did marginally better at 00:00–01:00 UTC than at 16:00–17:00 UTC, 4.27 against 3.82 replies ([Syften](https://syften.com/blog/best-time-to-post-on-hacker-news/)). A third analysis of 73k Show HNs put Sunday noon UTC first ([HN thread](https://news.ycombinator.com/item?id=47986108)). These are observational, they disagree in detail, and the best hour is only 1.4 times the average. The band they share is a US morning, 07:00–10:00 PT; this file uses 08:00 PT. Platform mechanics: [hacker-news.md](../04-channels/launch-platforms/hacker-news.md).

## Channel order and why

| Step | What fires | When | Gate | Why it sits here |
|---|---|---|---|---|
| 1. Seed | Site, repo, docs, packages, status page, analytics. Beta users and allies told the date. | T-1 | Clean-machine smoke test is green | Every later click lands here. The Launch Equation is multiplicative: a broken install zeroes the day. |
| 2. Ignite | One ranking channel: Show HN **or** Product Hunt | Its clock: 08:00 PT or 00:01 PT | Maker free for 3–4 hours, reachable all day | HN "divides points by a power of the time since a story was submitted" ([FAQ](https://news.ycombinator.com/newsfaq.html)), so the first hours cannot be bought back and need your whole attention. |
| 3. Owned audience | Email list, X, Bluesky or Mastodon, LinkedIn, your Discord | 15 minutes after an HN post; at each region's morning on a Product Hunt day | Ignition post is up and correct | The only reach you control. It supplies the first real usage and independent mentions while you are watching. Links go to your own URL. |
| 4. Amplify | Proof posts; notes to newsletter editors, non-embargoed journalists, partners, investors, creators | From about 3 hours after ignition, or T+1 | **Waits for proof:** a rank, a number or a stranger's quote exists | Gatekeepers and social graphs respond to evidence that others already care. Without it this is a cold pitch. |
| 5. Second wave | Subreddits, Lobsters, developer platforms, community Slacks and Discords, regional channels | T0 afternoon to T+3, one at a time | Ignition-thread backlog is zero; that community's rules allow the post | Each one is another thread that needs its own presence. |
| 6. Paid (Tier M/L) | Promoted posts, retargeting, sponsorship | T0 afternoon at the earliest | **Waits for proof:** visitor-to-signup rate at your preset bar; no open incident | Paying to amplify a leaking funnel burns money and audience ([paid](../04-channels/amplification/paid-advertising-and-sponsorships.md)). |
| 7. Capture and compound | Proof on the site, changelog, follow-up content | Continuous | — | Spike attention decays in hours to days; only captured assets remain. |

Link hygiene for step 3:

- **On an HN day** every owned post links to your site or repo and does not mention the thread. On a Product Hunt day, linking the launch page is the platform's norm, with a feedback ask and no vote ask ([product-hunt.md](../04-channels/launch-platforms/product-hunt.md)).
- **X:** as of Nov 2026 put the link in the post itself and make the caption stand alone. X's head of product said in October 2025 that link posts reach fewer people because of lower engagement, not a penalty, and that "the post should stand alone as great content so write a solid caption" ([Nieman Lab](https://www.niemanlab.org/2025/10/x-makes-overtures-to-journalists-with-new-feature-designed-to-improve-reach-for-links/)). An October 2026 vendor analysis of 28,124 posts found the typical account's link posts got 1.05 times the impressions of its other posts, though links did worse on 27 of 60 accounts ([OpenTweet](https://opentweet.io/answers/does-x-penalize-links-2026)). Details: [x-twitter.md](../04-channels/social/x-twitter.md).
- **Everything else:** follow the channel file ([linkedin.md](../04-channels/social/linkedin.md), [email-and-owned-audience.md](../04-channels/amplification/email-and-owned-audience.md)); one network's behaviour does not transfer to another. Tag every owned link so that sources can be separated later ([analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).

## Never solicit, never cross-link

| Platform | Never | Clean alternative | Rule as of Nov 2026 |
|---|---|---|---|
| Hacker News | Ask anyone to upvote or comment. Send the thread URL to your list, team chat or friends. Let friends or staff post praise. Delete and repost. Tie the post to a press time. | Post it yourself, stay in the thread, tell your audience "we launched" with a link to your own site. | "Please don't ask friends to upvote or comment" ([Show HN](https://news.ycombinator.com/showhn.html)). "Don't solicit upvotes, comments, or submissions" and "Please don't delete and repost" ([guidelines](https://news.ycombinator.com/newsguidelines.html)). "Make sure your friends don't post booster comments" ([Launch HN notes](https://news.ycombinator.com/yli.html)). |
| Product Hunt | Ask for upvotes. Offer anything in exchange. Mention the launch inside your HN thread. | Share the launch page with your own community and ask for honest feedback. | Reported by secondary guides. Product Hunt's own pages refused automated checking, so the wording is (unverified) here: confirm in [product-hunt.md](../04-channels/launch-platforms/product-hunt.md). |
| Reddit | Ask for votes anywhere. Have teammates vote or comment as if strangers. Paste one post into many subreddits. | Post as yourself, say you built it, follow each subreddit's self-promotion rule. | Rule 2: "Participate authentically … and do not spam or engage in disruptive behaviors (including content manipulation)" ([Reddit Rules](https://redditinc.com/policies/reddit-rules)). Reddit's help article on vote manipulation refused automated checking (unverified): see [reddit.md](../04-channels/launch-platforms/reddit.md). |
| GitHub | Buy or swap stars. Run "star to enter" giveaways. Automate stars or follows. | Ask people who found it useful. | The policy bans "rank abuse, such as automated starring or following" and activity "incentivized by (or incentivizes inauthentic engagement with) rewards such as … gifts or other give-aways" ([Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)). |
| Press | Publish anywhere before an agreed embargo time. Offer two outlets the same exclusive. | One time, in writing, in UTC. | [press-and-media-relations.md](../04-channels/amplification/press-and-media-relations.md) |

Treat a ranking thread's URL as untouchable while it ranks. HN says only that "anti-abuse software" affects rank and that "Some votes are dropped by anti-abuse software" ([FAQ](https://news.ycombinator.com/newsfaq.html)); how it detects coordination is unpublished. Founders widely believe that votes from visitors who arrive by direct link are discounted (heuristic). The policy that is safe either way: give the thread URL to nobody until it has left the front page, then cite it as a reference with no ask. The FAQ adds that "HN readers are sensitive to this and will detect it, flag it, and use unkind words like 'spam'".

Tell your team and seed circle in advance, in writing: do not vote, do not comment, do not share. One employee comment that hides its affiliation can undo the day. Disclosure and fake-engagement rules across platforms: [03-ethics-legal-and-platform-rules.md](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Roles and response-time targets

| Role | Owns on the day | Solo | Team |
|---|---|---|---|
| Launch lead | Run-of-show, go/no-go, branch decisions, the pause button | You | One named person who is not a thread owner |
| Thread owner | One ignition thread: the post and every reply | You | The person who built the thing; one owner per thread |
| Ops on call | Uptime, rollbacks, patch releases; the only one who changes production during an incident | You | Engineer with deploy rights |
| Support and community | Inbox, chat, issue triage, onboarding help | You, after the thread | One person per shift |
| Social and amplification | Mentions, proof posts, notes to allies and partners | You, in the gaps | Marketer or co-founder |
| Scribe | Launch log, snapshots, screenshots of proof | You, at fixed times | Anyone not on a thread |
| Press and partner liaison | Embargo times, journalist replies, partner posts | Usually absent | Tier L, or the launch lead |

| Queue | First 3 h after ignition | Rest of T0 | T+1 to T+3 |
|---|---|---|---|
| Ignition-thread comments | ≤ 15 min | ≤ 60 min | ≤ 12 h |
| Outage or install-breaking bug: public acknowledgement | ≤ 15 min | ≤ 15 min | ≤ 60 min |
| Same: workaround or fix shipped | ≤ 60 min | ≤ 2 h | ≤ 24 h |
| Security report: private acknowledgement | ≤ 60 min | ≤ 60 min | ≤ 4 h |
| Support inbox and chat | ≤ 30 min (team) · ≤ 2 h (solo) | Same | ≤ 24 h |
| GitHub issues and pull requests: first response | ≤ 2 h | ≤ 4 h | ≤ 24 h |
| Social mentions | ≤ 60 min | ≤ 2 h | ≤ 24 h |
| Journalist, partner or buyer inbound | ≤ 30 min | ≤ 60 min | ≤ 4 h |

These are editorial targets (heuristic), not measured optima. The first row has a primary basis. HN's launch notes say: "Reply when comments start appearing. Take breaks, but don't leave the thread for long without answering. The hivemind gets cranky without attention, and your post will fall down the page faster." ([Launch HN notes](https://news.ycombinator.com/yli.html)). HN threads stay open to new comments for two weeks ([FAQ](https://news.ycombinator.com/newsfaq.html)), so the last column is not optional. When queues collide, a solo maker works in this order: outage → install-breaking bug → ignition thread → people who replied to your own posts → everything else tonight.

## Monitoring list

| Watch | Where | Cadence | Act when |
|---|---|---|---|
| Ignition rank | HN `/shownew`, `/show`, front page and your item page; the Product Hunt board | Every 15 min for 3 hours, then hourly | Branch table in Runbook A |
| Thread backlog | The thread itself, oldest unanswered first | Continuous | More than 3 unanswered for 15 min: drop everything else |
| Uptime | External checks on site, docs, install script, download host and API at 1-minute intervals | Alerts | Two failed checks in a row: declare an incident |
| Errors and saturation | 5xx rate, p95 latency, database connections, queue depth, memory | Dashboard plus alerts | 5xx above 1% for 5 min: declare an incident |
| Spend and quotas | Bandwidth, serverless and model-API spend caps, auth and email-provider limits, rate limits | Hourly | 70% of any cap: raise it or degrade on purpose |
| Funnel | Visitors by referrer, installs or signups, first-value event, checkout | Hourly snapshot | Visitor-to-signup rate far below your beta baseline: fix the top friction before amplifying |
| Repository | Stars per hour, issues, pull requests, Discussions, traffic referrers, Trending | Hourly | An issue with no reply after 2 hours |
| Mentions | Searches for the product name and domain on X, Bluesky, Mastodon, Reddit, LinkedIn and HN search; keyword alerts | Hourly | Any mention that contains a question or an error |
| Inboxes | Support, security, press, DMs, community chat | Continuous | Per the response targets |
| Email | Delivery, bounce and complaint rates of the launch send | One hour after sending | Anything abnormal: pause further sends ([email](../04-channels/amplification/email-and-owned-audience.md)) |

Thresholds are heuristics; set your own from beta data. Metric definitions: [01-metrics-and-kpis.md](../08-measurement/01-metrics-and-kpis.md).

**Sizing.** One front-page post with 208 points logged about 15k unique visitors and 18k pageviews over 20 hours, a peak of 308 concurrent users, and 1.75k pageviews per hour about three hours after submission, having taken one to two hours to climb the front page. The author noted that "over 30% of people" block analytics scripts and put real traffic nearer 20k ([Broadbent, May 2024](https://harrisonbroadbent.com/blog/hacker-news-traffic-spike-anatomy/)). An older post-mortem measured about 600 HTTP requests per second at peak on a page with two unoptimised images ([ma.ttias.be](https://ma.ttias.be/the-frontpage-hacker-news-stats-graphs-analysis/)). Static and cached pages cope with this; uncached dynamic pages and third-party quotas are what fail (inference). Read server or CDN logs, not only the analytics script. Traffic is also not the outcome: one 26-hour front-page run in October 2025 produced 838 GitHub stars, 187 self-serve customers and 8 demo requests from only 1,298 measured visits to the product site ([post-mortem](https://blog.abdellatif.io/hackernews-front-page-26-hours-traffic)); that is one success story, not a base rate.

## Runbook A: solo (Tier S), one ignition channel

Worked for Flakehound (fictional): a solo-built open-source CLI with Show HN as ignition, a small email list, X and Bluesky accounts and a Discord. If Product Hunt is your ignition instead, take the 00:01 and 04:00 rows from Runbook B, sleep from 01:30 to 06:30 PT, then follow this table from 06:30 without the HN rows (heuristic).

| PT | UTC (winter / summer) | Do | Gate or note |
|---|---|---|---|
| T-1 17:00 | 01:00 / 00:00 on T0 | Freeze. Tag the release, publish to every registry, run each install command (`brew`, `cargo`, `npx`, `uvx`, Docker, the GitHub Action) on a clean machine, click every link in the README, site and docs. | No green smoke test, no launch. |
| T-1 19:00 | 03:00 / 02:00 on T0 | Stage: Show HN title, URL and first comment in a text file ([template](../11-templates/show-hn-post.md)); email and social posts as drafts; status page and static fallback page ready. | Nothing is scheduled. |
| T-1 21:00 | 05:00 / 04:00 on T0 | Tell beta users and allies it goes public tomorrow and that honest posts in their own words, wherever they normally talk about tools, help. Do not name HN; do not ask for votes or comments ([wording](../11-templates/supporter-mobilization-messages.md)). Sleep. | |
| 06:30 | 14:30 / 13:30 | Smoke test again. Check status pages. Skim the HN front page for an event that would bury you. | Go/no-go by 07:30. |
| 08:00 | 16:00 / 15:00 | Submit the Show HN from your own account. Add your first comment at once: who you are, why you built it, how it works, what is unfinished, what feedback you want. | Window 07:00–10:00 PT. |
| 08:05 | 16:05 / 15:05 | Confirm it is on `/shownew`. You are now done influencing rank: tell nobody the thread URL. | |
| 08:15 | 16:15 / 15:15 | Owned wave by hand: launch email, X thread, Bluesky or Mastodon, Discord, LinkedIn ([email](../11-templates/launch-email-sequence.md), [thread](../11-templates/x-launch-thread.md)). | Links to site or repo, never to HN. |
| 08:30–11:00 | 16:30–19:00 / 15:30–18:00 | Thread duty: answer every comment within 15 minutes. Fix install-breaking bugs now; file everything else as issues. | Outage → bug → thread → the rest. |
| 09:30 | 17:30 / 16:30 | Checkpoint at T+90 minutes: read the branch table below. | |
| 11:00 | 19:00 / 18:00 | If proof exists, use it once (see "Amplify early wins"). Otherwise post the demo clip. Answer mentions. | |
| 12:00 | 20:00 / 19:00 | Snapshot 1 into the log. Eat. Twenty minutes away from screens. | |
| 12:30–15:00 | 20:30–23:00 / 19:30–22:00 | Second wave, one at a time: the one subreddit where you are a known participant, a developer-platform version of the launch article, GitHub issues answered, trivial pull requests merged. | Only while the thread backlog is zero. |
| 15:00 | 23:00 / 22:00 | Snapshot 2. Tag `v0.1.1` if you fixed anything, and say so where each bug was reported. | |
| 15:00–18:00 | 23:00–02:00 +1 / 22:00–01:00 +1 | Thread replies within 60 minutes. Thank people who posted about it. Invite the five most detailed commenters into your community. | |
| 18:00 | 02:00 +1 / 01:00 +1 | Write tomorrow's note: open bugs, promises made, three follow-ups. Dinner. | |
| 21:00 | 05:00 +1 / 04:00 +1 | Final sweep of thread, inbox and issues. Snapshot 3. Uptime alerts on, everything else off. Sleep. | Close-out list below. |
| T+1 07:00 | 15:00 / 14:00 | Overnight comments first: Europe and Asia were awake. Then [03-launch-week-and-first-30-days.md](03-launch-week-and-first-30-days.md). | |

At T+90 minutes:

| You see | It means | Do |
|---|---|---|
| On the front page (top 30) | Ignition caught. In one documented run traffic peaked about three hours after posting ([Broadbent](https://harrisonbroadbent.com/blog/hacker-news-traffic-spike-anatomy/)). | Cancel the second wave. Stay in the thread. Watch capacity and quotas. |
| On `/show` with a few points and comments | Modest interest | Keep answering. Run the day as planned. |
| Two or three points, no comments, sinking on `/shownew` | The usual outcome: the median Show HN ends on 2 points ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)) | Do not delete, repost or call in friends. Run the owned and second-wave plan. Diagnose tomorrow with [04-crisis-and-failure-recovery.md](04-crisis-and-failure-recovery.md). HN allows "a small number of reposts" when a story "has not had significant attention" ([FAQ](https://news.ycombinator.com/newsfaq.html)); the legitimate route is in [hacker-news.md](../04-channels/launch-platforms/hacker-news.md). |
| `[flagged]`, `[dead]`, or the title was edited | Users, software or moderators acted | Say nothing in the thread. Fix the cause if there is one (signup wall, superlative title). Email hn@ycombinator.com with a short factual question. |

**If you are not in the Americas.** 08:00 PT is 17:00 in Central Europe and 21:30 (winter) or 20:30 (summer) in India. Post at 07:00 PT instead (16:00 CET; 20:30 or 19:30 IST) and stay with the thread for at least four hours, which in India ends around midnight. The cost is real: you sleep through the US afternoon, when replies should still be fast. Either have a co-maintainer in a US time zone answer under their own name, saying they work on the project, or state in your first comment when you will be back (heuristic). Do not move the post to your own morning for comfort: 09:00 CET is 03:00 ET, the weakest hour in the 2026 data ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)).

## Runbook B: team (Tier M/L), stacked day

Three spike channels in one day: Product Hunt at 00:01 PT, press and the US owned wave at 06:00 PT, Show HN at 08:00 PT.

- **One named owner per thread.** A thread keeps one voice; anyone else who replies says they are on the team.
- **Tier M (three people):** stack all three only if one of you lives in Europe or Asia and can own 00:01–08:00 PT in daylight (09:01–17:00 CET; 13:31–21:30 IST in winter). Otherwise move Product Hunt or HN to another day (Runbook C).
- **Tier L:** three shifts, 21:00–05:00, 05:00–13:00 and 13:00–21:00 PT, each with a thread owner, Ops and Support; 15-minute written handovers; the launch lead on the middle shift.
- Without Product Hunt, delete the rows before 05:00.

| PT | UTC (winter / summer) | Action | Owner |
|---|---|---|---|
| T-1 15:00 | 23:00 / 22:00 | Go/no-go review. Freeze. Confirm in writing: Product Hunt launch scheduled, embargo times, partner posts, approved drafts, on-call rota, war room, launch log. | Launch lead |
| T-1 21:00 | 05:00 / 04:00 on T0 | Production smoke test, paging test, fallback-page test. Night shift starts. | Ops |
| 00:01 | 08:01 / 07:01 | The Product Hunt page goes live by itself and the day runs to midnight PT ([Science of Apps](https://scienceofapps.com/blog/best-time-to-launch-product-hunt/), citing Product Hunt; official [help article](https://help.producthunt.com/en/articles/17734355-3-set-your-goals-and-pick-your-launch-date)). Maker comment within five minutes (heuristic; [kit](../11-templates/product-hunt-kit.md)). Publish the launch post, changelog and site banner. | Maker |
| 00:15 | 08:15 / 07:15 | Europe and Asia owned wave: email segment for those time zones, community announcement, team members' personal posts. Ask for honest feedback, never for votes. | Social |
| 00:15–04:00 | 08:15–12:00 / 07:15–11:00 | Answer every Product Hunt comment within 15 minutes. Log each friction point. | Maker, then night shift |
| 04:00 | 12:00 / 11:00 | Checkpoint 1: rank, comments, visitor-to-signup rate, errors. Fix the top friction before the US wakes. Guides report that vote counts are hidden for the first four hours (unverified), so read nothing into the order before now. | Launch lead |
| 05:00 | 13:00 / 12:00 | Written shift handover. Smoke test. | All |
| 06:00 | 14:00 / 13:00 | US wave: main email send, founder's X thread and LinkedIn post, company accounts, partner posts in their own words. Press: embargo lifts (rule below); "we're live" notes to pre-briefed writers and newsletter editors. | Social; Press liaison |
| 07:30 | 15:30 / 14:30 | HN go/no-go: thread owner free for three hours, site stable, nothing dominating the front page. | Launch lead |
| 08:00 | 16:00 / 15:00 | Show HN from the technical maker's own account, first comment at once. War-room message: "HN is live. Do not vote, comment or share the link." | Thread owner |
| 08:00–11:00 | 16:00–19:00 / 15:00–18:00 | One person only on HN, one only on Product Hunt, Ops on call, Support on inboxes, Social on mentions. | — |
| 09:30 | 17:30 / 16:30 | Checkpoint 2: HN branch decision (table in Runbook A). | Launch lead |
| 11:00 | 19:00 / 18:00 | Amplify wave 1, only with proof: one proof post per account, site banner, three-line note to newsletter editors and warm journalists, factual update to investors and partners. | Social; Press liaison |
| 12:00 | 20:00 / 19:00 | Snapshot. Lunch in rotation. Last sweep of European replies. | Scribe |
| 13:00 | 21:00 / 20:00 | Written shift handover. Second-wave communities start, one owner per thread. | Launch lead |
| 14:00 | 22:00 / 21:00 | Paid decision: on only if the visitor-to-signup rate meets the preset bar and no incident is open. | Launch lead |
| 15:00 | 23:00 / 22:00 | Snapshot. Ship the day-one patch release and changelog entry; reply where each bug was reported. | Ops |
| 17:00 | 01:00 +1 / 00:00 +1 | Asia-Pacific wave ([regional channels](../04-channels/international/global-and-regional-channels.md)) and an honest thank-you post with numbers. | Social |
| 21:00 | 05:00 +1 / 04:00 +1 | Close-out stand-up: incidents, promises, follow-ups, overnight on-call. | Launch lead |
| 23:59 | 07:59 +1 / 06:59 +1 | Product Hunt day ends. Screenshot the final board. | Scribe |
| T+1 06:00 | 14:00 / 13:00 | Thirty-minute retro-lite, then the day-2 plan. | All |

Two rules for this stack:

- **The embargo time is the first public moment.** A Product Hunt page is public from 00:01 PT. Tell every embargoed journalist so; if they want to be first, lift at 00:01 PT or move Product Hunt to another day (inference).
- **HN stays uncoupled.** HN's launch notes say: "Don't coordinate your HN launch with other events, e.g. press articles. It does no good and is a pain. All you need for HN is enough free time to engage with commenters on that day." ([Launch HN notes](https://news.ycombinator.com/yli.html)). In a stacked day that means the HN thread owner has no other duty from 08:00 to 11:00 PT, and the post slips a day the moment that stops being true.

## Runbook C: multi-day stagger

One spike channel per day, with a quiet day between spikes to fix, collect proof and rest.

| Day | Spike | Anchor: PT (UTC winter / summer) | Also that day | Carries forward |
|---|---|---|---|---|
| D0 = T-1 | None | 21:00 (05:00 / 04:00 on T0) | Seed circle told; smoke test | — |
| D1 = T0, Tuesday | Show HN | 08:00 (16:00 / 15:00) | Owned wave at 08:15; nothing else new | Objections, bug list, first proof, a site that survived load |
| D2 = T+1 | None | 06:00 (14:00 / 13:00) | Patch release; proof post on LinkedIn and X; notes to newsletter editors; first subreddit | Corrected copy and FAQ |
| D3 = T+2, Thursday | Product Hunt | 00:01 (08:01 / 07:01) | Maker comment cites D1 facts; Europe and Asia owned wave at 00:15, US wave at 06:00 | Second proof point, a new audience |
| D4 = T+3 | None | 06:00 (14:00 / 13:00) | Creator and newsletter pieces, developer-platform article, second community | — |
| D5–D7 | None | — | Write up the numbers and the fixes | [Launch week](03-launch-week-and-first-30-days.md) |

If press matters (O6), press goes on D1 with the owned wave, because news is only new once, and HN follows on a free day. HN's notes say exactly this: "If you've granted a press exclusive, wait till you're free and do HN then." ([Launch HN notes](https://news.ycombinator.com/yli.html)).

| | Stack (one day) | Stagger (3–5 days) |
|---|---|---|
| Peak | Highest concurrency: the same person may meet you in several places within hours, and all traffic falls inside one 24-hour window for velocity-based lists | Lower peak, several smaller ones |
| Presence | Split: two threads each want the maker during their first hours | Full attention for each thread |
| Failure | Correlated: one outage, hostile thread or heavy news day hits every channel | Isolated: you fix between spikes |
| Proof | Nothing to carry: amplifiers fire before anything has happened | Each day cites the last ("#4 on HN on Tuesday") |
| Learning | Copy is frozen across channels | Tuesday's objections rewrite Thursday's tagline and FAQ |
| News value | One clean "launched today" for press | Later spikes are no longer news; press must be first |
| Control | You post everywhere first | Someone may post your link on a later channel before your slot; accept it and join that thread |
| Cost | One exhausting day that needs three or more people | A week of alertness, which wears a solo maker down |

No controlled comparison of the two was found during research; the table is reasoning from platform mechanics (inference). Rule of thumb (heuristic): Tier S staggers; Tier M stacks two channels at most, with separate owners; Tier L stacks three with shifts, or staggers on purpose as a launch week ([05-relaunching-and-continuous-launching.md](05-relaunching-and-continuous-launching.md)).

## Amplify early wins in real time

| Trigger | Within | Do | Points to |
|---|---|---|---|
| A stranger posts specific praise or a result | 30 min | Thank them. Ask permission if it was private. Add the quote, with a link, to the site and README. | Repo or signup |
| Ranking milestone: HN front page, Product Hunt top 5, a subreddit's top post, GitHub Trending | 30 min | Timestamped screenshot into the log. Three-line note to the newsletter editors and journalists you listed in advance. One factual public post per account (see the caution below). | Your site |
| Round number: first 100 installs, 1,000 stars | Same day | A chart and thanks, naming contributors. | Repo |
| A recognised person mentions it | 15 min | Reply with substance, repost, thank them privately. Tier M/L: add it to the press note. | — |
| The same question three times | 2 h | Ship the answer as a docs section or comparison page and link it in each reply. | Docs |
| Bug reported, then fixed | On release | Reply in the same place: "fixed in v0.1.1, thank you". Add a changelog line. | Changelog |
| An unexpected referrer: a forum, a regional site, a newsletter | 2 h | Go there, read its rules, answer questions as the maker. | — |
| Inbound from a company or investor | 1 business hour | Reply personally and log it. Never pitch in a public thread. | — |

- One fact per post, exact and timestamped. Never round up and never write "help us reach #1".
- At most two or three launch posts per network per day from one account (heuristic); replies do not count.
- **Caution, grey area:** publicly announcing a live HN rank sends your followers to the thread. The rule bans soliciting votes, not stating facts, but a burst of sympathetic accounts looks like a ring. Clean alternative: use a live HN rank only in private notes to editors and journalists, and post it publicly once the thread has left the front page.
- Turn the day's proof into permanent assets the same evening: site banner, README badge, press-kit line ([converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).

## Criticism, live

HN's moderators wrote the best short guide, for YC companies, and it applies to any maker thread (inference): "Respond to objections by first finding something to agree with, even if it's just the positive intention behind the comment." "When criticized, act like the critics are doing you a favor." "You never have to convince a critic—your goal is to win over the large silent audience." ([Launch HN notes](https://news.ycombinator.com/yli.html)).

| Type | Reply pattern |
|---|---|
| You are wrong on a fact (benchmark, licence, claim) | Concede in the first sentence. Fix the README or page now. Reply with what changed. |
| "X already does this" | Agree that X is good. State the one concrete difference and who should stay with X. |
| Policy objection: licence, pricing, telemetry, privacy | State the policy plainly with a link. If they have a point, change it today and say so. Do not argue about intent. |
| Missing feature or platform | Say yes, no or when, honestly. Open an issue and link it. Promise no date you have not planned. |
| Dismissal ("just a wrapper") | One calm factual reply, then stop. |
| Hostility or bad faith | No reply, or one line correcting a factual claim. Never ask friends to pile in. |
| Security problem posted in public | Thank them, ask for details through a private channel, fix, then disclose. |

- Answer top-level questions before nested debates, in plain technical language. The same notes say "Don't use superlatives (fastest, biggest, first, best)" and "Don't address other users by their usernames".
- Update the artefact, not only the reply: the next reader should not hit the same objection.
- If you are angry, write the reply in a file and post it after ten minutes or not at all.

## Outages and bugs, live

| Level | Example | First 15 minutes | Pause |
|---|---|---|---|
| SEV1 | Site, install or signup down for everyone; data exposure | One owner declares it in the war room. Mitigate before diagnosing: roll back, scale up, serve the static fallback, switch signup to a waitlist, turn off the expensive feature. Acknowledge in the thread, on the status page and in a pinned post. | All outbound: owned sends, amplification, paid. Keep answering live threads. |
| SEV2 | One platform or path broken (say, the Homebrew formula on Intel Macs); slow pages; delayed emails | Publish a workaround in the docs and a pinned issue. Answer each report with it. | Paid and new communities |
| SEV3 | Cosmetic defect, typo, edge case | File an issue. Batch it into the evening patch. | Nothing |

1. **Say three things every time:** what is affected, what you are doing, when the next update comes. That is Atlassian's definition of incident communication, with the warning that "Silence during downtime costs more trust than the outage itself"; it recommends "a dedicated status page as their primary incident communication solution" ([Atlassian](https://www.atlassian.com/incident-management/incident-communication)).
2. **Update every 30 minutes** even when nothing has changed (heuristic).
3. **One person changes production.** "The operations team should be the only group modifying the system during an incident." ([Google SRE Book](https://sre.google/sre-book/managing-incidents/)). On a team, someone else writes the updates, so that responders "focus on the problem at hand, rather than worrying about crafting messages to customers" ([PagerDuty](https://docs.pagerduty.com/ops-guides/incident-response-guide/customer-liaison)). Solo: alternate 25 minutes of fixing with 5 minutes of updating.
4. **Patch discipline:** smallest possible diff, CI green, a patch tag, a changelog line, a reply wherever the bug was reported.
5. **In the thread, own it plainly.** A technical audience forgives an overloaded server far sooner than silence (heuristic).
6. **Within 24 hours** publish a short write-up: cause, fix, what changes. It doubles as second-wave content ([crisis playbooks](04-crisis-and-failure-recovery.md)).

```text
ACKNOWLEDGE (thread reply, status page, pinned post)
We're seeing [symptom] for [who] since [HH:MM UTC]. Cause: [known cause | still investigating].
Workaround: [steps | none yet]. Next update by [HH:MM UTC].

RESOLVED
Fixed at [HH:MM UTC]. Cause: [one sentence]. Change: [what shipped, version].
If you were affected: [action]. Sorry for the trouble, and thank you [reporter] for the report.
```

## What not to do

- Do not ask for votes, hint at votes, or pass a ranking thread's URL around.
- Do not post and then board a flight, enter meetings or go to sleep.
- Do not ship features, migrations or dependency upgrades on T0.
- Do not paste one text into every community, or marketing copy into a technical one.
- Do not let several teammates answer in one thread without saying who they are.
- Do not delete and repost a stalled submission.
- Do not switch on paid traffic before today's funnel has converted real visitors.
- Do not put a signup wall or waitlist in front of a Show HN: the rules ask you to make it easy to try "without barriers such as signups or emails" ([Show HN](https://news.ycombinator.com/showhn.html)).
- Do not announce numbers you cannot back with a screenshot.
- Do not refresh the rank instead of answering: rank is an output of the answers.
- Do not argue with moderators in public.
- Do not end the day without capturing: every visitor who left without a star, a subscription or an install is gone.

## Close-out (T0, 21:00 PT)

- [ ] Launch log complete: timeline, three snapshots, incidents.
- [ ] Every thread comment answered; open questions listed for the morning.
- [ ] Every promise made in public filed as an issue.
- [ ] Patch releases tagged and the changelog updated.
- [ ] Proof saved: timestamped screenshots of ranks and numbers, quotes with links or permission.
- [ ] Capture counts recorded: subscribers, stars, community members, installs, signups.
- [ ] Thanks sent to beta users, allies and anyone who reported a bug.
- [ ] Overnight alerts limited to uptime; on-call named.
- [ ] Tomorrow's three actions written down ([first 30 days](03-launch-week-and-first-30-days.md)).

## Related

- [01-master-timeline.md](01-master-timeline.md) — where this day sits between T-90 and T+90.
- [03-launch-week-and-first-30-days.md](03-launch-week-and-first-30-days.md) — day 2 onward.
- [04-crisis-and-failure-recovery.md](04-crisis-and-failure-recovery.md) — flop diagnosis, incident communications, relaunching legitimately.
- [05-relaunching-and-continuous-launching.md](05-relaunching-and-continuous-launching.md) — launch weeks and repeat launches.
- [00-channel-map-and-prioritization.md](../04-channels/00-channel-map-and-prioritization.md) — choosing the ignition channel.
- [hacker-news.md](../04-channels/launch-platforms/hacker-news.md), [product-hunt.md](../04-channels/launch-platforms/product-hunt.md), [reddit.md](../04-channels/launch-platforms/reddit.md), [lobsters-and-tech-aggregators.md](../04-channels/launch-platforms/lobsters-and-tech-aggregators.md) — canonical platform rules and mechanics.
- [github-discovery-and-trending.md](../04-channels/developer-ecosystem/github-discovery-and-trending.md), [developer-newsletters.md](../04-channels/developer-ecosystem/developer-newsletters.md) — second-wave targets.
- [04-supporter-and-relationship-mobilization.md](../02-pre-launch/04-supporter-and-relationship-mobilization.md) — briefing the seed circle without soliciting.
- [launch-day-checklist.md](../12-checklists/launch-day-checklist.md), [channel-submission-tracker.md](../12-checklists/channel-submission-tracker.md) — tick-box versions.
- [01-solo-developer-open-source-tool.md](../09-scenarios/01-solo-developer-open-source-tool.md) — the full Flakehound (fictional) scenario.

## Sources

- [Show HN Guidelines — Hacker News](https://news.ycombinator.com/showhn.html) — what qualifies, "around to discuss", no asking friends to upvote or comment, no signup barriers.
- [Hacker News Guidelines](https://news.ycombinator.com/newsguidelines.html) — no soliciting of upvotes, comments or submissions; no delete-and-repost.
- [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html) — ranking formula and other ranking factors, anti-abuse software, reposts, two-week comment window.
- [Launch HN instructions for YC startups — Hacker News](https://news.ycombinator.com/yli.html) — reply cadence, booster comments, handling critics, not coordinating HN with press.
- [Update re Show HNs — Hacker News](https://news.ycombinator.com/showlim) — the temporary Show HN restriction notice, read Nov 2026.
- [Ask HN: Please restrict new accounts from posting](https://news.ycombinator.com/item?id=47300329) — moderator dang announcing the Show HN restriction, early 2026.
- [HN comment by dang in "Don't post generated/AI-edited comments"](https://news.ycombinator.com/item?id=47346735) — the norm against generated replies; restriction confirmed.
- [Best time to post on Hacker News, from every Show HN of the last year — The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) — Show HN base rates and hit rates by day and hour, 365 days to 25 Nov 2026.
- [Best time to post on Hacker News — Syften](https://syften.com/blog/best-time-to-post-on-hacker-news/) — replies by hour and day for 216,816 submissions, Mar–Oct 2026 (vendor analysis).
- [What predicts Show HN front page success? I analyzed 73k recent ShowHN posts — HN thread](https://news.ycombinator.com/item?id=47986108) — the "Sunday noon UTC" finding.
- [Anatomy of a Hacker News traffic spike — Harrison Broadbent](https://harrisonbroadbent.com/blog/hacker-news-traffic-spike-anatomy/) — visitors, concurrency, hourly curve, analytics undercount (May 2024).
- [How much traffic does a #1 spot on HN typically bring? — HN thread](https://news.ycombinator.com/item?id=41808941) — a commenter's 30k unique visitors (Oct 2024).
- [The front page of Hacker News: stats, graphs, analysis — ma.ttias.be](https://ma.ttias.be/the-frontpage-hacker-news-stats-graphs-analysis/) — about 600 requests per second at peak (older post).
- [Hacker News Front Page: what 26 hours of traffic got us — blog.abdellatif.io](https://blog.abdellatif.io/hackernews-front-page-26-hours-traffic) — stars, customers and demo requests from one run; Reddit outage anecdote (Oct 2025).
- [The best day and time to launch on Product Hunt — Science of Apps](https://scienceofapps.com/blog/best-time-to-launch-product-hunt/) — 00:01 PT go-live, day ends at midnight PT, "the day you're most prepared for" (secondary, Nov 2026).
- [Set your goals and pick your launch date — Product Hunt Help](https://help.producthunt.com/en/articles/17734355-3-set-your-goals-and-pick-your-launch-date) — official page for launch timing; it refused automated fetching, so it was not read first-hand.
- [Reddit Rules](https://redditinc.com/policies/reddit-rules) — Rule 2 on authentic participation, spam and content manipulation.
- [GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) — inauthentic activity, rank abuse, incentivised engagement.
- [X makes overtures to journalists with new feature designed to improve reach for links — Nieman Lab](https://www.niemanlab.org/2025/10/x-makes-overtures-to-journalists-with-new-feature-designed-to-improve-reach-for-links/) — X's head of product on link posts (Oct 2025).
- [Does X Penalize Links in 2026? What 28,124 Posts Show — OpenTweet](https://opentweet.io/answers/does-x-penalize-links-2026) — impressions of link and non-link posts (vendor data, Oct 2026).
- [Daylight Saving Time Rules — NIST](https://www.nist.gov/pml/time-and-frequency-division/popular-links/daylight-saving-time-dst) — US daylight-time start and end rules.
- [IANA Time Zone Database, `europe` source file](https://data.iana.org/time-zones/tzdb/europe) — EU rule: last Sundays of March and October at 01:00 UTC.
- [Incident communication best practices — Atlassian](https://www.atlassian.com/incident-management/incident-communication) — what to say during an incident, status page as primary channel.
- [Customer Liaison — PagerDuty Incident Response Guide](https://docs.pagerduty.com/ops-guides/incident-response-guide/customer-liaison) — separating customer communication from the fix.
- [Managing Incidents — Google SRE Book](https://sre.google/sre-book/managing-incidents/) — incident roles; only operations modifies the system.
