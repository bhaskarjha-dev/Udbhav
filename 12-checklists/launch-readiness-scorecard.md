# Launch Readiness Scorecard

> **Phase:** P1 (baseline near T-30, decision at T-14 to T-8, gate re-check at T-1) · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-11-28)

## TL;DR

- Ten dimensions, each scored 0 to 5 against a written description and multiplied by a weight. The weights sum to 100, so the result is a number from 0 to 100, plus a set of gates.
- **Go** at 70 or more with no gate tripped. **Delay** at 50 to 69, or when a delay gate trips. **No-go** below 50, or when product truth or time-to-first-value scores 0 or 1, or a compliance blocker is open.
- The weights, gates and thresholds are **editorial judgment**, not measured values. Use them as a discipline, not as a prediction.
- Score evidence, not hope. A level counts only if you can point to the artefact that proves every clause in it: a recording, a link, a number, a signed permission.
- The Launch Equation is multiplicative, so a high total cannot buy back a zero. That is what the gates are for.
- A delay means "keep seeding in small rooms and work the fix list". It never means "stop". A late launch costs little; a first impression spent on a broken install costs the room.

## How to score

1. Choose the weight column (default, or one of the variants below) **before** you score, and write down why.
2. For each dimension, read the levels from 0 upward and stop at the last one whose every clause you can prove. No half points. When in doubt, take the lower level.
3. Write the evidence beside each score. No evidence, no points.
4. Ask one person outside the project to score product truth, time-to-first-value, positioning and assets from the public artefacts alone. Where they score lower, use their score.
5. Points for a dimension = score × weight ÷ 5. Add the ten results.
6. Apply the gates first, then the thresholds.
7. Build the fix list. For every dimension below 4, the points available are (4 − score) × weight ÷ 5. Rank the fixes by points per day of work and do them in that order.

Score three times: a baseline near T-30 to direct the work, the decision at T-14 to T-8 (the slot the [playbook](../PLAYBOOK.md) and the [master timeline](../05-launch-execution/01-master-timeline.md) give it), and a re-check of the gates at T-1 alongside the [launch-day checklist](launch-day-checklist.md). The scorecard decides whether the date stands. The go/no-go lines in the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) decide whether the day itself goes ahead.

## Dimensions and weights

Editorial judgment. Half of the points sit on the three dimensions that money and reach cannot repair.

| # | Dimension | What it asks | Equation term | Weight | One level is worth | Where to fix it |
|---|---|---|---|---|---|---|
| 1 | Product truth | Do real outsiders get value and come back? | Product truth, Retention | 20 | 4.0 | [Readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md) · [Beta](../02-pre-launch/03-beta-seeding-and-social-proof.md) |
| 2 | Time-to-first-value | How long from the public URL to a first result? | Conversion | 15 | 3.0 | [Readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md) · [Docs and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md) |
| 3 | Positioning | Does a stranger get it in five seconds? | Resonance | 15 | 3.0 | [Positioning](../01-foundations/05-positioning-narrative-and-messaging.md) · [Message testing](../02-pre-launch/05-validation-and-message-testing.md) |
| 4 | Assets | Is the kit finished, native to each channel and tested? | Resonance, Conversion | 10 | 2.0 | [Content inventory](../03-assets/06-launch-content-inventory.md) · [Templates](../11-templates/README.md) |
| 5 | Audience | Who will see it first because they chose to? | Reach, Referral | 8 | 1.6 | [Audience building](../02-pre-launch/02-audience-building-and-waitlists.md) · [Supporters](../02-pre-launch/04-supporter-and-relationship-mobilization.md) |
| 6 | Proof | What can a sceptic check? | Resonance | 8 | 1.6 | [Beta and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md) |
| 7 | Channel readiness | Fit, standing, rules, drafts, stocked shelves | Reach | 10 | 2.0 | [Channel map](../04-channels/00-channel-map-and-prioritization.md) · [Tracker](channel-submission-tracker.md) |
| 8 | Operations | Will it survive the day, and will you? | Conversion, Retention | 6 | 1.2 | [Runbook](../05-launch-execution/02-launch-day-runbook.md) · [Crisis recovery](../05-launch-execution/04-crisis-and-failure-recovery.md) |
| 9 | Measurement | Will you know what happened and why? | All terms (diagnosis) | 4 | 0.8 | [Metrics](../08-measurement/01-metrics-and-kpis.md) · [Analytics](../08-measurement/02-analytics-attribution-and-tooling.md) |
| 10 | Monetisation | Is the path to money or benefit open before the traffic? | Outcomes O4, O5 | 4 | 0.8 | [Monetization models](../07-monetization-and-funding/01-monetization-models.md) · [Sponsorship](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md) |

### Weight variants

Editorial judgment. Each column sums to 100. Changing weights after you have seen the total is how a delay turns into a go.

| Dimension | Default | Revenue from day one | Enterprise or sales-led | Owned-audience launch | Research release |
|---|---|---|---|---|---|
| Product truth | 20 | 20 | 20 | 18 | 22 |
| Time-to-first-value | 15 | 15 | 10 | 7 | 13 |
| Positioning | 15 | 15 | 15 | 15 | 13 |
| Assets | 10 | 8 | 10 | 12 | 12 |
| Audience | 8 | 8 | 6 | 18 | 8 |
| Proof | 8 | 8 | 14 | 8 | 14 |
| Channel readiness | 10 | 8 | 7 | 6 | 8 |
| Operations | 6 | 6 | 10 | 6 | 5 |
| Measurement | 4 | 4 | 4 | 3 | 3 |
| Monetisation | 4 | 8 | 4 | 7 | 2 |

- **Default:** open-source tools, free products, most developer and AI tools.
- **Revenue from day one:** indie SaaS, paid apps, anything with a checkout on launch day.
- **Enterprise or sales-led:** first value often arrives through a guided pilot, and buyers ask for references and security answers first.
- **Owned-audience launch:** books, courses, crowdfunded hardware, games. The list you built decides most of the result.
- **Research release:** papers, models, datasets. Reproducibility is the proof.

## Gates and thresholds

Editorial judgment throughout. Apply the gates before you look at the total.

| Gate | Condition | Verdict | Why |
|---|---|---|---|
| G1 | Product truth is 0 or 1 | No-go | Nobody outside has got value, so reach multiplies nothing |
| G2 | Time-to-first-value is 0 or 1 | No-go | Strangers cannot reach value unaided, so every visitor is wasted. A Show HN must be something people can try ([Hacker News](../04-channels/launch-platforms/hacker-news.md)) |
| G3 | A compliance blocker is open: unclear licence or ownership, a name that collides with an existing mark in your field, a claim you cannot substantiate, or a plan that depends on vote requests, bought stars or reviews, undisclosed paid endorsements or email to people who did not opt in | No-go | Penalties outlast the launch ([Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)). Not legal advice |
| G4 | Product truth, time-to-first-value or positioning is 2 | Delay | These are the terms that more reach makes worse, not better |
| G5 | Positioning, assets, channel readiness or operations is 0 or 1 | Delay | Each can be fixed in days or weeks and each is fatal on the day |
| G6 | Measurement is 0 or 1 | Delay by a day or two | An unmeasured launch teaches nothing |
| G7 | Monetisation is 0 or 1 and revenue or funding is your primary outcome | Delay | The traffic arrives once |
| G8 | The maker cannot give three to four uninterrupted hours from ignition and stay reachable all day | Move the date | The thread is the launch |

| Total | Gates | Verdict | What to do |
|---|---|---|---|
| 70 or more | None tripped | **Go** | Keep the date. Lock scope. Work the fix list in order until the freezes. Re-check the gates at T-1 |
| 50 to 69 | No no-go gate | **Delay** | Move T by the time the fix list needs, typically one to four weeks `(heuristic)`. Keep seeding: a quiet release in one small room, more beta users, more proof. Do not spend one-shot channels (a Show HN, a Product Hunt day, a press embargo). Re-score |
| Any | A delay gate tripped | **Delay** | Fix the gated dimension first, then re-score |
| Below 50 | Any | **No-go** | Cancel the public date. Return to beta: recruit users by hand, fix product truth and time-to-first-value, test the message. Set a re-score date, not a launch date |
| Any | A no-go gate tripped | **No-go** | The same |

Three notes on reading the result:

- **A go is not a forecast.** Outcomes are heavy-tailed and partly luck; the [master timeline](../05-launch-execution/01-master-timeline.md) gives the base rates. The scorecard raises the floor and cannot promise the ceiling.
- **Do not chase 100.** Above about 85, the remaining points are cheaper to earn from real traffic than from more polish `(heuristic)`.
- **Two delays in a row for the same dimension** mean the plan is wrong, not the date. Narrow the audience, cut the scope or change the launch type ([Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)) `(heuristic)`.

## The rubric

Counts and time bands in the rubric are heuristics for self-serve software. Translate them for other products: design partners for enterprise, units in testers' hands for hardware, independent reproductions for research, beta readers who finished for a book or course.

### 1. Product truth (weight 20)

Evidence: usage by outsiders, meaning people who are not doing you a favour and whom you did not help in person.

| Score | Description |
|---|---|
| 0 | It does not work end to end, or only you have ever run it. |
| 1 | It works for your own case. No outsider has completed the core task. |
| 2 | A few outsiders completed the core task, with your help. None came back unasked. |
| 3 | At least 5 outsiders from the first audience completed the core task unaided, and at least 2 used it again within a week. The worst reported bugs are fixed. |
| 4 | 10 or more outside users. A visible share returns every week without reminders. At least 2 have recommended it unprompted or say they would be disappointed to lose it. |
| 5 | Four or more weeks of real use by 30 or more outside users, or by several teams. Referrals arrive unprompted. You can name the activation moment, and most new users reach it. |

### 2. Time-to-first-value (weight 15)

Evidence: the stopwatch test. A stranger from the first audience, a clean machine or a fresh account, the public URL, no help. If the product cannot be tried in minutes at all (hardware, a book, an enterprise platform), time the path to the first credible evidence of value instead: a demo video, a sample chapter, a sandbox, a notebook that reproduces the result.

| Score | Description |
|---|---|
| 0 | A stranger has no way to try it: a waitlist, "contact us", or undocumented build steps. |
| 1 | More than an hour, or it needs your help, or the documented install fails on a clean machine. |
| 2 | 15 to 60 minutes. An account, payment details or configuration is required before any value. |
| 3 | 5 to 15 minutes. The documented path works unaided on the main platform. Some friction remains. |
| 4 | Under 5 minutes: one command or one click to a real result, verified on a clean machine for every platform you advertise. Errors say what to do next. |
| 5 | Under 2 minutes, or instant with no sign-up (playground, hosted demo, sample data). Five timed strangers all succeeded without reading the docs. |

### 3. Positioning (weight 15)

Evidence: the repeat-back test. Show the one-liner or the top of the page for five seconds to five strangers from the first audience. Ask what it is, who it is for and why they would care.

| Score | Description |
|---|---|
| 0 | There is no one-liner. You describe it differently each time. |
| 1 | A one-liner exists, but it is a feature list, a slogan or jargon. Untested. |
| 2 | Tested on friends only, or strangers cannot repeat it back and ask "what is this?" or "how is it different from X?". |
| 3 | 3 of 5 strangers repeat it back and name who it is for. The alternative you replace is named. |
| 4 | 4 or 5 of 5 repeat it back. The difference from the named alternative, and from doing nothing, is stated with proof. The same wording leads the site, the README and every post. At least two titles were tried in a small room. |
| 5 | Users describe it in your words without prompting. Message variants were compared on real click or reply data. Written answers exist for every predictable objection. One narrative (why now, why this, why you) runs through everything. |

### 4. Assets (weight 10)

Evidence: the [content inventory](../03-assets/06-launch-content-inventory.md), with a status for each asset.

| Score | Description |
|---|---|
| 0 | Nothing exists beyond the product. |
| 1 | A README or page exists, without a demo, a clear install or visuals. |
| 2 | README or page with one-liner and install. The demo is missing or out of date. No channel post is drafted. |
| 3 | Core set done: README or product page, landing page with capture, demo GIF or video, quickstart, launch-post draft, primary channel post. Rough edges remain (no social card, mobile untested). |
| 4 | Full kit done and reviewed by one outsider: a native piece for every planned channel, link previews that render, written objection answers, a press-kit folder, every link tagged. |
| 5 | Level 4, tested: page speed and mobile checked, video captioned, copy proofread by a second person, second-wave and follow-up pieces for T+1 to T+14 drafted. |

### 5. Audience (weight 8)

Evidence: list size, engagement and the allies list. Relevance beats size: fifty engaged people in a narrow niche can outweigh thousands of general followers.

| Score | Description |
|---|---|
| 0 | No list, no relevant followers, nobody waiting. |
| 1 | A personal network only. No capture form is live. |
| 2 | The capture form is live. Fewer than 50 relevant subscribers or followers. No allies list. |
| 3 | 50 to 250 relevant subscribers or followers, or 10 or more named allies who have agreed to look on the day. You have posted about the work several times. |
| 4 | 250 to 1,000 relevant subscribers or followers, or an active community. An allies list of 20 or more with personal notes drafted. Four or more weeks of regular public posts. The list has been emailed before. |
| 5 | More than 1,000 engaged people, or the audience of an earlier launch. Open and reply rates are known. Supporters are briefed with asks every platform allows. Partners with their own audiences have committed to share. |

### 6. Proof (weight 8)

Evidence: what a stranger can check without trusting you.

| Score | Description |
|---|---|
| 0 | Nobody but you has said anything. Claims are unbacked. |
| 1 | Your own claims and a demo, nothing else. |
| 2 | Positive feedback exists but cannot be quoted, and no number supports the main claim. |
| 3 | 2 or 3 quotes with name and written permission, plus one before-and-after number or a benchmark others can rerun. |
| 4 | Level 3, plus one story of real use (who, problem, result). The proof sits on the page, in the README and in the posts. The benchmark method is published. |
| 5 | Third-party validation: an independent write-up, a known adopter on record, or public usage numbers. Every claim in the launch copy traces to evidence. |

### 7. Channel readiness (weight 10)

Evidence: the [channel submission tracker](channel-submission-tracker.md), your account histories, and the live listings.

| Score | Description |
|---|---|
| 0 | No channels are chosen, or the plan is "post everywhere". |
| 1 | Channels chosen by fame, not fit. Accounts are new. Rules are unread. |
| 2 | 1 to 3 ignition channels chosen by fit, but the accounts have little history and the registries and listings are not published. |
| 3 | The accounts have real history. Each channel's rules are read and recorded in the tracker. The primary post is drafted against the channel file. The main registry or store listing is live. |
| 4 | Level 3, plus: every relevant registry, marketplace and store listing live and complete, a dated second-wave schedule, editors and creators pitched with early access, a backup ignition channel ready. |
| 5 | Level 4, plus: a quiet release in one small room done and its lessons applied, you are a known contributor in each target community, partner and newsletter slots confirmed with dates. |

### 8. Operations (weight 6)

Evidence: test results, the run-of-show, the incident plan, your calendar.

| Score | Description |
|---|---|
| 0 | One spike or one bug takes it down and nobody would notice. Licence, name or privacy is unresolved. |
| 1 | No capacity check, no monitoring, no support channel, and the maker is not free on the day. |
| 2 | The site is static or cached, but the hosted demo or API is unprotected. Support is improvised. There is no incident plan. |
| 3 | Site on static hosting or a CDN. Rate limits or a queue on hosted parts. Uptime and error alerts. A visible support channel. Calendar cleared. Licence, privacy note and security contact in place. |
| 4 | Level 3, plus: a load test at a multiple of expected peak, hotfix and rollback rehearsed, a run-of-show with an owner per line, a status-message plan, prepared replies for known issues, and checkout tested with a real payment if you sell. |
| 5 | Level 4, plus: a full dry run of the day, severity levels and message templates, cover across time zones (Tier M and L), and a fallback for every single point of failure, including accounts, two-factor devices, DNS and a second ignition channel. |

### 9. Measurement (weight 4)

Evidence: a test visit that shows up, correctly attributed, where you expect it.

| Score | Description |
|---|---|
| 0 | Nothing is instrumented. |
| 1 | A page-view counter only. Sources cannot be told apart. |
| 2 | Analytics on the site. No tagged links, no funnel events, no baseline. |
| 3 | Analytics, a tagged link per channel, one event each for sign-up or install and for first value, and written targets for T+7 and T+30. |
| 4 | Level 3, plus: a "how did you hear about us?" field, a baseline week recorded, a daily archive of platform statistics running, launch log and results sheet ready. |
| 5 | Level 4, plus: activation and retention measurable by cohort, attribution cross-checked by two methods (tags and self-report), retros booked for T+7 and T+30, consent and privacy requirements met. |

### 10. Monetisation (weight 4)

Evidence: the live pages and one completed test transaction. If money is not an objective at all (a research release, a community project), score the same ladder for the benefit you do want: citations, contributors, a job, a grant. The level-3 minimum still applies: a way to learn who is using it and a way to reach them again.

| Score | Description |
|---|---|
| 0 | No idea how the work could pay for itself or what you would ask for. Nothing is in place. |
| 1 | A vague intent ("sponsorships, maybe"). No page, no link, no way to learn who uses it. |
| 2 | A model is chosen but nothing is live: no sponsor link, pricing page or interest form. |
| 3 | The minimum is live: a sponsor link or a pricing or "team plan interest" page, a way to learn who uses it at work, and an updates list. |
| 4 | Level 3, plus: checkout tested end to end with a real payment (if selling), the launch offer decided, sponsor tiers with concrete benefits, a named person who answers every lead within 24 hours, terms and refund policy published. |
| 5 | Level 4, plus: paying customers, sponsors or design partners signed before launch, pricing tested with real buyers, and investor or grant materials ready if O5 is an objective. |

## Score sheet

Copy this table. Date each scoring and keep the earlier ones.

| # | Dimension | Weight | Score (0–5) | Points (score × weight ÷ 5) | Evidence | Fix before launch |
|---|---|---|---|---|---|---|
| 1 | Product truth | 20 | | | | |
| 2 | Time-to-first-value | 15 | | | | |
| 3 | Positioning | 15 | | | | |
| 4 | Assets | 10 | | | | |
| 5 | Audience | 8 | | | | |
| 6 | Proof | 8 | | | | |
| 7 | Channel readiness | 10 | | | | |
| 8 | Operations | 6 | | | | |
| 9 | Measurement | 4 | | | | |
| 10 | Monetisation | 4 | | | | |
| | **Total** | 100 | | | | |

- Gates tripped (G1 to G8):
- Verdict (go, delay or no-go) and date:
- If delay: the new T and the re-score date:

## Worked example: Flakehound at T-14 (fictional)

Flakehound is the fictional open-source CLI used across this knowledge base: one developer, no audience, about $500. Default weights. Every number below is invented for illustration.

| Dimension | Weight | Score | Points | Evidence |
|---|---|---|---|---|
| Product truth | 20 | 4 | 16.0 | Ten outside beta users recruited by hand; six ran it in CI in each of the last two weeks; two recommended it in their team chat |
| Time-to-first-value | 15 | 4 | 12.0 | From `brew install` to the first explained flake in under four minutes on clean macOS and Ubuntu machines; Windows untested and not advertised |
| Positioning | 15 | 3 | 9.0 | 3 of 5 strangers repeated the one-liner; two asked how it differs from retry plugins |
| Assets | 10 | 3 | 6.0 | README, one-page site, terminal recording, launch-post draft, Show HN draft; no social card; X thread not drafted |
| Audience | 8 | 2 | 3.2 | 38 release-notes subscribers; no allies list |
| Proof | 8 | 3 | 4.8 | Two named quotes; one before-and-after number from a beta team |
| Channel readiness | 10 | 3 | 6.0 | An HN account with real comment history; active in two subreddits for six weeks, rules recorded; crates.io and the Homebrew tap live; npm and PyPI wrappers and the GitHub Action not yet published |
| Operations | 6 | 3 | 3.6 | Static site, alerts on, calendar cleared, MIT licence, security contact |
| Measurement | 4 | 2 | 1.6 | Site analytics only; no tagged links |
| Monetisation | 4 | 3 | 2.4 | `FUNDING.yml`, a "who is using Flakehound?" discussion, the release-notes list |
| **Total** | 100 | | **64.6** | |

No gate is tripped. The total is in the delay band. The fix list, ranked by points per day of work:

| Fix | Dimension | Level | Points | Work |
|---|---|---|---|---|
| Add tagged links, install and first-value events, and written targets | Measurement | 2 → 3 | +0.8 | Half a day |
| Rewrite the one-liner to answer "how is it different from retries?", re-test on five strangers, try two titles in the small-room release | Positioning | 3 → 4 | +3.0 | Two days |
| Social card, X thread, LinkedIn post, objection answers, review by one outsider | Assets | 3 → 4 | +2.0 | Two days |
| Publish the npm and PyPI wrappers and the GitHub Action, date the second wave, pitch three newsletter editors, name a backup ignition channel | Channel readiness | 3 → 4 | +2.0 | Three days |
| **Total** | | | **+7.8 → 72.4** | About eight days |

Eight days of work is two weeks of evenings, so the date moves by one week. Re-scored at the new T-7, the total is 72.4 with no gate tripped: go. Audience stays at 2. That is accepted in writing, the plan leans on rooms where the developer already has standing instead of on an owned list, and growing the list becomes a P3 goal.

## Scoring mistakes

- **Scoring intent.** "The video is nearly done" is level 2, not level 3.
- **Counting friends as outsiders.** If you helped them install it, they do not count for product truth or for the stopwatch test.
- **Averaging away a zero.** Read the gates first.
- **Re-weighting after the total.** Choose the column before you score.
- **Delaying without a list.** A delay with no fix list and no re-score date is a cancellation.
- **Treating a go as a promise.** The method raises the odds, and it makes a quiet attempt leave assets behind.

## Related

- [Master launch checklist](master-launch-checklist.md): the items behind every level in the rubric.
- [Launch-day checklist](launch-day-checklist.md): the operational go/no-go on the day.
- [Launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md): how to run the stopwatch test and survive the spike.
- [Launch Equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md): why the terms multiply.
- [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md): the failure each low score predicts.

## Sources and verification

This file was written from the author's knowledge and from files already in this repository, without web verification (2026-11-28).

**Repository files it relies on**

- [Playbook](../PLAYBOOK.md): the Launch Equation, the readiness steps (section 5, steps 1 to 5), the timing of the scorecard (section 7) and the Flakehound outline (section 13).
- [Master timeline](../05-launch-execution/01-master-timeline.md) and [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md): the decision window, the freezes, the go/no-go lines and the maker's hours on the day.
- [Hacker News](../04-channels/launch-platforms/hacker-news.md): the rule that a Show HN must be something people can try.

**Canonical references named in the text**

- None beyond the repository files above. Platform rules are not restated here; the channel files hold them.

**Verify before relying on them**

- The weights, the weight variants, the gates and the 70 and 50 thresholds are editorial judgment. They have not been validated against launch outcomes. Adjust them to your own history once you have two or three scored launches.
- Every count and time band in the rubric (5, 10 and 30 outside users; 2, 5, 15 and 60 minutes; 50, 250 and 1,000 subscribers; one to four weeks of delay; "above about 85") is a heuristic for self-serve software.
- The Flakehound scores, subscriber counts and timings are invented for illustration.
- Gate G3 lists legal topics as prompts to check. It is not legal advice.
