# X (Twitter)

> **Phase:** P1–P4 (spike in P2) · **Outcomes:** O1, O2, O3, O6, O7 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **X is a 48-hour spike with a 2-hour audition.** X's published ranking code drops posts older than 48 hours from For You, and its lift for low-impression posts covers only original posts under 2 hours old, with fewer than 200 home-timeline views, from authors with at most 50,000 followers ([README](https://github.com/xai-org/x-algorithm), [`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs)). Be at the keyboard for those two hours.
- **Ranking is a weighted sum of predicted actions per viewer.** As read on 2026-11-28, the largest positive weights sit on a predicted copy-link share (20), reply (5, or 20 when author and viewer follow each other), quote (5), DM share (5) and follow (4); a like is 0.708. Predicted report (−234), mute (−58.8), "not interested" (−53.07) and block (−31.2) pull the other way. Write for replies and private shares from the right people, and never bait the wrong ones.
- **Put the link in the launch post.** In July 2026 X's head of product said links no longer need to go in replies and Elon Musk added that X has not penalised link posts "for over a year"; the published weights include a positive term for predicted link opens and no link penalty; a 28,124-post vendor dataset found no impression gap. One model-based analysis disagrees, so make the post work without the click.
- **Make post 1 complete:** hook line, 20–60 s native demo video, install command, link. Thread replies and plain reposts are discounted or filtered for people who do not follow the poster, so the thread serves readers who click in.
- **Relationships are the lever; tricks are not.** Since July 2026 original posts from mutual follows carry extra reply weight. X shut Communities down (announced 23 April 2026, final date 30 May 2026). X states that engagement after navigating straight to a post "has no ranking impact", and automated likes, follows, quotes and unsolicited replies are gone from the self-serve API.
- **Capture in the same session:** one destination, a landing page with install, star and email capture, a pinned post, and a hand-written reply to every commenter.
- **Honest odds:** in one 2026 vendor dataset the median post got about 50 impressions. Without an existing audience or allies, expect a quiet launch on X and plan it as a supporting channel.

## Scorecard

*Editorial judgment, not measurement.*

| Dimension | Assessment |
|---|---|
| Allocators | Ranking algorithm (For You) · social graph and dark social (mutual follows, quotes, DMs, copied links) · owned audience (followers) · paid placement (optional) |
| Class | Owned + Earned; Paid optional |
| Spike or compounding | Spike: 48 hours per post. The follower graph and your reputation compound slowly. |
| Impact (1–5) | 4 for AI, developer tools, startups, crypto and research with a visual result; 2 for most other categories |
| Effort (1–5) | 2 on launch day; 4 for the 60–90 days of presence that make launch day work |
| Cost | $0 organic. Optional: X Premium, video production, ads |
| Time-to-result | Minutes to 48 hours |
| Best for | Solo developers, AI labs, VC-backed startups, researchers, anyone whose peers, press and investors already post there |
| Poor fit | Buyers who are not on X (most non-tech B2B, local, many consumer niches: see [linkedin.md](linkedin.md) and [short-form-video.md](short-form-video.md)); accounts created for the launch; products with nothing to show in 30 seconds |

## How it really works

Everything here is "as of Nov 2026" and comes from X's own code and statements unless labelled otherwise.

### The evidence and its limits

X publishes the code behind the For You feed at [xai-org/x-algorithm](https://github.com/xai-org/x-algorithm). The 13 August 2026 release added the scoring weights and the visibility-filtering systems. X says it runs "cron scripts that set the defaults in this repository's code to be the primary production values" and aims for experiments at "10% or more" of traffic to be visible there ([README](https://github.com/xai-org/x-algorithm)). Three limits: Grok classifier prompts and some spam rules are withheld; every number below was read on 2026-11-28 and can change without announcement; the repository covers For You only, not search, trends, the order of replies under a post, or ads.

### The pipeline

1. **Candidates.** In-network: recent posts from accounts the viewer follows. Out-of-network: a retrieval model, cluster similarity and a shared list of popular recent posts ([README](https://github.com/xai-org/x-algorithm)). Retrieval has no per-user ID embedding; "the user is represented by what they interacted with" ([`phoenix/README.md`](https://github.com/xai-org/x-algorithm/blob/main/phoenix/README.md)). Staying on one topic, and engaging with the people in it, is what makes you retrievable for strangers who engage with that topic (inference).
2. **Filters before scoring.** Among others: posts older than 48 hours, posts the viewer has already seen, muted keywords, blocked or muted authors, and "reposts and replies from accounts the viewer does not follow" ([README](https://github.com/xai-org/x-algorithm)).
3. **Scoring.** A transformer ("Phoenix") predicts, for this viewer and this post, the probability of each action; `Final Score = Σ (weight_i × P(action_i))` ([README](https://github.com/xai-org/x-algorithm), [`scoring.rs`](https://github.com/xai-org/x-algorithm/blob/main/xai-value-model/scoring.rs)).
4. **Adjustments.** Each further post by the same author in one feed request is multiplied by a decaying factor; out-of-network posts, and replies and reposts from followed accounts, are multiplied by a factor below 1; low-impression posts by smaller authors can be lifted; a final re-rank gives up "a little score for less similarity between neighbours" ([README](https://github.com/xai-org/x-algorithm)).
5. **Visibility filtering** is a separate system that can drop a post. Some rules "drop a post only when it is a recommendation from an account the viewer does not follow — spam caught at high recall" ([README](https://github.com/xai-org/x-algorithm)).

Direction of travel: on 8 October 2026 the ranking model was changed to estimate time spent "much better", and on 13 October 2026 retrieval was "also trained to surface posts that people read all the way through" ([README](https://github.com/xai-org/x-algorithm)). Substance that is read to the end is being rewarded more, not less.

### The weights (read 2026-11-28)

From [`home-mixer/params/param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs):

| Predicted action, per viewer | Weight |
|---|---|
| Share via copy link | 20.0 |
| Reply | 5.0, plus 15.0 when viewer and author follow each other |
| Quote | 5.0 |
| Share via DM | 5.0 |
| Follow the author | 4.0 |
| Share (generic) | 2.118 |
| Repost | 1.0 |
| Like | 0.708 |
| Click dwell time (continuous) | 0.385 |
| Click on the post | 0.274 |
| Open link | 0.2 |
| Dwell · photo expand · click on quoted post | 0.05 each |
| Dwell time (continuous) | 0.0075 |
| Video open · video quality view · "post video" · profile click | 0.0 each |
| Not dwelled | −0.02 |
| Block author | −31.2 |
| Not interested | −53.07 |
| Mute author | −58.8 |
| Report | −234.0 |

How to read it:

- **Weights multiply predicted probabilities for one viewer, not counts.** X warns that "it'd be incorrect to see that a report has 468 times higher weight than a like and conclude that e.g. '1 report cancels out 468 likes'" ([README](https://github.com/xai-org/x-algorithm)). Rare actions get large weights so they can matter at all: "the baseline probability of a Report is more than 1000x lower than a Like" ([`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs)).
- **What follows for a launch (inference):** a post that people are likely to answer, quote or paste into a team chat outranks one that is merely liked; because predictions come from each viewer's own history, a post written for developers ranks for people who behave like developers; and anything that makes non-target viewers mute you or tap "not interested" costs far more than a like gains.

### Mutual follows and small accounts

- **Mutual-follow boost.** In July 2026 X shipped a change that "boosts original posts from people you mutually follow by increasing the weight on the predicted probability that you'll reply to a post from one of those authors". It launched broadly at 20 on 13 July and was set to 15 on 24 July after feedback that people were seeing too little from accounts they did not follow ([`BIDIRECTIONAL_BOOST_CHANGE.md`](https://github.com/xai-org/x-algorithm/blob/main/docs/BIDIRECTIONAL_BOOST_CHANGE.md)). The boost is added to the reply weight ([`weights.rs`](https://github.com/xai-org/x-algorithm/blob/main/xai-value-model/weights.rs)). People who follow you back and tend to answer you are now your most valuable launch-day audience.
- **Low-impression lift.** The README describes a "New-Author Boost" for "authors whose impressions are below a threshold". In the code a post qualifies if it is an original (not a reply or repost), its author has at most 50,000 followers, it is at most 7,200 seconds old and it has fewer than 200 home-timeline views; one qualifying post per request can be raised to about the 16th slot, chosen by sampling on likes per home view ([`author_cold_start.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/scorers/author_cold_start.rs), [`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs); my reading of the code). Your first couple of hundred impressions are an audition judged largely on like rate.
- **Same-author decay.** Ten posts on launch day compete with each other. Put the effort into one post and its replies (inference from the author-diversity adjustment).

### Links

- **What X says.** In October 2025 X's head of product, Nikita Bier, wrote that link posts "tend to get lower reach" because "the web browser covers the post and people forget to Like or Reply. So X doesn't get a clear signal whether the content is any good". He denied that links are deboosted, announced a test (iOS first) that keeps the post visible while a link is open, and added: "the post should stand alone as great content so write a solid caption" ([Nieman Lab](https://www.niemanlab.org/2025/10/x-makes-overtures-to-journalists-with-new-feature-designed-to-improve-reach-for-links/)). In late July 2026 he told Mark Zuckerberg "you do not need to put the links in replies anymore", and Elon Musk added: "We haven't for over a year" ([Free Press Journal](https://www.freepressjournal.in/tech/x-product-head-nikita-bier-confirms-link-penalty-removed-over-a-year-ago-tells-mark-zuckerberg-he-can-post-them-directly)). That reverses Musk's October 2023 position that "links don't get as much attention, because there is less time spent if people click away" ([Business Insider](https://www.businessinsider.com/twitter-x-links-policy-nikita-bier-elon-musk-2025-10)).
- **What the code shows.** A predicted link open carries +0.2 and click dwell time +0.385; no scoring term penalises a post for containing a link ([`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs)). The link-specific rules I found concern reputation: a post is labelled spam when a hop in its redirect chain has a "BAD" or "LOW_QUALITY" verdict, with exemptions for high-PageRank and government-verified authors ([rule 3226](https://github.com/xai-org/x-algorithm/blob/main/botmaker-rules/scarecrow/bot/Tweet_Spam_High_Recall_RTF_All_Bad_URL_Sources.bot), [rule 6754](https://github.com/xai-org/x-algorithm/blob/main/botmaker-rules/scarecrow/bot/LQ_Tweets_With_LQ_URL_Verdict_At_Mention_To_NonFollower_v2.bot)). How verdicts are assigned is not in the files I read.
- **What independent data shows.** OpenTweet, a scheduling vendor, compared 13,815 link posts with 14,309 no-link posts published through its tool between 1 January and 10 October 2026. Across 60 accounts with at least five of each, the median account's link posts got 1.05 times the impressions of its no-link posts, and links did worse on 27 of the 60. The sample is mostly small accounts and observational ([OpenTweet](https://opentweet.io/answers/does-x-penalize-links-2026)). The same page reports that a January 2026 model-based analysis by PPC Land estimated about 94% fewer views for link posts; I have not read that analysis.
- **Verdict.** The evidence favours "no explicit penalty since about mid-2025", but it is not settled, and a link post still loses if it earns fewer reactions. Put the link in the launch post; write the post so it is worth a reply before the click; link straight to your own domain or repository without stacked shorteners or redirects (inference from the redirect-chain rules); check that the link card renders.
- **API tax.** Creating a post that contains a URL through the X API costs $0.200, against $0.015 for a plain post ([X API pricing](https://docs.x.com/x-api/getting-started/pricing)). Schedulers pass that on or strip links ([OpenTweet](https://opentweet.io/answers/does-x-penalize-links-2026)), so publish the launch post by hand in the X app.

### Threads, replies, reposts and quotes

- **Replies.** Out-of-network replies are filtered from For You and replies from followed accounts are discounted ([README](https://github.com/xai-org/x-algorithm)). Every post in your thread after the first is a reply, so it reaches far fewer people than post 1 (inference). Replies you write under other people's posts are seen mainly inside that conversation.
- **Reposts.** A plain repost reaches the reposter's followers at a discount and does not travel out-of-network; repeated reposts of one post are deduplicated ([README](https://github.com/xai-org/x-algorithm)).
- **Quotes.** A quote is an original post by the quoter and is ranked as one; a predicted quote carries weight 5.0 against 1.0 for a repost ([`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs)). An ally's quote with their own opinion is worth more to you than their repost (inference).
- **Reply quality.** X scores replies with a language model on a 0–3 rubric as part of reply-spam detection and reply ranking; the prompt is withheld ([`classifier_simple_reply_scorer.py`](https://github.com/xai-org/x-algorithm/blob/main/grox/flows/reply_spam/classifier_simple_reply_scorer.py)). Generic praise and machine-written replies are what such a scorer exists to demote (inference).

### Video

The three video-specific probability weights (video open, video quality view, "post video") were 0.0 on 2026-11-28; video earns rank the way anything else does, through predicted time spent and engagement ([`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs)). The config keeps a 10-second minimum duration for the video-quality-view term (`MinVideoDurationMs = 10_000`). There is no automatic "video boost" in the published defaults, but a demo that shows the result in the first seconds is still the strongest proof you can attach (heuristic).

### Pods, inauthentic engagement and automation

- **Pods do not do what their sellers claim.** X's code comment says that for an action to count in recommendations "it must take place on a post served in Home Timeline. Directly navigating to a post (i.e., coordinating via groupchat) has no ranking impact" ([`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs)).
- **They are detectable.** A behavioural model reads each account's action sequence, including "burstiness, mechanical cadence", with heads named FollowBot, LikeBot, EngagementAmplifier, ReplySpamBot, TweetSpamBot, RTBot and MultiActionBot, and "graduated actioning (challenge vs. suspend)" ([`bdsm/README.md`](https://github.com/xai-org/x-algorithm/blob/main/bdsm/README.md)).
- **They break the rules.** The [X Rules](https://help.x.com/en/rules-and-policies/x-rules) prohibit platform manipulation (official page; help.x.com refuses automated fetches, so not read first-hand). The Developer Policy, which I did read, says: "Your service shouldn't compensate people to take actions on X", "Never post identical or substantially similar content across multiple accounts" and "Always get explicit consent before sending people automated replies or Direct Messages" ([X Developer Policy](https://docs.x.com/developer-terms/policy)).
- **The API closed the door.** Since 23 February 2026 programmatic replies "are now only permitted when the original Post's author has 'summoned' the replier (by @mentioning that account or quoting one of its Posts)", and on 16 April 2026 "Following, Likes, and Quote-Posts via the API have been removed from all self-serve tiers" ([X API changelog](https://docs.x.com/changelog)).
- **Clean alternative:** tell real supporters when you launch, give them the product early and let them say what they think in their own words. See [supporter mobilization](../../02-pre-launch/04-supporter-and-relationship-mobilization.md) and [ethics and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

### Communities, Premium and transparency

- **Communities are gone.** X announced the shutdown on 23 April 2026 with a final date of 30 May 2026 (extended from 6 May). Bier's stated reason: Communities "were used by less than 0.4% of users—yet contributed to 80% of spam reports, financial scams, and malware on X" ([TechCrunch](https://techcrunch.com/2026/04/23/x-is-shutting-down-communities-because-of-low-usage-and-lots-of-spam/), [Engadget](https://www.engadget.com/social-media/x-is-shutting-down-its-communities-feature-182843958.html)). The offered replacements are XChat group chats with public joinable links (500 members at the time, 1,000 planned) and Custom Timelines for Premium subscribers. Neither is a room to post a launch into; your small rooms are now your mutuals, group chats and off-platform communities ([discord-slack-telegram-communities.md](discord-slack-telegram-communities.md)).
- **Premium.** Media limits "follow the authenticated user (X Premium / verified status)" ([X media limits](https://docs.x.com/x-api/media/quickstart/best-practices)). I found no Premium or verification term among the scoring weights in [`param.rs`](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs). X's Premium page is where reply prioritisation and current prices are stated (unverified: [help.x.com](https://help.x.com/en/using-x/x-premium) refused my automated fetch).
- **Under the Hood.** X is piloting a report of the "visibility-impacting labels" on your account and posts at [x.com/i/jf/under_the_hood](https://x.com/i/jf/under_the_hood) ([README](https://github.com/xai-org/x-algorithm)). Check it before launch.

### Format limits

| Item | Limit | Source |
|---|---|---|
| Standard post | 280 weighted characters; any URL counts as 23, an emoji as 2 | [X docs: counting characters](https://docs.x.com/fundamentals/counting-characters) |
| Longer post (Premium) | 25,000 characters on all Premium tiers; 4,000 in the mobile composer; mentions after the first 280 characters do not notify | Reported by [ClimbX](https://climbx.so/blog/twitter-character-limit) from X's Help Center, checked 24 Sep 2026 |
| Media per post | 4 photos, or 1 GIF, or 1 video | [X media limits](https://docs.x.com/x-api/media/quickstart/best-practices) (API rule; whether the app composer allows mixes is unverified) |
| Image | 5 MB; JPG, PNG, GIF or WEBP | [X media limits](https://docs.x.com/x-api/media/quickstart/best-practices) |
| GIF | 15 MB; up to 1280×1080 and 350 frames | [X media limits](https://docs.x.com/x-api/media/quickstart/best-practices) |
| Video length | Sources conflict. Developer docs (1 Sep 2026): 20 minutes and 8 GB by default, 125 minutes and 16 GB for Premium or verified. Help Center as reported by Znix: 140 seconds and 512 MB free; for Premium up to 4 hours on web and iOS, 10 minutes on Android | [X media limits](https://docs.x.com/x-api/media/quickstart/best-practices), [Znix](https://znix.ai/blog/twitter-video-length-specs-2026) |
| Video encoding | H.264 High Profile, AAC LC, 30 or 60 fps; 1280×720, 720×1280 or 720×720; 1080p playback for subscribers only | [X media limits](https://docs.x.com/x-api/media/quickstart/best-practices) |
| Alt text · bio · display name · handle | 1,000 · 160 · 50 · 15 characters | Reported by [ClimbX](https://climbx.so/blog/twitter-character-limit) |
| Feed life | 48 hours in For You | [README](https://github.com/xai-org/x-algorithm) |

Plan the launch video at 140 seconds or less and the launch post at 280 characters or less. Then it works on any account, whichever limit is right.

## Before you post

- [ ] **Account (Must · S/M/L).** Use an account with 60–90 days of on-topic activity (heuristic). People follow people: the founder or maintainer posts the launch and the product account quotes it (heuristic).
- [ ] **Profile (Must).** One-line bio that says what you build; website field pointing at the owned asset; a pinned post ready to be replaced. A predicted follow carries weight 4.0, so give visitors a reason.
- [ ] **Health check (Should).** Open Under the Hood and resolve any label before launch day.
- [ ] **Mutuals (Must).** Weeks of real replies with people in your niche (playbook steps 2–3).
- [ ] **Allies (Must).** 10–30 people who have used the product, each told the time personally. No scripts.
- [ ] **Video (Must).** 20–60 s (stay between 10 s and 140 s), 1280×720 or 720×1280, H.264/AAC, captions burned in, the result on screen within 3 seconds, no logo intro (heuristic). See [launch video and demos](../../03-assets/02-launch-video-and-demos.md).
- [ ] **Fallbacks (Should).** A GIF under 15 MB and 2–4 screenshots under 5 MB, each with alt text.
- [ ] **Link (Must).** One direct URL on your own domain, UTM-tagged, card tested, capture live on the page ([website and landing page](../../03-assets/01-website-and-landing-page.md)).
- [ ] **Copy (Must).** Launch post of 280 characters or less, a 5-post thread, day-2 and day-3 posts, answers to the five questions you expect ([template](../../11-templates/x-launch-thread.md)).
- [ ] **Publishing path (Should).** Post by hand, not through an API scheduler.
- [ ] **Premium (Could).** Only if you need longer video, 1080p playback or long posts.

## Playbook

**P1 — T-60 to T-1 (Tier S: 20–30 minutes a day)**

1. **T-60: pick a lane.** Choose the one to three topics your product lives in and post only inside them.
2. **T-60 onward: build in public, 3–5 posts a week.** Each post carries an artifact: a terminal GIF, a benchmark, a design decision, a failure and its fix. Ask a question you want answered. Details: [audience building and waitlists](../../02-pre-launch/02-audience-building-and-waitlists.md).
3. **T-60 onward: reply where your users already talk.** Ten minutes a day of specific, hand-written replies under posts by maintainers, engineers and writers in your niche: add a fact, a measurement or a counter-example. Follow people whose work you use. The goal is mutual follows with people who would answer your launch post.
4. **T-30: seed.** Give 10–30 of them the build; collect quotes, numbers and bugs ([beta seeding](../../02-pre-launch/03-beta-seeding-and-social-proof.md)).
5. **T-14: state the problem.** One post about the pain, a short clip of the fix and a waitlist link.
6. **T-7: produce.** Record the demo, write the post and thread, test the link card, check Under the Hood.
7. **T-2: tell allies.** One personal message each: the time, what it is, no script, no obligation.

**P2 — T0**

8. **Hour 0: publish by hand.** Tuesday to Thursday, 13:00–17:00 UTC suits a US and European technical audience (heuristic). The ten well-known launch posts listed below all went out between 12:29 and 20:59 UTC, nine of them Monday to Thursday (decoded from the post IDs; a small, survivorship-biased sample). If you are also on Hacker News or Product Hunt that day, follow the order in the [launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md).
9. **Minute 1: add the thread and pin post 1.**
10. **Hours 0–2: stay in the replies.** Answer every reply within minutes, with substance. Fix what breaks and say so in the thread.
11. **Hours 0–6: staggered quotes.** The product account quotes with the one-line pitch; teammates quote with a different angle each (architecture, benchmark, origin). Different words, different times.
12. **Hours 2–24: amplify real proof.** When something happens (a front page, a milestone, a respected user's verdict), post it as a new post with a screenshot. That is the Amplify step of the cascade.

**P2–P3 — T+1 to T+7**

13. **T+1: results post.** Quote your launch post with numbers, thanks and what you fixed.
14. **T+2 to T+7: one new angle a day.** A deep dive, a benchmark with its method, a user story, what the product cannot do, the roadmap. Each links to the owned asset.

**P4**

15. **Treat every release as a small launch.** Same anatomy, new 48-hour window ([relaunching](../../05-launch-execution/05-relaunching-and-continuous-launching.md)).

## Copy and format examples

Flakehound is **fictional**; bracketed items must be replaced with your real data. Full templates: [x-launch-thread.md](../../11-templates/x-launch-thread.md).

**Launch post** (about 210 weighted characters):

```text
Every team has a test they re-run until it passes.

Flakehound finds it, reproduces it locally and tells you why it flaked.

Open source (Rust, MIT). One command:
brew install flakehound

flakehound.dev

[video, 40 s: red CI run -> `flakehound hunt` -> failing seed replayed -> cause printed]
```

**Thread** (replies to post 1, prepared in advance):

```text
2/ How it works: it reruns suspect tests under shuffled order, seeds and timing, records the failing run, then replays it deterministically. [diagram]

3/ Proof: [your measured result on a named public repo, with the command to reproduce it]

4/ What it does not do yet: [two honest limits]

5/ Works with [runners]. CI: one GitHub Action step. Docs: flakehound.dev/docs

6/ Try it on your worst test and tell me what it gets wrong. Repo: github.com/[you]/flakehound. Thanks to [one or two beta users] for the early bug reports.
```

**Hooks** (line 1 must make sense with no context):

| Pattern | Fictional example |
|---|---|
| A problem everyone recognises | "Every team has a test they re-run until it passes." |
| Result first | "This found a test that fails once in [N] runs and replayed the failure on the first try." |
| Show, do not tell | "A flaky test caught, reproduced and explained in 40 seconds:" plus the video |
| Honest origin | "I spent [N] months of evenings on the tool I wanted at my last job. It is open source today." |
| Contrast | "Retrying a flaky test hides it. Flakehound makes it fail on demand." |

Do not spend line 1 on your feelings or on "🧵 1/12". "Today we're excited to introduce…" works only when the rest of the sentence is a category claim you can back, as Cognition's did.

**Note to an ally** (individual, two days before):

```text
Flakehound goes public Tuesday around 14:00 UTC. You have used the beta, so if you think it is useful, an honest take in your own words (or a hard question under the post) would help more than a repost. No script, no obligation.
```

**Day-2 results post** (quoting the launch post):

```text
48 hours of Flakehound: [stars] stars, [issues] issues, [PRs] pull requests. Biggest surprise: [one line]. Fixed since launch: [one line]. Thank you.
```

**Real launch posts to study.** Each URL was confirmed on 2026-11-28 through X's public oEmbed endpoint (author and text); times are decoded from the post IDs. Engagement counts are not reproduced because I could not machine-verify them: open each post to see them. All are 2023–2025 and all are survivors: large audiences, funding or an unusually striking demo did much of the work. oEmbed confirms that each post has media attached but not its type; where a row says video or film, that is my recollection of the launch (unverified).

| Post | Sent (UTC) | First line | What to steal |
|---|---|---|---|
| [Charlie Marsh, uv](https://x.com/charliermarsh/status/1758216803275149389) | 2024-02-15 19:48 | "Announcing uv: an extremely fast Python package installer and resolver, written in Rust." | Closest analogue to a solo CLI: what it is, what it replaces, one speed number, from a personal account |
| [bolt.new](https://x.com/boltdotnew/status/1841873251313844631) | 2024-10-03 16:09 | "What if AI dev products (Claude, v0, etc) let you install packages, run backends & edit code?" | Question hook naming the gap, then "Introducing", bullets and a link in post 1 |
| [Cognition, Devin](https://x.com/cognition/status/1767548763134964000) | 2024-03-12 13:50 | "Today we're excited to introduce Devin, the first AI software engineer." | Category claim followed by three proofs and attached media; bold claims invite public scrutiny |
| [DeepSeek-R1](https://x.com/deepseek_ai/status/1881318130334814301) | 2025-01-20 12:29 | "DeepSeek-R1 is here!" | Bulleted proof: benchmark comparison, open source, MIT licence, try-it link |
| [Manus](https://x.com/ManusAI/status/1897294098945728752) | 2025-03-05 14:32 | "Introducing Manus: the first general AI agent." | One claim, one link, one video |
| [Anthropic, Claude 3.7 Sonnet](https://x.com/AnthropicAI/status/1894092430560965029) | 2025-02-24 18:30 | "Introducing Claude 3.7 Sonnet: our most intelligent model to date." | Plain statement, then the single idea that is new |
| [OpenAI, Sora](https://x.com/OpenAI/status/1758192957386342435) | 2024-02-15 18:14 | "Introducing Sora, our text-to-video model." | Shows the output next to the prompt that produced it |
| [tldraw](https://x.com/tldraw/status/1724892287304646868) | 2023-11-15 20:49 | "let's go" | When the demo is astonishing, the text can almost vanish |
| [Roy Lee, Cluely](https://x.com/im_roy_lee/status/1914061483149001132) | 2025-04-20 20:59 | "Cluely is out. cheat on everything." | Five words and a film; polarising hooks buy attention at a reputational price |
| [Avi Schiffmann, friend](https://x.com/AviSchiffmann/status/1818284595902922884) | 2024-07-30 13:56 | "introducing friend. not imaginary." | Minimal text, an order link in post 1, a cinematic video |

At least five of the ten put an external link in the first post, at a time when hiding links was standard advice.

## After you post

1. **Reply to everyone for 48 hours.** Give each person their specific next step (a docs page, an issue link, the install command), not "check it out".
2. **Treat quotes as separate rooms.** Answer the quoter in their thread; their followers are reading.
3. **Handle criticism once, with facts.** Thank, correct or concede, link the fix. Do not argue with bait; if it escalates, use [crisis and failure recovery](../../05-launch-execution/04-crisis-and-failure-recovery.md).
4. **Capture.** The link lands on a page whose first screen states what it is and offers the install command, the GitHub star and an email field with a concrete promise ("release notes, monthly"). Pin the launch post and update the bio. Within 24 hours post one thing only subscribers will get. Follow back relevant new followers: they are the mutual graph for your next launch. See [email and owned audience](../amplification/email-and-owned-audience.md) and [converting spikes into compounding assets](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md).
5. **Record.** Sessions from X by UTM, stars, installs and signups inside 48 hours ([analytics and attribution](../../08-measurement/02-analytics-attribution-and-tooling.md)).

## Metrics and realistic expectations

- **Measure in this order:** signups, installs and stars attributed to X; link clicks; replies and quotes from people in your target audience; new followers who match your ICP; impressions last.
- **Base rate.** In OpenTweet's 2026 data, pooled across mostly small accounts, the median post got 57 impressions with a link and 44 without ([OpenTweet](https://opentweet.io/answers/does-x-penalize-links-2026)). Most posts go nowhere.
- **X sends few clicks.** Nieman Lab notes that referrals from X to news sites, "though never huge", have "cratered" ([Nieman Lab](https://www.niemanlab.org/2025/10/x-makes-overtures-to-journalists-with-new-feature-designed-to-improve-reach-for-links/)). Value X for awareness, relationships and proof you can cite elsewhere more than for traffic (inference).
- **Order-of-magnitude expectations for the first 48 hours** (heuristic; practitioner judgment, not data):

| Starting point | Typical outcome |
|---|---|
| New or dormant account, no allies | Tens to a few hundred impressions; almost no clicks |
| 500–2,000 relevant followers, a few engaged mutuals | Low thousands of impressions; tens of clicks |
| 5,000–20,000 relevant followers and 10–30 allies who quote | Tens to hundreds of thousands of impressions; hundreds to low thousands of clicks |
| Breakout: a novel demo plus a quote from a very large account | Millions of impressions; cannot be planned |

- **Survivorship.** The posts people study are the breakouts. Judge your launch against your own previous posts and against the downstream numbers in [metrics and KPIs](../../08-measurement/01-metrics-and-kpis.md).

## Mistakes that kill it

- A text-only "we're live" plus a link, with nothing to watch and nothing to answer.
- Launching from an account created that week: no mutuals, no history for retrieval, and none of the reputation that exempts established accounts from the URL spam rules.
- A teaser as post 1 and the substance in replies that out-of-network viewers never receive.
- A video that opens on a logo, has no captions, or is too long to upload on a free account.
- Tagging a row of large accounts. Mentions past the first 280 characters do not even notify.
- Scheduling through a tool that strips the link or cannot post it.
- Pods, paid or rewarded engagement, bought followers, automated replies: X says engagement coordinated through direct links has no ranking impact, its behaviour model exists to challenge or suspend such accounts, and exposure is public and permanent.
- Bait that reaches the wrong people. A mute or "not interested" prediction outweighs many likes.
- Ten launch-day posts instead of one post and a hundred replies.
- Walking away after posting.
- No capture: followers and impressions are borrowed, the email list and the repository are yours.
- Planning around Communities, which no longer exist.

## Advanced / Tier M–L tactics

- **Multi-voice launch (Tier M–L).** Company account, founder and two or three engineers each publish their own angle within the same six hours, quoting the main post. Every quote is an original post entering a different graph. Never reuse wording across accounts.
- **Creator amplification (Tier M–L).** Shortlist 10–30 accounts whose followers are your ICP, earn the relationship in P1, give early access, and let them post their own verdict. If money or free product changes hands, the post must be disclosed: X labels posts flagged as paid partnerships (the API field `paid_partnership` arrived on 3 June 2026, [X API changelog](https://docs.x.com/changelog)) and the US FTC expects clear disclosure ([FTC Endorsement Guides FAQ](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking)). Not legal advice. Full method: [influencers and creators](../amplification/influencers-and-creators.md).
- **Ads in brief (Tier M–L).** Use ads to extend a post that already worked organically, to a narrow audience, on days 2–7; do not use them to rescue a post that did not (heuristic). Organisation verification is sold as Premium Business (formerly Verified Organizations), reported at $200 a month for Basic and $1,000 a month for Full Access in the US, with ad credits bundled for a limited time (reported by [Zolyp](https://www.zolyp.com/blog/x-verified-organizations) from X's Help Center, checked 20 Oct 2026). Whether a paid checkmark is still required to advertise, and current minimums, are unverified: business.x.com refused my automated fetch, so confirm in Ads Manager. For measurement, X added a first-party Conversion API for app events on 29 October 2026 ([X API changelog](https://docs.x.com/changelog)). Full treatment: [paid advertising and sponsorships](../amplification/paid-advertising-and-sponsorships.md).
- **Launch film (Tier L).** A scripted 60–120 s film can carry a consumer or AI launch, as the Cluely and friend posts show; it costs real money and attracts critics as well as fans.
- **Group link instead of a Community (Tier S–M).** A pinned XChat group link gives early users a room on X; for anything durable, use your own community platform.
- **Long-form follow-up (Tier S–M, needs Premium).** Publish the technical deep dive as a long post on day 2 or 3. Ranking and retrieval were both retuned in October 2026 towards time spent and full reads.

## Related

- [Channel map and prioritization](../00-channel-map-and-prioritization.md)
- [LinkedIn](linkedin.md) · [Bluesky, Mastodon and Threads](bluesky-mastodon-threads.md) · [YouTube](youtube.md) · [Short-form video](short-form-video.md)
- [Hacker News](../launch-platforms/hacker-news.md) · [Product Hunt](../launch-platforms/product-hunt.md)
- [Virality and word-of-mouth mechanics](../../01-foundations/06-virality-and-word-of-mouth-mechanics.md)
- [Audience building and waitlists](../../02-pre-launch/02-audience-building-and-waitlists.md) · [Supporter and relationship mobilization](../../02-pre-launch/04-supporter-and-relationship-mobilization.md)
- [Launch video and demos](../../03-assets/02-launch-video-and-demos.md)
- [Launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md)
- [Solo developer open-source tool scenario](../../09-scenarios/01-solo-developer-open-source-tool.md)
- [Case studies: open source and developer tools](../../10-case-studies/01-open-source-and-developer-tools.md) · [AI launches](../../10-case-studies/03-ai-launches.md)
- [X launch thread template](../../11-templates/x-launch-thread.md) · [Supporter mobilization messages](../../11-templates/supporter-mobilization-messages.md)
- [Anti-patterns and myths](../../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md) · [Ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources

- [xai-org/x-algorithm: README](https://github.com/xai-org/x-algorithm) — For You pipeline, filters (48-hour age filter, out-of-network replies and reposts), adjustments, August–October 2026 updates, Under the Hood tool, what is withheld.
- [x-algorithm: home-mixer/params/param.rs](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/params/param.rs) — scoring weights and low-impression-lift parameters as read on 2026-11-28; comments on how weights work and on direct navigation.
- [x-algorithm: xai-value-model/scoring.rs](https://github.com/xai-org/x-algorithm/blob/main/xai-value-model/scoring.rs) — the weighted-sum arithmetic and the list of scored actions.
- [x-algorithm: xai-value-model/weights.rs](https://github.com/xai-org/x-algorithm/blob/main/xai-value-model/weights.rs) — the mutual-follow boost is added to the reply weight.
- [x-algorithm: docs/BIDIRECTIONAL_BOOST_CHANGE.md](https://github.com/xai-org/x-algorithm/blob/main/docs/BIDIRECTIONAL_BOOST_CHANGE.md) — July 2026 mutual-follow boost and its timeline.
- [x-algorithm: home-mixer/scorers/author_cold_start.rs](https://github.com/xai-org/x-algorithm/blob/main/home-mixer/scorers/author_cold_start.rs) — eligibility logic for the low-impression lift.
- [x-algorithm: phoenix/README.md](https://github.com/xai-org/x-algorithm/blob/main/phoenix/README.md) — retrieval represents a viewer by engagement history.
- [x-algorithm: bdsm/README.md](https://github.com/xai-org/x-algorithm/blob/main/bdsm/README.md) — behavioural detection of inauthentic and coordinated accounts.
- [x-algorithm: reply_spam/classifier_simple_reply_scorer.py](https://github.com/xai-org/x-algorithm/blob/main/grox/flows/reply_spam/classifier_simple_reply_scorer.py) — language-model reply scoring on a 0–3 rubric.
- [x-algorithm: rule 3226 (bad URL sources)](https://github.com/xai-org/x-algorithm/blob/main/botmaker-rules/scarecrow/bot/Tweet_Spam_High_Recall_RTF_All_Bad_URL_Sources.bot) — spam label from a bad URL verdict in the redirect chain.
- [x-algorithm: rule 6754 (low-quality URL verdict)](https://github.com/xai-org/x-algorithm/blob/main/botmaker-rules/scarecrow/bot/LQ_Tweets_With_LQ_URL_Verdict_At_Mention_To_NonFollower_v2.bot) — high-recall spam label from a low-quality URL verdict.
- [X: Under the Hood transparency tool](https://x.com/i/jf/under_the_hood) — pilot report of visibility-limiting labels (linked from the README).
- [X API changelog](https://docs.x.com/changelog) — 23 Feb 2026 reply restriction, 16 Apr 2026 pricing and removal of likes, follows and quotes, 3 Jun 2026 paid-partnership field, 29 Oct 2026 Conversion API for app events.
- [X API pricing](https://docs.x.com/x-api/getting-started/pricing) — $0.015 per post and $0.200 per post with a URL.
- [X Developer Policy](https://docs.x.com/developer-terms/policy) — automation, identical content across accounts, pay-to-engage.
- [X docs: counting characters](https://docs.x.com/fundamentals/counting-characters) — 280 weighted characters, URLs as 23, emoji as 2.
- [X docs: media best practices](https://docs.x.com/x-api/media/quickstart/best-practices) — media per post, image, GIF and video limits, encoding recommendations.
- [The X Rules](https://help.x.com/en/rules-and-policies/x-rules) — official rules page; help.x.com refused automated fetches on 2026-11-28, so not read first-hand.
- [About X Premium](https://help.x.com/en/using-x/x-premium) — official Premium page; automated fetch refused on 2026-11-28, not read first-hand.
- [Nieman Lab, 20 Oct 2025](https://www.niemanlab.org/2025/10/x-makes-overtures-to-journalists-with-new-feature-designed-to-improve-reach-for-links/) — Bier's statement on link posts and the in-app link test; referral traffic from X.
- [Business Insider, 20 Oct 2025](https://www.businessinsider.com/twitter-x-links-policy-nikita-bier-elon-musk-2025-10) — Musk's October 2023 statement on links.
- [Free Press Journal, 29 Jul 2026](https://www.freepressjournal.in/tech/x-product-head-nikita-bier-confirms-link-penalty-removed-over-a-year-ago-tells-mark-zuckerberg-he-can-post-them-directly) — Bier's and Musk's July 2026 statements on links.
- [OpenTweet: Does X penalize links in 2026?](https://opentweet.io/answers/does-x-penalize-links-2026) — 28,124-post comparison, median impressions, the conflicting PPC Land estimate, scheduler behaviour.
- [TechCrunch, 23 Apr 2026](https://techcrunch.com/2026/04/23/x-is-shutting-down-communities-because-of-low-usage-and-lots-of-spam/) — Communities shutdown, reasons, XChat links, Custom Timelines.
- [Engadget, 23 Apr 2026](https://www.engadget.com/social-media/x-is-shutting-down-its-communities-feature-182843958.html) — Communities retirement date.
- [ClimbX: X character limits](https://climbx.so/blog/twitter-character-limit) — Premium post length, mention behaviour, alt text, bio, name and handle limits (secondary).
- [Znix: X video length specs](https://znix.ai/blog/twitter-video-length-specs-2026) — Help Center video limits and the conflict with developer docs (secondary).
- [Zolyp: Premium Business](https://www.zolyp.com/blog/x-verified-organizations) — organisation verification naming, prices and ad credits (secondary).
- [FTC Endorsement Guides: What People Are Asking](https://www.ftc.gov/business-guidance/resources/ftcs-endorsement-guides-what-people-are-asking) — US disclosure expectations for paid or gifted endorsements.
- Launch posts verified by oEmbed: [uv](https://x.com/charliermarsh/status/1758216803275149389), [bolt.new](https://x.com/boltdotnew/status/1841873251313844631), [Devin](https://x.com/cognition/status/1767548763134964000), [DeepSeek-R1](https://x.com/deepseek_ai/status/1881318130334814301), [Manus](https://x.com/ManusAI/status/1897294098945728752), [Claude 3.7 Sonnet](https://x.com/AnthropicAI/status/1894092430560965029), [Sora](https://x.com/OpenAI/status/1758192957386342435), [tldraw](https://x.com/tldraw/status/1724892287304646868), [Cluely](https://x.com/im_roy_lee/status/1914061483149001132), [friend](https://x.com/AviSchiffmann/status/1818284595902922884) — first-post anatomy and timing examples.
