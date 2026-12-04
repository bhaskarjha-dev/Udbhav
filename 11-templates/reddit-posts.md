# Template: Reddit Posts

> **Phase:** P1–P3 · **Outcomes:** O1, O2, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Reddit is many separate communities, each with its own rules and moderators. Read the sidebar rules and recent top posts of every subreddit before writing for it; many ban self-promotion outright or allow it only in a weekly thread.
- Write a post for each subreddit, as a member sharing something useful: the problem, what you built, how it works, its limits, and a question. Disclose that you made it.
- Post to a few well-matched subreddits over several days, never the same text to many at once. Canonical rules: [Reddit channel file](../04-channels/launch-platforms/reddit.md).

## When to use

- You have, or build over weeks, a genuine history in the subreddits your users read.
- The subreddit allows project posts (check rules, flair, and whether there is a dedicated "show-off" or self-promotion thread).
- The post would be useful to readers even if they never click your link.

## Rules in 60 seconds

Canonical source: [Reddit channel file](../04-channels/launch-platforms/reddit.md). Official references: Reddit's Content Policy and Reddiquette at [redditinc.com](https://www.redditinc.com/) and [reddit.com](https://www.reddit.com/). From the author's knowledge, to verify:

1. **Each subreddit's rules come first.** Sidebar rules, posting requirements (minimum account age or karma), required flair and days when project posts are allowed are set by moderators.
2. **Self-promotion norms.** Reddit's long-standing guidance has been that self-promotion should be a small part of your activity; the older "9:1" rule of thumb (nine non-promotional contributions per promotional one) is widely quoted but is no longer, to the author's knowledge, an official site rule. Treat it as a sensible floor `(heuristic)`.
3. **Disclose affiliation.** Say "I built this". Undisclosed promotion and sock-puppet accounts violate Reddit rules.
4. **No vote manipulation.** Asking people to upvote, vote rings and multiple accounts are prohibited site-wide and can get your domain banned.
5. **Spam.** Posting the same link across many subreddits in a short time is treated as spam.

## Fill-in template

```text
TITLE:
<What I made + what it does for this subreddit's readers>   — plain, no caps lock, no "game-changer"
  e.g. "I built <Name>, a <category> that <does what> — feedback welcome"
  or a descriptive title if the subreddit dislikes "I built"

FLAIR: <as required by the subreddit>

BODY:
<One or two sentences: the problem, framed the way this community talks about it.>

I made <Name> to <solve it>. <Disclosure: "I'm the developer; it's free/open source" or "it has a free tier; paid is $X/month".>

How it works:
<two to four sentences, at the technical level of this subreddit>

What it's not good at yet:
<honest limits>

<Link: repo / demo / store page. One link, not five.>

<A genuine question for this community: "How do you handle X today?" or "What would make this useful in your setup?">
```

## Worked example (Flakehound, fictional)

*Flakehound is fictional. Numbers are example values. Subreddit names below are illustrative of the kind of community to look for; confirm each one exists and permits project posts before using it.*

### For a language subreddit (e.g. the Rust community)

```text
TITLE:
Flakehound: a CLI that reruns your tests under perturbations to find and explain flaky ones (MIT, written in Rust)

BODY:
Flaky tests in CI were eating a lot of my team's time, and retry plugins only hid them. I built Flakehound to find which tests flake and why. I'm the author; it's MIT licensed with no telemetry.

How it works: it records seed, order and timing for each run, reruns only the tests whose outcomes vary, and bisects over order, parallelism, timing and network faults to find the smallest set of conditions that flips a test. Implementation notes for this sub: it drives cargo test via the libtest JSON output and uses tokio for the scheduler.

Not good at yet: Windows is experimental, and it can't perturb tests that drive their own browsers.

Repo: github.com/<owner>/flakehound

I'd especially like to hear from anyone with large workspaces: does the rerun cost stay acceptable for you?
```

### For a testing or DevOps subreddit

Lead with the CI problem and the GitHub Action, not with Rust. Mention that it works with npm, pytest and go test. Ask how readers currently quarantine flaky tests.

### Weekly self-promotion thread (where required)

```text
Flakehound — finds flaky tests, reproduces them, explains the likely cause. Free, open source CLI + GitHub Action. I'm the author; feedback welcome. github.com/<owner>/flakehound
```

## Variations

### Write-up first, product second

For subreddits that ban project posts but welcome technical content, post a genuine write-up ("What I learned classifying 500 flaky tests", example) with data and method. Mention the tool once, at the end, if the rules allow it. The write-up must stand on its own.

### Results follow-up (weeks later)

A post about what changed since launch, what users found, and what you fixed. Only where the subreddit welcomes updates; many dislike repeat posts.

### Non-developer product (consumer app)

```text
TITLE: I made a shared grocery list for flat-shares that works offline — looking for feedback
BODY:
In our flat the list app never synced in the supermarket basement, so we kept buying duplicates. I built Pantry Ledger (fictional example) to fix that: it works offline, syncs later, and splits receipts. I'm the developer; it's free, with an optional paid plan for receipt scanning.
Not great yet: Android widget is basic; no web version.
<store link>
How do you split shared groceries now?
```

Look for communities about the problem (shared living, budgeting, cooking) rather than app-promotion subreddits, and check every one's self-promotion rule; problem communities are often the strictest.

### Asking for feedback before launch (P1)

Many subreddits allow feedback requests more readily than announcements. Post a specific question ("Would this report format tell you enough to fix the test?") with a screenshot, weeks before launch.

## Posting plan

1. T-60 to T-14: participate genuinely in three to six target subreddits; note each one's rules, flair and allowed days in your [channel submission tracker](../12-checklists/channel-submission-tracker.md).
2. T0 to T+7: one post per subreddit, spaced at least a day apart `(heuristic)`, each rewritten for its audience.
3. Answer every comment for the first several hours; edit the post with fixes ("Edit: Windows build fixed, thanks u/…").
4. Never repost a removed post. Message the moderators politely if you think the removal was a mistake.

## Pre-flight checklist

- [ ] Rules, flair and posting requirements read for each subreddit today.
- [ ] Your account has genuine, non-promotional history there.
- [ ] Post rewritten for this audience; title plain and descriptive.
- [ ] Affiliation disclosed in the body.
- [ ] One link; it works on mobile, without signup if possible.
- [ ] Honest limits included; price stated if there is one.
- [ ] No upvote asks anywhere; no alt accounts; colleagues not seeded to comment.
- [ ] Time blocked to reply.

## Common mistakes

- Cross-posting the same text to ten subreddits in an hour.
- New account, first post is a launch.
- Marketing tone and feature lists; readers respond to the problem and the honest limits.
- Hiding that you are the maker.
- Arguing with moderators or reposting after removal.
- Asking a Discord to "go upvote the Reddit post".

## Related

- [Reddit channel file](../04-channels/launch-platforms/reddit.md) (canonical rules and mechanics)
- [Maker and indie communities](../04-channels/launch-platforms/maker-and-indie-communities.md)
- [Channel submission tracker](../12-checklists/channel-submission-tracker.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Show HN post](show-hn-post.md) · [Product Hunt kit](product-hunt-kit.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It relies on the web-researched [Reddit channel file](../04-channels/launch-platforms/reddit.md); the official references are Reddit's Content Policy and Reddiquette, reachable from [redditinc.com](https://www.redditinc.com/) and [reddit.com](https://www.reddit.com/).

**Verify before relying on this:**

- The current status of the "9:1" self-promotion guideline (no longer official, to the author's knowledge) — Reddit Help Center, self-promotion guidance, at [reddit.com](https://www.reddit.com/).
- The site-wide bans on vote manipulation and undisclosed or multi-account promotion — Reddit Content Policy at [redditinc.com](https://www.redditinc.com/).
- What Reddit treats as spam (repeated cross-posting of one link) — Reddit Help Center spam page.
- Each target subreddit's self-promotion rules, karma or account-age thresholds and allowed days — that subreddit's sidebar and wiki.
- That the example subreddits exist and permit project posts — the subreddits themselves.
