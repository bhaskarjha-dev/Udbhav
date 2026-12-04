# Validation and Message Testing

> **Phase:** P0–P1 · **Outcomes:** O1, O2, O4 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Validate the two terms most launches get wrong: **Resonance** (does the message land in five seconds?) and **Product truth** (does anyone want it enough to act?). Both are cheap to test before T0 and expensive to discover on launch day ([Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md)).
- Test behaviour, not opinions. A click, a sign-up, a payment or a repeated use outweighs "I'd definitely use that". Rob Fitzpatrick's *The Mom Test* is the standard guide to asking questions that people can't answer politely.
- Use the cheapest test that answers your question: five-second test → headline test → smoke test → small-room launch → pre-sale. Each costs more and tells you more.
- Fake-door tests are ethical only if you reveal the truth immediately, collect nothing you won't use, and never take money for something that doesn't exist without a clear refund promise.
- Price with evidence: Van Westendorp for a range, real checkout or pre-sale for the number.
- Before every major launch, run a 60-minute pre-mortem and decide go/no-go against criteria written down in advance.

## Choose the test

| Question | Test | Cost | Time | Signal strength |
|---|---|---|---|---|
| Is the one-liner understood? | Five-second test | Free–low | 1 day | Medium (comprehension only) |
| Which framing wins? | Headline / message A/B test | Low | 3–14 days | Medium |
| Does anyone want this? | Smoke test (landing page + traffic) | Low–medium | 1–3 weeks | Medium–high |
| Do existing users want feature X? | Fake-door test | Low | Days | Medium |
| Does it work for real people in one room? | Small-room launch | Low | 1–2 weeks | High |
| Will they pay, and how much? | Van Westendorp + pre-sale | Low–medium | 1–4 weeks | Highest |
| Should we launch now? | Pre-mortem + go/no-go | One meeting | 1 hour | Decision tool |

## Five-second tests

Goal: confirm that a stranger from the beachhead understands what it is, who it is for, and what to do next.

1. Show the hero section of the landing page, README top, or launch post title for five seconds.
2. Hide it. Ask: "What is this? Who is it for? What would you do next?"
3. Test with 5–10 people from the target audience, not friends who know the project `(heuristic)`.
4. Pass if most can paraphrase the category and the audience. Fail if answers are generic ("some developer tool") or wrong.
5. Rewrite and retest. One round typically fixes most problems.

Tools: do it on a video call, or use a remote testing service (Lyssna, formerly UsabilityHub, offers five-second tests; Maze and UserTesting cover broader usability). Check their pricing pages; panel recruitment is the costly part.

*Flakehound* (fictional) example: "Reliability tooling for modern engineering" failed (answers: "monitoring?"). "Find out why your tests fail at random — one command, locally and in CI" passed.

## Headline and message tests

- **Organic split:** post two framings to similar audiences (two short posts a few days apart, or two newsletter subject lines to random halves of the list). Compare click-through, not likes.
- **Paid split (Tier M–L):** run two ad variants with identical targeting and budget to the landing page. Small budgets give noisy results; treat differences under roughly 2× as inconclusive unless you have hundreds of clicks per variant `(heuristic)`. See [paid advertising](../04-channels/amplification/paid-advertising-and-sponsorships.md).
- **Landing-page A/B:** only with enough traffic; low-traffic sites should change one thing and watch for a large effect rather than wait for statistical significance.
- **Comment mining:** read how people describe the problem in communities and reuse their exact words. The words strangers use beat the words you invented ([positioning](../01-foundations/05-positioning-narrative-and-messaging.md)).
- Never test on the launch platform itself: a weak "test" Show HN or Product Hunt post burns the launch ([Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md)).

## Smoke tests

A smoke test measures demand before the product is fully built: a landing page describing the product, real traffic from the target audience, and a measurable commitment.

1. Write the page (promise, demo or mock-up, one call to action) per [landing page](../03-assets/01-website-and-landing-page.md).
2. Choose the commitment: email sign-up (weak), sign-up plus qualifying question (medium), deposit or pre-order (strong).
3. Drive targeted traffic: a post in one community where it is allowed, a small ad budget, direct outreach, your build-in-public audience ([audience building](02-audience-building-and-waitlists.md)).
4. Set the pass threshold **before** you look at results (for example, "≥ N qualified sign-ups from ≥ M targeted visitors and ≥ 5 people who agree to a call").
5. Talk to everyone who converts.

Classic examples: Dropbox's demo video before broad availability (see [audience building](02-audience-building-and-waitlists.md)); Buffer's founder Joel Gascoigne has described testing a two-page site with a pricing page before building the product. Verify the details in their own accounts before citing them.

## Fake-door tests and their ethics

A fake door is a button, menu item or plan for something not yet built; clicking it measures intent.

Ethical rules (this knowledge base's standard):

- **Reveal immediately:** the click leads to "This isn't built yet — want to be told when it is?" Never a dead end or error.
- **No money without a product,** unless clearly labelled as a pre-order with a delivery date and an unconditional refund.
- **Minimal data,** used only for the stated purpose.
- **Limited exposure:** show the door to a sample, not every user, and remove it after the test.
- **Don't fake in public channels:** a fake-door product posted to Show HN, Product Hunt or Reddit as if real is deception and breaks their rules.
- Consumer-protection law in many jurisdictions forbids advertising goods you don't intend to supply. Not legal advice; see [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Small-room launches

Release to one small, relevant room before the loud launch: a niche subreddit that welcomes projects, a Discord, a company Slack, a meetup, your beta list ([maker communities](../04-channels/launch-platforms/maker-and-indie-communities.md), [Reddit](../04-channels/launch-platforms/reddit.md)).

- Watch: install success rate, time-to-first-value, the first questions asked (each one is a missing line in your docs), and whether anyone uses it twice.
- Fix the top three frictions before the main launch ([readiness](01-launch-readiness-and-time-to-value.md)).
- A small room is not a smaller big launch: don't spend a one-shot venue (HN, PH) as a test.

## Pricing tests

### Van Westendorp Price Sensitivity Meter

Ask target buyers four questions about the product (after they understand it):

1. At what price would it be so cheap you'd doubt its quality?
2. At what price is it a bargain?
3. At what price is it getting expensive, but you'd still consider it?
4. At what price is it too expensive to consider?

Plot cumulative distributions; the intersections give a range of acceptable prices (the commonly used points are the "point of marginal cheapness" and "point of marginal expensiveness", with an "optimal" and an "indifference" point between). Use it for a range, with at least a few dozen respondents from the real audience `(heuristic)`. Weakness: it measures stated, not revealed, preference.

### Other methods

- **Real checkout test:** show different prices to new visitors (where legal and honest), or change the price for successive cohorts, and measure conversion. Grandfather earlier buyers.
- **Gabor-Granger:** ask willingness to buy at a sequence of prices; quick demand-curve estimate.
- **Conjoint analysis (Tier L):** trade-offs among features and price; needs a survey tool and sample size.
- **Sales conversations (B2B):** say a price out loud and watch the reaction; ask what they pay today for the problem.
- Monetization design and model choice: [monetization models](../07-monetization-and-funding/01-monetization-models.md).

## Pre-sales as validation

Money is the strongest signal. Forms:

| Form | Fits | Safeguards |
|---|---|---|
| Founding-member pre-order (discounted lifetime or annual plan) | Indie SaaS, courses, books | Delivery date; refund promise; written scope |
| Paid pilot / letter of intent | B2B | Clear success criteria; refundable or credited |
| Crowdfunding | Hardware, games, creative work | Platform rules on what you may promise; realistic delivery dates ([hardware scenario](../09-scenarios/07-hardware-or-physical-product.md)) |
| Sponsorship pledges | Open source | Honest about what sponsors get ([sponsorship](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)) |

Pass threshold example (indie SaaS, `heuristic`): ten paying strangers in four weeks from targeted outreach is a strong go; zero after 100 qualified conversations is a strong signal to rethink the audience, the problem or the price. Payment processors and tax obligations apply to pre-orders: not professional advice.

## Pre-mortem procedure

Gary Klein's pre-mortem: imagine the launch has already failed and explain why. It surfaces risks people are reluctant to voice.

1. **Set-up (5 min):** gather everyone involved (solo: invite two trusted peers). State: "It's T+30. The launch was a flop. Why?"
2. **Silent writing (10 min):** each person lists reasons independently.
3. **Round-robin (15 min):** one reason per person per turn until all are listed.
4. **Cluster and score (10 min):** group by Launch Equation term; score likelihood × impact (1–5 each).
5. **Mitigate (15 min):** for every score ≥ 12, assign an owner, a fix and a date, or an explicit accepted risk.
6. **Feed the go/no-go** below and the [crisis plan](../05-launch-execution/04-crisis-and-failure-recovery.md).

Common failure reasons to prompt with: install breaks on a clean machine; title misunderstood; site falls over; launch collides with a big industry event; no capture on the page; founder unavailable to answer comments; supporters break voting rules; pricing page missing.

## Go/no-go criteria

Write these at T-21 and decide at T-3. Any **Must** failing means delay; delays cost little, a wasted first impression costs the room ([PLAYBOOK.md](../PLAYBOOK.md)).

| # | Criterion | Level | Evidence |
|---|---|---|---|
| 1 | A stranger reaches first value in the target time (e.g. ≤ 5 min) on a clean machine | Must | Recorded test |
| 2 | Five-second test passed by most testers from the beachhead | Must | Notes |
| 3 | At least 10 real users have used it more than once | Must | Analytics |
| 4 | Capture (email, star, install, account) works and is tracked | Must | Test sign-up |
| 5 | All pre-mortem risks scoring ≥ 12 mitigated or accepted | Must | Pre-mortem doc |
| 6 | Readiness scorecard above its line | Must | [Scorecard](../12-checklists/launch-readiness-scorecard.md) |
| 7 | Testimonials or proof assets in hand | Should | [Beta seeding](03-beta-seeding-and-social-proof.md) |
| 8 | Pricing or sponsor path live | Should | Page URL |
| 9 | Supporters briefed with compliant asks | Should | [Supporter brief](04-supporter-and-relationship-mobilization.md) |
| 10 | No collision with a major event in your audience's calendar | Could | Calendar check ([timing](../01-foundations/07-launch-types-timing-and-cadence.md)) |

## Mistakes that kill it

- Asking friends "Would you use this?" and calling it validation.
- Reading results before setting thresholds.
- Testing on the one-shot launch venue.
- Fake doors that take money or never reveal the truth.
- Treating a Van Westendorp range as a final price.
- Skipping the pre-mortem because "we're already late".

## Related

- [Launch readiness and time-to-value](01-launch-readiness-and-time-to-value.md)
- [Audience building and waitlists](02-audience-building-and-waitlists.md)
- [Positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md)
- [Master launch checklist](../12-checklists/master-launch-checklist.md)

## Sources and verification

Written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [PLAYBOOK.md](../PLAYBOOK.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md).

Canonical references named: Rob Fitzpatrick, *The Mom Test* (2013); Peter van Westendorp, Price Sensitivity Meter (1976); Gary Klein, "Performing a Project Premortem", *Harvard Business Review* (2007); Eric Ries, *The Lean Startup* (2011) for smoke tests and MVPs.

**Verify before relying on this:**

- Buffer's two-page smoke test with a pricing page — Joel Gascoigne's own account on the Buffer blog.
- Dropbox demo-video smoke test details — Drew Houston's own talks.
- Van Westendorp question wording and intersection definitions — van Westendorp's 1976 ESOMAR paper or a market-research textbook.
- Pre-mortem procedure as described by Klein — *Harvard Business Review*, September 2007.
- Lyssna (formerly UsabilityHub) five-second tests and pricing; Maze and UserTesting pricing — each vendor's pricing page.
- Legality of price testing and pre-orders in your market — local consumer-protection regulator; not legal advice.
