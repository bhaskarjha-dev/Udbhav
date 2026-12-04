# Why Launches Fail

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Most launches do not fail loudly; they fail quietly.** The default outcome is silence: a post nobody sees, a spike nobody captures, or users who try it once and leave. Treat "nothing happened" as a diagnosable failure of one term of the Launch Equation, not as a verdict on you.
- **Map every failure to one term.** `Product truth × Reach × Resonance × Conversion × Retention × Referral` multiplies, so the failure is usually one near-zero term. The taxonomy below gives each term's symptoms, causes and cheapest test.
- **The "80–95% of new products fail" figure is not well supported.** It circulates without a traceable primary study; the better-grounded research on new-product success (for example the PDMA best-practice surveys) has reported failure rates closer to roughly 40% for launched products, varying by industry and definition. Do not plan around a myth in either direction `(unverified: check the original studies)`.
- **Startup post-mortem analyses consistently rank "no market need" first.** CB Insights' analysis of startup post-mortems put "no market need" at the top of its list of reasons (cited by roughly four in ten failed startups in its widely shared analysis), ahead of running out of cash and team problems. These are self-reported and biased, but they point at **Product truth**, not Reach, as the dominant killer.
- **Builders over-invest in Reach.** The commonest launch-specific failures are Resonance (nobody understands the title in five seconds) and Conversion (it takes twenty minutes to try), both cheap to fix ([PLAYBOOK §2](../PLAYBOOK.md)).
- **Run the diagnostics in section 4 before and after every launch**, and write a retro within T+14. A quiet launch that leaves assets and a diagnosis is a step, not a failure.

## 1. What "failure" means, and what the base rates really say

Define failure against your own primary outcome ([objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md)), not against someone else's launch-day screenshot. Three distinct failures get mixed together:

| Failure kind | Definition | Typical time it becomes visible |
|---|---|---|
| **Launch failure** | The launch event produced little attention or capture relative to plan | T0–T+7 |
| **Product failure** | People arrived and tried it, but it did not deliver enough value to keep them | T+7–T+90 |
| **Business failure** | The product works for some users but cannot sustain itself (revenue, maintainer time, funding) | Months to years |

The evidence differs for each.

### 1.1 The "most new products fail" claim

The claim that 80%, 90% or 95% of new products fail is repeated in marketing books, articles and talks, often attributed to a Harvard Business School professor or to Nielsen. When people have tried to trace it, they usually find no published dataset behind the high figures; it appears to be a remark repeated until it became a statistic `(unverified)`. What the more careful literature supports, at the level of confidence this file can give without re-checking:

- **Academic and industry surveys of new-product development** (for example the Product Development and Management Association's best-practice studies, and Castellion and Markham's 2013 review in the *Journal of Product Innovation Management*, "Perspective: New Product Failure Rates: Influence of Argumentum ad Populum and Self-Interest") have argued that the 80–90% figures are unsupported and that reported failure rates for commercialised products cluster around 40%, with wide variance by industry and by how "failure" is defined `(unverified: check the paper)`.
- **Consumer packaged goods** have high failure rates in retail distribution (many SKUs are delisted within a year or two), which is probably where the large numbers come from; it does not generalise to software or developer tools `(inference)`.
- **Software and open source** have no meaningful single failure rate. The closest observable proxies are channel base rates, for example that of nearly 50,000 Show HN posts in a year, half finished with two points or fewer and only 2.9% reached 50 points ([Hacker News channel file](../04-channels/launch-platforms/hacker-news.md)). That is a launch-attention base rate, not a product-success rate.

**Decision rule:** expect any single launch event to be quiet (heuristic: most are), expect a launched product with real Product truth to find *some* users, and judge the product on retention of the users who arrive, not on the size of the spike.

### 1.2 Startup post-mortems

- **CB Insights** has published analyses of startup post-mortems that list the top reasons founders give. In the version most often cited, "no market need" ranked first, followed by running out of cash, not the right team, being outcompeted, pricing or cost issues, a poor product, the lack of a business model, and poor marketing. A later revision put running out of cash / failure to raise first, with no market need close behind `(unverified: check the current CB Insights report for exact ranks and percentages)`.
- **Caveats:** post-mortems are written by survivors of the failure, are self-selected (publicised failures only), and attribute causes after the fact. "Ran out of cash" is usually a symptom of one of the other causes `(inference)`.
- **Startup Genome's reports** argued that premature scaling, spending on growth before product–market fit, was the most common pattern among failed startups in its dataset `(unverified)`. In launch terms: firing Reach before Product truth and Retention are proven.
- **Shutdown base rates** are better measured than causes: government statistics such as the US Bureau of Labor Statistics Business Employment Dynamics series show that roughly half of new US establishments are gone within about five years `(check the BLS page; this covers all businesses, not tech)`.

What all of these agree on: launches die more often from a lack of real demand and from scaling before it is proven than from a bad launch day. Your launch plan cannot rescue a zero in Product truth; it can only reveal it faster and more cheaply.

### 1.3 Survivorship bias in launch advice

Launch advice is built from the wins: the front-page post, the #1 Product of the Day, the viral thread. The same tactics are used in many launches that went nowhere, and nobody writes those up ([failed and troubled launches](../10-case-studies/05-failed-and-troubled-launches.md), [patterns across cases](../10-case-studies/06-patterns-across-cases.md)). Outcomes are heavy-tailed and partly random ([PLAYBOOK §1](../PLAYBOOK.md)), so a single quiet result tells you little and a single viral result proves little.

## 2. Failure taxonomy mapped to the Launch Equation

Each row is one term at or near zero. Find your row by symptom, then confirm with the test.

| Term | Symptoms you see | Common root causes | Cheapest confirming test | Fix (detail) |
|---|---|---|---|---|
| **Product truth** | People try it and leave; polite praise, no usage; no one would be "very disappointed" if it vanished | Solving a problem nobody ranks in their top three; audience too broad; a demo that is impressive but not useful; a "vitamin" | 40% "very disappointed" survey on activated users; ten user interviews asking about the last time they had the problem | Narrow the audience; fix top frictions; or pivot ([readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md)) |
| **Reach** | Almost no traffic; posts at zero; the launch email goes to forty people | Launching cold with no owned audience; wrong channels for the audience; account too new for the venue; posting to your own circle only | Reach map: list each channel, the expected right-people exposures, and whether you have standing there | Channel fit and preparation ([channel map](../04-channels/00-channel-map-and-prioritization.md), [audience building](../02-pre-launch/02-audience-building-and-waitlists.md)) |
| **Resonance** | Views without clicks; "what is this?" comments; people describe it wrongly | Clever name instead of a clear category; feature list instead of outcome; no proof; jargon for an outside audience | Five-second test with five strangers from the audience; click-through rate of the title vs. venue norm | Rewrite the one-liner and title; lead with a demo ([positioning](../01-foundations/05-positioning-narrative-and-messaging.md)) |
| **Conversion** | Visits without installs, sign-ups or stars; high bounce; abandoned onboarding | Sign-up wall; long install; broken quickstart on a clean machine; site down under load; no single next step | Stopwatch TTFV on a clean machine; funnel by step; watch three people try it unaided | One-line install, no-account demo, quickstart ([docs and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md), [landing page](../03-assets/01-website-and-landing-page.md)) |
| **Retention** | Install spike, then flat; week-4 cohort near zero | Activation moment never reached; product needed only once; bugs; no habit trigger; no reason to return | Cohort retention curve; does it flatten above zero? | Activation work, fast fixes ([activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)) |
| **Referral** | Growth stops when you stop posting | Output is private and unshareable; no integrations; never asked for the share; product not remarkable | One-sentence growth loop: "Each user causes X, which exposes Y new people" — can you write it? | Shareable artefacts, badges, integrations ([growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md), [virality](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)) |

### 2.1 Failures outside the equation (operational and strategic)

These zero the outcome without belonging to one term:

| Failure | What happens | Prevention |
|---|---|---|
| **Capture failure** | A real spike arrives and leaves nothing behind: no email capture, no follow, no star prompt, no analytics | Capture plumbing live before T0 ([converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)) |
| **Infrastructure failure** | The site or demo falls over in the first hour, the one hour that decides ranking | Static hosting/CDN, rate limits, a status page, a load test ([launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)) |
| **Rule violation** | Post killed, account banned, listing removed, legal complaint | Read [ethics, legal and platform rules](03-ethics-legal-and-platform-rules.md) before planning tactics |
| **Trust failure** | A misleading claim, a fake-review scandal, a security hole or a licence problem becomes the story | Substantiate claims; disclose; security contact ([crisis and recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)) |
| **Timing collision** | A larger announcement (a platform keynote, a major model release, a news event) absorbs attention on your day | Check the calendar; keep the date movable ([timing](../01-foundations/07-launch-types-timing-and-cadence.md)) |
| **Absent founder** | Nobody answers comments for six hours; the thread turns against you | Clear the day; prepare answers to the ten hardest questions |
| **Money not ready** | Attention arrives but there is no sponsor link, pricing page or team plan | Prepare monetisation before traffic ([monetization models](../07-monetization-and-funding/01-monetization-models.md)) |
| **One-shot thinking** | Treating a quiet launch as final and abandoning a good product | Plan relaunches ([relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)) |
| **Name or trademark conflict** | A cease-and-desist forces a rename after you have built recognition | Clear the name before T-30 ([section 6 of the rules file](03-ethics-legal-and-platform-rules.md)) |
| **Maintainer burnout** | Issue flood after an OSS launch; the maintainer disappears; users churn | Triage templates, contribution guide, saying no ([community](../06-post-launch-growth/02-community-and-contributors.md)) |

## 3. Failure patterns by archetype

| Archetype | Most common killer `(heuristic)` | Early warning |
|---|---|---|
| Solo OSS developer | Conversion (install friction) and Reach (no standing in venues) | Clean-machine install takes more than two minutes; HN account with no history |
| Indie SaaS | Product truth (audience too broad) and money not ready | "Cool!" replies but no one enters a card |
| VC-backed startup | Premature scaling: buying Reach before retention is proven | Paid CAC rising while week-4 retention is flat |
| AI product / model | Resonance (indistinguishable from dozens of similar demos) and Retention (novelty decay) | Huge day-one traffic, steep week-two drop |
| Researcher | Conversion (paper with no runnable code or demo) | People share the abstract but nobody runs it |
| Consumer app | Retention (no habit) and Reach (store discovery) | Day-1 retention below the category norm |
| Hardware | Operations (shipping, manufacturing delays) and trust | Crowdfunding backers waiting past the promised date |
| Enterprise | Resonance (internal jargon) and Conversion (sales-call gate) | Press release coverage, no trial sign-ups |

## 4. Diagnostics

### 4.1 Pre-mortem (run at T-30)

1. Gather everyone involved (or sit alone for 30 minutes). Say: "It is T+30 and the launch failed. Write down why."
2. List every reason independently, then group them under the six terms and section 2.1.
3. For each reason, write the earliest signal you would see and a cheap mitigation.
4. Move the top three mitigations into the [master timeline](../05-launch-execution/01-master-timeline.md). Score readiness with the [readiness scorecard](../12-checklists/launch-readiness-scorecard.md).

### 4.2 Launch-day triage (T0, hourly)

Read the funnel left to right and stop at the first broken step.

```text
Exposure?   -> no: Reach problem (wrong venue, post buried, killed by rules?)
Clicks?     -> no: Resonance problem (title, thumbnail, first line)
First value?-> no: Conversion problem (site down? install broken? sign-up wall?)
Captured?   -> no: Capture problem (no email/star/follow prompt)
```

Check for a killed or flagged post before rewriting anything: on many venues a removed post simply looks like a quiet one `(heuristic)`.

### 4.3 Retro (T+7 to T+14)

| Question | Data source |
|---|---|
| Which term was weakest, by numbers? | Funnel by channel ([metrics](../08-measurement/01-metrics-and-kpis.md)) |
| Which channel produced activated users, not visits? | Tagged links, "how did you hear?" ([attribution](../08-measurement/02-analytics-attribution-and-tooling.md)) |
| What did people misunderstand? | Comments, support tickets, interview notes |
| What did we capture that compounds? | Email list, stars, followers, backlinks, registry listings |
| What is the next launch and what changes? | Roadmap, [relaunch plan](../05-launch-execution/05-relaunching-and-continuous-launching.md) |

### 4.4 Worked example: Flakehound (fictional)

The fictional Flakehound CLI launches with a Show HN. Result: 9 points, 400 visits, 30 GitHub stars, 6 installs reported by telemetry opt-in. Triage: exposure happened (400 visits from a 9-point post is normal), the click-through was fine, but only a small share of visitors installed. The stopwatch test on a clean machine shows `cargo install` takes four minutes to compile and the README opens with architecture, not a GIF. Diagnosis: **Conversion**, not Reach. Fix: publish prebuilt binaries via `brew` and `npx`, put a 20-second GIF at the top, add a no-install GitHub Action example. Relaunch to Reddit and a newsletter three weeks later with the improved quickstart. The numbers are invented for illustration.

## Related

- [The Launch Equation and master framework](../01-foundations/02-launch-equation-and-master-framework.md)
- [Anti-patterns and myths](02-anti-patterns-and-myths.md)
- [Ethics, legal and platform rules](03-ethics-legal-and-platform-rules.md)
- [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)
- [Failed and troubled launches](../10-case-studies/05-failed-and-troubled-launches.md)
- [Launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [PLAYBOOK.md](../PLAYBOOK.md), [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md) (Show HN base rates, web-researched).

Canonical references named in the text: CB Insights' analyses of startup post-mortems (CB Insights research site); Castellion and Markham, "New Product Failure Rates: Influence of Argumentum ad Populum and Self-Interest", *Journal of Product Innovation Management* (2013); PDMA best-practice studies ([PDMA](https://www.pdma.org/)); Startup Genome reports ([Startup Genome](https://startupgenome.com/)); US Bureau of Labor Statistics Business Employment Dynamics ([BLS](https://www.bls.gov/)).

**Verify before relying on this:**

- The ranks and percentages of failure reasons in CB Insights' current startup post-mortem report ("no market need" vs "ran out of cash") — CB Insights research reports.
- That Castellion and Markham (2013) found the 80–95% figure unsupported and an actual rate near 40% — the paper in the *Journal of Product Innovation Management*.
- The PDMA best-practice survey figures for commercial success rates of new products — [PDMA](https://www.pdma.org/).
- Startup Genome's finding that premature scaling is the leading pattern in failed startups — [Startup Genome](https://startupgenome.com/) report archive.
- The roughly-half five-year survival rate for new US establishments — BLS Business Employment Dynamics establishment survival tables at [BLS](https://www.bls.gov/).
