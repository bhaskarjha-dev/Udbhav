# Bluesky, Mastodon and Threads

> **Phase:** P1–P4 (spike in P2) · **Outcomes:** O1, O3, O7, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Three different rooms.** Bluesky has a dense core of developers, researchers, journalists and academics who left X; Mastodon (the fediverse) is smaller, strongly open-source and privacy-minded and hostile to marketing tone; Threads is the largest by registered users, broad-consumer and creator-heavy, fed by Instagram.
- **Discovery differs per platform.** Bluesky: custom feeds and starter packs. Mastodon: hashtags and boosts, no algorithmic feed at all. Threads: an Instagram-style recommendation algorithm plus topic tags.
- **Links are welcome on Bluesky and Mastodon.** Neither ranks your following feed against links; put the link in the first post. On Threads, test both; reach mechanics are opaque.
- **Etiquette beats reach tricks:** alt text on every image (expected on Mastodon and Bluesky), content warnings where a server asks, hashtags in CamelCase, no automated cross-posting that dumps X-formatted text with @handles that do not resolve.
- **Cross-post, but natively.** Use a scheduler or bridge for reach, then reply by hand on each platform. Bridges (such as Bridgy Fed) and Threads' fediverse sharing connect the networks, but each audience notices copy-paste.
- **Honest odds:** for most developer tools these are supporting channels. Expect tens to low hundreds of engagements without an existing following; a well-placed starter pack or a niche custom feed can do more than follower count (heuristic).

## Scorecard

*Editorial judgment, not measurement.*

| Dimension | Bluesky | Mastodon | Threads |
|---|---|---|---|
| Allocators | Custom feeds (algorithms anyone can build) · social graph · moderators of feeds and starter packs | Social graph (boosts) · hashtags · server admins | Ranking algorithm · Instagram graph |
| Class | Owned + Earned | Owned + Earned | Owned + Earned |
| Spike or compounding | Spike per post; followers compound | Slow spike (boosts propagate over hours); followers compound | Spike |
| Impact (1–5) | 3 for dev tools, research, science, journalism; 2 otherwise | 3 for open source, privacy, Linux, self-hosting; 1 for commercial SaaS | 3 for consumer, creator, lifestyle; 1–2 for dev tools |
| Effort (1–5) | 2 | 2–3 (etiquette) | 2 |
| Cost | $0 | $0 | $0 |
| Time-to-result | Minutes to a day | Hours to two days | Minutes to a day |
| Poor fit | Enterprise buyers | Anything that reads as advertising, crypto/NFT, growth-hack tone | Technical B2B |

## How it really works

### Who is where

Audience sizes change quickly and the author has not verified current figures. Treat these as orders of magnitude from memory and check the primary sources listed in the verification section.

| Platform | Scale (author knowledge) | Who is there | Primary source to check |
|---|---|---|---|
| Bluesky | Passed roughly 30 million registered accounts during 2025 (unverified); daily actives are a much smaller share | Developers, AI and ML researchers, scientists, journalists, academics, left-of-centre politics, artists | Bluesky's official blog and its public stats; the network is open, so third-party counters read the firehose |
| Mastodon / fediverse | Single-digit millions of monthly active accounts across thousands of servers (unverified) | Open-source maintainers, Linux and FOSS, privacy, infosec, academia, some journalists | joinmastodon.org server statistics; fediverse counters |
| Threads | Meta reported monthly actives in the hundreds of millions during 2025 (unverified) | Broad consumer, Instagram creators, brands, celebrities, some tech | Meta quarterly earnings calls and Meta newsroom |

Read these as audience profile, not just size: a technical tool with 300 Bluesky followers of the right kind can outperform 3,000 Threads followers (inference).

### Bluesky mechanics

- **AT Protocol, open firehose.** Every public post is public data; anyone can build feeds, clients and moderation labellers.
- **Following feed** is chronological. **Discover** is Bluesky's default algorithmic feed. **Custom feeds** (e.g., topic feeds for science, developers, a language or a framework) are built by third parties and pinned by users; many include a post if it matches keywords, a hashtag or a specific emoji, or if the author is on a curated list. Getting into the right two or three topic feeds is the closest thing to "trending" (inference).
- **Starter packs** are curated lists of accounts (and feeds) that new users can follow in one tap. Being included in a relevant starter pack ("Rust developers", "ML researchers") is the strongest follower-growth lever on Bluesky; making a good one yourself is a generous and visible community act (heuristic).
- **Links** render as cards and are not known to be penalised.
- **Post limit** is 300 characters (author knowledge; check); threads are normal. Video uploads are supported with length limits to check.
- **Custom domain handles** (e.g., `@flakehound.dev`) verify identity via DNS and signal authenticity for a project account.

### Mastodon mechanics

- **Federated.** You join a server (instance); your home timeline is chronological; there is no algorithmic recommendation of posts. Each server has its own rules, and some defederate from others.
- **Discovery** happens through **boosts** (reposts), **hashtags** (users follow hashtags; hashtag search is the main discovery), the local and federated timelines, and the server's trending section, which admins can moderate.
- **No quote posts** historically (the Mastodon project has been adding quote posts with opt-in controls; check status). Full-text search is limited and opt-in; hashtags are what make you findable.
- **Character limit** is 500 by default; some servers raise it.
- **Server choice for a project:** a topic server (e.g., for FOSS or a language community) gives you a relevant local timeline; a general large server is fine too. Read rules: some servers forbid commercial accounts or require bot accounts to be flagged.
- **Verification** works through `rel="me"` links: put a link to your profile on your website with `rel="me"` and the link shows as verified.

### Threads mechanics

- **Algorithmic For You feed** mixes followed and recommended accounts, weighted heavily by Instagram signals early in an account's life (inference).
- **Topic tags** (one per post) replace hashtags as the main categorisation (author knowledge; check current behaviour).
- **Fediverse integration:** Threads users can opt in to share posts to the fediverse, so Mastodon users can follow them; check the current scope of this feature.
- **Character limit** is 500 per post (author knowledge).
- Meta has said publicly it does not boost political and news content by default; how links are treated is opaque, so test (unverified).

## Before you post

1. **T-60 to T-30:** claim handles on all three; on Bluesky set a custom domain handle; on Mastodon add `rel="me"` verification; on Threads link the Instagram account if it fits your brand.
2. Post 2–4 times a week about the problem space, not the product; reply to others in your niche. On Bluesky, find and follow the topic feeds and starter packs for your field; on Mastodon, follow the relevant hashtags.
3. **T-14:** ask creators of relevant starter packs if your account (with a real posting history) fits; never ask to be added to packs you do not belong in.
4. Prepare one image or short video with alt text, a 280-character core post that fits all three limits, and per-platform hashtags.

## Playbook

1. **T0, after ignition** ([02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md)): post on Bluesky first if your audience is technical, Threads first if consumer. Link in the first post, demo media with alt text, one question.
2. **Within 30 minutes:** post the Mastodon version with 2–4 CamelCase hashtags (`#RustLang #Testing #OpenSource #DevTools`), written in a plain, non-salesy voice.
3. **Within 1 hour:** Threads version with one topic tag; consider a carousel of screenshots.
4. **First two hours:** reply to every reply on every platform by hand. On Mastodon, boosts arrive slowly; keep checking for a day.
5. **T+1 to T+7:** post one useful follow-up each (a tip, a fix shipped from feedback, a contributor thank-you). Quote-post users who share it (where supported) to say thanks.
6. **P3–P4:** keep a weekly cadence; curate or contribute to a starter pack and a custom feed for your niche.

## Copy and format examples

Bluesky / Threads (Flakehound, fictional example):

```text
Flaky tests waste hours. I built Flakehound: an open-source CLI that reruns your suite, finds the flaky ones and tells you why (order, timing, shared state).

cargo install flakehound
flakehound.dev

What's the worst flaky test you've had?
```

Mastodon:

```text
I've released Flakehound, a free, MIT-licensed CLI that finds flaky tests and explains the cause. Runs locally, no account, no telemetry.

Feedback very welcome, especially from people with large CI suites.

https://flakehound.dev

#RustLang #OpenSource #Testing #DevTools
```

Full launch-thread templates live in [x-launch-thread.md](../../11-templates/x-launch-thread.md); adapt length to each limit.

## Cross-posting tools and bridges

| Tool type | Examples (author knowledge) | Note |
|---|---|---|
| Multi-network schedulers | Buffer, Typefully, Hootsuite and others support some combination of Bluesky, Mastodon and Threads | Check which networks each currently supports and on which plan |
| Bridges | Bridgy Fed (connects Bluesky and the fediverse in opt-in fashion) | Followers on the other network see your posts; replies may not all flow back |
| Threads fediverse sharing | Built into Threads settings | Opt-in; scope to check |
| Open-source posting scripts | Many CLI tools post via the Mastodon API and the AT Protocol | Mark bot accounts as bots on Mastodon |

Rules for cross-posting: rewrite mentions per network, never auto-post X threads with dangling @handles, keep alt text, reply natively.

## After you post

- Pin the launch post on each profile for the launch week.
- Capture: link to the landing page with email signup and GitHub; add per-platform UTM parameters ([02-analytics-attribution-and-tooling.md](../../08-measurement/02-analytics-attribution-and-tooling.md)).
- Save every positive reply as social proof (with permission) for the landing page ([01-website-and-landing-page.md](../../03-assets/01-website-and-landing-page.md)).

## Metrics and realistic expectations

- Measure clicks, follows gained and replies, not likes. Bluesky and Mastodon referral traffic is often visible in analytics; Mastodon clients can hide referrers (inference).
- From a cold account, a launch post typically earns single to low double digits of reposts; with an established niche following of a few thousand, low hundreds (heuristic).
- A Mastodon post from an open-source maintainer that gets boosted by a few large FOSS accounts can drive a meaningful star spike over 24–48 hours (heuristic).

## Mistakes that kill it

- Marketing voice and emoji walls on Mastodon; no alt text.
- Automated cross-posts from X with broken mentions and "link in replies" habits.
- Begging to be added to starter packs or feeds you do not fit.
- Hashtag spam (more than about five) or tagging unrelated trending topics.
- Ignoring server rules on commercial or bot accounts.
- Treating member counts from memory as current; check before quoting them in a deck.

## Advanced / Tier M–L tactics

- **Build a custom Bluesky feed** for your niche (e.g., "flaky tests and CI"); it gives your account recurring visibility and goodwill.
- **Run your own Mastodon server or a verified domain** for a large project or company (Tier L); several organisations do this for identity.
- **Labellers and moderation:** large communities on Bluesky can run labelling services; usually overkill for a launch.
- **Threads for consumer launches:** coordinate with Instagram Reels ([short-form-video.md](short-form-video.md)) and creators ([influencers-and-creators.md](../amplification/influencers-and-creators.md)).

## Related

- [x-twitter.md](x-twitter.md)
- [linkedin.md](linkedin.md)
- [discord-slack-telegram-communities.md](discord-slack-telegram-communities.md)
- [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md)
- [01-solo-developer-open-source-tool.md](../../09-scenarios/01-solo-developer-open-source-tool.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [x-twitter.md](x-twitter.md), [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md), [02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md).

Canonical references named in the text: [Bluesky](https://bsky.app), [AT Protocol](https://atproto.com), [Join Mastodon](https://joinmastodon.org), [Threads](https://www.threads.net), [Bridgy Fed](https://fed.brid.gy).

**Verify before relying on this:**

- Bluesky registered-user count (believed above 30 million during 2025) and daily actives — Bluesky official blog (bsky.social/about/blog).
- Threads monthly active users (hundreds of millions per Meta in 2025) — Meta quarterly earnings materials and Meta newsroom.
- Mastodon / fediverse monthly active accounts — joinmastodon.org statistics.
- Post character limits: Bluesky 300, Mastodon 500 default, Threads 500 — each platform's help pages.
- Mastodon quote-post rollout status — Mastodon blog at blog.joinmastodon.org.
- Threads topic tags and fediverse sharing scope — Threads help in the Instagram Help Center.
- Which schedulers currently support Bluesky, Mastodon and Threads — each vendor's pricing page.
