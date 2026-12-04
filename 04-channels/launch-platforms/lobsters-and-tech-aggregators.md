# Lobsters and Tech Aggregators

> **Phase:** P2–P4 · **Outcomes:** O1, O2, O7, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Beyond Hacker News, Product Hunt and Reddit there is a second ring of aggregators. Each admits content differently: **invitation** (Lobsters, historically Tildes), **editorial selection** (Techmeme, Slashdot, DZone, Hacker Noon), **algorithmic feeds from sources** (daily.dev), **federated communities** (Lemmy), or **answering questions** (Stack Overflow, Quora).
- **Lobsters** is invitation-only: you need an existing member to invite you. Its rules discourage self-promotion: as the author understands them, most of what you submit should not be your own work, and you should be an active participant first. Authored submissions are marked with an "authored by" checkbox. Read the About page before posting.
- **Techmeme** cannot be submitted to in the usual sense: its editors and algorithm pick stories from news coverage. You get there by being covered by outlets it tracks, or by tipping its editors.
- **Slashdot, DZone and Hacker Noon** accept submissions reviewed by editors; DZone and Hacker Noon are effectively publishing platforms for your article. Value is modest and mostly compounding (search).
- **daily.dev** surfaces posts from sources it ingests (blogs, publications) and from user "squads"; get your blog added as a source or post into relevant squads.
- **Stack Overflow and Quora**: never post launches. Answer real questions where your tool is a genuine answer, disclose affiliation every time, and follow each site's self-promotion rules.
- Every rule here is from the author's knowledge, not checked in Nov 2026. Read each site's own rules page before posting.

## Scorecard

Editorial judgment, not measurement.

| Venue | Allocators | Class | Spike / compounding | Impact 1–5 | Effort 1–5 | Cost | Best for | Poor fit |
|---|---|---|---|---|---|---|---|---|
| Lobsters | Human (community votes, moderators) | Earned | Spike, small | 2–3 | 3 (need invite, history) | $0 | Deep technical posts, systems, languages, security | Product marketing, SaaS pitches |
| Slashdot | Human editors | Earned | Spike | 1–2 | 1 | $0 | News-like open-source or science stories | Small tools |
| Tildes | Community votes | Earned | Spike, tiny | 1 | 2 | $0 | Thoughtful discussion pieces | Promotion |
| daily.dev | Algorithm + squads | Borrowed | Compounding feed | 2 | 2 | $0 (ads paid) | Developer blog posts | Product pages |
| DZone | Editors | Borrowed | Compounding (search) | 1–2 | 2 | $0 | Tutorials, enterprise dev topics | Announcements |
| Hacker Noon | Editors | Borrowed | Compounding (search) | 1–2 | 2 | $0 (sponsorships paid) | Founder stories, tech essays | Pure ads |
| Techmeme | Editors + algorithm | Earned | Spike | 3–4 if listed | 4 (needs press) | $0 (sponsor posts paid) | Funded startups, big launches, AI labs | Small tools |
| Lemmy instances | Community votes, moderators | Earned | Spike, small | 1–2 | 2 | $0 | Open-source, privacy, Linux, self-hosting | Commercial SaaS |
| Stack Overflow | Community, moderators | Earned | Compounding | 2 for dev tools | 3 | $0 | Libraries and CLIs that solve asked questions | Launches of any kind |
| Quora | Algorithm | Earned | Compounding | 1 | 2 | $0 | Consumer and B2B explainers | Developer audiences |
| Kagi Small Web, Lemmy-like niche boards, Echo JS | Human / community | Earned | Spike, tiny | 1 | 1 | $0 | Niche fits (JavaScript, personal blogs) | Anything off-topic |

## How it really works

Author knowledge at the time of writing; not verified for Nov 2026.

### Lobsters (https://lobste.rs)

- **Admission:** invitation-only. An existing user invites you from their account; there is also, in the author's understanding, an invitation-request channel described on the site (historically a chat room where you can ask). The invite tree is public: whoever invited you is visible and is held partly responsible if you misbehave.
- **Self-promotion:** the site's guidance, as the author recalls it, is that submitting your own work is fine occasionally, but if self-promotion makes up a large share of your activity (a commonly cited guideline is more than about a quarter of your submissions and comments), you are using Lobsters as a marketing channel and moderators may act. Check the exact wording on the About page; do not rely on this paraphrase.
- **Authored-by flag:** when submitting your own content, tick the "I am the author" checkbox. Failing to disclose is treated as worse than the self-promotion itself.
- **Tags:** every story must carry tags from a fixed set (e.g. `rust`, `testing`, `devops`, `show`). New users may be limited in tag use and in submitting new domains (inference from past behaviour; check).
- **Culture:** technical depth, no business/marketing content, no paywalls. A `show` tag exists for things you built. Titles should be the article title, not a pitch.
- **Practical path:** become active in comments for weeks before you need it; ask someone who knows your work for an invite rather than strangers.

### Slashdot (https://slashdot.org)

Users submit stories; editors pick a few each day and write a summary. Audience is older, sysadmin and open-source heavy. A Slashdot story still brings a burst (the "Slashdot effect" is now much smaller than in the 2000s; heuristic). Submit a news-style summary that links to a neutral write-up, not to your landing page.

### Tildes (https://tildes.net)

Non-profit, invite-based discussion site with groups like `~comp` and `~tech`. Small, thoughtful audience; promotion is unwelcome. Only post if the piece invites discussion, and only once you are a participant. Invitation status: check the site.

### daily.dev (https://daily.dev)

A browser extension and app that shows developers a personalised feed. Content enters through **sources** (blogs and publications the team ingests; you can request your blog be added) and **squads** (user groups, public or private, where members share posts). Upvotes and reading behaviour feed the ranking. For a launch: publish a technical blog post on your own domain, make sure it is ingested, and share it in one or two relevant squads. It also sells ads (Tier M–L). See [developer-blogging-platforms.md](../developer-ecosystem/developer-blogging-platforms.md).

### DZone (https://dzone.com)

Developer publication with contributor articles reviewed by editors. Accepts tutorials and opinion pieces; rejects thin promotion. Allows a byline and usually a link to your product within reason (check contributor guidelines). Value: long-tail search for enterprise-ish developer queries.

### Hacker Noon (https://hackernoon.com)

Open-submission publishing platform with editorial review. Founder stories, technical essays and "how I built" posts fit. Canonical-URL handling for cross-posts: check their guidance before republishing your own blog post. Sponsored placements exist (paid).

### Techmeme (https://www.techmeme.com)

Single-page tech news aggregator curated by an algorithm plus human editors. It ranks **news coverage**, not products. You appear when outlets it follows cover you; the headline cluster links to the lead story. There is a way to send tips to the editors (check the site's about or contact page). Sponsor posts are paid and labelled. Realistic for Tier L launches with press; for Tier S it is a by-product of a story that already broke elsewhere. See [press-and-media-relations.md](../amplification/press-and-media-relations.md).

### Lemmy (https://join-lemmy.org)

Federated Reddit-like software; communities live on instances (e.g. lemmy.world, programming.dev) and federate across the fediverse. Each community has its own rules, often stricter about self-promotion than Reddit and hostile to commercial or closed-source products. Read the sidebar, post as a participant, disclose authorship. Open-source, privacy and self-hosting tools fit best. See also [bluesky-mastodon-threads.md](../social/bluesky-mastodon-threads.md).

### Stack Overflow (https://stackoverflow.com)

Not a launch channel. Its help center rules on self-promotion, as the author understands them: you may mention your own product in an answer only when it genuinely answers the question, and you **must disclose** your affiliation in the answer; answers that are mainly a link, or a pattern of promoting your product, get deleted as spam. Good use: watch tags for questions your tool solves, write a complete answer that works without your tool too, add "Disclosure: I maintain Flakehound." Traffic has declined since AI assistants became common (widely reported; heuristic), but answers still feed search and AI training data. Also: create a tag for your tool only when real questions appear.

### Quora (https://www.quora.com)

Answer-driven, algorithmic. Self-promotion is tolerated in answers with disclosure, punished when spammy. Low value for developer tools; modest long-tail value for consumer and SMB products, partly via search. Spaces allow you to run a topic hub.

### Others worth knowing

- **Echo JS** (https://www.echojs.com): small HN-style board for JavaScript; open submission. Tiny but on-topic for JS tools.
- **Kagi Small Web** and personal-blog aggregators: for indie blog posts, not products.
- **Hashnode, DEV, Medium**: publishing platforms, covered in [developer-blogging-platforms.md](../developer-ecosystem/developer-blogging-platforms.md).
- **Regional aggregators** (Habr, V2EX, Qiita, Zenn): see [global-and-regional-channels.md](../international/global-and-regional-channels.md).

## Before you post

1. **Earn standing first.** For Lobsters, Tildes, Lemmy and Stack Overflow, your account history is your admission ticket. Start at T-60: comment, answer, submit others' work.
2. **Have an article, not an ad.** These venues reward a substantive post ("How we made flaky-test detection deterministic") on your own domain, linking to the repo. See [launch-blog-post.md](../../11-templates/launch-blog-post.md).
3. **Write a disclosure line** you will reuse: "I wrote this / I maintain this."
4. **Map tags and communities** per venue in [channel-submission-tracker.md](../../12-checklists/channel-submission-tracker.md).

## Playbook

1. **T-60 to T-1 — standing.** Participate on Lobsters (if you have an invite), the two relevant Lemmy communities, and Stack Overflow tags in your domain.
2. **T0 — do not fire these on the HN day unless the content fits.** Ignite with your primary spike channel ([hacker-news.md](hacker-news.md), [product-hunt.md](product-hunt.md)).
3. **T+1 to T+3 — Lobsters and Lemmy.** Submit the technical article, authored flag ticked, correct tags. Stay in the thread for the first few hours; answer criticism plainly.
4. **T+2 to T+7 — publishing platforms.** Adapted versions of the article on DZone or Hacker Noon, with canonical links where supported. Share the original in daily.dev squads.
5. **T+3 — Slashdot** only if you have a genuine news angle (a new open-source release with broad impact, a security finding).
6. **Ongoing — Stack Overflow and Quora.** A weekly 30-minute pass over relevant questions, answering with disclosure.
7. **Tier L — Techmeme** happens through press: coordinate embargoed coverage, then optionally send a tip linking the lead story.

## Copy and format examples

Fictional running example.

- Lobsters title: `Making flaky tests reproducible with deterministic scheduling` · tags `testing`, `rust`, `show` · authored ✔
- Stack Overflow answer ending: `Disclosure: I'm the author of Flakehound, an open-source tool that automates the rerun approach above.`
- Slashdot submission lead: `A new MIT-licensed tool claims to reproduce intermittent CI failures locally by recording scheduler and timing nondeterminism...`

## After you post

- Reply to every substantive comment within hours; thank critics, fix what they found, and link the fix later.
- Do not ask anyone to upvote on any of these sites; Lobsters and Lemmy moderators treat vote solicitation harshly, and it breaks rules everywhere ([03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- Capture: make sure the article links to the repo star button, docs and newsletter signup ([email-and-owned-audience.md](../amplification/email-and-owned-audience.md)).

## Metrics and realistic expectations

Heuristic, not measured: a well-received Lobsters story brings hundreds to low thousands of visits and high-quality technical feedback; Lemmy and Tildes posts bring tens to hundreds; DZone and Hacker Noon articles accumulate slowly through search; a Techmeme headline brings significant press-driven attention but is rare for Tier S. Most posts on any of these get little traction; judge by comments and stars, not visits.

## Mistakes that kill it

- Asking strangers for a Lobsters invite or submitting only your own work.
- Not ticking the authored flag, or hiding affiliation on Stack Overflow.
- Posting a landing page instead of a substantive article.
- Cross-posting identical text to every Lemmy community at once.
- Expecting Techmeme without press coverage.

## Advanced / Tier M–L tactics

- **Tier M–L:** daily.dev and Hacker Noon sell sponsored placements; treat them as paid media and measure with UTMs ([paid-advertising-and-sponsorships.md](../amplification/paid-advertising-and-sponsorships.md)).
- **Tier L:** sequence press so a top outlet's story leads the Techmeme cluster.
- **All tiers:** answers on Stack Overflow and substantive posts on these sites are among the sources AI engines learn from; consistent, accurate descriptions help ([ai-and-llm-discovery.md](../developer-ecosystem/ai-and-llm-discovery.md)).

## Related

- [hacker-news.md](hacker-news.md) · [reddit.md](reddit.md) · [product-hunt.md](product-hunt.md) · [launch-directories-and-listing-sites.md](launch-directories-and-listing-sites.md)
- [developer-blogging-platforms.md](../developer-ecosystem/developer-blogging-platforms.md) · [developer-newsletters.md](../developer-ecosystem/developer-newsletters.md)
- [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It relies on the repository files [hacker-news.md](hacker-news.md), [reddit.md](reddit.md), [developer-blogging-platforms.md](../developer-ecosystem/developer-blogging-platforms.md) and [global-and-regional-channels.md](../international/global-and-regional-channels.md). URLs are home pages only. No rule below is quoted; all are paraphrases to be checked.

**Verify before relying on this:**

- Lobsters invitation process, invitation-request channel and self-promotion guideline (including the roughly one-quarter heuristic) — Lobsters About page at https://lobste.rs
- Lobsters "authored by" flag and new-user limits on tags and domains — https://lobste.rs
- Tildes current invitation status — https://tildes.net
- daily.dev source-request process and squads — https://daily.dev
- DZone and Hacker Noon contributor and canonical-URL guidelines — https://dzone.com and https://hackernoon.com
- Techmeme tip process and sponsor-post terms — https://www.techmeme.com
- Stack Overflow self-promotion and disclosure rules — Stack Overflow Help Center at https://stackoverflow.com
