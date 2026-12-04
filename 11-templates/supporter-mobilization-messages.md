# Supporter Mobilization Messages

> **Phase:** P1–P2 · **Outcomes:** O1, O2, O3, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- In P1, to tell beta users, friends, colleagues and your email list that a launch is coming and ask whether they want to hear about it.
- On T0, to tell those same people the product is live and ask them to **try it and give honest feedback**, in whatever place suits them.
- In P2–P3, to thank them and ask for the actions that compound: a review, a share in their own words, a star if they actually use it, an issue report.

These messages are how you bring the few hundred people who already know you, which the [Product Hunt file](../04-channels/launch-platforms/product-hunt.md) says a top finish requires, without breaking any platform's rules. Strategy: [supporter and relationship mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md).

## Rules in 60 seconds

Follow the canonical channel files; they were web-researched on 2026-11-28.

1. **Hacker News: never ask anyone to upvote or comment** — not friends, users, a Discord or a newsletter. HN has no compliant way to mobilise votes; voting-ring detection downweights posts and moderators kill posts and ban accounts ([Hacker News](../04-channels/launch-platforms/hacker-news.md); [HN guidelines](https://news.ycombinator.com/newsguidelines.html), [Show HN guidelines](https://news.ycombinator.com/showhn.html)). Do **not** send supporters a link to your HN post. If you mention HN at all, say it after the fact ("we were on HN today") and link your product, not the thread.
2. **Product Hunt: never ask for upvotes**, directly or through incentives, contests, mass messages or coordinated pushes. You may share the link and ask for feedback, comments and help spreading the word ([Product Hunt](../04-channels/launch-platforms/product-hunt.md)). Messages to many people should be personal, not a blast.
3. **Reddit:** vote manipulation and asking for votes are against sitewide rules; never send people to a thread to vote ([Reddit](../04-channels/launch-platforms/reddit.md)).
4. **GitHub:** never ask for stars in exchange for anything; fake or incentivised stars break GitHub's acceptable-use rules ([GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md)). "Star it if you find it useful" in your own README is common; offering rewards is not.
5. **Reviews (app stores, G2 and similar):** never offer anything for a review or ask only happy users; that breaches store and consumer-protection rules. Ask everyone for honest reviews.
6. **Email law:** send launch emails only to people who opted in, with an unsubscribe link and your postal address where the law requires it (CAN-SPAM in the US, GDPR/PECR in the EU and UK). Not legal advice.
7. **The safe default message:** "It's live. Try it, and tell me honestly what breaks." Link to your site or repository.

## Template 1: Pre-launch heads-up (T-14 to T-7)

```text
Subject: [Product] launches on [date] — want a heads-up?

Hi [Name],

[One line tying them to it: "You tested an early build in [month]" / "You told me about [problem]".]

[Product] goes public on [date]. It [does what] for [whom]; since you saw it, [one change you made thanks to people like them].

Would you like a short note on the day? If you do try it then, the most useful thing is honest feedback — what confused you, what broke.

No reply needed if you're busy.
[Name]
```

## Template 2: Launch-day message (T0) — compliant

```text
Subject: [Product] is live

Hi [Name],

[Product] is public today: [site or repo URL]

If you have ten minutes: install it, try it on [a real task], and reply with the one thing that annoyed you most. I'm fixing issues all day.

If it's useful, telling a colleague who has [problem] helps more than anything.

Thanks — [Name]
```

**Optional Product Hunt variant** (PH only, never HN): "We're also on Product Hunt today — [PH product page link]. If you have thoughts, a comment there with honest feedback is welcome." No mention of votes, ranking or "support".

## Template 3: Community or group message (Discord, Slack, WhatsApp)

```text
Hi all — [Product], which some of you tried in beta, is public today: [site/repo URL].
I'd love honest feedback here or in [issues link]: what works, what doesn't.
(Please don't go vote anywhere for it — some sites penalise that. Just use it if it helps.)
```

## Template 4: Thank-you and next step (T+2 to T+7)

```text
Subject: Thank you — and what I changed

Hi [Name],

Thanks for trying [product]. Because of feedback this week, I [fixed X / shipped Y].

If you're still using it, two things help most:
- [An honest review on [store/site] / a short note on how you use it that I can quote with permission]
- [Sharing it with one person who has the problem]

If you stopped using it, I'd really like to know why — one line is enough.
[Name]
```

## Worked example: Flakehound (fictional)

*Names are placeholders; numbers are **example values**.*

**Heads-up (T-10, to 140 beta testers — example value, sent individually through a mail tool to opted-in testers)**

> Subject: Flakehound 1.0 launches on 12 January — want a heads-up?
>
> Hi [Name], you ran an early Flakehound build on your monorepo in October. It goes public on 12 January; the `--explain` output you said was unreadable is now one line per cause. Want a short note on the day? If you try it then, the most useful thing is honest feedback.

**Launch day**

> Subject: Flakehound is live
>
> Flakehound 1.0 is public: github.com/[owner]/flakehound *(placeholder)*. If you have ten minutes, run `flakehound hunt` on a test you suspect and reply with the one thing that annoyed you most. If it's useful, telling a teammate who keeps pressing "rerun" helps more than anything.

Note what is absent: no link to the Show HN thread, no "upvote", no "support us on". The founder posted the Show HN separately and lets it stand on its own.

**Thank-you (T+5)**

> Thanks to your reports, 1.0.2 fixes the pytest-xdist crash. If you still use it, a sentence on how you use it that I may quote with your name helps. If you stopped, one line on why would help more.

## Variations

- **Non-developer product (fictional "Pantrywise" meal-planning app):** ask friends and early families to install from the app store and try one week of plans; later ask *everyone* who used it for an honest store review, never only the happy ones, and never offer a reward for the review.
- **LinkedIn / X personal network:** post once in your own words; don't DM hundreds of contacts the same link ([LinkedIn](../04-channels/social/linkedin.md), [X](../04-channels/social/x-twitter.md)).
- **Company-internal (Tier L):** employees may share, but they must disclose that they work for the company when they endorse it, and must not vote on ranked sites as a coordinated group.
- **Open-source contributors:** ask for good-first-issue help and documentation fixes, not stars ([community and contributors](../06-post-launch-growth/02-community-and-contributors.md)).

## Pre-flight checklist

- [ ] Every recipient opted in or knows you personally; unsubscribe link in bulk email.
- [ ] No message contains "upvote", "vote", "support us on" or a link to an HN or Reddit thread.
- [ ] Product Hunt link, if any, asks for honest comments only.
- [ ] Primary link points to your site, repo or store page.
- [ ] Messages personalised in the first line; no group blast of identical text to many individuals on PH day.
- [ ] Someone is ready to answer feedback replies on T0 ([launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)).
- [ ] Employees and paid partners know to disclose their connection.

## Common mistakes

- "Please upvote us on HN" in a newsletter — the fastest way to have a launch killed.
- Posting the HN link in your Discord "so people can see it".
- Offering a discount or giveaway for upvotes, stars or reviews.
- Asking only satisfied users for reviews.
- Messaging people who never opted in.
- Forgetting the thank-you, which is where retention and referral come from.

## Related

- [Supporter and relationship mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md)
- [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Product Hunt](../04-channels/launch-platforms/product-hunt.md) · [Reddit](../04-channels/launch-platforms/reddit.md)
- [Launch email sequence](launch-email-sequence.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Templates index](README.md)

## Sources and verification

This file was written from the author's knowledge without web verification; platform rules are taken from the web-researched channel files.

- Repository files relied on: [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Reddit](../04-channels/launch-platforms/reddit.md), [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md), [PLAYBOOK](../PLAYBOOK.md).
- Official pages named: HN guidelines and Show HN guidelines.

**Verify before relying on this:**

- HN ban on soliciting votes or comments and on sharing links for voting — check the [HN guidelines](https://news.ycombinator.com/newsguidelines.html), [Show HN guidelines](https://news.ycombinator.com/showhn.html) and the HN FAQ.
- Product Hunt's current wording on what you may ask supporters for — check Product Hunt's community guidelines and launch guide in its help centre.
- Reddit's sitewide rule against vote manipulation — check Reddit's Content Policy on redditinc.com.
- GitHub's rule against incentivised or fake stars — check GitHub Acceptable Use Policies in GitHub Docs.
- App-store rules on incentivised reviews — check Apple App Store Review Guidelines and Google Play Developer Policy.
- Email consent and unsubscribe requirements — check the FTC CAN-SPAM guide on ftc.gov and the UK ICO's PECR guidance on ico.org.uk.
