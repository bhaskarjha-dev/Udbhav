# Template: Launch Blog Post

> **Phase:** P2 (drafted in P1) · **Outcomes:** O1, O2, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- You need the **one canonical page** that every other launch asset links to: the Show HN text, the X thread, the LinkedIn post, the email, the press pitch and the newsletter blurbs all point here.
- You are announcing v1.0, a major release, a pivot, funding, or a launch week day.
- You want something that keeps working after the spike: it ranks in search, gets cited by AI answer engines, and can be cross-posted to developer blogging platforms with a canonical link.

Do not use it as the only asset. A blog post is Capture and Compound; it rarely ignites by itself unless it is posted to a spike channel such as [Hacker News](../04-channels/launch-platforms/hacker-news.md).

## Rules in 60 seconds

- **Lead with the problem and the result, not the history.** Paragraph one says what it is, for whom, and what it does that they could not do before. The story of how you built it goes later or into a second post.
- **Show it working within the first screen:** a GIF, a short video, or a terminal transcript, followed by the one-line install.
- **One primary call to action**, repeated at the end, plus a capture option (email or follow) for readers not ready today.
- **Be honest about limits.** A "What it doesn't do yet" section earns more trust from sceptical readers than any adjective. HN and Lobsters readers punish marketing tone (see [Hacker News](../04-channels/launch-platforms/hacker-news.md)).
- **Host it on your own domain** and cross-post with a canonical URL to platforms such as DEV or Hashnode; the platform rules are in [developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md).
- **Make it machine-readable:** a descriptive title tag, Open Graph tags and image (see [website and landing page](../03-assets/01-website-and-landing-page.md)), plain HTML text rather than text in images, and the facts stated plainly so AI engines can quote them ([AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).
- **Length:** 800–1,500 words is usually enough for a launch post `(heuristic)`. Deep technical write-ups can run longer and often do better on HN than announcements `(heuristic)`.

## Fill-in template

```markdown
# [Name]: [what it does] for [whom]
<!-- Alternative title shapes:
     "Introducing [Name], [category] that [result]"
     "[Name] 1.0: [the one change that matters]"
     "We built [Name] because [problem]. Here's how it works." -->

[One-sentence summary: Name is a category that does X for Y, without Z.]

[Demo: GIF / 30-60 s video / terminal transcript. Caption: what the reader is seeing.]

    [one-line install or sign-up command / button]

## The problem

[2-4 sentences. A specific, recognisable situation. Use a concrete scene, not a market statistic you cannot source.]

## What [Name] does

[3-5 short paragraphs or bullets, each a capability phrased as a result:]
- **[Result 1].** [How, in one sentence.]
- **[Result 2].** [How.]
- **[Result 3].** [How.]

## How it works

[The technical idea in plain words. One diagram or code block. This is the section experts read.]

## Try it in [N] minutes

1. [Install]
2. [First command / first action]
3. [What you should see]

[Link to quickstart.]

## What it doesn't do (yet)

- [Honest limitation 1]
- [Honest limitation 2]
- [What's next, with no dates you are not sure of]

## Who's behind it

[1-3 sentences: who you are, why you care, how it's funded or licensed.]

## Get involved

- [Primary CTA: install / star / sign up]
- [Feedback channel: issues, Discord, email]
- [Capture: newsletter / release notes / follow]
- [Optional: sponsor link or team-plan waitlist]

[Thanks: beta users and contributors by name, with their permission.]
```

## Worked example (Flakehound, fictional)

*Flakehound is the knowledge base's fictional running example. Every number below is an example value, not a real measurement.*

```markdown
# Flakehound: find, reproduce and explain flaky tests on your own machine

Flakehound is an open-source CLI (Rust, MIT) that reruns your test suite under controlled conditions, tells you which tests are flaky, reproduces each failure with a single command, and explains the likely cause.

[GIF, 25 s: `flakehound hunt` runs a Jest suite 50 times, flags 3 tests, prints `flakehound repro checkout.spec.ts:88 --seed 4127`, which fails on the first try.]

    brew install flakehound   # also: cargo, npx, uvx, Docker, GitHub Action

## The problem

A test fails in CI. You rerun the job, it passes, you merge. A week later it fails again on someone else's pull request. Nobody can reproduce it locally, so it gets a retry annotation and stays broken.

## What Flakehound does

- **Finds flaky tests before CI does.** `flakehound hunt` reruns the suite with shuffled order, varied timing and isolated state, and reports tests whose result changes.
- **Reproduces a failure on demand.** Every flaky result comes with a seed and a command that replays the same order and timing.
- **Explains the likely cause.** It classifies failures as order dependence, timing, shared state or network, and points at the line.
- **Fits your stack.** Jest, Vitest, pytest, Go test and cargo test in this release.

## How it works

[Diagram: runner wrapper → perturbation engine (order, clock, scheduler) → result comparator → classifier.]

## Try it in 3 minutes

1. `brew install flakehound`
2. `flakehound hunt --runs 50` in your repo
3. Read the report; run the `repro` line for any flagged test.

## What it doesn't do (yet)

- No Java or .NET runners yet.
- Timing perturbation on Windows is limited.
- It does not fix tests for you; it tells you where to look.

## Who's behind it

I'm a solo developer who lost too many afternoons to retry buttons. Flakehound is MIT-licensed and free. A hosted team dashboard (Flakehound Cloud) may follow if teams ask for it; join the waitlist if you would use one.

## Get involved

- Install it and tell me what it found: GitHub issues or the Discord.
- Star the repo if it helped; it helps others find it.
- Release notes by email: flakehound.dev/updates

Thanks to the 40 beta testers (example value) who ran it against their suites and reported every crash.
```

**Why it works:** the title says what and for whom; the GIF proves the claim before any adjective; the limitations section pre-empts the first three HN comments; there is one install line and one capture link.

## Variations

### Non-developer product (fictional example: a scheduling app for dental clinics)

Replace "How it works" with **"A day with [Name]"**: walk through the receptionist's morning before and after, in five to eight steps. Replace the install command with a button and say what happens after the click ("14-day trial, no card" only if true). Put one named customer quote near the top, with permission, and price or "free during beta" stated plainly.

### Release / v2 post

Title: `[Name] 2.0: [biggest change]`. Open with what changed for existing users, then what newcomers get. Include an upgrade section and breaking changes. Credit contributors.

### Technical deep dive (the post that often travels further on HN)

Title the post after the hard problem, not the product: "How we reproduce timing-dependent test failures deterministically". The product appears in the intro and the end. Submit as a normal link, not as Show HN, unless readers can try the tool (see [Hacker News](../04-channels/launch-platforms/hacker-news.md)).

### Research or AI model release

Add **Results** (with the exact benchmark, setting and comparison, and a link to the paper or eval code), **Limitations and risks**, and **How to access**. See [AI launches](../10-case-studies/03-ai-launches.md) and [research breakthrough scenario](../09-scenarios/05-research-breakthrough-or-paper.md).

## Pre-flight checklist

- [ ] Title states what and for whom in under ~70 characters, so search results do not truncate it `(heuristic)`.
- [ ] Demo visible without scrolling on a phone.
- [ ] Install or sign-up step tested on a clean machine or fresh browser profile today.
- [ ] Every number is real and sourced, or clearly labelled as an example.
- [ ] Every testimonial or thank-you named with permission.
- [ ] Open Graph title, description and image set; preview checked in LinkedIn's Post Inspector and a chat app.
- [ ] Canonical URL set; cross-posts point back to it.
- [ ] Links tagged so you can attribute traffic ([analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).
- [ ] Email capture works and sends a confirmation.
- [ ] Page served statically or cached; survives a front-page spike ([website](../03-assets/01-website-and-landing-page.md)).
- [ ] Published before the first spike-channel post goes out ([launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)).

## Common mistakes

- Opening with "We're excited to announce". Readers skip to the first concrete sentence; make that sentence the first one.
- Three paragraphs of origin story before the reader learns what the product does.
- Superlatives ("revolutionary", "blazing fast") without a measurement. Replace with the measurement or delete.
- Benchmark claims without the setup. Sceptical readers will rerun them.
- No limitations section, so the comments write it for you.
- Hosting the only copy on a third-party platform you do not control.
- Five calls to action of equal weight.
- Forgetting to update the post with what happened (a short "Update" note with fixes from launch-day feedback builds trust).

## Related

- [Positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)
- [Launch content inventory](../03-assets/06-launch-content-inventory.md)
- [SEO and content marketing](../04-channels/amplification/seo-and-content-marketing.md)
- [Show HN post template](show-hn-post.md) · [X launch thread](x-launch-thread.md) · [LinkedIn launch post](linkedin-launch-post.md) · [Launch email sequence](launch-email-sequence.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [Hacker News](../04-channels/launch-platforms/hacker-news.md), [developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md), [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md), [website and landing page](../03-assets/01-website-and-landing-page.md), [PLAYBOOK.md](../PLAYBOOK.md).

**Verify before relying on this:**

- That DEV and Hashnode still support a canonical URL field for cross-posts: each platform's editor help pages (dev.to, hashnode.com).
- The title length at which Google truncates titles in results (roughly 50–70 characters is a heuristic, measured in pixels): Google Search Central documentation on title links.
- Show HN rules on what may be submitted as Show HN versus a normal link: the Show HN guidelines at news.ycombinator.com/showhn.html.
- LinkedIn Post Inspector still exists and refreshes cached previews: LinkedIn's Post Inspector page.
