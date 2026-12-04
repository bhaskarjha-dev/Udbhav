# Template: X Launch Thread

> **Phase:** P2–P3 · **Outcomes:** O1, O2, O3, O7 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- One strong first post carries the thread: a plain claim plus native video or GIF showing the product working. Most readers never open the replies.
- Five to eight posts: hook with demo → problem → how it works → proof → how to try → ask. Put the link in a reply or the last post, and test whether that matters for you.
- Platform mechanics and rules live in the canonical [X channel file](../04-channels/social/x-twitter.md).

## When to use

- Launch day (T0), after or alongside your ignition channel, to reach your existing followers and let allies quote or repost.
- Follow-ups at T+1 to T+7: results ("front page of HN", example), user reactions with permission, a deeper technical thread.
- Weak fit if you have very few followers and no allies to share: post anyway, but expect reach from other channels, not from X `(heuristic)`.

## Rules in 60 seconds

Canonical source: [X channel file](../04-channels/social/x-twitter.md). The official references are the X Help Center and X Rules at [help.x.com](https://help.x.com/) and [x.com](https://x.com/). From the author's knowledge, to verify:

1. **Characters:** standard accounts are limited to 280 characters per post; paid (Premium) accounts can post much longer text. Write each post to fit 280 so it reads the same for everyone. URLs count as a fixed shortened length (23 characters, to the author's knowledge).
2. **Media:** up to four images, or one video or GIF, per post. Video length limits differ between free and paid accounts (roughly 2 minutes 20 seconds for free accounts, to the author's knowledge). Keep a launch demo to 15–45 seconds anyway `(heuristic)`.
3. **Platform manipulation and spam rules** forbid fake accounts, coordinated inauthentic engagement, buying engagement and mass unsolicited mentions. Asking real friends to share is fine; engagement pods and bought reposts are not.
4. **Paid partnerships** must be disclosed if you pay anyone to post.
5. **Links:** practitioners widely report that posts with external links get less reach; check the channel file for the current state before choosing where the link goes.

## Fill-in template

```text
1/ (hook + native media)
<Name> <does what> for <whom>, <without the usual cost>.
<One concrete detail or number, true.>
[attach 15–45 s screen recording, captions burned in, first frame shows the result]

2/ (problem)
<The pain, in the reader's words. One specific scene.>
<What people do today and why it fails.>

3/ (how it works)
<Mechanism in two or three sentences. No jargon you would not say aloud.>
[optional image: diagram or output screenshot]

4/ (proof)
<What happened in beta: real number with source, or a quote with permission and name.>

5/ (try it)
<One-line install or one link. Free / licence / price.>
<link>

6/ (honest limits + what's next)
<What it doesn't do yet. What's coming.>

7/ (ask)
<One ask: try it and reply with what breaks / star the repo / tell a teammate who has this problem.>
<If launching elsewhere today: "Also on <HN / Product Hunt> if you want to discuss it there."  (no vote ask)>
```

## Worked example (Flakehound, fictional)

*Flakehound is fictional. All numbers are example values.*

```text
1/
Flakehound finds flaky tests, reproduces them, and tells you why they flake. Locally or in CI, one binary, MIT.
Below: it catches an order-dependent test in a real-sized suite in under two minutes (example value).
[32 s video: run `flakehound hunt -- cargo test`, report appears, highlighted line "depends on test order: user_cache not reset"]

2/
You know the routine: CI goes red, you re-run, it goes green, everyone moves on. Do that enough and the team stops trusting the suite at all.

3/
Flakehound reruns only the tests whose outcome varies, under controlled changes to order, parallelism, timing and network. Then it bisects to the smallest set of conditions that flips the test.

4/
In the beta, 40 teams (example value) ran it on their suites. The most common cause it found was shared state between tests, not timing (example finding).

5/
Try it in any repo with a test suite:
brew install flakehound
Also cargo, npx, uvx, Docker and a GitHub Action.
flakehound.dev

6/
Not there yet: Windows is experimental, and it can't perturb tests that drive their own browsers. Causes are reported as likely, not certain.

7/
If you have a flaky suite, run it and reply with what it found, or what broke. I'm answering everything today.
```

Every post stays under 280 characters except where it carries a URL, so check the counter.

## Variations

### Short version (single post)

```text
<Name>: <does what> for <whom>. <Proof in five words.> <Install or link.>
[demo video]
```

Use it if you have few followers; a thread needs readers who open replies.

### Results follow-up (T+1 to T+3)

```text
Yesterday <Name> <true result: "reached the HN front page", "was starred by N people">. Thank you.
The three most requested things, and what I'm doing about each:
1. ...
```

Only state results you can show. Do not post screenshots of someone's reply without permission if it is not public.

### Technical deep-dive thread (T+3 to T+10)

Seven to twelve posts on one hard problem you solved, with diagrams. The product is mentioned once at the end. This often outlasts the launch thread `(heuristic)`.

### Non-developer product (consumer app)

```text
1/ <Name> is a <category> for <specific person and situation>.
[15 s phone-screen video of the core moment, captions on]
2/ <The everyday annoyance it removes, as a scene.>
3/ <What it does differently, in one sentence a non-specialist understands.>
4/ <Free / price. App Store / Google Play / web link.>
5/ <Ask: "Try it this week and tell me the one thing you'd change.">
```

Example shape (fictional): "Pantry Ledger is a shared grocery list for flat-shares that works offline in the supermarket basement."

## Pre-flight checklist

- [ ] First post works on its own: claim + demo, understandable without the replies.
- [ ] Video native-uploaded, captions burned in, first frame shows the outcome, under 45 s.
- [ ] Each post fits 280 characters (or you accept that free-account readers may see a truncated view).
- [ ] Link tested, tagged for attribution (UTM), points to the fastest path to first value.
- [ ] Numbers are real, or clearly labelled as examples; quotes used with permission.
- [ ] Pinned to your profile; profile bio and link updated to the launch.
- [ ] Allies told in advance, with the link and a suggested angle, and no request to manipulate engagement.
- [ ] Blocked time to reply to every reply for the first few hours.

## Common mistakes

- Hook that teases ("I've been working on something…") instead of saying what it is.
- Link-only first post with no media.
- Emoji walls, hashtags strings, "🚀🔥" decoration. It signals ad copy to a technical audience.
- Thread of 20 posts that nobody reads past post three.
- Asking for votes on another platform ("go upvote us on PH/HN"). That breaks those platforms' rules even if it does not break X's.
- Buying reposts or using engagement pods.
- Posting and disappearing.

## Related

- [X channel file](../04-channels/social/x-twitter.md) (canonical rules and mechanics)
- [LinkedIn launch post](linkedin-launch-post.md) · [Launch video script](launch-video-script.md)
- [Launch video and demos](../03-assets/02-launch-video-and-demos.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [Supporter mobilization messages](supporter-mobilization-messages.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It relies on the web-researched [X channel file](../04-channels/social/x-twitter.md) and [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md), and names the X Help Center ([help.x.com](https://help.x.com/)) as the official reference.

**Verify before relying on this:**

- The 280-character limit for standard accounts and longer posts for Premium — X Help Center, "about longer posts" / posting pages at [help.x.com](https://help.x.com/).
- URLs counting as 23 characters — X Help Center or X developer documentation on character counting.
- Media limits: four images or one video/GIF per post; video length limits for free vs paid accounts — X Help Center, media upload pages at [help.x.com](https://help.x.com/).
- What counts as platform manipulation and spam — the X Rules, platform manipulation policy at [help.x.com](https://help.x.com/).
- Whether posts with external links currently get reduced reach — the [X channel file](../04-channels/social/x-twitter.md) and any official X statements.
- Paid-partnership disclosure requirements — X paid partnerships policy at [help.x.com](https://help.x.com/) and local advertising law.
