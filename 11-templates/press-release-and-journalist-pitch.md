# Press Release and Journalist Pitch

> **Phase:** P1–P3 · **Outcomes:** O6, O1, O7 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- You have news a reporter's readers would care about: a launch that people can use today, a number that surprises (usage, performance, a benchmark), a first-of-its-kind capability, funding, or a story about a real problem with real people in it.
- You already have proof from earlier in the cascade (beta users, a community result, a public repository). Press is an **Amplify** channel: journalists rarely cover something nobody has used yet `(heuristic)`.
- Use the **press release** as a reference document on your site and in your press kit, not as the pitch. Use the **short pitch** for one named journalist who covers your beat. Use the **embargo pitch** when you want coverage to land on launch morning. Use the **follow-up** once, three to five working days later.
- Skip press entirely if your outcome is O2 adoption by developers and you are Tier S: a Show HN, a newsletter mention and a good README usually move more installs than a trade-press article `(heuristic)`. See [press and media relations](../04-channels/amplification/press-and-media-relations.md).

## Rules in 60 seconds

Canonical detail: [press and media relations](../04-channels/amplification/press-and-media-relations.md). Platform-specific rules do not apply here; these are professional norms, labelled as such.

1. **One journalist, one email, personalised.** Name a recent article of theirs and say why this fits their beat. Never bcc a list `(heuristic)`.
2. **Subject line = the news.** No "exciting", "revolutionary", "game-changing". Reporters delete hype on sight `(heuristic)`.
3. **Embargoes are agreements, not announcements.** Ask "Would you accept this under embargo until [date, time, timezone]?" and send details only after a yes. An embargo sent unasked binds nobody `(heuristic; standard newsroom practice)`.
4. **Exclusives are offered to one outlet at a time**, with a deadline for an answer.
5. **Never misstate a number.** Every figure in a release must be true on the day it publishes and traceable to a source you can show.
6. **No attachments in a cold email**; link to a press kit page ([brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)).
7. **Follow up once.** Silence after one follow-up is an answer.
8. **Funding, financial or securities claims** may carry legal obligations. This is not legal advice: have counsel review anything about fundraising, revenue or forward-looking statements.

## Template 1: Press release

```text
FOR IMMEDIATE RELEASE   |   or: EMBARGOED UNTIL [Day, DD Month YYYY, HH:MM TZ]

[Headline: who did what, in plain words, under ~12 words]
[Subhead: the one fact that makes it matter — a number, a first, a customer]

[CITY], [DATE] — [Company/creator] today [released / launched / announced] [product], a [category] that [does what] for [whom]. [One sentence on the problem, with a concrete cost: time, money, risk.]

[Paragraph 2 — how it works, in two or three sentences a non-specialist understands. One concrete example.]

[Paragraph 3 — proof. Usage, benchmark, early users, a named customer who has agreed to be named. Every number sourced and dated.]

"[Quote from the founder: a point of view or the reason it exists, not a restatement of features.]" said [Name], [title].

"[Quote from a real user who has approved the exact wording.]" said [Name], [title, organisation].

[Paragraph 4 — availability: price, platforms, where to get it, licence, what is free.]

[Paragraph 5 — what comes next, without promises you cannot keep.]

About [Company/creator]
[Two or three factual sentences. Founded, location, what it builds.]

Media contact
[Name] · [email] · [phone, optional] · Press kit: [URL]

###
```

## Template 2: Short journalist pitch (cold)

```text
Subject: [Specific news in under ~8 words, e.g. "Open-source tool that reproduces flaky tests locally"]

Hi [First name],

You wrote [article title] on [date] about [their angle]. [Product] [does what] — [one concrete number or example that extends their story].

Why now: [the news hook — release today, a milestone, a trend you have data on].

Proof: [one or two facts with sources: users, benchmark, repository, a user willing to talk].

I can offer [a demo / a user to interview / the data set / an early build]. Press kit: [URL].

Would this be useful for you?

[Name]
[Title, product, one link]
```

## Template 3: Embargo pitch (two steps)

```text
STEP 1 — ASK (send 5–10 working days before T0; heuristic)

Subject: Under embargo? [the news in under ~8 words]

Hi [First name],

On [day, date] at [HH:MM TZ] we release [product], which [does what] for [whom]. Given your coverage of [beat / article], I think it fits your readers because [reason].

Would you accept details under embargo until then? If yes, I'll send the release, a pre-release build and time with [founder / a user].

[Name]

STEP 2 — AFTER A YES

Subject: [Product] details — embargoed until [day, date, HH:MM TZ]

Thanks, [First name]. Everything below is under embargo until [day, date, HH:MM TZ].
- Release: [link, unlisted]
- Build / demo access: [link, credentials if any]
- Data behind the claims: [link]
- Interview slots: [three options with timezone]
I'll tell you immediately if the time moves.
```

## Template 4: Follow-up (once)

```text
Subject: Re: [original subject]

Hi [First name],

Following up once in case this got buried. Since I wrote: [one new fact — a number, a user, a release detail].

If it's not a fit, no reply needed — thanks for reading.

[Name]
```

## Worked example: Flakehound (fictional)

*Flakehound is a fictional open-source CLI; every figure below is an **example value**, not a real result.*

**Press release (excerpt)**

> **Flakehound, a free tool that finds and explains flaky tests, released today**
> Open-source CLI reproduces intermittent test failures on a developer's laptop
>
> [CITY], 12 January 2027 — Independent developer [Name] today released Flakehound 1.0, an open-source command-line tool (MIT licence) that detects, reproduces and explains flaky tests locally and in CI. Flaky tests — tests that pass and fail without a code change — cost teams reruns, blocked merges and lost trust in their test suites.
>
> Flakehound reruns a suspect test under controlled variation (ordering, timing, parallelism, environment) and reports the condition that makes it fail, with a one-line reproduction command.
>
> During a three-month beta, 140 developers *(example value)* ran Flakehound on their own projects; the public repository passed 2,000 GitHub stars *(example value)* in its first week of preview.
>
> "Most teams treat a flaky test as bad luck and press rerun. I wanted a tool that turns it into a bug report," said [Name], creator of Flakehound.
>
> Flakehound is free and installs with `brew`, `cargo`, `npx`, `pip`/`uvx`, Docker or a GitHub Action from flakehound.dev.

The user quote is omitted on purpose: include one only when a real user has approved the exact words.

**Short pitch**

> Subject: Open-source tool that reproduces flaky tests locally
>
> Hi [First name], you wrote about CI costs at [outlet] last month. Flakehound, an open-source CLI released today, reruns a failing test under controlled variation and prints the condition that breaks it. In beta, 140 developers *(example value)* used it; [beta user, with permission] is happy to talk about the bug it found in their payment service. Press kit: flakehound.dev/press. Useful for you?

**Follow-up**

> Following up once. Since I wrote, the repo reached the Hacker News front page *(example value — state only if true)* and [company] added it to their CI. If it's not a fit, no reply needed.

## Variations

- **Non-developer product (consumer app, fictional "Pantrywise" meal-planning app):** lead the release with a household outcome ("cuts weekly food waste, according to a four-week trial with 60 households" — *example value; run and document the trial before claiming it*), pitch lifestyle, personal-finance or local reporters, and offer a real family to interview rather than a technical demo.
- **Research result:** headline the finding, not the lab; link the paper and data; offer the lead author and an independent expert who has read it. See [research breakthrough scenario](../09-scenarios/05-research-breakthrough-or-paper.md).
- **Funding announcement:** news is what the money enables plus a traction fact; offer an exclusive to one outlet first. See [fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md).
- **Trade press / newsletter writer:** same short pitch, shorter; most newsletter editors want a link and one sentence ([outreach templates](influencer-and-newsletter-outreach.md)).
- **Exclusive offer:** add "I'm offering this to you first as an exclusive until [time/date]; if you pass, I'll offer it elsewhere."

## Pre-flight checklist

- [ ] News hook passes the "so what for their readers" test in one sentence.
- [ ] Every number is true, dated, and backed by a link or file you can share.
- [ ] Every quote is real and approved in writing by the person quoted.
- [ ] Press kit page live: logo, screenshots, short video, founder photo and bio, fact sheet ([press kit](../03-assets/05-brand-visuals-and-press-kit.md)).
- [ ] Journalist list built from recent bylines on your beat (10–30 names for Tier S/M, heuristic), each with a personal first line.
- [ ] Embargo time stated with date, time and timezone, and aligned with the [master timeline](../05-launch-execution/01-master-timeline.md).
- [ ] Product works for a stranger on launch morning (demo account, no waitlist).
- [ ] Someone available to answer reporters during launch day ([runbook](../05-launch-execution/02-launch-day-runbook.md)).
- [ ] Legal review of any financial or forward-looking statements (Tier M/L).

## Common mistakes

- Sending the press release as the pitch. Nobody reads a wall of boilerplate in a cold email.
- Hype words and superlatives without evidence ("the world's first", "revolutionary").
- Mass bcc emails and pay-to-distribute wire services as a substitute for relationships; wire distribution rarely produces editorial coverage on its own `(heuristic)`.
- Sending embargoed material before the journalist has agreed to the embargo.
- Pitching a waitlist. Reporters prefer things readers can use.
- Following up three times, or on social media after an email was ignored.
- Inventing a "customer quote" or rounding numbers upward.

## Related

- [Press and media relations](../04-channels/amplification/press-and-media-relations.md)
- [Brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)
- [Positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)
- [Master timeline](../05-launch-execution/01-master-timeline.md)
- [Launch blog post template](launch-blog-post.md)
- [Templates index](README.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [press and media relations](../04-channels/amplification/press-and-media-relations.md), [master timeline](../05-launch-execution/01-master-timeline.md), [PLAYBOOK](../PLAYBOOK.md).
- The norms on embargoes, exclusives and follow-ups are practitioner conventions, labelled `(heuristic)`; no statistics are given.

**Verify before relying on this:**

- That embargoes bind only after explicit agreement — check the ethics guidance of a press body such as the Society of Professional Journalists (spj.org) and the target outlet's own policy.
- Lead time of 5–10 working days for embargo pitches — check against [press and media relations](../04-channels/amplification/press-and-media-relations.md) once researched.
- That wire-service distribution rarely yields editorial coverage — check the wire service's own reporting and independent PR practitioner data.
- Legal requirements for funding or financial announcements in your jurisdiction — check with counsel and the securities regulator's site (for the US, sec.gov).
- Disclosure rules if a journalist received a free product or paid trip — check the outlet's ethics policy and the FTC Endorsement Guides on ftc.gov.
