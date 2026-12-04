# Template: Product Hunt Launch Kit

> **Phase:** P1–P3 · **Outcomes:** O1, O2, O7 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- A Product Hunt (PH) kit is: name, tagline, description, topics, gallery (images and optional video), links, pricing, maker's first comment, and a set of messages to your own audience that ask for feedback, never for upvotes.
- Write the tagline as plain function ("Find and explain flaky tests in CI"), not slogan.
- Launches go live at 12:01 AM Pacific; you must be present all day. Rules, odds and fit are in the canonical [Product Hunt channel file](../04-channels/launch-platforms/product-hunt.md).

## When to use

- The product can be used today, self-serve, and its buyers include makers, developers or early adopters.
- You can bring 100+ people who already know you, and you can give the launch a full day (see the fit test in the [channel file](../04-channels/launch-platforms/product-hunt.md)).
- Not for waitlists or sales-led B2B.

## Rules in 60 seconds

Canonical source: [Product Hunt channel file](../04-channels/launch-platforms/product-hunt.md). Confirm on PH's own launch guide and help centre at [producthunt.com](https://www.producthunt.com/) before launch, because PH edits them without notice.

1. **Never ask for upvotes**, directly or through incentives, contests, mass messages or coordinated pushes. You may share the link and ask for feedback, comments and help spreading the word. Penalties run from lost rank to removal and bans.
2. **Hunt it yourself** from a personal account created well in advance. Paying a hunter breaks the guidelines.
3. **Timing:** the day runs on Pacific time from 12:01 AM. You can schedule ahead (the channel file reports up to 30 days).
4. **Featuring is editorial.** Only featured launches reach the homepage.
5. **Field limits (author knowledge, check in the submission form):** product name about 40 characters, tagline 60 characters, description about 260 characters; gallery images recommended at 1270 × 760 pixels, with a recommended minimum of two or three images; one video link (YouTube) optional. The submission form shows live counters: trust them over this list.
6. **Relaunch** requires a significant update and a waiting period that the channel file reports as disputed.

## Fill-in template

```text
NAME (≤ ~40):            <Name>
TAGLINE (≤ 60):          <Verb> <object> <for whom / where>   — no "the best", no emoji
DESCRIPTION (≤ ~260):    <What it does in one sentence.> <Who it's for and the problem.> <What's different.> <Free / price.>
TOPICS (3):              <primary category>, <secondary>, <audience topic>
LINKS:                   <site or repo> · <app store / install page>
PRICING:                 Free / Free options / Paid (state honestly)
MAKERS:                  <you and teammates, each with a personal account>
PROMO (optional):        <a real offer for PH visitors: e.g. 3 months of the team plan free>

GALLERY (1270×760, in this order):
 1. The result: product UI showing the outcome, with a short caption overlaid
 2. The problem → solution in one frame
 3. How it works (diagram or 3 steps)
 4. Key feature close-up
 5. Proof (real numbers or quotes with permission) or integrations
 6. Pricing / how to get it
VIDEO (optional): 30–90 s demo, captions on

MAKER'S FIRST COMMENT (post the minute it goes live):
Hi Product Hunt, I'm <name>, <role>.
Why I built it: <the specific problem, 2 sentences>.
What it does: <3 short lines or bullets>.
What's different from <alternative>: <1–2 sentences, fair>.
What's not there yet: <honest limits>.
<Offer, if any.>
I'd love feedback on <one specific question>. I'm here all day to answer.

AUDIENCE MESSAGE (email / X / LinkedIn / community, after go-live):
We launched <Name> on Product Hunt today. If <problem> is something you deal with, I'd value your honest feedback in the comments there: <link>.
```

## Worked example (Flakehound, fictional)

*Flakehound is fictional. Numbers are example values. Note that a dev CLI is a middling PH fit: the channel file rates developer tools launched with an audience as reasonable, and the paid "Flakehound Cloud" dashboard would be a better PH launch than the CLI.*

```text
NAME:          Flakehound
TAGLINE:       Find, reproduce and explain flaky tests in CI   (46 chars)
DESCRIPTION:   Flakehound reruns your test suite under controlled changes to order, timing and network, finds the tests that flake, and tells you why, with a command to reproduce each one. Open source CLI, free. Works with cargo, npm, pytest and go test.
TOPICS:        Developer Tools, Open Source, GitHub
LINKS:         flakehound.dev · github.com/<owner>/flakehound
PRICING:       Free

GALLERY:
 1. Terminal report: "3 flaky tests found — likely cause: test order" (caption: "Know why it flaked")
 2. Split frame: red CI → re-run → green, vs Flakehound report
 3. Three steps: install · hunt · fix
 4. Close-up of the reproduction command
 5. Supported runners and CI logos (only those that truly work)
 6. "Free and MIT licensed. brew install flakehound"

FIRST COMMENT:
Hi Product Hunt, I'm <name>, a backend engineer.
Why I built it: on my last team, red CI runs that went green on re-run were routine, and we stopped trusting the suite.
What it does:
- reruns only tests whose results vary
- finds the smallest set of conditions that flips each one
- prints a likely cause and a reproduction command
Different from retry plugins: those hide flaky tests; this explains them.
Not there yet: Windows is experimental; browser-driven tests aren't perturbed.
I'd love feedback on whether the report tells you enough to fix the test. I'm here all day.

AUDIENCE EMAIL (to the beta list of 300, example value):
Subject: Flakehound is public today
Thanks for testing Flakehound in beta. It's out today and on Product Hunt. If you have a minute, an honest comment about what worked or didn't for your suite would help other engineers decide: <link>. And if it found a real bug for you, a reply to this email with the story would mean a lot.
```

## Variations

### Paid SaaS (Flakehound Cloud, fictional)

Tagline: `Flaky-test dashboard for teams, built on an open CLI`. Pricing: "Free options". Add a real PH-visitor offer in the first comment and on a dedicated landing page. State the price, not "contact us".

### AI product

Name the model or method only if it matters to the user. Gallery image 1 must show a real output, not a mock-up. Address data handling in the first comment, since it is the commonest question for AI launches `(heuristic)`.

### Non-developer product (consumer app)

```text
NAME:        Pantry Ledger            (fictional)
TAGLINE:     A shared grocery list that works offline
DESCRIPTION: Pantry Ledger keeps one grocery list for everyone in a flat-share, syncs when you're back online, and splits receipts. Free on iOS and Android; optional paid plan for receipt scanning.
GALLERY:     phone frames: list in use in-store → offline badge → receipt split → pricing
FIRST COMMENT: Why I built it (the supermarket basement with no signal), what it does, what's next, a question about splitting rules.
```

## Launch-day sequence (summary)

1. 12:01 AM PT: confirm the page is live; post the first comment.
2. First hour: message your own audience with the feedback ask above; post on X and LinkedIn ([X thread](x-launch-thread.md), [LinkedIn post](linkedin-launch-post.md)).
3. All day: reply to every comment within about 30 minutes `(heuristic)`; thank people by name; fix and say so.
4. Next day: post results and lessons; add the badge to the site only if it means something to your audience.

Full detail: [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

## Pre-flight checklist

- [ ] Fit test passed in the [channel file](../04-channels/launch-platforms/product-hunt.md); product usable today.
- [ ] Personal PH account active for weeks, with genuine activity.
- [ ] All fields within the form's counters; tagline plain and specific.
- [ ] Gallery images at the recommended size; image 1 shows the result; captions readable on a phone.
- [ ] First comment written in your own words and saved.
- [ ] Every outbound message asks for feedback or comments, never upvotes; no incentives tied to voting.
- [ ] Landing page and signup tested for a spike; UTM on the PH link.
- [ ] Full day cleared, starting at 12:01 AM PT (convert to your time zone).

## Common mistakes

- "Please upvote" anywhere, including DMs and Slack groups. It is the fastest way to lose the launch.
- Paying a hunter or a "launch service" that promises votes.
- Tagline as slogan ("Testing, reimagined") instead of function.
- Gallery of logos and abstract art with no product shown.
- Launching a waitlist.
- Launching the CLI and the paid dashboard separately within weeks, spending the relaunch window.

## Related

- [Product Hunt channel file](../04-channels/launch-platforms/product-hunt.md) (canonical rules and odds)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) · [Launch-day checklist](../12-checklists/launch-day-checklist.md)
- [Supporter mobilization messages](supporter-mobilization-messages.md)
- [Brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)
- [Maker and indie communities](../04-channels/launch-platforms/maker-and-indie-communities.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It relies on the web-researched [Product Hunt channel file](../04-channels/launch-platforms/product-hunt.md) and [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md); the official reference is Product Hunt's launch guide and help centre at [producthunt.com](https://www.producthunt.com/).

**Verify before relying on this:**

- Field limits: name about 40, tagline 60, description about 260 characters — the PH submission form and launch guide at [producthunt.com](https://www.producthunt.com/).
- Gallery image recommended size 1270 × 760 and the minimum number of images; video hosting accepted — PH launch guide / help centre.
- The rule against asking for upvotes and the permitted "ask for feedback" wording — PH community guidelines and launch guide.
- Self-hunting and the ban on paid hunters — PH launch guide.
- 12:01 AM Pacific start and scheduling up to 30 days ahead — PH "Preparing for launch" page, as cited in the [channel file](../04-channels/launch-platforms/product-hunt.md).
- The relaunch waiting period (reported as six months, possibly two since October 2026) — PH help centre.
