# The Launch Equation and Master Framework

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **The equation:** `Outcome ≈ Product truth × Reach × Resonance × Conversion × Retention × Referral`, repeated over many launches and compounded through owned assets. It multiplies, so the weakest term caps the result and a zero anywhere zeroes it. Find the weakest term before you plan anything.
- **Diagnose with six cheap tests**, each with a pass line in section 2: the 40% "very disappointed" survey, a reach map, a five-second test, a stopwatch on time-to-first-value (TTFV), a cohort retention curve and a one-sentence growth loop.
- **Fix in this order:** Product truth → Retention → Conversion → Resonance → Reach, with Referral designed in early and amplified last. Reach is the easiest term to buy and the most expensive to waste.
- **Run every launch as the cascade** `Seed → Ignite → Amplify → Capture → Compound` across phases `P0`–`P4`. Capture plumbing must be live before `T0`; a spike with nothing to catch it is a rented crowd.
- **Spikes decay by design and compounding assets take months.** Hacker News ranks by dividing points by [a power of the time since submission](https://news.ycombinator.com/newsfaq.html), and only [1.74% of new pages reach Google's top 10 within a year](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/). Use spikes to feed slow assets, and start the slow assets in `P1`.
- **Default shape: a minimum effective launch, repeated.** Y Combinator's Kat Mañalac warns founders that ["if you're like most startups, you will launch something and no one will care"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer). Go maximal only when Product truth is proven and either the moment cannot be repeated or ignition is close to guaranteed.
- **Tier changes breadth, not logic.** Tier S fires one or two channels; Tier L orchestrates all seven allocators. The equation, the order of fixes and the cascade stay the same.

## 1. The equation, read as arithmetic

Treat each term as a number you can estimate, then multiply. The terms are fixed in [STRUCTURE.md](../STRUCTURE.md); this table shows how to read each one as a quantity.

| Term | Question it answers | Read it as |
|---|---|---|
| **Product truth** | Does it deliver real value, fast, for a specific person? | A gate between 0 and 1 on everything downstream. It caps Retention and Referral and decides whether early users and gatekeepers will vouch for you. |
| **Reach** | How many of the *right* people are exposed, and how many times? | A count of right people, exposed often enough to register. |
| **Resonance** | Does the message land in five seconds (positioning, story, proof, novelty)? | The share of exposed people who act on the message: click, visit, read on. |
| **Conversion** | How little friction is there between interest and first value (TTFV)? | The share of interested people who reach first value. |
| **Retention** | Do they keep using it? | The share of activated users still active after a period that matches natural usage. |
| **Referral** | Do they tell others (built-in loops + remarkability)? | A multiplier of 1 or more. If each retained user brings `k` new users and `k` is below 1, the multiplier is `1 / (1 − k)`. |

If you know Dave McClure's AARRR funnel ([credited and critiqued by Reforge](https://www.reforge.com/blog/growth-loops)), the equation is that funnel with two terms added in front, Product truth and Resonance, because launches fail there first, and with revenue moved out into the outcome families ([objectives and outcome map](03-objectives-and-outcome-map.md)).

**Illustrative arithmetic** for the fictional Flakehound CLI. The numbers are invented to show the mechanics; they are not benchmarks.

| Plan | Reach | Resonance | Conversion | Retention (week 4) | Referral | Durable users |
|---|---|---|---|---|---|---|
| A: maximise reach | 40,000 | 2% → 800 visits | 10% → 80 activated | 20% → 16 | × 1.1 | ≈ 18 |
| B: fix weak terms first, one quarter of the reach | 10,000 | 6% → 600 visits | 35% → 210 activated | 40% → 84 | × 1.25 | 105 |

Plan B earns about six times the outcome from a quarter of the exposure. Three operating rules follow from the multiplication (inference):

1. **Work the weakest term.** The gain from improving one term is proportional to the product of all the others, so effort spent on a strong term is taxed by the weak one.
2. **Fix from the product outward:** Product truth → Retention → Conversion → Resonance → Reach. Attention spent on a leaky product cannot be re-spent, because most spike channels give each version of your product one real hearing (heuristic). Paul Graham's version: ["All you need from a launch is some initial core of users"](https://paulgraham.com/ds.html), and how you are doing a few months later depends more on how happy those users are than on how many there were.
3. **A zero is a zero.** No value, nobody exposed, nobody understands, nobody can get started, nobody returns: any one of these ends the chain. Referral is the exception because it is a multiplier with a floor of 1; no referral means linear growth, not zero.

**Repeated and compounded.** The equation scores one launch. The outcome you care about is the sum over many launches, where each launch's Reach starts from the owned audience captured by the previous ones. That is why small early numbers are acceptable: Graham's arithmetic for 100 users growing 10% a week is ["After a year you'll have 14,000 users"](https://paulgraham.com/ds.html).

## 2. Diagnostics for each term

Run these in `P0`–`P1`, before you choose channels. Each takes a week or less. Pass lines marked (heuristic) are editorial rules of thumb. The cited benchmarks predate 2025 and come from self-selected samples; use them as orders of magnitude.

| Term | Test (one week or less) | Pass line | If it fails |
|---|---|---|---|
| **Product truth** | Ask people who used it at least twice in the last two weeks: "How would you feel if you could no longer use it?" (very / somewhat / not disappointed). This is Sean Ellis's survey as [Rahul Vohra of Superhuman describes it](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/). | 40% or more answer "very disappointed". Ellis set the line after benchmarking "nearly a hundred startups", and results become directional at around 40 respondents (both per Vohra). With fewer users: at least five strangers who came back in two separate weeks without a reminder (heuristic). | Do not fire spike channels. Narrow the segment, then fix the product: Superhuman scored 22%, reached 33% by segmenting to the users who loved it, and 58% after three quarters of product work (same source). |
| **Reach** | Draw a reach map: every named place your beachhead already pays attention, tagged by allocator (1–7) and by your standing there (none / member / known), plus the size of your owned audience. Then run the Bullseye framework from Weinberg and Mares's *Traction*: brainstorm all 19 traction channels, cheaply test the promising few, focus on the one that works ([as summarised in Nat Eliason's book notes](https://www.nateliason.com/notes/traction-gabriel-weinberg-justin-mares)). | Ten or more named watering holes; standing in at least one; a plan that puts three or more exposures from different sources in front of a target person during launch week (heuristic; the evidence on repetition is in [first principles](01-first-principles-of-launch.md)). | Extend `P1` and earn standing. Do not compensate with paid reach until Resonance and Conversion are measured. |
| **Resonance** | Five-second test: show the top of your landing page or README for five seconds to 5–10 people from the beachhead who have never seen it. Ask: what is it, who is it for, why would you care? | Four of five answer the first two questions correctly in their own words (heuristic). The time budget is real: NN/g reports that users often leave web pages in 10–20 seconds and that ["you must clearly communicate your value proposition within 10 seconds"](https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/) (a 2011 analysis; treat the exact seconds as dated). | Rewrite the positioning before touching the product, then test two or three headlines in small rooms: [validation and message testing](../02-pre-launch/05-validation-and-message-testing.md). |
| **Conversion** | Stopwatch test: a stranger from the beachhead, on a clean machine, goes from your headline to first value while you watch in silence. Record minutes, steps, and every point that demanded a decision, an account or a card. In beta, measure activation rate: the share of signups that reach your first-value milestone. | TTFV under five minutes for a self-serve tool and under 60 seconds for a CLI or web demo (heuristic). Reference point: in [Lenny Rachitsky and Yuriy Timen's survey of 500+ products](https://www.lennysnewsletter.com/p/what-is-a-good-activation-rate), average activation was 34% and the median 25% (SaaS only: 36% and 30%). Losing two-thirds of signups before first value is normal. | Remove steps: a no-signup path, sample data, a one-line install, sensible defaults. See [launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md). |
| **Retention** | Plot a cohort curve for beta users: the share still active each week after activation. Define "active" at the product's natural frequency (a flaky-test tool is used when tests flake, not daily). | The curve flattens above zero for the beachhead segment (heuristic). Six-month user retention benchmarks [compiled by Lenny Rachitsky from growth practitioners](https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29): consumer social ~25% good and ~45% great; consumer transactional ~30% and ~50%; consumer SaaS ~40% and ~70%; SMB and mid-market SaaS ~60% and ~80%; enterprise SaaS ~70% and ~90%. | Treat it as a Product truth problem and return to the first row. Launching harder only produces a larger churned cohort. See [activation, retention and feedback loops](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md). |
| **Referral** | Write your loop in one sentence: "a user does X, which produces Y that non-users see, and some of them become users". Add "How did you hear about us?" to signup and count the answers that name a person. Estimate `k` as invitations or exposures per user × their conversion rate. | At least one loop that runs without you posting, and a measured `k`, however small (heuristic). Reforge's test is whether five people in your team give the same answer to ["How does your product grow?"](https://www.reforge.com/blog/growth-loops) | Build a shareable artefact into normal use: a report, badge, link or output file. See [growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md) and [virality mechanics](06-virality-and-word-of-mouth-mechanics.md). |

For a paper, model or dataset, Product truth means the result holds in someone else's hands: before launch, have three outsiders reproduce the headline claim from your public artefacts alone (heuristic).

### Score it

Give each term 0–3, then let the lowest score, not the average, set your launch shape (editorial rubric). The printable version is the [launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md).

| Term | 0 | 1 | 2 | 3 |
|---|---|---|---|---|
| Product truth | No one outside your circle has used it | Strangers tried it; none returned | Some strangers reuse it unprompted | 40% or more "very disappointed" in the beachhead |
| Reach | No owned audience, no standing anywhere | You know the rooms but are a stranger in them | Standing in one room plus a small owned list | An owned audience that reliably ignites, plus gatekeeper relationships |
| Resonance | You cannot say it in one sentence | You can; strangers cannot repeat it | Four of five pass the five-second test | Strangers repeat your phrase back unprompted |
| Conversion | No self-serve path | Path exists; TTFV unmeasured or over 30 minutes | TTFV measured and under five minutes | Activation instrumented and at or above the median for your product type |
| Retention | No data | Usage decays to zero | The curve flattens for one segment | At the "good" benchmark for your category |
| Referral | No reason or way to share | Users praise it when asked | Some users arrive through other users | Loop measured, `k` known, artefacts shareable by default |

- **Any 0:** not launchable on spike channels. Do a silent or soft launch and recruit by hand.
- **Lowest score 1:** minimum effective launch aimed at learning; expect to relaunch.
- **All 2 or more:** minimum effective launch aimed at results, or bigger if section 9 allows.
- **Product truth, Conversion and Retention at 3:** eligible for a maximal launch.

### Read the symptoms after a launch

| What you observe | Weakest term | First move |
|---|---|---|
| Posts sink without views | Reach: wrong room, wrong time, no standing | Change the room or the allocator before changing the message |
| Views but few clicks | Resonance: headline or first line | Rewrite the first five seconds; retest in a small room |
| Visits but few installs or signups | Resonance on the page, then Conversion | Five-second test, then stopwatch test |
| Signups but few reach first value | Conversion | Cut steps; add a no-signup path |
| Activated users gone by week 4 | Product truth, Retention | Interview the ones who stayed; narrow the segment |
| Users stay but growth is flat | Referral, compounding Reach | Build the loop; start evergreen assets |
| Big spike, nothing owned afterwards | Capture was missing | Install capture, then relaunch |

## 3. Phases P0–P4

`T` is launch day. The windows are outer bounds: a Tier S minimum effective launch can compress `P1` into two to four weeks if the assets are small (heuristic). Day-by-day scheduling is in the [master timeline](../05-launch-execution/01-master-timeline.md).

| Phase | Window | Job | Terms it moves most | Cascade stage | Exit gate (heuristic) |
|---|---|---|---|---|---|
| `P0 Foundations` | before T-90 | Decide objective, beachhead, positioning and launch shape; prove Product truth | Product truth, Resonance | none yet | One primary objective with guardrails ([objectives](03-objectives-and-outcome-map.md)); a named beachhead ([audience](04-audience-icp-and-beachhead.md)); one sentence that passes the five-second test ([positioning](05-positioning-narrative-and-messaging.md)); Product truth score of 2 or more |
| `P1 Pre-launch` | T-90 … T-1 | Build assets, standing, beta users, proof and capture plumbing | Conversion, Resonance, owned Reach | Seed | Stopwatch test passed; 10–30 seeded users ([beta seeding](../02-pre-launch/03-beta-seeding-and-social-proof.md)); 3–5 quotable proofs; capture live; supporters briefed |
| `P2 Launch` | T0 … T+7 | Fire spike channels in a compressed window; answer everyone; cite the result elsewhere ([runbook](../05-launch-execution/02-launch-day-runbook.md)) | Reach, Resonance | Ignite, Amplify | Every planned channel fired; every comment answered; one citable result or a diagnosed miss |
| `P3 Sustain` | T+8 … T+30 | Follow-up content, onboarding fixes, converting the spike into owned assets | Conversion, Retention | Capture | Capture rate and week-4 retention measured; top three friction points fixed; retro written against the equation |
| `P4 Compound` | T+31 onward | Evergreen assets, growth loops, relaunch cycles | Retention, Referral, compounding Reach | Compound | Next launch dated; at least one compounding channel producing without you posting |

## 4. The cascade

```mermaid
flowchart TD
    PT(["P0 Foundations: Product truth proven, objective and beachhead chosen"]) --> S
    subgraph PRE["P1 Pre-launch: T-90 to T-1"]
        S["SEED: small rooms, beta users, allies, proof collected"]
    end
    subgraph LAUNCH["P2 Launch: T0 to T+7"]
        I["IGNITE: 1-3 spike channels fired inside a compressed window"]
        A["AMPLIFY: secondary channels cite the ignition"]
    end
    subgraph SUSTAIN["P3 Sustain: T+8 to T+30"]
        C["CAPTURE: borrowed attention becomes owned assets"]
    end
    subgraph COMPOUND["P4 Compound: T+31 onward"]
        K["COMPOUND: evergreen assets, growth loops, the next launch"]
    end
    S -->|"proof, first responders, allies on standby"| I
    I -->|"a citable result"| A
    I -->|"visitors"| C
    A -->|"visitors"| C
    C -->|"subscribers, followers, stars, installs, members, customers"| K
    K -->|"a larger owned audience seeds the next launch"| S
    I -.->|"no ignition: diagnose the weakest term, fix it, fire again"| S
```

The diagram shows order of emphasis, not strict sequence: Capture plumbing is installed during Seed and runs from the first minute of Ignite.

| Stage | Goal | Allocators that decide it | Exit signal | Typical failure |
|---|---|---|---|---|
| **Seed** | Small rooms, beta users, allies, proof collected | 3 Social graphs and dark social; 4 Owned audiences; early contact with 2 Human gatekeepers | People outside your circle reach first value; you hold quotes, numbers and a demo; allies know the date | Skipping it, so launch day starts from zero proof |
| **Ignite** | One to three spike channels fired inside a compressed window (24–48 hours, heuristic) | 1 Ranking algorithms; 2 Human gatekeepers | A citable result: front page, rank, star count, signups, a named endorsement | Spreading across ten channels and answering none properly |
| **Amplify** | Secondary channels cite the ignition to create surround sound | 2 Human gatekeepers; 3 Social graphs and dark social; 6 Platforms and ecosystems; optionally 5 Paid placement | Mentions you did not ask for | Amplifying a miss: there is nothing to cite |
| **Capture** | Convert borrowed attention into owned assets | 4 Owned audiences is the destination | Subscribers, followers, stars, installs, members and customers counted per channel | One vague call to action, or several competing ones |
| **Compound** | Evergreen assets, growth loops and the next launch | 1 Ranking algorithms (search); 6 Platforms and ecosystems; 7 AI answer engines and agents; Embedded loops | Arrivals that do not depend on you posting | Treating launch day as the finish line |

Why this order works:

- **Seed before Ignite**, because proof and first responders must exist before strangers arrive. Brief allies to try the product and comment honestly; never trade anything for votes, stars or reviews. Vote rings, fake stars and astroturfing break platform rules and poison the proof you are building: see [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).
- **Compress Ignite**, because ranking allocators reward recent velocity. Hacker News states that ["the basic algorithm divides points by a power of the time since a story was submitted"](https://news.ycombinator.com/newsfaq.html), so the same points earn more rank in two hours than in twelve (inference). Compression also lets one person be fully present in every thread.
- **Amplify only a result.** Later audiences lean on earlier audiences' verdicts; the evidence on cumulative advantage is in [first principles](01-first-principles-of-launch.md).
- **If Ignite misses, loop back.** Diagnose with the symptom table, change one thing (room, angle, timing or asset) and fire again in two to six weeks (heuristic). Mañalac's reason for launching on several channels in turn: ["you might launch on one channel and get no response, you'll launch on another channel and you'll get a huge response"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer).

## 5. Spike vs compounding

| | Spike channels | Compounding channels |
|---|---|---|
| Examples | Hacker News, Product Hunt, press, a viral post | SEO, docs, evergreen video, registries, integrations, email list, community, AI-engine presence |
| Decay or growth | Decay in hours to days | Grow for months to years |
| Who allocates | Recency-weighted ranking and editors | Search ranking, ecosystems, AI answer engines, your own list |
| What you get | Attention, a citable result, first users, feedback, links | Durable discoverability (`O10`) and steady adoption |
| Time to first result | Same day | Slow. In Ahrefs' re-run of its ranking study, [only 1.74% of one million newly seen pages reached the top 10 within a year (6.11% in a filtered sample of non-empty English pages), and 72.9% of top-10 pages were more than three years old](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/) |
| Main risk | Luck, timing, one hearing per version | Slow feedback; needs upkeep |

Rules:

1. **Every spike gets a capture asset and a compounding asset before it fires.** Example: a Show HN post (spike) → a release-notes email signup (capture) → a docs page answering the top question from the thread (compounding).
2. **Start slow clocks early.** Publish docs, registry listings and the first evergreen pages in `P1`, so they are indexed and linkable when the spike lands. Launch-day links then point at assets that keep their value ([SEO and content](../04-channels/amplification/seo-and-content-marketing.md)).
3. **Shift the mix after T+30.** Before launch, most effort goes to the spike and its assets; from `P4`, most effort goes to compounding channels and loops, with a spike only at each relaunch (heuristic).
4. **Judge a spike by what remains at T+30**, not by its peak: owned contacts, retained users, links and rankings. Definitions are in [metrics and KPIs](../08-measurement/01-metrics-and-kpis.md).

Graham's warning explains rule 4: founders who bet on ["the Big Launch"](https://paulgraham.com/ds.html) behave as if startups were "projectiles rather than powered aircraft". Reforge makes the same point structurally: funnels ["do not accurately represent how the fastest growing products grow"](https://www.reforge.com/blog/growth-loops); loops that reinvest their own output do.

## 6. Converting borrowed attention into owned assets

"Borrowed attention" is used here in the cascade's broad sense: attention that arrives through any Earned, Paid or Borrowed channel, lent to you for a moment by an allocator. "Owned" means you can reach the person again without that allocator's permission. Move each visitor at least one rung up this ladder (inference):

| Rung | Asset | Who controls your next contact | Capture mechanism |
|---|---|---|---|
| 0 | View or impression | The platform | None: the visit ends and so does the relationship |
| 1 | Follow, star, wishlist, upvote | The platform's ranking still decides delivery | Follow and star prompts, release "watch" |
| 2 | Install or registry presence | You, through releases and update notices | One-line install, changelog, in-product notice |
| 3 | Email address or community membership | You, subject only to inbox filtering | Release-notes signup, waitlist, community invite |
| 4 | Activated, retained user | Habit | Onboarding to first value, then a reason to return |
| 5 | Customer, contributor, advocate | The relationship | Pricing, contribution paths, referral prompts |

Checklist before `T0`:

- [ ] One primary call to action above the fold on every landing surface: site, README, video description, profile bio.
- [ ] An email capture that needs no account ("email me release notes").
- [ ] A lighter second option for people who are not ready: star, follow or watch releases.
- [ ] "How did you hear about us?" at signup, because private sharing hides referrers ([analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md)).
- [ ] A welcome email that delivers first value, live before traffic arrives ([launch email sequence](../11-templates/launch-email-sequence.md)).
- [ ] A community invite link that does not expire mid-launch.

Track **capture rate** per channel: owned contacts gained ÷ unique visitors from that channel. No reliable cross-industry benchmark exists for it (unverified), so compare your own channels and launches against each other. Full mechanics: [converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md) and [email and owned audience](../04-channels/amplification/email-and-owned-audience.md).

## 7. Minimum effective launch vs maximal launch

**Minimum effective launch (MEL):** the smallest launch that still exercises every term of the equation and every cascade stage once. It is the default because the practitioner evidence favours many cheap shots over one expensive one:

- Mañalac's 2019 Startup School lecture ([transcript](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer), [video](https://www.ycombinator.com/library/6i-how-to-launch-again-and-again)) starts from the premise that most launches get no response. She wants to "destroy the idea that launching is just one moment in time" and lists launches to run in turn: silent, friends and family, strangers, online communities, request access, social media, pre-order, new product or feature, your own community, and press.
- Graham calls the Big Launch ["one sort of initial tactic that usually doesn't work"](https://paulgraham.com/ds.html).
- Lenny Rachitsky's study of how the biggest consumer apps got their first 1,000 users found that ["Most startups found their early users from just a single strategy"](https://www.lennysnewsletter.com/p/how-the-biggest-consumer-apps-got) and "No one found success from more than three". The sample is companies that became large, so read it as what survivors did, not as a success rate.
- Brian Balfour, quoting Peter Thiel's "Distribution follows the power law", argues that a company with product-channel fit ["will get 70%+ of their growth from one channel"](https://brianbalfour.com/essays/product-channel-fit-for-growth). That is his assertion from examples, not a dataset.

MEL components (Tier S, two to four weeks, within about $500; all heuristic):

1. One beachhead segment and one sentence that passes the five-second test.
2. One path to first value, measured with a stopwatch.
3. 10–30 seeded users and three quotable proofs.
4. One capture mechanism plus one lighter fallback.
5. One or two ignite channels where the beachhead already gathers and you have standing.
6. One owned announcement, even if the list is 50 people.
7. Founder presence: reply to everything for 48 hours.
8. One follow-up artefact within seven days: results, lessons, or a fix shipped from feedback.
9. A retro scored against the equation, and a date for the next launch.

**Maximal launch:** all seven allocators orchestrated around one date: owned list, embargoed press and newsletters, ranking platforms, creators, partners and marketplaces, paid amplification, and docs ready for AI answer engines. It usually needs Tier M–L resources and eight to twelve weeks of preparation (heuristic).

| | Minimum effective launch | Maximal launch |
|---|---|---|
| Purpose | Learn which term is weakest; win a core of users | Convert proven Product truth into one citable event |
| Preconditions | Lowest diagnostic score of 1 or more | Product truth, Conversion and Retention at 3; capacity tested; proof in hand |
| Ignite channels | 1–2 | 3 or more, plus gatekeepers under embargo |
| Reversibility | High: relaunch in weeks | Low: one hearing from press, partners and many communities |
| Cost of a miss | Days | Months of preparation and the news value of being new |
| Best for | `O2` adoption, feedback, `O8` early community | `O5` investment, `O6` press, `O9` partnerships, category claims |

Go maximal when Product truth is proven and at least one of these holds: the moment cannot be repeated (hardware ship date, embargoed paper, funding news, keynote slot, model release); you already own an audience large enough to make ignition near-certain; or a single high-profile event is itself the objective. Otherwise climb the ladder: MEL, relaunch, then a larger launch once the diagnostics hold.

**Honest odds.** No reliable base rate exists for how often either shape succeeds (unverified). The big launches you can name are survivors; big launches that missed rarely leave a case study. What could be documented is in [patterns across cases](../10-case-studies/06-patterns-across-cases.md) and [why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md).

## 8. Tiers S / M / L

Tier sets how many allocators you can serve well at once. All cells are editorial judgment.

| | Tier S (≤ ~$500, nights and weekends) | Tier M (~$5k–50k, 1–3 people) | Tier L ($50k+, dedicated marketing/PR) |
|---|---|---|---|
| Default shape | MEL, relaunched every 4–8 weeks | MEL first, then one orchestrated launch a quarter | Maximal for tentpoles; rolling launches for features |
| Allocators to serve first | 3 Social graphs and dark social; 1 Ranking algorithms in communities where you have standing; 6 Platforms and ecosystems; 4 Owned audiences from day one | Add 2 Human gatekeepers (newsletters, niche press, creators) and small tests of 5 Paid placement | All seven, including PR, paid, partners and events |
| Ignite channels | 1–2 | 2–3 | 3 or more, plus embargoed gatekeepers |
| Where money goes | Domain, email tool, basic video | Video, design, newsletter sponsorships, part-time PR or DevRel help | Agency or in-house PR, paid media, creators, events, production |
| Scarce resource | Your hours | Focus | Speed and a single clear message |
| Characteristic failure | No standing anywhere on launch day | Ten channels done badly | Reach outrunning Product truth |
| Edge to exploit | The maker answering every comment personally | Budget concentrated on one proven channel | Brand, existing list, partner distribution |

At Tier S, hours are the budget. Weinberg and Mares's "50% rule", in [Nat Eliason's summary of *Traction*](https://www.nateliason.com/notes/traction-gabriel-weinberg-justin-mares), is to "spend 50% of your time on product, 50% on traction". Channel-by-channel priorities for each tier are in the [channel map](../04-channels/00-channel-map-and-prioritization.md).

## 9. Decision tree: choose your launch shape

```mermaid
flowchart TD
    Q1{"1. Product truth proven? 40%+ 'very disappointed', or strangers reuse it unprompted"}
    Q1 -->|"No"| SOFT["SILENT OR SOFT LAUNCH: recruit users by hand, fix, retest. No spike channels yet."]
    Q1 -->|"Yes"| Q2{"2. Does each user need other users present to get value?"}
    Q2 -->|"Yes"| ROLL["DENSE-NETWORK ROLLING LAUNCH: one community, city or team at a time"]
    Q2 -->|"No"| Q3{"3. Is supply or capacity capped, or is a public failure hard to undo?"}
    Q3 -->|"Yes"| GATE["GATED LAUNCH: waitlist, pre-order or staged access, opened in waves"]
    Q3 -->|"No"| Q4{"4. Is the moment unrepeatable, or is ignition close to guaranteed?"}
    Q4 -->|"Yes"| MAX["MAXIMAL LAUNCH: all seven allocators orchestrated around one date"]
    Q4 -->|"No"| MEL["MINIMUM EFFECTIVE LAUNCH: 1-2 ignite channels, relaunch every 4-8 weeks"]
    SOFT -.->|"diagnostic passes"| Q2
    GATE -.->|"capacity proven"| Q4
    MEL -.->|"each cycle grows the owned audience"| Q4
```

How to answer each question:

1. **Product truth proven?** Use the pass line in section 2. If in doubt, the answer is no.
2. **Network dependence?** Yes for marketplaces, social and multiplayer products, and communities. An empty network converts and retains nobody, so density in one small group beats thin reach across many.
3. **Capped or hard to undo?** Yes for hardware inventory, compute quotas, human-assisted onboarding, regulated or safety-critical products, and anything where an outage on day one becomes the story.
4. **Unrepeatable or near-guaranteed?** Near-guaranteed means an engaged owned audience inside the beachhead (on the order of a thousand people who open or reply, heuristic), a gatekeeper who has already confirmed interest, or Tier L budget across several allocators.

| Shape | What it is | First three moves |
|---|---|---|
| **Silent or soft launch** | Live and usable but unannounced; users recruited by hand | Put up a page with one call to action; recruit ten strangers individually; rerun the Product truth test |
| **Dense-network rolling launch** | One community, city, campus or team at a time, until each is dense enough to be useful | Pick the smallest group that can sustain itself; saturate it; move to the adjacent group with the first as proof |
| **Gated launch** | Waitlist, pre-order or staged access that meters demand to capacity | Announce with a request-access page; admit in waves; publish what each wave taught you |
| **Minimum effective launch, repeated** | Section 7's nine components on a 4–8 week cadence (heuristic) | Run the nine components; retro against the equation; date the next launch |
| **Maximal launch** | All seven allocators around one date | Lock the date and embargo list by T-60 (heuristic); rehearse capacity; give every channel a named owner |

Two illustrations of the rolling shape, both from [Lenny Rachitsky's collection of founder accounts](https://www.lennysnewsletter.com/p/how-the-biggest-consumer-apps-got): Facebook's first night reached a 300-person Harvard house mailing list and had "somewhere between twelve hundred and fifteen hundred registrants" within twenty-four hours, and Slack's pattern was "to share Slack with progressively larger groups". Any shape can also be anchored to an external date such as a conference or platform event. Definitions, timing and cadence for every launch type are in [launch types, timing and cadence](07-launch-types-timing-and-cadence.md); relaunch mechanics are in [relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md).

## 10. Worked example: Flakehound (fictional)

Flakehound is this knowledge base's fictional running example: an open-source Rust CLI, built by a solo developer, that detects, reproduces and explains flaky tests. Every figure below is invented.

- **Scores.** Product truth 2: 14 beta users at three companies, nine of whom ran it in two separate weeks unprompted; too few for the 40% survey. Reach 1: 120 GitHub followers, no list, a lurker in the relevant communities. Resonance 2: four of five strangers passed the five-second test on the README. Conversion 2: `brew install` to the first explained flaky test in under three minutes on a sample repository. Retention 2: use is episodic, and seven of 14 were active in week 4. Referral 1: praise when asked, but no artefact that travels.
- **Weakest terms: Reach and Referral.** Fixes before launch: four weeks of useful participation where test-infrastructure engineers gather, and a shareable flake report (Markdown plus a CI comment) that carries the project name to teammates.
- **Decision tree.** Product truth is proven enough to proceed; there is no dependence on other users; a local CLI has no capacity limit; ignition is not guaranteed at Tier S. Result: minimum effective launch, repeated.
- **Cascade.** Seed with the 14 users, three quotes and a two-minute demo. Ignite with a Show HN and one relevant subreddit inside 24 hours. Amplify by sending the result to two developer newsletters. Capture with a release-notes signup on `flakehound.dev` and a prompt to watch releases. Compound with one docs page per CI system, registry and GitHub Action listings, and a relaunch at about T+42 around the next feature.

The full version is the [solo developer open-source scenario](../09-scenarios/01-solo-developer-open-source-tool.md).

## Related

- [First principles of launch](01-first-principles-of-launch.md): why the default outcome is silence, the seven allocators, cumulative advantage, diffusion and repetition.
- [Objectives and outcome map](03-objectives-and-outcome-map.md): choosing the "Outcome" on the left of the equation.
- [Audience, ICP and beachhead](04-audience-icp-and-beachhead.md) and [positioning, narrative and messaging](05-positioning-narrative-and-messaging.md): the inputs to Reach and Resonance.
- [Virality and word-of-mouth mechanics](06-virality-and-word-of-mouth-mechanics.md): the Referral term in depth.
- [Launch types, timing and cadence](07-launch-types-timing-and-cadence.md): each launch shape in detail.
- [Channel map and prioritization](../04-channels/00-channel-map-and-prioritization.md): which channels serve which allocator at each tier.
- [Master timeline](../05-launch-execution/01-master-timeline.md) and [relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md): the phases and the cascade as a schedule.
- [Converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md) and [growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md): Capture and Compound.
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md): measuring each term.
- [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md): the zeroes in practice.
- [PLAYBOOK](../PLAYBOOK.md): the whole answer in one document.

## Sources

- [Paul Graham, "Do Things That Don't Scale"](https://paulgraham.com/ds.html) — the Big Launch "usually doesn't work"; a launch only needs an initial core of users; compounding from 100 users at 10% a week.
- [Y Combinator blog, "Startup School Week 4 Recap: Kat Mañalac and Gustaf Alströmer"](https://www.ycombinator.com/blog/startup-school-week-4-recap-kat-manalac-and-gustaf-alstromer) — transcript of "How to Launch (Again and Again)": most launches get no response, launching is continuous, the list of launch types, different channels reveal the right users.
- [Y Combinator Library, "How to launch (again and again)"](https://www.ycombinator.com/library/6i-how-to-launch-again-and-again) — video page for the same lecture.
- [Reforge, "Growth Loops are the New Funnels"](https://www.reforge.com/blog/growth-loops) — AARRR credited to Dave McClure; funnels versus loops; "How does your product grow?"
- [Brian Balfour, "Product Channel Fit Will Make or Break Your Growth Strategy"](https://brianbalfour.com/essays/product-channel-fit-for-growth) — channels set the rules; Thiel's power law of distribution; the 70%-from-one-channel assertion.
- [First Round Review, "How Superhuman Built an Engine to Find Product-Market Fit"](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/) — Sean Ellis's 40% benchmark, survey wording and sample guidance; Superhuman's 22% → 33% → 58%.
- [Lenny Rachitsky and Yuriy Timen, "What is a good activation rate"](https://www.lennysnewsletter.com/p/what-is-a-good-activation-rate) — activation benchmarks from a survey of 500+ products.
- [Lenny Rachitsky, "What is good retention"](https://www.lennysnewsletter.com/p/what-is-good-retention-issue-29) — six-month user retention benchmarks by business type.
- [Lenny Rachitsky, "How the biggest consumer apps got their first 1,000 users"](https://www.lennysnewsletter.com/p/how-the-biggest-consumer-apps-got) — seven early-user strategies; most companies used one; Facebook and Slack rolling examples.
- [Nielsen Norman Group, "How Long Do Users Stay on Web Pages?"](https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/) — users often leave in 10–20 seconds; communicate the value proposition within 10 seconds.
- [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html) — how stories are ranked (points divided by a power of time).
- [Ahrefs, "How Long Does It Take to Rank in Google? And How Old Are Top-Ranking Pages?"](https://ahrefs.com/blog/how-long-does-it-take-to-rank-in-google-and-how-old-are-top-ranking-pages/) — 1.74% of new pages reach the top 10 within a year; age of top-ranking pages.
- [Nat Eliason, notes on *Traction* by Gabriel Weinberg and Justin Mares](https://www.nateliason.com/notes/traction-gabriel-weinberg-justin-mares) — secondary summary of the 19 traction channels, the Bullseye framework and the 50% rule (the book itself was not consulted first-hand).
