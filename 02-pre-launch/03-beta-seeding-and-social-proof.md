# Beta Seeding and Social Proof

> **Phase:** P1 (T-90 to T-1) · **Outcomes:** O2, O3, O8, O6 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Before the public launch, get 10 to 100 real users by hand: personal messages to people who have the problem now, one conversation at a time. This is the step every later channel depends on ([Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html)).
- Recruit where the pain is visible: issues and forum threads where people complain about the problem, your own network filtered by role, and small communities you already belong to. Expect roughly 1 in 5 to 1 in 10 well-targeted messages to turn into a tester `(heuristic)`.
- Run the beta as a friction hunt: watch people use it, fix the top three blockers each week, and log every quote.
- Ask for testimonials at the moment of success, with a specific prompt and an explicit permission line. Collect four kinds of proof: quotes, numbers (benchmarks, before/after), logos or named users, and third-party validation.
- Identify 3 to 10 champions — users who got real value and like you — and brief them for launch day without ever asking for votes.
- Never fake proof: no invented testimonials, paid reviews without disclosure, bought stars or sock-puppet accounts. See [ethics and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Private beta vs design partners

| Model | Size | Best for | What you give | What you get |
|---|---|---|---|---|
| Friends-and-network alpha | 3–10 | Catching crashes and obvious confusion | Early access | Bug reports; not proof (friends are biased) |
| Private beta | 10–100 | Developer tools, consumer apps, SaaS | Early access, direct line to you, credit in release notes | Friction data, retention signal, testimonials |
| Design partners | 3–8 organisations | B2B, Flakehound Cloud-type team products | Influence over roadmap, free or discounted period, priority support | Weekly feedback, logo and case study rights, first paid conversions |
| Open beta / soft launch | Unlimited, unannounced | Testing spike readiness | Public access without noise | Real-world install data before T0 |

Write a one-paragraph beta agreement even for an informal beta: what they get, what you ask (a 20-minute call, two feedback replies, permission to quote if they agree later), how long it runs and what happens to their data. For design partners, put logo use and case-study rights in writing up front; it is much harder to ask later `(heuristic)`.

## Recruiting the first 10–100 users by hand

### Where to find them

1. **Public pain.** Search issue trackers of adjacent tools, Stack Overflow, Reddit, forums and social posts for people describing the problem in their own words. For Flakehound (fictional): issues titled "intermittent failure", "flaky test", "passes locally fails in CI" in popular test-runner repositories.
2. **Your network, filtered.** List everyone who has the role and the problem (former colleagues, classmates, conference contacts). Not everyone you know.
3. **Small rooms.** Discord or Slack communities, meetups and subreddits where you already participate; follow each room's self-promotion rules. See [Reddit](../04-channels/launch-platforms/reddit.md) and [maker communities](../04-channels/launch-platforms/maker-and-indie-communities.md).
4. **Your audience.** Waitlist and newsletter subscribers: email them personally, not as a blast. See [audience building](02-audience-building-and-waitlists.md).
5. **Adjacent maintainers and creators** who write about the problem.

### Script 1: reply to public pain (comment or DM)

```text
Hi [name] — saw your [issue/post] about [their exact problem, in their words].
I've been building [product], a [one-liner] that [specific outcome relevant to their case].
It's early and free. Would you be up for trying it on [their project/case]? I'll help you set it up and fix anything that gets in the way.
No worries if not — and if you've already solved it, I'd love to know how.
```

Rules: reply only where it genuinely answers the question, disclose that you built it, one message, no follow-up chain in public. A useful answer that mentions your tool is welcome in most rooms; a drive-by link is spam `(heuristic)`.

### Script 2: direct email to a filtered contact

```text
Subject: 20 minutes on [problem]?

Hi [name],
You mentioned [context — team, stack, past conversation]. I'm building [product]: [one-liner].
I'm looking for 10 people who deal with [problem] to try it before public launch, and I think you're one of them.
What it involves: a 20-minute call where you try it on your own [codebase/workflow] while I watch, and a short reply a week later.
What you get: early access, I fix your blockers first, and credit in the release notes if you like.
Could you do [two specific time slots]?
[Your name]
```

### Script 3: waitlist personal invite

```text
Subject: You're in — and a question

Hi [first name], thanks for signing up for [product]. You're in the first group.
Install: [one-line command or link]. First result should take about [N] minutes.
One question: what made you sign up? Just hit reply — I read every answer.
```

The reply-to question is the trick: it gives you the language of the pain for your copy, and the people who reply are your best testers `(heuristic)`.

### Script 4: design-partner ask (B2B)

```text
Hi [name],
We're building [product] for [role] at teams like [their company] who struggle with [problem].
We're choosing [3–5] design partners for [dates]. Partners get [free period / discount], a weekly 30-minute call with me, and real influence on the roadmap.
In return we ask for honest feedback, and — if it works for you — permission to name [company] and share a short case study at launch.
Worth a 20-minute conversation?
```

### Cadence and numbers

- Send 10 to 20 personal messages a day for two to three weeks, track them in a simple sheet (name, source, sent, replied, onboarded, used again, quote, permission) — the same lightweight CRM as in [supporter mobilization](04-supporter-and-relationship-mobilization.md).
- One polite follow-up after 4–7 days; then stop.
- Onboard the first ten personally, on a call or screen share. Watching is the point: this is your [TTFV audit](01-launch-readiness-and-time-to-value.md) with real users.

## How known products found their first users

Labels: "described by" means the founder or a primary essay describes it; "reported" means widely retold, check before quoting.

| Product | What they did | Basis |
|---|---|---|
| Stripe | Founders installed the product for early users on the spot rather than sending a link — the "Collison installation" | Described in [Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html) |
| Airbnb | Founders went to New York hosts in person, helped them and improved their listing photos | Described in [Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html) |
| Dropbox | A demo video aimed at the Digg/HN audience drove a waitlist before broad availability; an early Hacker News post | Reported, and told by founder Drew Houston in talks; see [startups and SaaS case studies](../10-case-studies/02-startups-and-saas.md) |
| Reddit | Founders seeded early content themselves, including from multiple accounts, so the site did not look empty | Reported from founder interviews; **a cautionary example**: today this would be astroturfing on most platforms. Seed honestly with your own named posts and invited users instead |
| Pinterest | Founder personally emailed and met early users and recruited design bloggers and local meetups | Reported from founder talks |
| Product Hunt | Began as an email newsletter built in a short time to test the idea with a community of makers before the site existed | Reported by its founder; see [Product Hunt](../04-channels/launch-platforms/product-hunt.md) |

For open-source tools, the repository's own researched cases are the better reference: see [open source and developer tool case studies](../10-case-studies/01-open-source-and-developer-tools.md) and [AI launches](../10-case-studies/03-ai-launches.md). The common thread across all of them: the founders did the unscalable, personal work first, and the public launch amplified something that already worked for a small group `(inference)`.

## Running the beta as a friction hunt

1. **Week 1:** onboard 5–10 people live. Log every hesitation and question.
2. **Each Friday:** rank frictions by how many people hit them × how badly; fix the top three; ship; tell testers what you fixed ("you asked, we shipped" builds champions).
3. **Day 7 check-in** with every tester: "Did you use it again? What for? What stopped you?" This is your retention signal for the [readiness bar](01-launch-readiness-and-time-to-value.md).
4. **Grow in rings:** 10 → 30 → 100 only when the previous ring reaches first value without your help.
5. **Exit criteria** for the beta: readiness gates 1–3 pass and you hold enough proof (below).

## Collecting proof before launch

### The proof inventory (target by T-14)

| Proof type | Target | Example for Flakehound (fictional) |
|---|---|---|
| Testimonial quotes with name and role | 3–5 | "[Quote], — [Name], [role] at [company]" (real, permissioned) |
| Numbers | 1–3 | "Found 14 flaky tests in our 3,000-test suite in one run" from a beta user's report — only real measured figures |
| Benchmark | 1 reproducible | Runtime overhead vs plain test run, with scripts published so anyone can reproduce |
| Logos / named users | 3+ with written permission | Companies or well-known projects using it |
| Case study | 1 short | Problem → what they did → result → quote, 300–600 words |
| Third-party validation | any | A maintainer's endorsement, inclusion in a curated list, a newsletter mention, a talk accepted |

Benchmarks: publish the method, hardware, versions and scripts, compare against the strongest fair baseline, and state where you lose. Developer audiences test claims, and a benchmark caught cherry-picking damages the launch more than having none `(heuristic)`.

### Script 5: testimonial request at the moment of success

Ask when they have just had a win (a bug found, a report shared, a thank-you message).

```text
That's great to hear — thanks for telling me.
Would you be willing to let me quote you on the site and in the launch post? Something like a sentence on [the problem it solved for you] and [what changed].
Happy to draft it from what you just wrote for you to edit, or you can write your own.
Please also tell me how you'd like to be named: full name + role + company, name + role, or anonymous.
Nothing goes public until you've approved the exact wording.
```

Drafting from their own words is acceptable only if they approve the final text; never publish a quote they did not approve. Store the approval message.

### Script 6: logo and case-study permission (B2B)

```text
Hi [name], with launch on [date], could we:
1. show [company]'s logo under "Used by", and
2. publish a short case study (draft attached, ~400 words, your quote highlighted)?
Your legal or comms team may need to approve; I'm happy to adjust anything. If logo use isn't possible, a quote attributed to "[role] at a [industry] company" is helpful too.
```

Many companies require communications or legal approval for logo use; ask early and accept "no" gracefully `(heuristic)`.

### Script 7: champion briefing (T-3)

```text
Hi [name], [product] goes public on [date] at [time, timezone] on [channel].
You've been one of the most helpful early users, so I wanted you to hear it first.
If you'd like to help, the most useful thing is to share your honest experience where you'd normally talk about tools like this — your own words, whatever they are.
Please don't upvote on request or post on behalf of others; platforms penalise that and so would I.
Link (live on the day): [link]. Thank you for shaping this.
```

This follows the platform-rule guidance in [Hacker News](../04-channels/launch-platforms/hacker-news.md) and [Product Hunt](../04-channels/launch-platforms/product-hunt.md): share the link, never ask for votes.

## Identifying champions

Signals that a tester is a champion: used it again unprompted; filed detailed issues or a pull request; mentioned it publicly without being asked; brought a colleague; asked about the paid plan. Give champions early access to every release, public credit, a direct line to you, and something to share (a badge, a short write-up of their result). Detail on mobilising them: [supporter mobilization](04-supporter-and-relationship-mobilization.md); long term: [community and contributors](../06-post-launch-growth/02-community-and-contributors.md).

## Non-developer products

- **Consumer app:** recruit testers from the specific community (a running club for a running app); use the platform's official beta channels (TestFlight on iOS, testing tracks in Google Play) and check their current limits on the official help pages. App-store reviews must never be incentivised or written by you or staff.
- **SaaS:** design partners from your network and LinkedIn, with sample-data onboarding; testimonials should name the measurable outcome.
- **Hardware:** a small batch of beta units to target users and reviewers; collect video testimonials and unboxing reactions with permission.
- **Book or course:** advance readers or a pilot cohort; endorsements ("blurbs") from people the audience recognises; quotes from pilot students with results.
- **Research:** share preprints with a few groups who can reproduce results; their independent replication is the strongest third-party validation.

## Ethics and disclosure

- Testimonials must be genuine, from real users, and represent typical experience or be labelled; in the US the FTC's endorsement guides and its rule on fake reviews apply, and other jurisdictions have similar consumer-protection rules. Not legal advice.
- Disclose any material connection (free access, payment, friendship, employment) when a champion posts about you.
- No incentive in exchange for positive reviews or votes. A thank-you gift for feedback is different from payment for praise; keep the line clear.

## Mistakes that kill it

- Counting friends' compliments as validation.
- Recruiting with a mass blast instead of individual messages.
- Collecting quotes after launch, when the moment of excitement has passed.
- Unapproved or edited testimonials.
- Benchmarks without reproducible scripts.
- Asking beta users to "upvote us at 12:01".

## Related

- [Launch readiness and time-to-value](01-launch-readiness-and-time-to-value.md)
- [Audience building and waitlists](02-audience-building-and-waitlists.md)
- [Supporter and relationship mobilization](04-supporter-and-relationship-mobilization.md)
- [Validation and message testing](05-validation-and-message-testing.md)
- [Virality and word-of-mouth mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)
- [Audience, ICP and beachhead](../01-foundations/04-audience-icp-and-beachhead.md)
- [Supporter mobilization messages](../11-templates/supporter-mobilization-messages.md)
- [Launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [PLAYBOOK.md](../PLAYBOOK.md) (step 2), [launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [startups and SaaS case studies](../10-case-studies/02-startups-and-saas.md), [open source case studies](../10-case-studies/01-open-source-and-developer-tools.md).
- Canonical references: [Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html) (Stripe and Airbnb examples, recruiting users by hand); FTC endorsement guides and fake-review rule; Apple TestFlight and Google Play testing documentation.
- Response rates, proof targets and cadence are editorial heuristics.

**Verify before relying on this:**

- The Stripe "Collison installation" and Airbnb New York examples as described — [Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html).
- Dropbox's demo-video waitlist and early Hacker News post — Drew Houston's own talks or posts; cross-check with [startups and SaaS case studies](../10-case-studies/02-startups-and-saas.md).
- Reddit founders seeding content with multiple accounts — founder interviews (primary source needed before quoting).
- Pinterest's founder-led early recruitment and Product Hunt's start as an email newsletter — each founder's own published account.
- Current US rules on testimonials, endorsements and fake reviews — FTC Endorsement Guides and the FTC rule on consumer reviews and testimonials, ftc.gov.
- Current tester limits and review requirements for TestFlight and Google Play testing tracks — Apple Developer TestFlight documentation; Google Play Console help.
