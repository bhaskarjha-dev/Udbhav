# Template: LinkedIn Launch Post

> **Phase:** P2 (presence built in P1) · **Outcomes:** O1, O4, O7, O9 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- Your product has a business buyer, or the people who approve its adoption (engineering managers, CTOs, heads of operations) spend work time on LinkedIn.
- You are announcing a launch, a funding round, a major customer, a partnership or a hire.
- You, the founder, have posted on LinkedIn in the weeks before; a cold account posting one launch announcement usually reaches few people (see [LinkedIn](../04-channels/social/linkedin.md)).

Poor fit: consumer products, or developer tools adopted bottom-up by individual engineers, where [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Reddit](../04-channels/launch-platforms/reddit.md) and [X](../04-channels/social/x-twitter.md) matter more. Even then, a LinkedIn post reaches colleagues and former colleagues cheaply.

## Rules in 60 seconds

The canonical rules and evidence are in [LinkedIn](../04-channels/social/linkedin.md). In short:

- **Post from a person, not the company page.** The founder posts; the company page and teammates follow with their own words, not reshares of identical text.
- **Line one must make sense to a stranger.** Out-of-network distribution starts only after someone outside your network reacts, so the hook cannot rely on knowing you.
- **Only the first two or three lines show before "…see more"** (roughly 200 characters on desktop, fewer on mobile; author knowledge, check in the composer preview). Put the what-and-for-whom there.
- **Length limit:** to the author's knowledge, a personal post allows up to **3,000 characters**. Verify in the composer; the effective sweet spot is far shorter: 600–1,300 characters `(heuristic)`.
- **Put the link in the post, once.** The channel file reports that the first-comment workaround now tends to backfire; a single link in the body is the recommendation.
- **Native media beats a link card for reach** `(heuristic)`: a short native video with captions, or a document (PDF carousel) of 5–10 slides.
- **No engagement pods, auto-comment tools or giveaways.** LinkedIn limits reach of pods and automated comments and restricts accounts.
- **Answer every comment in the first hours** with a real reply, not "Thanks!".
- **Hashtags:** zero to three, specific. They are not a reach lever to rely on `(heuristic)`.

## Fill-in template

```text
[HOOK, line 1: the problem or result, in words a stranger in your audience recognises. ≤ ~120 characters.]
[Line 2: what you launched, for whom. Name + category + result.]

[Blank line]

[2-3 short lines: the situation before. Concrete scene, no statistics you can't source.]

[Blank line]

What [Name] does:
→ [Result 1]
→ [Result 2]
→ [Result 3]

[Blank line]

[1-2 lines of proof: a beta user's result (with permission) or a demo description. No invented numbers.]

[Blank line]

[What it doesn't do yet / who it's not for, in one line.]

[Blank line]

[One ask: try it / tell a colleague who owns X / reply with Y.]
[One link.]

[Optional: thanks to named people who helped, tagged with their permission.]
[0-3 specific hashtags]
```

## Worked example: founder post (Flakehound, fictional)

*Flakehound is fictional. Numbers marked "example value" are invented for illustration.*

```text
Your CI is green on the second retry. That isn't a passing test, it's a flaky one.
Today I'm releasing Flakehound, a free open-source CLI that finds, reproduces and explains flaky tests on your own machine.

Every team I've worked on had the same ritual: a test fails, someone clicks retry, it passes, we merge. Weeks later it fails for someone else, and nobody can reproduce it.

What Flakehound does:
→ Reruns your suite with shuffled order and varied timing, and lists tests whose result changes
→ Gives each flaky failure a seed and a one-line command that replays it
→ Classifies the likely cause: order dependence, timing, shared state or network

One beta team ran it on their Python suite and found 11 order-dependent tests in an afternoon (example value).

It works with Jest, Vitest, pytest, Go and cargo test. No Java yet.

If you lead a team that has a "just retry it" culture, I'd value 10 minutes of your feedback, or forward this to whoever owns your CI.
flakehound.dev

Thanks to everyone who ran the beta and sent crash logs.
#testing #devops
```

About 1,000 characters: inside the limit, the hook and product line fit before "see more".

## Variations

### Company page follow-up (post 1–3 hours after the founder)

```text
Flakehound is live: open-source flaky-test detection for Jest, Vitest, pytest, Go and cargo.
[Native 30-60 s captioned video of `flakehound hunt` and `repro`.]
Install: flakehound.dev
```

Keep it short; the company page's job is to give the video a home and appear in searches for the name.

### Teammate or supporter post

Ask supporters to write in their own words what they used it for. Give them facts and a link, never a script to paste; identical posts look coordinated and help nobody. See [supporter mobilization messages](supporter-mobilization-messages.md).

### Non-developer product (fictional example: "ShiftKind", rota software for care homes)

```text
Care home managers spend Sunday nights rebuilding next week's rota by hand.
We've launched ShiftKind, rota software that builds a legal, fair schedule for a care home in minutes.

[Before: the spreadsheet, the phone calls, the gaps.]
What it does:
→ Builds the weekly rota from staff availability and required ratios
→ Lets staff swap shifts from their phones, with the manager approving in one tap
→ Flags rule breaches before the rota is published

[Proof: a named pilot home's manager, quoted with permission, or none.]
Free for the first month for homes under 50 staff [only if true].
[link]
```

On LinkedIn the non-developer version often outperforms the developer one, because buyer and user share the platform `(inference)`.

### Funding or milestone announcement

Lead with what it means for customers ("this lets us ship X"), then the round, then thanks to investors and the team. Avoid revenue or user numbers you would not stand behind in public. Securities rules may restrict what you can say about a raise in progress; this is not legal advice.

### Document (carousel) post

Slides: 1 hook, 2 problem, 3–5 one capability each with a screenshot, 6 limitations, 7 CTA with URL. Text in the post summarises the slides in three lines.

## Pre-flight checklist

- [ ] Founder has posted on LinkedIn at least weekly for the previous month or more `(heuristic)`.
- [ ] Profile headline and About say what you build and for whom (the feed matches text to profiles; see [LinkedIn](../04-channels/social/linkedin.md)).
- [ ] Hook and product line visible before "see more" in the composer's preview, on mobile.
- [ ] Under 3,000 characters (verify the current limit in the composer); ideally 600–1,300.
- [ ] One link, tagged for attribution, and its preview card checked in Post Inspector.
- [ ] Every number is real or labelled; every quoted or tagged person agreed.
- [ ] Video has burned-in captions (many people watch muted `(heuristic)`).
- [ ] Two hours free after posting to answer comments.
- [ ] Posted at a time your audience is at work in their main time zone (weekday morning is the usual default `(heuristic)`).
- [ ] Landing page has email capture ([landing page copy](landing-page-copy.md)).

## Common mistakes

- Opening with "I'm thrilled/humbled/excited to announce". Line one is your only chance to earn the click on "see more".
- Broetry: one-word lines and manufactured drama. Sceptical readers in your target audience read it as a signal to scroll.
- Copying the X thread verbatim. Rewrite for a work context: who on a team benefits, and why a manager should care.
- Engagement bait ("Comment 'YES' and I'll DM you the link"). It conflicts with LinkedIn's rules on inauthentic engagement and filters for the wrong people.
- Joining a pod or buying engagement.
- Tagging 20 people who did not agree to it.
- Posting and leaving. Unanswered comments end the post's distribution early `(heuristic)`.

## Related

- [LinkedIn](../04-channels/social/linkedin.md) (canonical channel rules)
- [Positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)
- [Launch blog post](launch-blog-post.md) · [X launch thread](x-launch-thread.md) · [Launch video script](launch-video-script.md)
- [Enterprise and B2B scenario](../09-scenarios/08-enterprise-b2b-or-large-company.md)

## Sources and verification

This file was written from the author's knowledge without web verification; platform rules defer to the web-researched [LinkedIn](../04-channels/social/linkedin.md) channel file.

Repository files relied on: [LinkedIn](../04-channels/social/linkedin.md), [PLAYBOOK.md](../PLAYBOOK.md).

**Verify before relying on this:**

- Personal post character limit of 3,000: LinkedIn Help Center, article on post character limits, and the composer itself.
- Where "…see more" truncates (about 200 characters on desktop, fewer on mobile): the composer's preview on desktop and mobile.
- Document (PDF) posts are still available to personal profiles and their page limits: LinkedIn Help Center, sharing documents.
- Native video length and file-size limits for personal posts: LinkedIn Help Center, video specifications.
- LinkedIn's policy on engagement pods, automation and giveaways: LinkedIn Professional Community Policies and User Agreement.
