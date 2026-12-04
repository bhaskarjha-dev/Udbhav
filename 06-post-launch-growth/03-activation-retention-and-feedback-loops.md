# Activation, Retention and Feedback Loops

> **Phase:** P1–P4 (onboarding built in P1, measured from P2, iterated in P3–P4) · **Outcomes:** O2, O3, O4, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Retention is the term in the Launch Equation that decides whether a launch was worth it.** A spike into a product that does not retain buys a brief graph and nothing else.
- **Define activation as the earliest behaviour that predicts retention,** then shorten the path to it. Find it from data (which early actions do retained users share?), not by guessing.
- **Read retention by cohort, never in aggregate.** A healthy product's cohort curve flattens; one that slopes to zero has a product-truth problem no channel can fix.
- **Benchmarks vary widely by category;** compare yourself with your own earlier cohorts first and treat any published benchmark as a rough guide to check at its source.
- **Run the Sean Ellis product-market-fit survey** ("How would you feel if you could no longer use this product?"). Ellis proposed that when about 40% or more answer "very disappointed", a product has reached product-market fit. Superhuman's Rahul Vohra later turned the survey into a published process.
- **Close the loop fast:** collect feedback continuously, ship weekly, and announce changes in a public changelog and roadmap that credit the people who asked.

## 1. Activation and the aha moment

**Activation** is the point where a new user first gets the core value. The **aha moment** is the user's experience of it; the **activation metric** is the measurable behaviour that stands for it.

Widely retold industry examples (verify before quoting): Facebook's early growth team focusing on getting new users to a number of friends within their first days ("7 friends in 10 days" is the commonly quoted version), Slack treating a team's message count as the threshold after which teams tended to stay, and Dropbox focusing on putting a file in a synced folder. The details matter less than the method.

How to find yours (procedure):

1. **List candidate early actions** (first run, first result, first integration, first invite, first share).
2. **Split users into retained versus churned** at a horizon that fits your use frequency (week 4 for a daily tool, month 3 for a monthly one).
3. **Compare the share of each group that did each action in the first session or first week.** The action with the biggest gap and a plausible causal story is your candidate.
4. **Test causality cheaply:** push a random half of new users toward the action and see whether their retention rises. Correlation alone misleads (a power user does everything).
5. **Set a threshold** ("ran on a real project and saw at least one result in the first 24 hours") and make it the onboarding target.

For small samples (Tier S), use qualitative interviews with retained users: "What made you decide to keep using it?" (heuristic).

## 2. Onboarding: shortening time-to-first-value

Time-to-first-value (TTFV) is the Conversion term of the [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md). Docs-side detail lives in [docs-quickstart-and-onboarding.md](../03-assets/04-docs-quickstart-and-onboarding.md) and readiness in [launch-readiness-and-time-to-value.md](../02-pre-launch/01-launch-readiness-and-time-to-value.md).

| Lever | What to do | Example |
|---|---|---|
| Remove steps | Delete every field and choice not needed for first value | Defer account creation until the user wants to save |
| Defaults and sample data | Work out of the box; preload a demo project | `flakehound demo` runs on a bundled flaky test suite |
| Progressive disclosure | Show advanced options after first success | Config file generated only when needed |
| Empty states that teach | Replace blank screens with the next action | "No runs yet. Paste this into CI." |
| Checklists | Three to five steps to activation, with progress | Install → first run → CI → invite |
| Lifecycle messages | Emails and in-product nudges tied to behaviour | Nudge users who installed but never ran |
| Human touch (Tier S strength) | Personal welcome, office hours, reply to every question | Founder answers in Discussions within hours |

Measure the funnel step by step: visit → install/sign-up → first run → activation. Fix the biggest drop first. Watch real users attempt it in silence (five sessions usually reveal the main blockers; heuristic).

## 3. Cohort retention

**A cohort** is a group of users who started in the same period (often the launch week). Plot the share still active in each later period.

```mermaid
flowchart LR
  A["Cohort table: rows = start week"] --> B["Columns = weeks since start"]
  B --> C["Plot curves"]
  C --> D{"Curve flattens?"}
  D -- "Yes" --> E["Retained core exists: scale acquisition"]
  D -- "No, slopes to zero" --> F["Fix product truth and activation first"]
```

Reading rules (heuristic):

- **Shape over level.** A curve that flattens at any non-trivial level means some users found lasting value. Find out who they are and target more of them.
- **Launch cohorts look worse.** Spike traffic includes many curious visitors; compare launch cohorts with later organic cohorts separately.
- **Later cohorts should improve.** If each new cohort's curve sits higher, your iteration works. This is the best single health signal after launch.
- **Choose the right activity definition:** a meaningful action (ran a scan, sent a message), not "opened the app".
- **Use the right period:** daily for daily tools, weekly for work tools, monthly for occasional tools.

**Benchmarks.** Published benchmarks exist from analytics vendors and investors (for example Mixpanel, Amplitude and Lenny Rachitsky's survey-based retention benchmarks) and differ widely by category, business model and definition. I am not confident enough of specific current figures to state them; check the source report and its definitions before using any number. A rough practitioner guide is that consumer products retain far fewer users than B2B tools and that net revenue retention, not user retention, is the key SaaS metric (heuristic). Metrics definitions: [metrics-and-kpis.md](../08-measurement/01-metrics-and-kpis.md).

**Open-source signals of retention** (no telemetry by default): repeat downloads trends, dependents counts, returning contributors, issues from the same organisations over time, and opt-in telemetry only with clear disclosure (heuristic).

## 4. Feedback collection

Combine methods; each answers a different question.

| Method | Answers | When | Tier |
|---|---|---|---|
| Sean Ellis PMF survey | Do we have product-market fit, and for whom? | After users have had real use (see below) | S / M / L |
| Onboarding reply-to question | What job are people hiring us for? | Welcome email | S |
| User interviews (20–30 min) | Why they came, what almost stopped them, what they would miss | Weekly in P3 | S / M |
| In-product micro-survey | Friction at a specific step | After a key action | M / L |
| Cancellation / uninstall survey | Why they left | At churn | M / L |
| "How did you hear about us?" | Attribution including dark social | Sign-up | S / M / L |
| Issues, Discussions, community | Bugs and feature demand | Continuous | S |
| Support tickets tagged by theme | Recurring pain | Weekly review | M / L |
| NPS | Relationship trend | Quarterly at most | L |

### 4.1 The Sean Ellis PMF survey

**Origin:** Sean Ellis, the growth marketer who led early growth at Dropbox, LogMeIn and Eventbrite and later coined "growth hacking", proposed the question and the 40% benchmark around 2009–2010 on his blog, based on comparing survey results across many startups. He later built a survey tool around it and wrote about it in *Hacking Growth* (Ellis and Morgan Brown, 2017). Rahul Vohra described Superhuman's "PMF engine" built on the survey in a First Round Review article (2018).

**The core question:** "How would you feel if you could no longer use [product]?" Answers: *Very disappointed* · *Somewhat disappointed* · *Not disappointed (it isn't really that useful)* · *N/A, I no longer use it*.

**The threshold:** if roughly 40% or more of respondents say *very disappointed*, Ellis argued, the product has product-market fit; below that, growth is hard to sustain. Treat it as a heuristic signal, not a law.

**Procedure (adapted from Ellis and Vohra; check both originals):**

1. Survey people who have used the product meaningfully and recently (for example, activated and used it at least twice in the last two weeks; heuristic). Ignore one-time visitors.
2. Add follow-ups: "What type of people would most benefit?", "What is the main benefit you get?", "How can we improve it for you?"
3. Aim for at least 30–40 responses before reading percentages (heuristic); fewer is directional.
4. **Segment.** Find the persona with the highest "very disappointed" share; that is your real ICP ([audience-icp-and-beachhead.md](../01-foundations/04-audience-icp-and-beachhead.md)).
5. Vohra's method: double down on what "very disappointed" users love, and fix what holds back "somewhat disappointed" users who share the main benefit. Ignore the "not disappointed" group for roadmap purposes.
6. Re-run regularly (monthly or quarterly) and track the score as a leading metric.

## 5. Fast iteration

1. **Weekly feedback review:** tag all feedback by theme; count frequency × severity × fit with ICP.
2. **Pick one to three changes per week** that affect activation or retention most.
3. **Ship small and often;** use feature flags or betas for risky changes.
4. **Measure against the next cohort,** not against anecdotes.
5. **Tell the requester.** A personal "we shipped what you asked for" is the cheapest advocacy generator you have (heuristic).

Say no explicitly. Requests from users outside your ICP can pull the product in many directions; record them, thank people, and explain priorities publicly.

## 6. Public roadmap and changelog

Both turn iteration into visible momentum and give you recurring reasons to post ([relaunching-and-continuous-launching.md](../05-launch-execution/05-relaunching-and-continuous-launching.md)).

**Changelog** (essential, Tier S upward):

- One entry per release: date, version, what changed in user terms, credits to reporters and contributors.
- Follow an established convention such as Keep a Changelog ([keepachangelog.com](https://keepachangelog.com/)) and Semantic Versioning ([semver.org](https://semver.org/)) for libraries and CLIs.
- Publish in the repo (`CHANGELOG.md`), on GitHub Releases, on a `/changelog` page, and in a monthly email digest.
- Write a short highlight post when a release is substantive; that is a launch moment.

**Public roadmap** (optional, Tier S–M friendly):

- Columns: *Now* · *Next* · *Later* · *Not planned*. Avoid dates you cannot keep.
- Host on a GitHub Project board, Discussions, or a dedicated feedback tool with voting.
- Link roadmap items to the issues or threads where users asked, and close them with a link to the changelog entry.
- Risks: competitors see your plans; voting favours loud users. Weight votes by ICP fit (heuristic).

## 7. Worked example: Flakehound (fictional)

- **Activation metric hypothesis:** "detected at least one flaky test on the user's own project within 24 hours of install." Retained users nearly all ran it in CI, so the second metric becomes "added the GitHub Action in week one".
- **Onboarding change:** `flakehound init` writes the CI snippet automatically; the README quickstart shrinks from six steps to two.
- **Cohorts:** weekly cohorts from launch week, using opt-in anonymous telemetry disclosed in the README, plus Action-install counts. The launch cohort flattens at a low level; the T+30 organic cohort sits visibly higher after the `init` change.
- **PMF survey at T+45:** sent to opted-in users with two or more CI runs. "Very disappointed" responses concentrate among maintainers of large monorepos, who become the beachhead; the improvement requests from "somewhat disappointed" users point to GitLab support.
- **Loop closed:** GitLab support ships, the changelog credits the requesters, the roadmap moves "GitLab" from Next to Shipped, and the release becomes a mini-launch.

## 8. Mistakes

- Defining activation as sign-up.
- Reading total active users instead of cohorts; launch spikes hide churn.
- Running the PMF survey on everyone who ever visited.
- Quoting one benchmark as a target without checking its definition.
- Collecting feedback and never telling anyone what changed.
- Adding telemetry to an open-source tool without clear disclosure and opt-in or easy opt-out.

## Related

- [Launch equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md)
- [Audience, ICP and beachhead](../01-foundations/04-audience-icp-and-beachhead.md)
- [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [Converting spikes into compounding assets](01-converting-spikes-into-compounding-assets.md)
- [Growth loops and product-led distribution](04-growth-loops-and-product-led-distribution.md)
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [Analytics, attribution and tooling](../08-measurement/02-analytics-attribution-and-tooling.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [launch-equation-and-master-framework.md](../01-foundations/02-launch-equation-and-master-framework.md), [docs-quickstart-and-onboarding.md](../03-assets/04-docs-quickstart-and-onboarding.md), [audience-icp-and-beachhead.md](../01-foundations/04-audience-icp-and-beachhead.md). Canonical references named in the text: Sean Ellis's blog posts on the PMF survey (circa 2009–2010); *Hacking Growth* by Sean Ellis and Morgan Brown (2017); Rahul Vohra, "How Superhuman Built an Engine to Find Product/Market Fit", First Round Review (2018); [Keep a Changelog](https://keepachangelog.com/); [Semantic Versioning](https://semver.org/).

**Verify before relying on this:**

- Sean Ellis's original wording of the PMF question, the 40% "very disappointed" threshold and the date he first published it: check Sean Ellis's blog and *Hacking Growth*.
- Superhuman's PMF engine method and its reported scores: check Rahul Vohra's First Round Review article on review.firstround.com.
- Activation examples (Facebook "7 friends in 10 days", Slack's message threshold, Dropbox's synced-file focus): check primary talks or company accounts before quoting.
- Cohort retention benchmarks by category: check the current Mixpanel and Amplitude benchmark reports and Lenny Rachitsky's retention benchmarks, including their activity definitions.
- Minimum response count for a meaningful PMF survey (30–40 here is a heuristic): check Ellis's guidance.
- Telemetry disclosure expectations for open-source tools and privacy-law requirements: check the relevant regulator guidance; not legal advice.
