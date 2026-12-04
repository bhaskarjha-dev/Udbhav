# Template: Show HN Post

> **Phase:** P1–P2 · **Outcomes:** O1, O2, O7, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- A Show HN is for something people can try now. The title is `Show HN: <Name> – <what it does, plainly>`; the text is a short first-person note from the maker; the link goes to the thing itself (repo, demo, install page), not a waitlist.
- Never ask anyone to upvote or comment. Post when you can answer comments for six hours.
- Rules live in the canonical [Hacker News channel file](../04-channels/launch-platforms/hacker-news.md); this file gives copy only.

## When to use

- You have a working product that a technical reader can try in minutes, ideally without signing up: a CLI, library, open model, hosted demo, hardware with a real demo, or research with code.
- You have a genuine HN account with comment history (see the posting limit described in the [channel file](../04-channels/launch-platforms/hacker-news.md)).
- Do not use it for a landing page, waitlist, fundraiser, newsletter or blog post about a product. Write a normal submission (or nothing) instead.

## Rules in 60 seconds

Canonical source: [Hacker News channel file](../04-channels/launch-platforms/hacker-news.md), which quotes the official [Show HN guidelines](https://news.ycombinator.com/showhn.html) and [Guidelines](https://news.ycombinator.com/newsguidelines.html). Summary:

1. **Try-able now.** Readers must be able to use it. Sign-up walls, landing pages and reading material are off topic for Show HN.
2. **Title format:** begin with `Show HN:`. Keep it factual: no superlatives, no "the best", no clickbait, no exclamation marks. HN's title field is limited to 80 characters to the author's knowledge (verify in the submit form).
3. **No vote solicitation**, from anyone, in any channel. A voting-ring detector and moderators act on it.
4. **Your own words.** The channel file records that the 2026 guidelines exclude generated or AI-edited text and "quickly-generated one-offs". Write the post yourself.
5. **Be there.** Answer questions directly, accept criticism without arguing, and don't have friends post comments.
6. **One shot, then the official route.** If it sinks, follow the repost and second-chance guidance in the channel file rather than reposting repeatedly.

## Fill-in template

The title field, URL field and text field are separate. Leaving the URL empty and putting the link in the text is also acceptable; for a repo or demo, use the URL field.

```text
TITLE (≤ 80 chars):
Show HN: <Name> – <verb phrase saying what it does> <for whom / in what context>

URL:
<link to the try-able thing: repo, demo, or install page>

TEXT:
Hi HN, I'm <first name>. I built <Name> because <specific problem you had, one or two sentences, with a concrete detail>.

It <what it does, mechanically, in one or two sentences>. Try it with:

    <one-line install or a demo link that needs no account>

How it works: <two to four sentences on the interesting technical part: the approach, the trade-off, what was hard>.

What it doesn't do yet: <honest limits, known rough edges, platforms not supported>.

<Licence / pricing in one line: "MIT licensed, no telemetry" or "free tier, paid plan for teams at <price>">.

I'd especially like feedback on <one or two specific questions>. I'll be here answering questions today.
```

Length: 120–300 words of text is enough `(heuristic)`. No marketing headers, no bullet walls, no emoji, no links to social profiles.

## Worked example (Flakehound, fictional)

*Flakehound is the knowledge base's fictional running example. Every figure below is an example value, not a real result.*

```text
TITLE:
Show HN: Flakehound – find, reproduce and explain flaky tests locally and in CI

URL:
https://github.com/<owner>/flakehound   (example placeholder)

TEXT:
Hi HN, I'm <name>. On my last team about one CI run in ten (example value) failed for reasons nobody could reproduce, and we got into the habit of clicking "re-run" until it went green. I built Flakehound to stop guessing.

It's a single Rust binary that reruns a test suite under controlled perturbations (ordering, parallelism, timing, network faults), detects which tests change outcome, and writes a short report saying what the test depends on: shared state, wall-clock time, test order or an external call. Try it in a repo with a test suite:

    brew install flakehound && flakehound hunt -- cargo test

It also runs via cargo, npx, uvx and Docker, and there's a GitHub Action.

How it works: it records each run's seed, order and timings, then bisects over the perturbation space to find the smallest set of conditions that flips a test. Most of the effort went into keeping reruns cheap: it only reruns tests whose outcome varied, so a typical hunt costs a few times the suite's runtime, not hundreds.

What it doesn't do yet: Windows support is experimental, and it can't perturb tests that spawn their own browsers. It explains causes as likely, not certain.

MIT licensed, no telemetry. A hosted team dashboard may come later; the CLI stays free.

I'd like feedback on the report format and on test runners you'd want supported next. I'll be here all day.
```

Why it works: the title says what it does in plain words; the first line gives a real reason; the install line is one command; the technical paragraph gives HN something to discuss; the limits section pre-empts the top critical comment.

## Variations

### Hosted demo (SaaS or web tool)

```text
Show HN: <Name> – <what it does> (demo, no signup)
...
You can try it without an account at <demo URL>; it resets every hour and has sample data loaded.
```

Put "no signup" in the title only if it is true.

### Open model or research code

```text
Show HN: <Name> – <task> model that runs on <hardware> (<licence>)
...
Weights and code: <repo>. Eval: <benchmark>, <your score> vs <baseline>, script in /eval so you can reproduce it.
```

Give the numbers with how to reproduce them; HN readers will check.

### Non-developer product (consumer app or hardware)

Show HN suits non-developer products only when readers can try them and the build is interesting. Lead with the making.

```text
Show HN: <Name> – a <category> I built for <specific situation>
...
I'm a <role>, not a professional developer / I built this with <stack> over <period>.
Try it: <web link or app store link; say if it's iOS-only>.
The hard part was <technical or design problem>.
```

Example shape (fictional): `Show HN: Pantry Ledger – a shared grocery list that works offline for flat-shares`. If the product has nothing technical to discuss and requires an account, skip Show HN and use [Product Hunt](product-hunt-kit.md) or [Reddit](reddit-posts.md).

### Relaunch after a major release

`Show HN: Flakehound 1.0 – <new capability>`. Say in the first line what changed since any previous Show HN and link it.

## Pre-flight checklist

- [ ] The link works in a private window, on a clean machine, with no account. Install command tested.
- [ ] Title starts `Show HN:`, fits the field, contains no superlatives or hype words.
- [ ] Text written by you, in first person, with an honest "doesn't do yet" paragraph.
- [ ] README or landing page answers "what, why, how to install, licence" in the first screen ([README template](readme-template.md)).
- [ ] Site and demo can take a spike (static hosting, rate limits).
- [ ] Account has real comment history; you have read the current guidelines today.
- [ ] Nobody has been asked to upvote or comment. No "we're on HN!" mass messages with a vote ask.
- [ ] You have six free hours after posting. Timing guidance: see the [channel file](../04-channels/launch-platforms/hacker-news.md).
- [ ] Capture ready: stars, install, or an email field on the docs, not a pop-up.

## Common mistakes

- Linking a waitlist or marketing page. Off topic for Show HN.
- Marketing voice ("revolutionary", "10x", "game-changing"). It reads as an ad and draws flags.
- A title that names the product but not what it does: `Show HN: Flakehound` alone.
- Asking a Slack, Discord or newsletter to "show some love". This is vote solicitation.
- Arguing with critics, or having colleagues reply for you.
- Hiding the price or licence, which becomes the top comment.
- Posting and leaving. Unanswered questions in the first hour sink the thread.

## Related

- [Hacker News channel file](../04-channels/launch-platforms/hacker-news.md) (canonical rules)
- [GitHub repo and README](../03-assets/03-github-repo-and-readme.md) · [README template](readme-template.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) · [Launch-day checklist](../12-checklists/launch-day-checklist.md)
- [Solo developer open-source tool scenario](../09-scenarios/01-solo-developer-open-source-tool.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It relies on the web-researched [Hacker News channel file](../04-channels/launch-platforms/hacker-news.md) for platform rules and on the official [Show HN guidelines](https://news.ycombinator.com/showhn.html) and [Hacker News guidelines](https://news.ycombinator.com/newsguidelines.html), named here and not re-read for this file.

**Verify before relying on this:**

- That a Show HN title must begin with `Show HN:` and the content must be try-able without sign-up — [Show HN guidelines](https://news.ycombinator.com/showhn.html).
- The 80-character title limit — the HN submit form at [news.ycombinator.com](https://news.ycombinator.com/).
- The ban on generated or AI-edited text and "quickly-generated one-offs" (reported in the channel file as a 2026 change) — [Show HN guidelines](https://news.ycombinator.com/showhn.html) and [Guidelines](https://news.ycombinator.com/newsguidelines.html).
- The posting restriction for accounts without HN history — the `/showlim` page linked in the [channel file](../04-channels/launch-platforms/hacker-news.md).
- The ban on soliciting votes or comments — [Guidelines](https://news.ycombinator.com/newsguidelines.html) and the HN FAQ.
- The repost and second-chance procedure — HN FAQ at [news.ycombinator.com](https://news.ycombinator.com/).
