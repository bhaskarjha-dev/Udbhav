# YouTube

> **Phase:** P1–P4 (publish at T0; pays back in P3–P4) · **Outcomes:** O1, O2, O7, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-11-28)

## TL;DR

- **YouTube is a compounding library and a video host, not a launch-day spike.** On a channel with no subscribers, nearly every first-week view of your launch video comes from places you send people from (your landing-page embed, X, Hacker News, Product Hunt), not from YouTube itself (heuristic).
- **Search is the surface that works from zero.** YouTube says search weighs relevance, engagement and quality, so a clear video that answers one specific "how do I…" query can be found without a single subscriber. Home and Suggested recommendations follow viewer satisfaction and arrive later, if at all.
- **You control two things: the click and the watch.** Title and thumbnail earn the click honestly; the first 30 seconds and tight editing earn the watch. YouTube names clicks, watch time, survey responses, shares, likes and dislikes as inputs to recommendations.
- **Ship a small set, not one film:** a 60–120 s launch film, a 4–10 min walkthrough with chapters, three to five tutorials titled after problems people search for, and vertical cut-downs ([short-form-video.md](short-form-video.md)).
- **Do not premiere to an empty room.** Upload unlisted by T-2, check processing, captions and links, and switch to Public shortly before your first launch post. Premieres and live streams suit channels and communities that can gather people at one time.
- **Clear the gates early.** Phone verification, "advanced features" (which, to the author's knowledge, gate clickable description links and pinned comments) and live streaming take from a day to weeks to unlock on a new channel.
- **The largest YouTube reach sits on other people's channels.** One dedicated video from a creator your users already trust will usually outrun your own channel's first year (heuristic). Treat creators as partners and disclose every paid or gifted relationship ([influencers-and-creators.md](../amplification/influencers-and-creators.md)).

## Scorecard

*Editorial judgment, not measurement.*

| Dimension | Assessment |
|---|---|
| Allocators | Ranking algorithms (Search, Home, Suggested, Shorts feed) · owned audience (subscribers) · creators deciding what to cover · platforms and ecosystems (embeds, Google video results) · paid placement (optional) · AI answer engines that read transcripts (inference; see [ai-and-llm-discovery.md](../developer-ecosystem/ai-and-llm-discovery.md)) |
| Class | Owned (your channel) · Borrowed and Earned (creators' channels) · Paid optional |
| Spike or compounding | Compounding. A query-matched tutorial can collect views for years; a launch film is exactly as spiky as the channels that link to it. |
| Impact (1–5) | 4 where value shows on screen and users search "how to" (developer tools, AI tools, creative software) · 5 through established reviewers for hardware, consumer tech and games · 2 on launch day for a brand-new channel |
| Effort (1–5) | 4: scripting, recording, editing. A first usable tutorial takes a solo maker one to two days (heuristic). |
| Cost | $0 with a screen recorder and a decent microphone. Editing help, motion design and creator fees are optional and vary widely. |
| Time-to-result | Launch film: same day, through embeds. Search: weeks to months. Recommendations: months, if ever. |
| Best for | Products that can be shown working; categories with tutorial demand; anything people research before buying; makers willing to teach on camera or by voice-over |
| Poor fit | Products with nothing to show; teams that will post one video and stop; launches that need a one-day spike from this channel alone |

## How it really works

This section is the author's understanding at the time of writing, based on YouTube's own explanations: the [How YouTube Works](https://www.youtube.com/howyoutubeworks/) site, [YouTube Help](https://support.google.com/youtube/), the [YouTube Blog](https://blog.youtube/) and the staff-run Creator Insider channel. None of it was re-checked for this file. YouTube publishes principles, never weights, so treat any third-party "algorithm hack" as correlation at best.

### Five sources of views

| Source of views | What decides it | What it means for a launch |
|---|---|---|
| **External**: embeds and links from your site, X, Hacker News, Product Hunt, docs, email, Google results | You, and the allocators of those other channels | Where a new channel's launch-week views come from. YouTube is the host; the other channel files decide the reach. |
| **YouTube Search** | YouTube says it prioritises relevance (how well title, description, tags and the video's content match the query), engagement (for example, watch time from that query) and quality (signals of a channel's expertise and trustworthiness on the topic) | The one YouTube surface that can work from zero subscribers, because it matches a query to a video. Aim each tutorial at one query. |
| **Home and Suggested** ("Up next") | Personalised predictions of what each viewer will choose and be satisfied by. YouTube names clicks, watch time, survey responses, shares, likes and dislikes as inputs, and tells creators to make videos for viewers, not for "the algorithm". | Needs evidence about who enjoys your videos, which a new channel lacks. Suggested can place you beside related videos once enough of the right viewers have watched; how many is not published. |
| **Subscriptions and notifications** | Your owned audience | Zero at the start; grows as a by-product of useful videos. |
| **Shorts feed** | A swipe feed: the main question is whether people keep watching or swipe away | A different viewing mode, covered in [short-form-video.md](short-form-video.md). |

### What YouTube says, against common myths

Check the current wording in the discovery and performance pages of YouTube Help before quoting any of these.

- **Tags barely matter.** YouTube describes tags as playing a minimal role, useful mainly for commonly misspelled words. Spend the time on the title, the thumbnail and the opening.
- **There is no preferred length.** YouTube says it uses both absolute and relative watch time and wants short and long videos to succeed. Make the video as long as the content needs and no longer.
- **Subscriber count is not itself a ranking input**, to the author's knowledge. What subscribers bring is early viewers. This is why a search-matched video from a tiny channel can rank.
- **Changing a title or thumbnail after publishing is allowed** and, by YouTube's own advice, worth doing when a video's click-through rate is below your normal.
- **Misleading titles and thumbnails break policy.** They fall under YouTube's spam and deceptive-practices rules, and they wreck the watch signals that follow the click.

### Limits and gates

| Item | Author's knowledge at the time of writing | Where to confirm |
|---|---|---|
| Title, description, tags | 100 characters; 5,000 characters; 500 characters of tags in total. Lists cut titles much earlier, so put the key words in the first 50–60 characters (heuristic). | YouTube Help, video details pages |
| Length and file size | 15 minutes until the channel is phone-verified; then 12 hours or 256 GB | YouTube Help, longer-videos page |
| Custom thumbnail | 16:9, 1280 × 720 recommended; needs phone verification; the long-standing 2 MB file limit may have been raised | YouTube Help, thumbnails page |
| Chapters | Timestamps listed in the description, the first at 0:00, at least three, in ascending order, each chapter 10 s or longer | YouTube Help, video chapters page |
| Shorts | Vertical or square, up to 3 minutes (raised from 60 s in October 2024). Links in Shorts descriptions and comments are not clickable; a Short can carry one "related video" link to your own video. | YouTube Help, Shorts pages |
| Clickable description links, pinned comments | To the author's knowledge both need "advanced features", granted through ID or video verification or through channel history that can take up to two months | YouTube Studio → Settings → Channel → Feature eligibility |
| External links in cards and end screens | YouTube Partner Program members only (main tier, to the author's knowledge: 1,000 subscribers plus 4,000 public watch hours in 12 months or 10 million Shorts views in 90 days). End screens occupy the last 5–20 s of a video at least 25 s long. | YouTube Help, end screens and Partner Program pages |
| Live streaming | Must be enabled; first activation can take up to 24 hours; streaming from the phone app has a subscriber minimum (50, less certain) | YouTube Help, live streaming pages |
| Premieres | Open to any channel; extras such as a trailer have a subscriber threshold (1,000, less certain) | YouTube Help, Premieres page |
| Declarations at upload | Audience (made for kids or not), paid promotion, and realistic altered or synthetic content | Upload flow in YouTube Studio |

### Why a new channel starts slowly

A channel with no uploads has no subscribers to notify, no viewing history for recommendations to learn from and no record on its topic for search to trust. That leaves two entry points: views you send from outside, and searches specific enough that few good videos compete. As a base rate, a random-sample study of YouTube by researchers at the University of Massachusetts Amherst (published in 2023, with a public dashboard called TubeStats) put the median public video at around 40 views (quoted from memory; verify before repeating). Plan from that floor.

## Before you post

### Decide what YouTube is for

In Launch Equation terms, your own channel lifts Resonance (the film makes the message land) and Conversion (the walkthrough shortens time-to-first-value) on launch day, and Reach only later, through search. How much to invest depends on the product:

| Product type | What YouTube is for | Lead with | Own channel or creators? |
|---|---|---|---|
| Developer tool, open source | Tutorials that rank for problem queries; proof that it works | Walkthrough plus problem tutorials | Both: explainer and live-coding channels move developers; your channel holds the reference library ([solo OSS scenario](../../09-scenarios/01-solo-developer-open-source-tool.md)) |
| AI product, model or agent | Capability demos people can judge with their own eyes; first looks and comparisons | Launch film plus uncut capability demos | Creators first, with early access under embargo ([AI scenario](../../09-scenarios/04-ai-product-model-or-agent.md)) |
| B2B SaaS | A demo library that answers buyers before a sales call | Product tour, one video per use case, customer stories | Own channel; views are few and valuable |
| Consumer app | Mostly Shorts and creators | Shorts ([short-form-video.md](short-form-video.md)) | Creators |
| Hardware | Reviews that buyers watch before paying; the product or crowdfunding film | Review units to reviewers under embargo | Creators above all ([hardware scenario](../../09-scenarios/07-hardware-or-physical-product.md)) |
| Games | Trailers, gameplay, creators playing | Trailer, then keys to creators | Both ([games scenario](../../09-scenarios/10-games.md)) |
| Research or paper | A 3–5 min explainer and the talk recording | Explainer with the key figure in the first 20 s | Both; explainer channels reach further |
| Course, book, creator product | The free sample that sells the paid thing | Your best lesson, complete | Own channel |
| Enterprise | Keynote stream, customer stories, documentation videos | Event stream cut into one video per feature | Own channel |

### Set up the channel

- [ ] **T-60** Claim a handle that matches the product name. Write a one-sentence channel description in the words your users search, and add site, docs and repo links to the profile.
- [ ] **T-60** Verify the channel by phone, which unlocks longer videos, custom thumbnails and live streaming. Request advanced features and check the result under Settings → Channel → Feature eligibility in [YouTube Studio](https://studio.youtube.com/).
- [ ] **T-30** Enable live streaming even if you have no plan for it; activation is not instant.
- [ ] **T-30** Add teammates through Permissions in YouTube Studio. Never share a password.
- [ ] **T-21** Set upload defaults (a description footer with the install command and links) and create playlists: "Start here", "Tutorials", "Releases".
- [ ] **T-14** Prepare the recording kit: external microphone, quiet room, large fonts, notifications off, tokens and emails hidden.

### Build the query list

1. Write 10–20 queries your users type when they have the problem, in their words. Sources: YouTube's search suggestions, questions from beta users, issues and support chats, and [Google Trends](https://trends.google.com/) set to YouTube Search.
2. Search each one and note the age, length and quality of the top results.
3. Keep the queries where results are old, padded, off-topic or missing and where your product is a natural part of the answer (heuristic).
4. Add the queries that will contain your name once people have heard of you: the name plus "demo", "tutorial", "review" and "vs". You must own those results.

## Playbook

In cascade terms: the unlisted link serves Seed, the film is the embed for Ignite, creators' videos and a live Q&A serve Amplify, the description and end screen do Capture, and the tutorial library is Compound.

### Timeline

1. **T-60 · Open the gates.** Channel, handle, phone verification, advanced features, live streaming (checklist above).
2. **T-45 to T-30 · Pick queries and creators.** Build the query list. Send first creator pitches now: recorded formats are booked weeks ahead ([master timeline](../../05-launch-execution/01-master-timeline.md)).
3. **T-21 · Script after the scope lock.** Write the film and the walkthrough from your locked positioning ([positioning](../../01-foundations/05-positioning-narrative-and-messaging.md), [script template](../../11-templates/launch-video-script.md)). Production craft is in [02-launch-video-and-demos.md](../../03-assets/02-launch-video-and-demos.md).
4. **T-7 to T-4 · Record after the code freeze.** Earlier means re-recording when the interface changes. Capture at 1080p or higher with fonts readable on a phone; viewers forgive plain pictures sooner than bad sound (heuristic).
5. **T-3 to T-2 · Upload as Unlisted.** That gives you the final URL to embed, test and send to creators and journalists under embargo. Set title, thumbnail, description, chapters, corrected captions (automatic captions mangle product names), end screen, playlist and declarations. Wait for HD processing to finish, then watch it through once on a phone.
6. **T0, 30–60 minutes before the first post · Switch to Public.** Pin your comment, make the film the channel trailer and confirm the landing-page embed plays. On X, upload the file natively as part of the launch post instead of linking to YouTube ([x-twitter.md](x-twitter.md)); for LinkedIn follow [linkedin.md](linkedin.md). Link to YouTube from docs, the README and email. On Hacker News lead with the repo and the install command, not the video ([hacker-news.md](../launch-platforms/hacker-news.md)).
7. **T0 to T+2 · Attend.** Answer every comment. Put corrections and the most asked question in the pinned comment. Read the retention graph after 48 hours.
8. **T+3 to T+30 · Publish one tutorial a week.** Each answers one query, links to the walkthrough and is embedded in the matching docs page ([docs and quickstart](../../03-assets/04-docs-quickstart-and-onboarding.md)). Cut each into one or two Shorts.
9. **T+30 onward · Let the data choose.** In Analytics, read the search terms that already find you and the comments asking for more; make those. Add a short release video to every relaunch ([relaunching](../../05-launch-execution/05-relaunching-and-continuous-launching.md)).

### The video set

Lengths are heuristics; Flakehound is the fictional running example.

| Video | Length | Job | Title pattern |
|---|---|---|---|
| Launch film | 60–120 s | Resonance in the first five seconds; the embed everyone shares | `Flakehound: catch and reproduce flaky tests (launch demo)` |
| Walkthrough | 4–10 min | Conversion for the curious: install to first value, uncut where it matters | `Flakehound in 6 minutes: install, detect, reproduce, fix` |
| Problem tutorials, three to five | 5–15 min | Search and O10: the problem is the title, the product is the means | `How to find flaky tests in pytest and reproduce them locally` |
| Comparison | 5–10 min | Catches "X vs Y" and "alternative to" searches; be fair or the comments will correct you | `Retrying flaky tests vs fixing them: what each approach misses` |
| Deep dive | 20–40 min | Reputation with experts (O7) | `How Flakehound reproduces order-dependent test failures` |
| Shorts | 20–60 s | Discovery by strangers | See [short-form-video.md](short-form-video.md) |

Keep Shorts on the same channel: YouTube's guidance, to the author's knowledge, is to organise channels by audience, not by format. Point each Short's "related video" link at the walkthrough.

### Publish, premiere or go live

| Option | What happens | Use it when | Avoid it when |
|---|---|---|---|
| Unlisted, then Public (default) | The final URL exists early; the video is watchable the moment you switch it | Almost always, and always for a channel without an audience | You cannot be at the keyboard to switch it |
| Scheduled publish | The video stays private until the set time, then goes public by itself | The time is fixed and nobody needs the link early | You need to test an embed or share under embargo |
| Premiere | A public watch page with a countdown and reminders; at the set time everyone watches together with live chat; afterwards it is a normal video | You can bring a crowd at one moment: an existing community, engaged subscribers, a team event | Your traffic arrives over 24–48 hours from HN, X or Product Hunt. A visitor who meets "premieres in 3 hours" leaves. |
| Live stream | Real-time video with chat; the recording becomes a normal video | Q&A, a live install on a clean machine, a keynote, a hardware demo, a game reveal | Nobody is free to moderate chat, or the setup is untested |

### Running a launch live stream

1. Enable live streaming by T-30 and run an unlisted test at T-7 with your encoder (for example [OBS Studio](https://obsproject.com/)): sound levels, readable screen, recording saved.
2. Schedule the stream for T+1 to T+3, not for the ignition hours, when you must be in the comment threads (inference). Scheduling creates a watch page with a reminder button; put that link in the launch posts and the launch email.
3. Run of show for 40 minutes: 2 min on what it is and for whom → 10 min live demo from a clean machine → 25 min of questions from chat → 3 min on what to do next. One person presents; a second moderates chat and collects questions. Choose a low-latency setting so answers follow questions.
4. Afterwards trim the dead start, add chapters, retitle for search and cut two or three clips.

### Creators: the borrowed-channel route

Creators already have what your channel lacks: subscribers, viewing history and standing on the topic. Their video about you also ranks for your product's name for years. Finding, pitching, fees and contracts are in [influencers-and-creators.md](../amplification/influencers-and-creators.md), with the pitch in [the outreach template](../../11-templates/influencer-and-newsletter-outreach.md). What is specific to YouTube:

| Format | What it is | Use |
|---|---|---|
| Organic coverage | The creator covers you because it is a story for their viewers | Tier S: early access and a demo that is new to them |
| Dedicated video | A whole review, tutorial or first look, paid or unpaid | The evergreen asset; aim for one live between T0 and T+2 |
| Integrated sponsorship | A 60–90 s segment inside a video on another topic | Awareness at Tier M–L; weak for products that need explaining |
| Live build or reaction | The creator tries the product on stream | Honest and risky: the install must work first time |

The main kinds of tech channel, with well-known examples of each at the time of writing (named to show the type, not as recommendations or as channels known to take pitches): short explainers (Fireship), live coding and reactions (ThePrimeagen, Theo – t3.gg), long tutorials (freeCodeCamp.org, Traversy Media), AI research explainers (Two Minute Papers, Yannic Kilcher) and consumer-tech reviews (MKBHD, Linus Tech Tips).

1. Search your problem queries and note which channels rank. Small channels in your exact niche usually convert better than large general ones (heuristic).
2. Watch three recent videos from each before you write.
3. Pitch the story for their audience, with early access, a build that installs first time and a reproducible demo. Send facts and assets, never a script, and accept that honest coverage includes criticism.
4. Agree an embargo and a publish window; T0 to T+2 serves the Amplify stage.
5. Supply a tagged link for their description and pinned comment.
6. If money, free product, equity or commission changes hands, the creator ticks YouTube's paid-promotion box and discloses in the video as local advertising law requires (in the US, the FTC's Endorsement Guides). Write that into the agreement ([ethics and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)). This is not legal advice.
7. Afterwards, embed their video on your site, thank them in public and send them each major release first.

## Copy and format examples

All Flakehound examples are fictional. The full script template is [launch-video-script.md](../../11-templates/launch-video-script.md).

### Titles

- Put the query's words, or the outcome, in the first 50–60 characters.
- Name the problem, not the product, until people search for the product. The launch film is the exception: it is the video people look for after hearing your name.
- Promise only what the first minute delivers. Numbers and durations help when true.

| Weak | Better | Why |
|---|---|---|
| `Flakehound v1.0 Launch!!` | `Flakehound: catch and reproduce flaky tests (launch demo)` | Says what it does; findable by name and by problem |
| `Flakehound Tutorial Part 1` | `Why tests pass locally but fail in CI, and how to reproduce it` | Matches how the problem is searched |
| `Introducing our new dashboard` | `See every flaky test in your repo in one view (2 min)` | Outcome and length |

### Thumbnails

- One idea, readable at postage-stamp size: shrink it to about 160 pixels wide and look.
- Four words or fewer, and not the title repeated.
- Show the result state: a red failing run beside a green one beats a screenshot of the whole interface.
- High contrast, one focal point, the same colours and type on every video.

### The first 30 seconds

YouTube Analytics reports the share of viewers still watching at 30 seconds, so write that half-minute first.

```
0:00–0:10  The result on screen: the failing test caught and reproduced. No logo, no greeting.
0:10–0:20  Who this is for, and the problem in their words.
0:20–0:30  What the video shows, in order. Then start.
```

After that: one idea per video, speed up typing and installs, zoom on what matters, and end by pointing to the next video instead of saying goodbye.

### Description and pinned comment

```
Find, reproduce and explain flaky tests locally and in CI with Flakehound, an open-source CLI.

Install: brew install flakehound
Docs: flakehound.dev/docs
Repo: github.com/YOUR-ORG/flakehound

0:00 The result
0:25 Install
1:10 Detect flaky tests in an existing suite
3:05 Reproduce one locally
4:40 Add the GitHub Action
5:30 What it does not do yet

What is Flakehound? Two or three plain sentences that repeat the words people search: flaky tests, CI failures, pytest, Jest.
Next video: How to find flaky tests in pytest and reproduce them locally
```

```
Pinned comment: Install and docs: flakehound.dev · I answer every question here. Known limit in this video: Windows support is experimental.
```

## After you post

- **Engage.** Reply to every comment in the first 48 hours and ask one specific question in the pinned comment ("Which test runner should the next video cover?"). Treat criticism as a bug report.
- **Capture.** Line one of the description and the pinned comment carry the install command and one tagged link, because, to the author's knowledge, Analytics does not report clicks on description links ([analytics and attribution](../../08-measurement/02-analytics-attribution-and-tooling.md)). The end screen points to the next video. Email capture happens on the landing page ([website and landing page](../../03-assets/01-website-and-landing-page.md)).
- **Reuse.** Embed the walkthrough in the quickstart, show the film from the README ([README](../../03-assets/03-github-repo-and-readme.md)), publish the transcript as an article and cut Shorts.
- **Embed with care.** Load the player on click so it does not slow the page, and do not count on autoplay: to the author's knowledge, autoplayed embeds do not count as views.
- **Maintain.** YouTube does not let you replace the file behind a URL. When the interface changes, publish a new video and update the old one's title, pinned comment, description and end screen to point to it. Do not delete a video that ranks.

## Metrics and realistic expectations

| Metric in YouTube Analytics | What it tells you | If it is weak |
|---|---|---|
| Impressions | Whether YouTube is showing the video at all | Normal for a new channel: tighten the query match, send outside traffic, wait |
| Impressions click-through rate | Whether title and thumbnail earn the click. YouTube's help pages say half of all channels and videos fall between 2% and 10%. Compare with your own earlier videos: the rate falls naturally as a video reaches people beyond your core audience. | Change the thumbnail first, then the title; give each change a week (heuristic) |
| Viewers still watching at 30 s | Whether the opening confirms the promise | Re-cut the opening; show the result sooner |
| Average view duration, percentage viewed, retention graph | Whether the video holds, and where it loses people | Cut at each dip; split a video that covers two topics |
| Traffic sources and search terms | Which surface works and which queries find you | Make the next video for a query that already finds you |
| Tagged clicks, installs, signups | Whether views become adoption | Move the install command and link higher; say the next step aloud |

What to expect (heuristic unless marked):

- **Launch film on a new channel:** views track what other channels send. A Hacker News front page delivers roughly 1,000 to 30,000 visitors in 24–48 hours ([hacker-news.md](../launch-platforms/hacker-news.md)), and only a minority press play on an embed, so ending launch week with views in the hundreds to low thousands is a normal, good result (inference).
- **First tutorials:** tens to a few hundred views each in the first month. A well-matched tutorial with weak competition keeps collecting views for years, and a few videos usually end up producing most of a channel's total.
- **Subscribers:** dozens, not thousands, from a first launch. The library is the asset; the count is a by-product.
- **Recommendations:** most videos from small channels are never widely recommended. The developer-tool videos you remember came from channels with years of uploads (survivorship bias).
- **Creators:** one dedicated video on an established channel in your niche commonly brings more qualified viewers than everything on your own channel that year.
- **When to judge:** at 90 days and eight to ten videos, not after one.

## Mistakes that kill it

- One launch film and nothing after it.
- Titles built on a product name nobody has heard yet.
- Logo animations, greetings and "before we start" ahead of the result.
- A Premiere countdown when launch traffic wants the video now.
- Unreadable screen text or poor sound.
- Uploading minutes before T0: low-resolution processing, no captions, untested embed.
- Leaving verification and feature access until launch week.
- Unlicensed music, which invites Content ID claims. Use YouTube's Audio Library or licensed tracks.
- Buying views or subscribers, sub-for-sub schemes and undisclosed paid reviews: against YouTube's fake-engagement and paid-promotion rules, and useless against systems that measure watching.
- Deleting and re-uploading a video that ranks, to fix a small error.

## Advanced / Tier M–L tactics

- **Test systematically.** Where Studio offers "Test & compare", run thumbnail variants (and titles, if your channel has that option) on every video and keep a log of what wins.
- **Translate.** Captions in your top languages, translated titles and descriptions, and multi-language audio or automatic dubbing where your channel has it ([global and regional channels](../international/global-and-regional-channels.md)).
- **Seed with paid distribution.** Promote in YouTube Studio or video campaigns in Google Ads can put the film in front of defined audiences. Treat paid views as reach, never as proof ([paid advertising](../amplification/paid-advertising-and-sponsorships.md)).
- **Run the launch as a live event (Tier L).** A rehearsed keynote stream; within the hour, the replay with chapters, a recap under ten minutes and one short video per feature. The per-feature videos do the long-term work (heuristic).
- **Build a creator programme.** An early-access list for every release, multi-video agreements and the right to run a creator's video as an ad.
- **Put video in the docs.** One short video per key task, owned by whoever owns the docs and re-recorded at each major release.
- **Publish every talk.** Make sure conference recordings reach YouTube with a searchable title ([events and talks](../amplification/events-conferences-and-talks.md)).

## Related

- [short-form-video.md](short-form-video.md) — Shorts, TikTok and Reels: formats, hooks, cadence.
- [influencers-and-creators.md](../amplification/influencers-and-creators.md) — finding, pitching, paying and contracting creators.
- [02-launch-video-and-demos.md](../../03-assets/02-launch-video-and-demos.md) and [launch-video-script.md](../../11-templates/launch-video-script.md) — producing and scripting the film.
- [seo-and-content-marketing.md](../amplification/seo-and-content-marketing.md) — keyword research and evergreen content beyond video.
- [ai-and-llm-discovery.md](../developer-ecosystem/ai-and-llm-discovery.md) — how AI answer engines find and cite you.
- [x-twitter.md](x-twitter.md) and [linkedin.md](linkedin.md) — native video on those platforms.
- [01-master-timeline.md](../../05-launch-execution/01-master-timeline.md) — where video sits in the calendar.
- [01-converting-spikes-into-compounding-assets.md](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md) — turning launch attention into evergreen assets.
- [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md) — whether YouTube belongs in your stack at all.

## Sources and verification

This file was written from the author's knowledge on 2026-11-28, without web verification.

**Repository files relied on**

- [hacker-news.md](../launch-platforms/hacker-news.md) — the range of visitors from a front-page run, used for the launch-week view estimate.
- [x-twitter.md](x-twitter.md) — native demo video as part of the launch post.
- [01-master-timeline.md](../../05-launch-execution/01-master-timeline.md) — lock order (scope at T-21, code at T-7) and creator lead times (T-45 to T-30).

**Canonical references named in the text**

- [How YouTube Works](https://www.youtube.com/howyoutubeworks/) — YouTube's own account of search (relevance, engagement, quality) and recommendations.
- [YouTube Help](https://support.google.com/youtube/) — discovery and performance FAQs, impressions and click-through rate, audience retention, tags, chapters, feature access, Premieres, live streaming, Shorts, end screens, Partner Program, paid-promotion and altered-content declarations.
- [YouTube Blog](https://blog.youtube/) — the 2021 post "On YouTube's recommendation system", which lists the signals named above, and product announcements.
- [YouTube Studio](https://studio.youtube.com/) — Settings → Channel → Feature eligibility shows what your own channel can do today.
- Creator Insider — YouTube's staff-run channel for creators.
- The University of Massachusetts Amherst random-sample study of YouTube (McGrady, Zuckerman and colleagues, 2023) and its TubeStats dashboard.
- US Federal Trade Commission, Endorsement Guides — [ftc.gov](https://www.ftc.gov/).
- Tools named: [Google Trends](https://trends.google.com/), [OBS Studio](https://obsproject.com/).

**Verify before relying on them**

- Every row of "Limits and gates": character limits, the 15-minute and 12-hour or 256 GB limits, thumbnail size, chapter rules, the 3-minute Shorts limit, end-screen timing, live-streaming activation and the phone-app subscriber minimum, Premiere extras and Partner Program thresholds.
- That clickable description links and pinned comments require advanced features, and how advanced features are granted in your country.
- That links in Shorts descriptions and comments are still not clickable and that the "related video" link still exists.
- YouTube's statements on search, recommendation signals, tags, video length, subscriber count, organising channels by audience, and changing titles or thumbnails after publishing.
- The 2%–10% range for impressions click-through rate; that Analytics has no report for description-link clicks; that autoplayed embeds do not count as views.
- Availability on your channel of Test & compare (thumbnails and titles), automatic dubbing, multi-language audio and Promote.
- The median-views figure from the University of Massachusetts Amherst study, quoted from memory.
- That the channels named as examples still publish in the formats described.
- Disclosure law in your jurisdiction; nothing here is legal advice.
- Every "(heuristic)" and "(inference)" label marks practitioner judgment or the author's reasoning, not a platform rule.
