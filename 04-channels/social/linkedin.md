# LinkedIn

> **Phase:** P1–P4 · **Outcomes:** O1, O2, O4, O7, O9 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **Launch through people, not the logo.** The founder publishes the launch post; the company page and colleagues follow with their own. In a November 2026 dataset of 5,654 B2B posts, posts by people drew a median of 92 engagements against 37 for company pages, although under 5,000 followers the two were about equal ([traxy](https://traxy.ai/blog/linkedin-people-vs-company-page-engagement)).
- **The feed matches your words to a reader's professional context.** LinkedIn's engineers describe retrieval that embeds a post's text, title and video transcript and matches it to members' profiles and engagement histories, then a sequential model that predicts long dwell, likes, comments and shares ([March 2026](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed), [November 2026](https://www.linkedin.com/blog/engineering/feed/profile-relevance-boosting-feed-relevance-with-llms-at-linkedin)). Say who the post is for and what it is about in plain words, and make your profile say the same.
- **Strangers see a post only after a stranger reacts.** One out-of-network source requires "a single viral action (like, comment, or share) from an unconnected member" before it recommends a post. Line one must make sense to someone who has never heard of you.
- **Put the launch link in the post, once.** LinkedIn has not confirmed a link penalty. Independent datasets put the reach cost of one link between about 16% and 36%, borne mostly by company pages, and the first-comment workaround now backfires: one study reports link comments hidden under the default sort in up to 80% of cases and 5.2 times worse conversion.
- **Pods, auto-comment tools and outreach bots are banned and throttled.** LinkedIn says it limits the reach of "engagement pods and automated comments", hides detected automated comments and restricts accounts. Giveaways are not allowed on the platform.
- **Expect less reach than online advice promises.** The largest independent study reports reach down 60% in two years for active creators, and vendor datasets show median posts reaching hundreds of people.
- **Capture off-platform.** Send readers to a page with email capture; treat a LinkedIn newsletter as a useful second list you do not own; put ad budget behind the founder's post (Thought Leader Ads) only after it has worked organically.

## Scorecard

*Editorial judgment, not measurement.*

| Dimension | Assessment |
|---|---|
| Allocators | Ranking algorithm (network plus suggested posts) · social graph (connections, colleagues, commenters) · owned audience (followers, newsletter subscribers) · paid placement (Sponsored Content, Thought Leader Ads) |
| Class | Owned + Earned + Paid; Borrowed through employees, customers and partners |
| Spike or compounding | Slow spike: a post is mostly spent within a few days (heuristic). Profile, followers and newsletter compound. |
| Impact (1–5) | 4–5 for B2B SaaS, enterprise, services and funded startups; 2–3 for developer tools bought by engineering leaders; 1 for consumer products and tools adopted bottom-up by individual developers |
| Effort (1–5) | 2 per post; 3–4 for the 60+ days of founder presence that make the launch post land |
| Cost | $0 organic; ads from a $10 daily minimum, realistically far more |
| Time-to-result | Hours to days for reach; weeks to months for pipeline |
| Best for | Products with a business buyer, founder-led B2B, hiring and partnership announcements, funding news |
| Poor fit | Anonymous or brand-only launches; audiences that do not use LinkedIn for work; anything that needs a click-heavy spike on one day (see [x-twitter.md](x-twitter.md) and [Hacker News](../launch-platforms/hacker-news.md)) |

## How it really works

Everything here is "as of Nov 2026".

### The evidence and its limits

LinkedIn publishes no ranking code and no weights, so the evidence is thinner than for X. Primary sources are two engineering posts ([12 March 2026](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed), [9 November 2026](https://www.linkedin.com/blog/engineering/feed/profile-relevance-boosting-feed-relevance-with-llms-at-linkedin)), a newsroom statement on inauthentic engagement ([13 March 2026](https://news.linkedin.com/2026/authentic-content-and-conversations)) and the policies. Every reach percentage below comes from independent practitioner or vendor datasets that measure correlation on samples they do not publish. The best known, Richard van der Blom's annual report, is produced by a researcher who, by his interviewer's account, has been "targeted by LinkedIn's legal team" and banned from the platform ([Creator Science](https://creatorscience.com/podcast/richard-van-der-blom-2/)). Treat the percentages as estimates.

One label to ignore: "360Brew". It comes from a paper describing a "research pre-production model", which its authors have since withdrawn ([arXiv 2501.16450](https://arxiv.org/abs/2501.16450)); neither engineering post about the production feed uses the name. Advice about "what 360Brew wants" is speculation.

### Retrieval: which posts are considered

- The feed balances "content from your network, who you follow, and the LinkedIn Economic Graph more broadly (i.e. suggested content)" ([March 2026](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed)).
- Each post becomes a text prompt containing "format, author information (name, headline, company, industry), engagement counts, article metadata, and post text". Each member becomes "profile information, skills, work history, education" plus the "sequence of posts they've previously engaged with" ([March 2026](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed)).
- A newer source, Profile Relevance, embeds "post text, titles, and transcripts, enhanced with author metadata such as location" and is evaluated on fit across "topic, location, job title, company, industry, seniority, and education". Member and author country names are added so that members "are more likely to see contents that reflect their local professional context" ([November 2026](https://www.linkedin.com/blog/engineering/feed/profile-relevance-boosting-feed-relevance-with-llms-at-linkedin)).
- Popularity counts. LinkedIn calls item popularity "such a strong relevance signal" and encodes it, with "engagement rates, recency signals, affinity scores", in percentile buckets that are refreshed "within minutes" as a post gains engagement ([March 2026](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed)).
- A threshold for strangers. Profile Relevance content "must have received a single viral action (like, comment, or share) from an unconnected member before being recommended". LinkedIn reports a "-18.8% reduction in hide rate" from this source and says "compelling posts can reach relevant audiences beyond their immediate network" ([November 2026](https://www.linkedin.com/blog/engineering/feed/profile-relevance-boosting-feed-relevance-with-llms-at-linkedin)).

### Ranking: what order they appear in

A "Generative Recommender" reads "more than a thousand of your historical interactions" and predicts "passive tasks (click, skip, long-dwell) and active tasks (like, comment, share)". Count and affinity features capture "the viewer's affinity to other actors". LinkedIn says it audits the models so that "posts from different creators compete on equal footing" and that ranking uses "never demographic attributes" ([March 2026](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed)).

### What follows for a launch (inference)

1. Name the audience and the topic in the first lines of the post and in the first spoken sentences of a video. Text, titles and transcripts are what gets matched.
2. Make your headline, About, skills and role descriptions use the vocabulary of your posts. Your headline, company and industry travel with every post you publish.
3. Keep your profile location accurate. If your buyers are in one country, expect more of your reach there.
4. Earn long dwell: a post worth reading to the end, a document worth paging through, a video worth finishing.
5. Earn real comments from people who usually engage with you (affinity) and at least one reaction from outside your network (the threshold above).
6. Stay on topic. The model reads histories as sequences: yours as an author and each reader's.

### Reach, cadence and length (independent data)

- **Reach is down.** Van der Blom's 2026 report covers 1.3 million posts from 50,000 creators and finds reach "down 60% for active creators over the last two years", alongside a shift from a relationship graph to an interest graph ([Creator Science](https://creatorscience.com/podcast/richard-van-der-blom-2/)).
- **Feed composition.** As summarised by one consultant from that research, about 31% of the average feed comes from first-degree connections, roughly 25% from second and third-degree connections and around 10% from Suggested Posts ([Melanie Goodman](https://melaniegoodmanlinkedinconsultant.substack.com/p/linkedin-algorithm-2026-reach-topic-authority)).
- **Cadence.** The same research puts the optimum at two to four posts a week, down from five or six, and reports a 26% drop in average reach per post for daily posting ([Creator Science](https://creatorscience.com/podcast/richard-van-der-blom-2/), [Melanie Goodman](https://melaniegoodmanlinkedinconsultant.substack.com/p/linkedin-algorithm-2026-reach-topic-authority)).
- **Length matters little.** AuthoredUp compared each of 709,195 posts with its own author's usual reach: differences between lengths shrink to "a few percent", text posts do best around 1,200 to 1,500 characters, and text-only posts under 400 characters land about 14% below the author's norm ([AuthoredUp](https://authoredup.com/blog/linkedin-character-limit)).
- **Hashtags.** Reported guidance is zero to three; posts without hashtags are said to outperform by 5 to 10% ([Melanie Goodman](https://melaniegoodmanlinkedinconsultant.substack.com/p/linkedin-algorithm-2026-reach-topic-authority)).

### People versus company pages

- In traxy's data (5,654 posts, 204 B2B accounts, 1 August to 10 November 2026) people drew a median of 92 reactions, comments and reposts per post against 37 for pages, and 17 comments against 3. Under 5,000 followers the two were about equal; at 20,000 to 100,000 followers people drew 121.5 against 31.5 ([traxy](https://traxy.ai/blog/linkedin-people-vs-company-page-engagement)).
- The often-quoted "employees get 8x more engagement" traces to a 2014 webinar recap; LinkedIn's own published figure is 2x ([traxy](https://traxy.ai/blog/linkedin-people-vs-company-page-engagement)). Plan on a modest multiple and on reaching different networks, not on magic.
- The page still matters: it is the sponsor identity for ads, the thing colleagues' profiles link to, and where buyers check that you are real.

### Links

- **LinkedIn's position.** "LinkedIn has never confirmed a deliberate downranking mechanism for outbound links, so this is an observed correlation across large samples" ([Ordinal](https://www.tryordinal.com/blog/linkedin-link-penalty-study)).
- **Measured gaps.** Van der Blom, on close to 300,000 posts from March to June 2026: one external link costs 16% of reach (18.8% in April), a second or third link brings it to about 7% below baseline, and more than that to 24% below ([van der Blom, 26 July 2026](https://www.linkedin.com/pulse/67-link-penalty-just-changed-most-people-missed-richard-van-der-blom-9iese)). LinkPost, on 358,021 posts of mixed account types: a median of 448 impressions with a link against 705 without, which it calls "an observational correlation, not a confirmed direct penalty" ([LinkPost](https://www.linkpost.gg/en/blog/liens-externes-portee-linkedin)). Ordinal reports 26.5% overall and says company pages absorb the loss "while personal profiles show almost none" ([Ordinal](https://www.tryordinal.com/blog/linkedin-link-penalty-study)).
- **The first-comment workaround.** Van der Blom reports that LinkedIn "now actively hides comments that contain links, from everyone except the author", in up to 80% of cases under the default relevance sort, and that "a link placed in the original post now converts 5.2 times better than the same link dropped in the comments". Adding the link by editing later "doesn't reliably preserve performance" ([van der Blom](https://www.linkedin.com/pulse/67-link-penalty-just-changed-most-people-missed-richard-van-der-blom-9iese)).
- **Rule.** For a launch post from a personal profile, put one link in the post: you give up perhaps a sixth of reach to keep the conversions. For awareness posts where no click is needed, go native (video, document, text) and leave the link out. From a company page, assume the cost is higher.

### Pods, automation and incentives

- **Pods.** LinkedIn: "an engagement pod, which is a coordinated group of people that like, comment and share posts to attempt to boost visibility and virality ... is not allowed on LinkedIn". It reports removing groups showing pod behaviour and warning members "of possible account restrictions and removals from LinkedIn programs, including Top Voices" ([LinkedIn newsroom](https://news.linkedin.com/2026/authentic-content-and-conversations)).
- **Automated comments.** Comments posted "using a browser extension, script, or third party tool ... aren't allowed". LinkedIn may "not show detected automated comments in the 'Most Relevant' comments and sometimes not show them outside the commenter's network" and may "restrict a member's ability to use LinkedIn" ([LinkedIn newsroom](https://news.linkedin.com/2026/authentic-content-and-conversations)). Van der Blom says about 80% of the comments he gets in the first five minutes are AI-written ([Creator Science](https://creatorscience.com/podcast/richard-van-der-blom-2/)); do not add to that pile.
- **Tools.** The User Agreement forbids using "bots or other unauthorized automated methods to ... add or download contacts, send or redirect messages, create, comment on, like, share, or re-share posts, or otherwise drive inauthentic engagement" ([User Agreement](https://www.linkedin.com/legal/user-agreement)). LinkedIn Help adds that it does not permit "any tools or services that try to manipulate LinkedIn's content algorithms" and that users "risk having their accounts restricted or shut down" ([LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a1341387)). That covers auto-connect and auto-DM tools that some growth write-ups recommend.
- **Incentives.** "You may not use LinkedIn to hold lotteries, contests, sweepstakes, or giveaways", and endorsements made for a personal benefit need "a clear and conspicuous notice" ([Professional Community Policies](https://www.linkedin.com/legal/professional-community-policies)). Not legal advice; see [ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).
- **Clean alternative.** Tell colleagues, customers and friends the date; ask those who have used the product to write what they think, in their own words, on their own schedule. See [supporter mobilization](../../02-pre-launch/04-supporter-and-relationship-mobilization.md).

### Newsletters and events

- **Newsletters.** Any member or page can create one; LinkedIn invites your connections or followers to subscribe, and "after publishing each newsletter edition, push, in-app, and email notifications are sent to all your subscribers" ([LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a522525)). Van der Blom's research reports newsletters outperforming regular posts on reach, engagement and conversion ([Creator Science](https://creatorscience.com/podcast/richard-van-der-blom-2/)). It is the one LinkedIn format that notifies people directly, but LinkedIn holds the subscriber list (whether addresses can be exported is unverified).
- **Events and LinkedIn Live.** LinkedIn Events offers single-click registration, livestreaming through LinkedIn Live, event ads and replay ([LinkedIn Events](https://business.linkedin.com/marketing-solutions/linkedin-live)). Access requirements for LinkedIn Live are unverified here; check LinkedIn Help before you plan around it.

### Format limits

| Item | Limit | Source |
|---|---|---|
| Post text | 3,000 characters; about 210 (desktop) or 140 (mobile) show before "see more" | [AuthoredUp](https://authoredup.com/blog/linkedin-character-limit) (secondary) |
| Comment | 1,250 characters (tested March 2026) | [AuthoredUp](https://authoredup.com/blog/linkedin-character-limit) |
| Headline · About | 220 · 2,600 characters | [AuthoredUp](https://authoredup.com/blog/linkedin-character-limit) |
| Article or newsletter edition | Title 150 characters; body about 110,000 | [AuthoredUp](https://authoredup.com/blog/linkedin-character-limit) |
| Poll | Question 140 characters; option 30 | [AuthoredUp](https://authoredup.com/blog/linkedin-character-limit) |
| Document post ("carousel") | PDF, PPT, PPTX, DOC or DOCX; 100 MB; 300 pages; all pages the same size; viewers can download it as a PDF | [LinkedIn Help: documents](https://www.linkedin.com/help/linkedin/answer/a518909) |
| Images | Up to 36 megapixels; GIF up to 500 frames | [LinkedIn Help: media types](https://www.linkedin.com/help/linkedin/answer/a564109) |
| Native video | 75 KB to 5 GB; 3 seconds (2 on mobile) to 15 minutes; 256×144 to 4096×2304; aspect ratio 1:2.4 to 2.4:1; 10 to 60 fps | [LinkedIn Help: video](https://www.linkedin.com/help/linkedin/answer/a548372) |
| Ad budget | $10 a day minimum for any format; $100 lifetime minimum for a new campaign | [LinkedIn budget guide](https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget) |

Design document pages at 1080×1350; LinkedIn publishes no page dimensions, so that is convention, not a rule ([Oiti](https://www.ghostwriting-ai.com/posts/linkedin-carousel-size)).

## Before you post

- [ ] **Founder profile (Must · S/M/L).** Headline, About, skills and current role describe the problem and the buyer in the words your posts use. Location is accurate.
- [ ] **Company page (Must for M/L, Should for S).** One-line pitch, link, logo. You need it to sponsor posts and for colleagues to link to.
- [ ] **Network (Must).** For 60 days or more, connect by hand with people who match your ICP and comment on what they post. No tools.
- [ ] **Voices (Should).** Three to ten colleagues, customers or beta users who will write their own posts during launch week.
- [ ] **Assets (Must).** A native demo video with captions that states the topic and the audience in its first sentences, or a document of 8 to 12 pages. See [launch video and demos](../../03-assets/02-launch-video-and-demos.md).
- [ ] **Link and capture (Must).** One UTM-tagged link to a page with email capture ([website and landing page](../../03-assets/01-website-and-landing-page.md)).
- [ ] **Copy (Must).** A launch post of about 1,000 to 1,500 characters with the hook inside the first 140; three follow-up posts; notes for replies ([template](../../11-templates/linkedin-launch-post.md)).
- [ ] **Newsletter (Could).** Create it before launch only if you will publish at least monthly.
- [ ] **Ads (Could · M/L).** Campaign Manager access, page admin rights and a budget for Thought Leader Ads.
- [ ] **Rules check (Must).** No pod, no extension, no giveaway; incentives disclosed.

## Playbook

**P1 — T-60 to T-1 (Tier S: 20 minutes a day)**

1. **T-60: align the profile and pick two or three topics.** Everything you post and comment on stays inside them.
2. **T-60 onward: post two to four times a week about the problem, not the product.** What you measured, what failed, what you learned, what you are building and why. One idea per post.
3. **T-60 onward: comment by hand** for 15 minutes a day on posts your buyers read. Add a fact or a counter-example. Connect with the people who answer you.
4. **T-45 to T-14: build the waitlist in public.** Show the product working and invite people to the list. RB2B's founder says six months of LinkedIn posts before launch produced "a 3000 person wait list" (self-reported; see the examples below). Details: [audience building and waitlists](../../02-pre-launch/02-audience-building-and-waitlists.md).
5. **T-7: brief your voices, finish the assets, test the link.**

**P2 — T0**

6. **Publish from the founder's profile on a weekday morning in your buyers' time zone**, Tuesday to Thursday, 08:00–10:00 local (heuristic; there is no primary evidence on timing). Link in the post.
7. **Stay for the first 90 minutes** (heuristic). Answer every comment with a real reply and, where it fits, a question. LinkedIn refreshes a post's popularity signals within minutes, so early conversation is not wasted.
8. **Later that day: the company page posts its own version** with a different angle, for example what the product is and who it is for.
9. **T0 to T+3: colleagues and customers publish their own posts**, in their own words, on different days. Someone whose network does not overlap yours is how the first reaction from an unconnected member arrives (inference).

**P2–P3 — T+1 to T+7**

10. **T+2: proof post.** Real numbers, a user's words (with permission), what broke and how you fixed it.
11. **T+3 to T+7: one deeper asset.** A document that teaches the idea, or a customer story.
12. **T+3 onward (Tier M–L): sponsor the best-performing founder post** as a Thought Leader Ad.
13. **T+7: a newsletter edition** that tells the launch-week story and links to the owned asset. **Within three weeks (Tier M–L):** a live demo as a LinkedIn Event.

**P4**

14. **Keep the weekly rhythm.** Each release, customer result or lesson is a post; each one points at the owned asset ([relaunching](../../05-launch-execution/05-relaunching-and-continuous-launching.md)).

## Copy and format examples

Flakehound is **fictional**; bracketed items must be replaced with real data. On LinkedIn the reader is the engineering leader who pays for flaky tests in lost time, not the developer who enjoys the CLI. Full templates: [linkedin-launch-post.md](../../11-templates/linkedin-launch-post.md).

**Founder launch post** (about 1,000 characters; the first sentence fits inside the mobile cut-off):

```text
Your team re-ran a failed CI job this week and it passed. Nobody knows why.

That is a flaky test. On my last team they cost us hours every week, and we stopped trusting red builds.

For [N] months I have been building Flakehound: an open-source CLI that finds flaky tests, reproduces the failure on your laptop and explains the cause.

What it does today:
→ Hunts flaky tests locally or in CI (one GitHub Action step)
→ Replays the exact failing run, deterministically
→ Tells you why: ordering, timing, shared state, network

What it does not do yet: [one honest limit].

[Beta team, with permission] used it to [real, measured result].

It is free and MIT-licensed. If you lead a team that has learned to ignore red builds, try it on your worst test and tell me where it falls short:
flakehound.dev

[Native video, 45-60 s, captions on: red build -> one command -> cause printed]
```

**Hooks for this audience** (fictional examples):

| Pattern | Example |
|---|---|
| A scene the buyer recognises | "Your team re-ran a failed CI job this week and it passed. Nobody knows why." |
| A measured cost | "We checked how many of our red builds were real bugs: [N]%." |
| Customer result | "[Team] cut CI re-runs by [N]% in two weeks. Here is exactly what they changed." |
| Honest origin | "I left [company] to fix one problem: tests that fail for no reason." |
| Borrowed proof | "[Publication] wrote about [your result]. Here is what the article left out." |

**Brief for colleagues and beta users** (a request, not a script):

```text
We launch Flakehound on LinkedIn on Tuesday at 15:00 UTC from my profile. If you want to help, write your own short post later in the week about one flaky test it caught for you (or missed), in your words, and say you were a beta user. Please do not copy my text, and do not feel obliged.
```

**Document outline** (8 pages, 1080×1350): 1 the scene · 2 what it costs a team · 3 why retries hide bugs · 4 find · 5 reproduce · 6 explain · 7 proof from a named team · 8 how to try it, with the URL printed on the page.

**Proof post, T+2:**

```text
Two days after launching Flakehound: [installs] installs, [issues] issues, [teams] teams trying it in CI. The most common cause it found: [one line]. What we got wrong: [one line], fixed in [version]. Thank you to everyone who sent a failing test.
```

**Real founder posts to study.** Both pages were fetched on 2026-11-28; dates are decoded from the post IDs. Neither is a day-one announcement: they are the proof and milestone posts that do the selling on LinkedIn. I could not verify any day-one launch post first-hand.

| Post | Sent (UTC) | First lines | What to steal |
|---|---|---|---|
| [Grant Lee, Gamma](https://www.linkedin.com/posts/grantslee_the-new-york-times-profiled-a-start-up-with-activity-7323361186639421440-1r6Y) | 2025-04-30 15:02 | "The New York Times profiled a start-up with 28 employees serving nearly 50 million users. That company is us." | Outside proof in line one, then a point of view. The page showed 6,886 reactions and 743 comments. This is the Amplify step of the cascade done well. |
| [Adam Robinson, RB2B](https://www.linkedin.com/posts/retentionadam_i-just-bootstrapped-rb2b-to-5m-arr-in-13mo-activity-7307841472014233601-_wTA/) | 2025-03-18 19:13 | "I just bootstrapped RB2B to $5m ARR in 13mo with 5 people." | Radical specificity and a numbered playbook. In it he says six months of LinkedIn posts before launch built "a 3000 person wait list". All figures are self-reported. |

Caveats: both founders already had audiences, and RB2B's founder mentions cutting paid marketing of "$100k/mo", so organic posts were not the only input. He launched RB2B in March 2024 and was repeating the waitlist-then-launch pattern for a new product in October 2026 ([RB2B newsletter](https://newsletter.rb2b.com/authors/adam-robinson)). One third-party account of his method recommends automating connection requests with a tool ([Nail It and Scale It](https://nailitandscaleit.substack.com/p/adam-robinsons-brilliant-bootstrapped)); that breaks the rules quoted above, so do the connecting by hand.

## After you post

1. **Reply to every comment for three days.** Real answers; a follow-up question where it is natural.
2. **Connect by hand with commenters who match your ICP.** Message only people who asked for something.
3. **Capture.** The link in the post leads to a page with email capture. Pin the launch post in your profile's Featured section and update your headline. Invite readers to the newsletter if you run one, and keep pointing to your own list ([email and owned audience](../amplification/email-and-owned-audience.md)).
4. **Feed the cascade.** Screenshots of real reactions from recognised people become proof for your site, your next post and other channels ([converting spikes into compounding assets](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).
5. **Record.** Sessions and signups by UTM, demo requests, qualified conversations started ([analytics and attribution](../../08-measurement/02-analytics-attribution-and-tooling.md)).

## Metrics and realistic expectations

- **Measure in this order:** signups, demo requests and conversations attributed to LinkedIn; comments and connection requests from people with the right job titles; followers and newsletter subscribers who match your ICP; link clicks; impressions last.
- **Base rates.** Across 358,021 posts collected by one tool vendor, the median post without a link got 705 impressions and with a link 448 ([LinkPost](https://www.linkpost.gg/en/blog/liens-externes-portee-linkedin)). Among 204 tracked B2B accounts, the median post by a person got 92 engagements ([traxy](https://traxy.ai/blog/linkedin-people-vs-company-page-engagement)). Both samples lean towards active accounts, so a first-time poster should expect less (inference).
- **Trend.** Reach for active creators is reported down 60% over two years ([Creator Science](https://creatorscience.com/podcast/richard-van-der-blom-2/)). Advice and screenshots from 2023–2024 overstate what you will get.
- **Paid benchmarks.** Median CPM $36.23 and CPC $4.19 across more than 1,000 accounts, with US-targeted CPM at $84.21 (Kiin 2026, reported by [Balistro](https://www.balistro.com/benchmarks/linkedin-ads-cost)). Thought Leader Ads: median CTR 2.68% against 0.42% for single-image ads and CPC $2.29 against $13.23, from 2,828 ads by 211 companies (ZenABM 2026, reported by [HeySid](https://www.heysid.com/resources/linkedin-thought-leader-ads-costs-and-benchmarks)).
- **Honest expectation (heuristic).** A good launch post from a founder with a few thousand relevant connections reaches thousands of the right people and starts a handful of real conversations. That is a strong result for B2B and a poor one if you were hoping for a traffic spike.
- **Survivorship.** The posts in the table above are outliers from founders with years of audience-building behind them.

## Mistakes that kill it

- Announcing only from the company page.
- Press-release voice: "We are thrilled to announce" followed by adjectives.
- Hiding the link in the first comment, or adding it by editing later.
- Joining a pod, installing an auto-comment extension or running connection and DM automation.
- "Comment LINK and I'll send it": it gates the capture step behind a message you cannot send at scale without prohibited automation, and it reads as bait (heuristic).
- Giveaways and contests, which the policies forbid.
- Colleagues pasting the same text or all reposting in the same minute.
- A profile that describes a different person from the one writing the posts.
- Posting daily during launch week instead of two to four strong posts.
- A wall of hashtags or tags of people who were not involved.
- A post for developers on a network where your reader is their manager.
- No capture: followers and newsletter subscribers are LinkedIn's, the email list is yours.

## Advanced / Tier M–L tactics

- **Thought Leader Ads (Tier M–L).** They "promote eligible posts from LinkedIn members" while "the post keeps the member's name, profile photo, and original voice, with your brand shown as the sponsor". To sponsor a colleague's post, create a campaign "with a brand awareness, engagement, or video views objective", choose single image or video as the format and pick the post; other members must approve a sponsorship request ([LinkedIn: Thought Leader Ads](https://business.linkedin.com/advertise/ads/sponsored-content/thought-leader-ads)). The format has been open to posts from any member since March 2024 (reported by [HeySid](https://www.heysid.com/resources/linkedin-thought-leader-ads-costs-and-benchmarks)). Sponsor a post that has already earned comments organically, target by job title and company list, and judge it on conversations and pipeline, not CPC. A common working range is $1,500 to $3,000 a month (reported by HeySid). Full treatment: [paid advertising and sponsorships](../amplification/paid-advertising-and-sponsorships.md).
- **Employee advocacy (Tier M–L).** Opt-in only. Give colleagues facts, assets and the date, never text to paste. Ask each to write about the part they built or sold. Their employer is visible on their profile; customers and partners with any incentive must say so.
- **Creator partnerships (Tier L).** LinkedIn's Creator Marketplace tools for finding and sponsoring creators are in beta with limited availability ([LinkedIn: Thought Leader Ads](https://business.linkedin.com/advertise/ads/sponsored-content/thought-leader-ads)). Disclosure rules apply. Method: [influencers and creators](../amplification/influencers-and-creators.md).
- **Launch event (Tier M–L).** A LinkedIn Event with a live demo two to three weeks after launch gives a second moment, a registration list inside LinkedIn and a replay to sponsor. See [events, conferences and talks](../amplification/events-conferences-and-talks.md).
- **Newsletter as launch log (Tier S–M).** Monthly editions that report progress give every release a notified audience.
- **Page verification (Tier M–L).** LinkedIn has enabled page verification "for all companies with a Premium Company Page subscription" ([LinkedIn newsroom](https://news.linkedin.com/2026/authentic-content-and-conversations)); consider it if impersonation or trust is a concern.
- **Funding and partnership news.** LinkedIn is where investors, partners and candidates will look for it; pair the announcement with [fundraising and investor attention](../../07-monetization-and-funding/03-fundraising-and-investor-attention.md).

## Related

- [Channel map and prioritization](../00-channel-map-and-prioritization.md)
- [X (Twitter)](x-twitter.md) · [YouTube](youtube.md) · [Short-form video](short-form-video.md) · [Bluesky, Mastodon and Threads](bluesky-mastodon-threads.md)
- [Audience, ICP and beachhead](../../01-foundations/04-audience-icp-and-beachhead.md) · [Positioning, narrative and messaging](../../01-foundations/05-positioning-narrative-and-messaging.md)
- [Audience building and waitlists](../../02-pre-launch/02-audience-building-and-waitlists.md) · [Supporter and relationship mobilization](../../02-pre-launch/04-supporter-and-relationship-mobilization.md)
- [Paid advertising and sponsorships](../amplification/paid-advertising-and-sponsorships.md) · [Email and owned audience](../amplification/email-and-owned-audience.md)
- [Launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md)
- Scenarios: [indie SaaS](../../09-scenarios/02-indie-saas-or-bootstrapped-product.md) · [VC-backed startup](../../09-scenarios/03-vc-backed-startup.md) · [enterprise B2B](../../09-scenarios/08-enterprise-b2b-or-large-company.md)
- [Case studies: startups and SaaS](../../10-case-studies/02-startups-and-saas.md)
- [LinkedIn launch post template](../../11-templates/linkedin-launch-post.md) · [Supporter mobilization messages](../../11-templates/supporter-mobilization-messages.md)
- [Anti-patterns and myths](../../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md) · [Ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources

- [LinkedIn Engineering: Engineering the next generation of LinkedIn's Feed (12 Mar 2026)](https://www.linkedin.com/blog/engineering/feed/engineering-the-next-generation-of-linkedins-feed) — retrieval prompts, popularity and recency signals, sequential ranking model, predicted actions, fairness audits.
- [LinkedIn Engineering: Profile Relevance (9 Nov 2026)](https://www.linkedin.com/blog/engineering/feed/profile-relevance-boosting-feed-relevance-with-llms-at-linkedin) — out-of-network retrieval from profile and post text, match dimensions, country matching, the one-engagement threshold, measured results.
- [LinkedIn newsroom: authentic content and conversations (13 Mar 2026)](https://news.linkedin.com/2026/authentic-content-and-conversations) — engagement pods, automated comments, enforcement, verification.
- [LinkedIn User Agreement](https://www.linkedin.com/legal/user-agreement) — prohibition on bots and automated engagement.
- [LinkedIn Help: prohibited software and extensions](https://www.linkedin.com/help/linkedin/answer/a1341387) — tools that automate activity or manipulate the algorithm; account risk.
- [LinkedIn Professional Community Policies](https://www.linkedin.com/legal/professional-community-policies) — no contests or giveaways; disclosure of incentives.
- [LinkedIn Help: LinkedIn Newsletters](https://www.linkedin.com/help/linkedin/answer/a522525) — who can create one; subscriber invitations and notifications.
- [LinkedIn Help: upload and share documents](https://www.linkedin.com/help/linkedin/answer/a518909) — document post file types, size and page limits.
- [LinkedIn Help: media file types supported](https://www.linkedin.com/help/linkedin/answer/a564109) — image and GIF limits.
- [LinkedIn Help: video sharing troubleshooting](https://www.linkedin.com/help/linkedin/answer/a548372) — native video size, duration, resolution and frame rate.
- [LinkedIn: Thought Leader Ads](https://business.linkedin.com/advertise/ads/sponsored-content/thought-leader-ads) — how the format works, eligible posts, objectives, Creator Marketplace beta.
- [LinkedIn: campaign budgets](https://business.linkedin.com/advertise/ads/best-practices/maximize-your-budget) — $10 daily and $100 lifetime minimums.
- [LinkedIn Events](https://business.linkedin.com/marketing-solutions/linkedin-live) — registration, LinkedIn Live, event ads, replay.
- [arXiv 2501.16450: 360Brew](https://arxiv.org/abs/2501.16450) — research pre-production model; paper withdrawn.
- [Creator Science podcast with Richard van der Blom (2 Jun 2026)](https://creatorscience.com/podcast/richard-van-der-blom-2/) — 2026 Algorithm Insights headline findings; his dispute with LinkedIn.
- [Richard van der Blom: The Link Penalty Just Changed (26 Jul 2026)](https://www.linkedin.com/pulse/67-link-penalty-just-changed-most-people-missed-richard-van-der-blom-9iese) — link reach costs, hidden link comments, conversion gap.
- [LinkPost: external links and reach (12 Jul 2026)](https://www.linkpost.gg/en/blog/liens-externes-portee-linkedin) — 358,021-post comparison and median impressions.
- [Ordinal: LinkedIn link penalty studies compared](https://www.tryordinal.com/blog/linkedin-link-penalty-study) — no confirmation from LinkedIn; company pages versus personal profiles.
- [Melanie Goodman: LinkedIn algorithm 2026 (7 May 2026)](https://melaniegoodmanlinkedinconsultant.substack.com/p/linkedin-algorithm-2026-reach-topic-authority) — feed composition, cadence and hashtag figures (secondary summary).
- [AuthoredUp: LinkedIn character limits](https://authoredup.com/blog/linkedin-character-limit) — character limits, "see more" cut-offs, post-length analysis.
- [Oiti: LinkedIn carousel size](https://www.ghostwriting-ai.com/posts/linkedin-carousel-size) — page-size convention for document posts (secondary).
- [traxy: people versus company pages (26 Nov 2026)](https://traxy.ai/blog/linkedin-people-vs-company-page-engagement) — engagement by account type and size; origin of the "8x" claim.
- [HeySid: Thought Leader Ads costs and benchmarks](https://www.heysid.com/resources/linkedin-thought-leader-ads-costs-and-benchmarks) — ZenABM 2026 benchmarks, March 2024 expansion, budget range (secondary).
- [Balistro: LinkedIn ads cost 2026](https://www.balistro.com/benchmarks/linkedin-ads-cost) — Kiin 2026 CPM and CPC medians (secondary).
- [Grant Lee, LinkedIn post (30 Apr 2025)](https://www.linkedin.com/posts/grantslee_the-new-york-times-profiled-a-start-up-with-activity-7323361186639421440-1r6Y) — example founder post and its public counts.
- [Adam Robinson, LinkedIn post (18 Mar 2025)](https://www.linkedin.com/posts/retentionadam_i-just-bootstrapped-rb2b-to-5m-arr-in-13mo-activity-7307841472014233601-_wTA/) — example founder post; self-reported waitlist and revenue.
- [RB2B newsletter: Adam Robinson](https://newsletter.rb2b.com/authors/adam-robinson) — RB2B launch date; 2026 relaunch pattern.
- [Nail It and Scale It: Adam Robinson's playbook](https://nailitandscaleit.substack.com/p/adam-robinsons-brilliant-bootstrapped) — third-party account of the method, including the automation it suggests (which LinkedIn prohibits).
