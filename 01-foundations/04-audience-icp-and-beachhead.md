# Audience, ICP and Beachhead

> **Phase:** P0–P1 (decide in P0; research, recruit and seed in P1; widen in P4) · **Outcomes:** O2, O3, O4, O8 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **Define the audience by a struggle, not a demographic.** A "job to be done" is the progress a person is trying to make in a particular circumstance ([Christensen et al., HBR 2016](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done)), and people switch only when "Push + Pull > Anxiety + Habit" ([Moesta and Spiek](https://jobstobedone.org/the-four-forces/)).
- **Launch into one beachhead segment.** Aulet's three tests: customers buy similar products, have a similar sales cycle, and "word of mouth communication exists between customers in the market" ([MIT Sloan Executive Education](https://executive.mit.edu/launching-a-successful-start-up-3-the-beachhead-market-MC7FUMDZ6IU5AIPP4WGIPN2PZJI4.html)). Moore's test: "big enough to matter, small enough to lead" ([Moore on Lenny's Podcast](https://www.lennysnewsletter.com/p/geoffrey-moore-on-finding-your-beachhead)).
- **Count true fans, not impressions.** Kelly's arithmetic is 1,000 fans × $100 a year, paid directly ([Kelly](https://kk.org/thetechnium/1000-true-fans/)); Li Jin's is 100 × $1,000 ([a16z](https://a16z.com/1000-true-fans-try-100/)). The first job of a launch is to find the first 10, then 100, people who would be very disappointed to lose the product.
- **Launch platforms reach early adopters; the mainstream needs something else.** In Rogers' model the first 2.5% and the next 13.5% adopt early; the pragmatists after them "will not buy on the basis of a vision" and want references from people like themselves.
- **Go where the segment already gathers and recruit by hand.** A review of more than 100 consumer companies found "only seven reliable ways to find your first 1,000 users", almost all targeted and manual ([Rachitsky](https://www.lennysnewsletter.com/p/consumer-business-find-first-users)); "You can't wait for users to come to you" ([Graham](https://paulgraham.com/ds.html)).
- **Research behaviour, not opinions.** Before launch: 10–15 conversations under the Mom Test rules. After launch: the "very disappointed" survey against the 40% benchmark, segmented to sharpen the ICP ([Vohra, First Round Review](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/)).
- **Separate user, buyer and champion** and give each its own message and proof. In bottom-up products the user is the champion who has to sell internally.

## 1. Why narrow comes first

Three terms of the [Launch Equation](02-launch-equation-and-master-framework.md) depend on a specific audience (inference):

- **Reach** means the *right* people, several times. At Tier S you cannot afford repeated exposure to "everyone"; you can to one community.
- **Resonance** requires a message written for one situation ([Positioning](05-positioning-narrative-and-messaging.md)).
- **Referral** needs density: adoption spreads where people see several peers using the thing ([Virality, section 9](06-virality-and-word-of-mouth-mechanics.md)).

Paul Graham's image: "Sometimes the right unscalable trick is to focus on a deliberately narrow market. It's like keeping a fire contained at first to get it really hot before adding more logs" ([Graham](https://paulgraham.com/ds.html)). Narrowing is sequencing, not shrinking: you choose where to win first and plan where to go next (section 4).

Both worked examples below are fictional: Flakehound is this knowledge base's running example; Sproutline is a garden-planning mobile app for first-time vegetable growers, built by a two-person bootstrapped team.

## 2. Jobs to be done: define the audience by the struggle

Christensen and co-authors define a job as the progress a person is trying to make in a given circumstance; products are "hired" to make that progress ([HBR 2016](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done); only the title and summary are readable without a subscription, so the definition is paraphrased). The practical consequence is that the same person is a prospect in one situation and not in another. Segment by situation.

**Job statement (heuristic template):** "When [situation], I want to [progress], so I can [outcome]."

- Flakehound: "When a CI run fails on a test that passed yesterday, I want to know within minutes whether it is a real bug or a flake, and why, so I can merge or fix instead of re-running and hoping."
- Sproutline: "When the season is about to start and my beds are empty, I want to know what to sow and when for where I live, so I get a harvest instead of another failed tray."

**The four forces.** Bob Moesta and Chris Spiek's model explains why people do and do not switch: "Push + Pull > Anxiety + Habit → the switch happens." They add that "most teams obsess over making their product more attractive (pull) while ignoring the two forces that actually kill most deals: anxiety and habit" ([jobstobedone.org](https://jobstobedone.org/the-four-forces/)).

| Force | Flakehound (fictional) | Sproutline (fictional) | Launch lever |
|---|---|---|---|
| **Push** of the current situation | Merges blocked by a test that passes on re-run; nobody trusts a red build | Last year's seedlings died; online advice conflicts | Name the struggle in their words in titles and headlines |
| **Pull** of the new solution | A red build that always means a real bug | Knowing what to do each Saturday | The demo and the promised land |
| **Anxiety** about the new solution | "Will it slow CI? Does our code leave the machine? Will it be abandoned?" | "Is it right for my climate? Will I pay and then give up?" | Proof, a free tier, no account, a clear licence, visible maintenance |
| **Habit** of the present | The re-run button is one click | A notebook and a favourite video channel | Make switching small and reversible: one config line; start from a photo of the bed |

Use the table as a launch checklist: every row needs at least one asset. Launches that only raise pull leave anxiety and habit untouched.

## 3. ICP: who exactly, and in which role

An ideal customer profile (ICP) describes the customer who gets the most value fastest and is cheapest for you to reach (heuristic definition). In B2B it is an account plus the roles inside it; for consumer and open-source products it is a person in a situation. Two refinements from practitioners:

- **Best-fit customers** are defined by the characteristics that make them "care a lot" about your differentiated value, not by who could conceivably use the product ([Dunford](https://www.aprildunford.com/post/a-quickstart-guide-to-positioning)).
- **The high-expectation customer** (Julie Supan's term, as used by Superhuman) is not an all-encompassing persona but the most discerning person in the target group: if the product satisfies them, it will satisfy the rest ([Vohra](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/)).

```text
ICP ONE-PAGER — <product>, v<n>, <date>
Situation / trigger (when does the job arise?):
Job statement:
Current alternative (what they do today):
Why they care a lot (the trait that makes them best-fit):
Not for (explicit disqualifiers):
Roles: user / champion / buyer / blocker:
Where they gather (5 named places):
Words they use for the problem (verbatim):
Proof they need before trying / before paying:
How many exist; how many can you reach by name:
```

| Field | Flakehound (fictional) | Sproutline (fictional) |
|---|---|---|
| Trigger | A merge blocked by a failure that vanishes on re-run | Late winter: empty beds, seed catalogues, a first allotment |
| Best-fit trait | Intermittent failures are routine and someone can add a CLI to CI without procurement | First or second season; lost plants last year or anxious about starting |
| Not for | Teams with no automated tests; runners and languages not yet supported | Experienced growers with their own system; climates the frost-date data does not cover |
| Proof needed | A reproduction on a real repository; overhead figures; source code | A plan that looks right for their own postcode; other beginners' results |

### User, buyer, champion, blocker

| Role | What they want | Flakehound (fictional) | Sproutline (fictional) |
|---|---|---|---|
| **User** | The job done with less effort | The developer whose pull request is blocked | The grower |
| **Champion** | To look good by bringing in something that works | The engineer who "owns CI by default" | A gardening-group admin, club secretary or creator who recommends tools |
| **Buyer** | Value for money and low risk | Engineering manager, later, for Flakehound Cloud | The grower again, or someone buying a gift |
| **Blocker** | No surprises | Security review; whoever pays the CI bill | The app-store listing, the price screen, a sceptical partner |

Rules (heuristic):

1. Launch messaging addresses the **user** first. Free, self-serve products are adopted bottom-up, and nobody champions what they have not tried.
2. Equip the **champion** to sell without you: a one-paragraph internal pitch, answers to the blocker's questions (security, licence, cost) and one number they can quote.
3. Speak to the **buyer** only when there is something to buy. Dunford reports that enterprise software typically loses 25% of deals to "no decision", so the buyer's default is to do nothing ([Dunford](https://www.aprildunford.com/post/a-quickstart-guide-to-positioning)).
4. Write each role's message in the [message house](05-positioning-narrative-and-messaging.md) and match each to a channel (section 9).

## 4. Beachhead: choose one segment to win first

Geoffrey Moore's *Crossing the Chasm* argues for concentrating on one group of customers at a time and using each as the base for the next. His three dependencies for crossing: "A compelling use case that will create pull, a whole product that nails the use case, and a word-of-mouth community that can communicate and reinforce the marketing message" (Moore, quoted in [Wikipedia's article on the book](https://en.wikipedia.org/wiki/Crossing_the_Chasm)). In a 2020s interview he puts the choice as "a target segment that is big enough to matter, small enough to lead, and a good fit with your crown jewels" ([Lenny's Podcast notes](https://www.lennysnewsletter.com/p/geoffrey-moore-on-finding-your-beachhead)).

Bill Aulet's *Disciplined Entrepreneurship* turns it into a test. "A beachhead market is the place where, once you gain a dominant market share, you will have the strength to attack adjacent markets", and a market qualifies when ([MIT Sloan Executive Education](https://executive.mit.edu/launching-a-successful-start-up-3-the-beachhead-market-MC7FUMDZ6IU5AIPP4WGIPN2PZJI4.html)):

1. "The customers within the market all buy similar products."
2. "The customers within the market have a similar sales cycle and expect products to provide value in similar ways."
3. "Word of mouth communication exists between customers in the market."

If your message, your proof or your onboarding has to change between two groups, they are two segments.

### Scoring candidates

Score each candidate 1–5 on seven criteria (editorial judgment; the criteria combine Moore's and Aulet's tests with the Launch Equation):

| Criterion | Question |
|---|---|
| Pain | How often and how badly does the job go wrong today? |
| Whole product today | Can you fully solve it for them now, without features you do not have? |
| Self-serve adoption | Can one person try it without permission or budget? |
| Reachability | Can you name five places where they gather, and are you credible there? |
| Word-of-mouth density | Do they talk to each other about tools? |
| Size | Big enough to matter, small enough to lead? |
| Adjacency | Does winning here make the next segment easier? |

**Flakehound (fictional scores).**

| Candidate segment | Pain | Whole product | Self-serve | Reach | Density | Size | Adjacency | Total |
|---|---|---|---|---|---|---|---|---|
| Maintainers of mid-size open-source projects with public CI | 4 | 5 | 5 | 5 | 5 | 3 | 5 | **32** |
| Backend teams at 20–200-engineer startups | 5 | 4 | 4 | 3 | 3 | 4 | 4 | 27 |
| Enterprise monorepo teams | 5 | 2 | 1 | 2 | 3 | 5 | 3 | 21 |
| Mobile teams with flaky UI tests | 4 | 1 | 4 | 3 | 3 | 4 | 2 | 21 |

Decision: launch into open-source maintainers. Their CI is public, so every diagnosis is a visible demonstration; they can adopt alone; and they talk in the open. Startup backend teams are the next pin, because maintainers work at those companies and that is where a paid Flakehound Cloud would sell. Both share the best-fit trait in the positioning one-pager. Enterprise waits until the whole product (single sign-on, support, security documentation) exists.

**Sproutline (fictional).** Candidates: first-time raised-bed growers in one climate region; experienced allotment holders; balcony and container gardeners; school gardens. The first wins for a whole-product reason: beginners need correct local sowing dates, and the team can get frost-date data right for one region before launch. Launching worldwide with wrong dates would break product truth.

### After the beachhead

- **Next pins.** Write down segments two and three now. Moore's sequence of playbooks runs "Early Market, Bowling Alley, Tornado, and Main Street", and he warns that what works in one stage underperforms in the others ([Lenny's Podcast notes](https://www.lennysnewsletter.com/p/geoffrey-moore-on-finding-your-beachhead)).
- **Exit test (heuristic):** move on when people in the segment's own gathering places recommend you without being asked. Earlier, you spread the seed too thin; never, and you have built a niche product by accident.

## 5. True fans: the unit of early success

Kevin Kelly's essay gives the arithmetic. "A true fan is defined as a fan that will buy anything you produce." Earn "on average, $100 profit from each true fan" per year, and "have a direct relationship with your fans. That is, they must pay you directly"; then "you need only 1,000 of them to earn $100,000 per year." He adds that "the number 1,000 is not absolute" and that "if you added one new true fan per day, it'd only take a few years to gain a thousand" ([Kelly](https://kk.org/thetechnium/1000-true-fans/)). Li Jin's 2020 update: creators "need to amass only 100 True Fans—not 1,000—paying them $1,000 a year, not $100", while noting that the benchmark "isn't intended to be an exact prescription" ([a16z](https://a16z.com/1000-true-fans-try-100/)).

| Model | Revenue per fan per year | Fans for $100k a year |
|---|---|---|
| Kelly | $100, direct | 1,000 |
| Li Jin | $1,000 | 100 |
| A $20-a-month subscription (inference) | $240 | about 420 |

What this means for a launch:

- **The target is small and nameable.** Success at T+30 for Tier S can be 100 people who use the product weekly and would miss it, not 100,000 views (heuristic).
- **The relationship must be direct.** Kelly's second condition is why Capture matters: an email address, a follow or a community membership you own, not only a spike on someone else's platform ([Converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).
- **Adapt the unit.** For open source, true fans are contributors, sponsors and champions inside companies, and the money usually comes from a few organisations ([Open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)). For B2B, think of 10–20 reference customers in one segment (heuristic).

Caveat: these essays are thinking tools, not studies. "Buys anything you produce" is a high bar, many creators never reach it, and neither essay offers base rates.

## 6. Early adopters versus the mainstream

Rogers' diffusion model splits adopters by timing: innovators (the first 2.5%), early adopters (the next 13.5%), early majority (34%), late majority (34%) and laggards (16%) ([summary of Rogers, University of Oklahoma](https://www.ou.edu/deptcomm/dodjcc/groups/99A2/theories.htm)). Early adopters "have the highest degree of opinion leadership among the adopter categories" ([Wikipedia, Diffusion of innovations](https://en.wikipedia.org/wiki/Diffusion_of_innovations)). The percentages are slices of a bell curve by convention, not measurements of your market.

Moore's addition is the chasm between early adopters and the early majority: pragmatists, "unlike early adopters, will not buy on the basis of a vision"; they need a "compelling reason to buy" and trust built on references ([Lenny's Podcast notes](https://www.lennysnewsletter.com/p/geoffrey-moore-on-finding-your-beachhead)). The theory is covered in [First principles of launch](01-first-principles-of-launch.md); what matters here is who each launch activity reaches.

| Group | What they need from you | Where a launch reaches them (heuristic) |
|---|---|---|
| Innovators | Novelty, access, internals, something to tinker with | Hacker News, GitHub, Product Hunt, early-access lists |
| Early adopters | A real advantage for their own problem; they tolerate rough edges | The same, plus niche communities, newsletters, creators |
| Early majority | References from peers in the same segment, a whole product, low risk | Search, integrations and marketplaces, case studies, peer communities, press they already read |
| Late majority | A standard, bundled, cheap | Defaults, bundles, partners |

Consequences:

1. Launch day mostly reaches the first two rows. Do not read their enthusiasm, or their indifference, as the market's.
2. The majority is won in P3–P4 with references and compounding channels, inside the beachhead first.
3. Early adopters are also where opinion leadership sits, so serving them well is how references are created.

## 7. Mapping watering holes

A watering hole is a place where the segment already gathers and talks about the job.

Lenny Rachitsky's review of early growth at more than 100 consumer companies lists seven routes to the first 1,000 users: reach out to friends and colleagues; reach out to targeted strangers; go where your target audience hangs out, online or offline; enlist influencers; get press; create viral content; get physical placement. His advice is to "pick two or three" and try them ([Rachitsky](https://www.lennysnewsletter.com/p/consumer-business-find-first-users)). Tinder started on college campuses; Pinterest's founder went to a conference of design bloggers ([Graham](https://paulgraham.com/ds.html)). These are stories told by survivors, but the pattern of small, targeted, manual starts is consistent.

Method (heuristic):

1. **Ask.** In every interview: "Where do you go to learn about this? Whose recommendations do you trust?"
2. **Search the pain in their words** on Reddit, Hacker News, Stack Overflow, GitHub issues, YouTube comments and app-store reviews of the alternatives.
3. **List candidates** by type: forums and subreddits, chat communities, newsletters, podcasts, video channels, conferences and meetups, marketplaces and registries, offline places.
4. **Score each** on size, activity in the last 30 days, relevance to the job, self-promotion rules and your standing there.
5. **Show up early.** Contribute for four to eight weeks before T0 where rules or norms penalise newcomers who only promote.
6. **Record them** in the [channel submission tracker](../12-checklists/channel-submission-tracker.md).

| Type | Flakehound (fictional plan) | Sproutline (fictional plan) |
|---|---|---|
| Aggregators and forums | Hacker News, Lobsters, r/programming and the language subreddits | r/vegetablegardening, r/gardening, gardening Facebook groups |
| Where the pain is written down | GitHub issues and pull requests that mention "flaky" | Comments under beginner gardening videos; app-store reviews of planner apps |
| Chat | Language and CI-tool Discords and Slacks | Local growers' group chats |
| Curators | Developer newsletters and podcasts | Gardening creators on YouTube, Instagram and TikTok |
| Offline | Meetups, testing and language conferences | Garden centres, seed swaps, allotment societies and garden clubs |

Check each community's current rules before posting; they change and are enforced unevenly ([Reddit](../04-channels/launch-platforms/reddit.md), [Discord, Slack and Telegram communities](../04-channels/social/discord-slack-telegram-communities.md)).

## 8. Audience research methods

| Method | When | Cost | What you learn |
|---|---|---|---|
| Problem interviews | P0 | 10–15 conversations | Whether the struggle is real, frequent and costly; their words |
| Switch interviews | P0–P1 | 5–10 people who recently changed tools | The timeline and the four forces behind a real switch |
| Watering-hole mining | P0 | A few evenings | Vocabulary, alternatives, objections, who is trusted |
| Review and issue mining | P0 | A few hours | What users praise and resent in the alternatives |
| Search-demand check | P0–P1 | An hour | Whether people look for the category, and when in the year ([Google Trends](https://trends.google.com/)) |
| Segment landing pages or waitlist | P1 | Days | Which segment and message convert ([Validation and message testing](../02-pre-launch/05-validation-and-message-testing.md)) |
| "Very disappointed" survey | After about 40 active users | An afternoon | Who your true fans are and what they value |
| Usage data | P3 onward | Instrumentation | Who activates and stays ([Activation, retention and feedback loops](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)) |

**Interviews: the Mom Test.** Rob Fitzpatrick's book is about how to learn "if your business is a good idea when everyone is lying to you" ([momtestbook.com](https://www.momtestbook.com/)). Its three rules: talk about their life instead of your idea; ask about specifics in the past instead of generics or opinions about the future; talk less and listen more ([summary by Atlanta Ventures](https://www.atlantaventures.com/the-3-rules-to-customer-interviews-from-the-mom-test/)).

```text
PROBLEM INTERVIEW (20–30 minutes; you mostly listen)
1. Tell me about the last time [the struggle] happened. What were you doing?
2. What did you do about it? Walk me through it.
3. What did it cost you: time, money, a missed deadline?
4. What else have you tried? What did you like and dislike?
5. How did you find those options? Whose advice do you trust on this?
6. Who else is involved when you change a tool like this?
7. Who else should I talk to?   (a real commitment: an introduction)
Never: pitch; ask "would you use…?"; ask "what would you pay?"
```

Stop when three interviews in a row add nothing new (heuristic). Compliments are not data; past behaviour and commitments (time, an introduction, money) are.

**After launch: the "very disappointed" survey.** Ask users "how would you feel if you could no longer use the product?" Sean Ellis's benchmark, as reported by Rahul Vohra, is 40% answering "very disappointed". Superhuman scored 22%, then looked only at the personas present in the "very disappointed" group and saw the score jump by ten points before changing the product. Vohra says results become "directionally correct" at around 40 respondents and recommends surveying people who used the product at least twice in the last two weeks ([Vohra, First Round Review](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/)). Use it to redraw the ICP around the people who love the product, then relaunch to more of them. The 40% line is one practitioner's benchmark, not a law.

## 9. Persona-to-channel fit

A channel fits only if the segment is there in numbers, its allocator can be served by your message, and you can show up credibly (heuristic). Otherwise skip it, however famous it is.

| Role | Where they pay attention | What convinces them | Start with |
|---|---|---|---|
| Flakehound user and champion | Aggregators, language communities, GitHub, developer newsletters, conference talks | A working demo on a real repository; candid trade-offs; source code | [Hacker News](../04-channels/launch-platforms/hacker-news.md), [GitHub discovery](../04-channels/developer-ecosystem/github-discovery-and-trending.md), [developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) |
| Flakehound buyer (later, for Cloud) | LinkedIn, engineering-leadership newsletters and podcasts, peers | Team-level numbers and a named reference | [LinkedIn](../04-channels/social/linkedin.md), [podcasts](../04-channels/amplification/podcasts-and-interviews.md) |
| Sproutline user | Gardening groups, video platforms, garden centres, local clubs | A plan for their own region; other beginners' harvests | [Short-form video](../04-channels/social/short-form-video.md), [YouTube](../04-channels/social/youtube.md), [Reddit](../04-channels/launch-platforms/reddit.md) |
| Sproutline multiplier (group admin, creator, club secretary) | Their own community | Something useful for their members; free access; credit | [Influencers and creators](../04-channels/amplification/influencers-and-creators.md) |

Full scoring of channels against segments is in the [channel map](../04-channels/00-channel-map-and-prioritization.md).

## 10. Pitfalls

1. "Everyone" as the audience, or a segment so wide that no two members know each other.
2. Demographic personas with a name and a stock photo instead of a situation and a struggle.
3. Choosing the segment you admire instead of the one that hurts most and can adopt alone.
4. Asking people whether they would use it.
5. Mistaking the launch-platform crowd for the market, in either direction.
6. Pitching the buyer when the user decides, or the reverse.
7. A beachhead too large to lead, or leaving before you lead it.
8. Launching outside the area where the whole product works.

## 11. Done when

- [ ] Job statement and four-forces table written from real conversations (Must · S/M/L)
- [ ] ICP one-pager filled, including explicit "not for" (Must · S/M/L)
- [ ] User, champion, buyer and blocker named, with one message each (Must · M/L; Should · S)
- [ ] Three or more candidate segments scored; one beachhead chosen; next two written down (Must · S/M/L)
- [ ] 10–15 problem interviews done; verbatim phrases collected (Must · S/M/L)
- [ ] Watering-hole map of at least ten named places, scored, with rules checked (Must · S/M/L)
- [ ] Two or three first-user strategies chosen (Must · S/M/L)
- [ ] "Very disappointed" survey scheduled for T+30 (Should · S/M/L)

## Related

- [First principles of launch](01-first-principles-of-launch.md) — diffusion, the chasm, thresholds
- [Objectives and outcome map](03-objectives-and-outcome-map.md) — which outcome the segment must deliver
- [Positioning, narrative and messaging](05-positioning-narrative-and-messaging.md) — best-fit customers feed the positioning
- [Virality and word-of-mouth mechanics](06-virality-and-word-of-mouth-mechanics.md) — seeding clusters
- [Launch types, timing and cadence](07-launch-types-timing-and-cadence.md) — sequencing segments across launches
- [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md) · [Beta, seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md) · [Validation and message testing](../02-pre-launch/05-validation-and-message-testing.md)
- [Channel map and prioritization](../04-channels/00-channel-map-and-prioritization.md)
- [Solo developer open-source tool scenario](../09-scenarios/01-solo-developer-open-source-tool.md) · [Consumer mobile app scenario](../09-scenarios/06-consumer-mobile-app.md)

## Sources

- [Christensen, Hall, Dillon and Duncan — Know Your Customers' "Jobs to Be Done" (HBR, September 2016)](https://hbr.org/2016/09/know-your-customers-jobs-to-be-done) — jobs-to-be-done definition (body paywalled; paraphrased)
- [jobstobedone.org — The Four Forces of Progress](https://jobstobedone.org/the-four-forces/) — push, pull, anxiety, habit and the switching inequality
- [MIT Sloan Executive Education — Launching a successful start-up #3: The Beachhead Market](https://executive.mit.edu/launching-a-successful-start-up-3-the-beachhead-market-MC7FUMDZ6IU5AIPP4WGIPN2PZJI4.html) — Aulet's definition and three conditions
- [Lenny's Podcast — Geoffrey Moore on finding your beachhead, crossing the chasm, and dominating a market](https://www.lennysnewsletter.com/p/geoffrey-moore-on-finding-your-beachhead) — segment test, pragmatists, the four playbooks
- [Wikipedia — Crossing the Chasm](https://en.wikipedia.org/wiki/Crossing_the_Chasm) — Moore's three dependencies; one group at a time
- [Kevin Kelly — 1,000 True Fans](https://kk.org/thetechnium/1000-true-fans/) — definition and arithmetic of true fans
- [Li Jin, a16z — 1,000 True Fans? Try 100](https://a16z.com/1000-true-fans-try-100/) — the 100 × $1,000 variant
- [University of Oklahoma — communication theories summary (Rogers)](https://www.ou.edu/deptcomm/dodjcc/groups/99A2/theories.htm) — adopter-category percentages
- [Wikipedia — Diffusion of innovations](https://en.wikipedia.org/wiki/Diffusion_of_innovations) — opinion leadership of early adopters
- [Lenny Rachitsky — How to kickstart and scale a consumer business: find your first 1,000 users](https://www.lennysnewsletter.com/p/consumer-business-find-first-users) — the seven strategies
- [Paul Graham — Do Things that Don't Scale](https://paulgraham.com/ds.html) — manual recruiting; narrow markets; Pinterest example
- [Rahul Vohra, First Round Review — How Superhuman Built an Engine to Find Product-Market Fit](https://review.firstround.com/how-superhuman-built-an-engine-to-find-product-market-fit/) — the "very disappointed" survey, 40% benchmark, segmentation, high-expectation customer
- [Rob Fitzpatrick — The Mom Test (book site)](https://www.momtestbook.com/) — purpose of the method
- [Atlanta Ventures — The 3 Rules to Customer Interviews from The Mom Test](https://www.atlantaventures.com/the-3-rules-to-customer-interviews-from-the-mom-test/) — wording of the three rules
- [April Dunford — A Quickstart Guide to Positioning](https://www.aprildunford.com/post/a-quickstart-guide-to-positioning) — best-fit customers; "no decision"
- [Google Trends](https://trends.google.com/) — seasonality of search demand
