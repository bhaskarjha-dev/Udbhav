# Virality and Word-of-Mouth Mechanics

> **Phase:** P0–P4 (design it in at P0, seed in P1–P2, measure and repeat in P3–P4) · **Outcomes:** O3, O1, O2, O8 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **Virality is an odds game, not a plan.** In a study of a billion diffusion events on Twitter, "structural virality is typically low" and popularity is "largely driven by the size of the largest broadcast" ([Goel et al., 2016](https://www.microsoft.com/en-us/research/publication/the-structural-virality-of-online-diffusion/)). Plan for a large seed plus modest sharing; treat a breakout as a bonus.
- **Know the arithmetic.** Viral coefficient K = invitations per user × conversion rate. True viral growth needs K > 1, which "only a very small number of companies" achieve; the bigger lever is a short cycle time ([Skok](https://www.forentrepreneurs.com/lessons-learnt-viral-marketing/)). Below 1, sharing still multiplies every seeded user by 1/(1−K): K = 0.2 adds 25%, K = 0.5 doubles the seed (inference from the same model).
- **Pick the kind of virality the product can support** (word of mouth, incentivised, demonstration, infectious, outbreak) and build one mechanism before launch. It cannot be bolted on afterwards.
- **Give people a reason and an object.** Use STEPPS (social currency, triggers, emotion, public, practical value, stories) as a checklist and ship one shareable artifact that normal use produces.
- **Seed many ordinary, relevant people in dense clusters, not a few stars.** "Ordinary influencers" are often the most cost-effective, and predictions of who will trigger a large cascade are "relatively unreliable" ([Bakshy et al., 2011](https://www.microsoft.com/en-us/research/publication/everyones-an-influencer-quantifying-influence-on-twitter/)).
- **Most recommendations are invisible.** Every visit SparkToro sent from Slack, Discord, WhatsApp, TikTok and Mastodon was recorded as "direct" ([SparkToro](https://sparktoro.com/blog/new-research-dark-social-falsely-attributes-significant-percentages-of-web-traffic-as-direct/)). Ask new users how they heard of you, and make the product easy to paste into a chat.
- **Controversy is a narrow tool.** Moderate controversy raises discussion and more of it reduces discussion; outrage travels but spends reputation. Never manufacture it and never fake grassroots support.

## 1. What the evidence says: honest odds

Three findings should set expectations before any tactic.

1. **Most things barely spread from person to person.** A study of diffusion across several online services found that the great majority of cascades are small and stop within one step of the original poster ([Goel, Watts and Goldstein, 2012](https://www.dangoldstein.com/papers/goel_watts_goldstein_diffusion_ec2012.pdf); a PDF, summarised here from search results rather than read line by line). The follow-up, on "a billion diffusion events on Twitter", found that popular items "regularly grow via both broadcast and viral mechanisms", yet "structural virality is typically low, and remains so independent of size, suggesting that popularity is largely driven by the size of the largest broadcast" ([Goel et al., 2016](https://www.microsoft.com/en-us/research/publication/the-structural-virality-of-online-diffusion/)). Most "viral" hits are one large account or outlet showing the item to many people at once.
2. **Nobody reliably picks winners in advance.** Tracking 74 million diffusion events from 1.6 million Twitter users, Bakshy and colleagues found that "predictions of which particular user or URL will generate large cascades are relatively unreliable" ([Bakshy et al., 2011](https://www.microsoft.com/en-us/research/publication/everyones-an-influencer-quantifying-influence-on-twitter/)). Watts and Peretti: "Reliably designing messages to exhibit viral properties is extremely difficult, it turns out, as is predicting which particular individuals will be responsible for spreading them", and for every famous success "there are many more attempts that fail" ([Watts and Peretti, HBR 2007](https://hbr.org/2007/05/viral-marketing-for-the-real-world)). The MusicLab experiment showed the same unpredictability for songs ([Salganik, Dodds and Watts, 2006](https://www.science.org/doi/10.1126/science.1121066); see [First principles of launch](01-first-principles-of-launch.md)).
3. **Recommendations are still the most trusted channel.** In Nielsen's 2021 Trust in Advertising study, "88% of global respondents trust recommendations from people they know more than any other channel" ([Nielsen](https://www.nielsen.com/insights/2021/beyond-martech-building-trust-with-consumers-and-engaging-where-sentiment-is-high/)).

So word of mouth is valuable and unreliable at the same time. You control three levers: **seed size** (how many of the right people see it first), **share rate per exposure** (remarkability, artifact, mechanism) and **number of attempts** (channels, formats, launches). The rest of this file works through each. None of it substitutes for product truth: people recommend what worked for them.

## 2. The arithmetic: K, cycle time and the big seed

David Skok's model is the standard reference ([Skok](https://www.forentrepreneurs.com/lessons-learnt-viral-marketing/)):

- **Viral coefficient:** `K = i × conv%`, where i is the invitations each new customer sends and conv% is the share of invitations that convert. Ten customers who each send 10 invitations at 20% conversion bring 20 more (K = 2).
- **K below 1 fizzles.** With conversion at 5% (K = 0.5), the same 10 customers grow "to 20 people, and then stops". "Unless you have a Viral Coefficient that is greater than 1, you will not have true viral growth", and "only a very small number of companies actually achieve true viral growth".
- **Viral cycle time (ct)** is the time for one loop: a user arrives, gets value, shares, and the recipient arrives. "The most important factor to increasing growth is not the Viral Coefficient, but the Viral Cycle Time". In Skok's example, 20 days at a two-day cycle gives 20,470 users; a one-day cycle gives over 20 million.

**Sub-viral sharing still pays.** In the same model, if only each new cohort invites, a seed of S users ends at S × 1/(1−K) for K < 1 (inference: a geometric series; it reproduces Skok's 10 → 20 example).

| K | Users per 100 seeded | Reading |
|---|---|---|
| 0.1 | 111 | Sharing adds 11%; reach does nearly all the work |
| 0.2 | 125 | Sharing adds a quarter |
| 0.5 | 200 | Every channel you earn or buy is worth double |
| 0.8 | 500 | Close to self-sustaining; rare |
| ≥ 1 | Grows until the reachable market saturates | True viral growth; rare |

This is why Watts and Peretti's answer to unpredictability is what they call big-seed marketing: start from a large seed and let modest sharing add to it, instead of hoping a tiny seed explodes ([HBR 2007](https://hbr.org/2007/05/viral-marketing-for-the-real-world); only the opening of the article is readable without a subscription, so the term is cited from the article's argument, not re-read for this file). In Launch Equation terms, Referral multiplies Reach; it does not replace it.

**Measure K at launch (heuristic).** Give users an invite link, referral code or shareable artifact URL. K ≈ new activated users who arrived through an existing user's share ÷ users in that cohort, over a fixed window such as 30 days. Because private sharing is invisible (section 8), the measured figure is a floor.

**Shorten the cycle (heuristic):** cut time-to-first-value ([Launch readiness and time to value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)); prompt sharing at the moment of value, not at sign-up; make sharing one action with a prefilled message; let the recipient see value without an account.

**Worked example (fictional; illustrative numbers, not benchmarks).** Flakehound gets 1,000 installs in launch week. Version A relies on users choosing to share: 12% paste a report link in team chat, five teammates see each, 5% of those install: K = 0.12 × 5 × 0.05 = 0.03. Version B ships a GitHub Action that posts the diagnosis as a pull-request comment: 40% of installers enable it, six teammates see each comment, 8% install locally: K = 0.4 × 6 × 0.08 = 0.19. The mechanism, not exhortation, moved K sixfold, and it is still far below 1.

## 3. Five kinds of virality: pick what the product can support

Josh Elman's taxonomy ([Elman](https://joshelman.medium.com/the-five-types-of-virality-8ba42051928d); Medium refused automated fetching, so definitions follow [Peak Capital's summary](https://peak.capital/virality-handbook/)). It is a practitioner's framework, not research. Both examples are fictional; Sproutline is the garden-planning app for first-time vegetable growers used as the non-developer example in these foundation files.

| Type | Mechanism (per Elman) | Flakehound | Sproutline | Build this |
|---|---|---|---|---|
| Word of mouth | The product is good enough that people cannot help telling others | "This found the flake that blocked us for months" | "It told me exactly when to sow" | Product truth and a name and one-liner people can repeat ([Positioning](05-positioning-narrative-and-messaging.md)) |
| Incentivised word of mouth | A reward for referring; "not as clean" but effective | Weak fit for a free CLI; possible later for Flakehound Cloud seats | A free month for both gardeners | A two-sided reward. Dropbox still gives Basic accounts 500 MB per referral, up to 16 GB, and the invited friend 500 MB, as of Nov 2026 ([Dropbox help](https://help.dropbox.com/storage-space/earn-space-referring-friends)) |
| Demonstration | Using it shows it off (Elman's example: early Uber) | The pull-request comment and CI log line every reviewer sees | A bed-plan image posted to a gardening group | Output that is visible to non-users by default, with the name on it |
| Infectious | It gets better when others join (social and communication networks) | A shared team dashboard (future Cloud) | A shared plot plan for a couple or allotment neighbours | Collaboration that needs an invite to deliver value |
| Outbreak | Fun to share, or carried by momentum (Pokémon Go) | A one-off report on the most common causes of flakiness in public projects | A "first harvest" challenge in season | A single piece of content; expect it to be a one-off |

Choose one primary type and build it before launch. Elman's caution, as quoted by Peak Capital, is that what matters is how many people end up "actually using it", "not downloading it, not clicking on it, not trying it for a day".

## 4. Why people share: STEPPS as a design checklist

Jonah Berger's *Contagious* (2013) groups the drivers of sharing into six principles, STEPPS ([book page](https://jonahberger.com/books/contagious/); principle list confirmed against [Business Explained's summary](https://business-explained.com/blog/stepps-framework/)). Use them as a checklist. Not all six are equally well evidenced and no product needs all of them.

| Principle | Meaning | Flakehound (fictional) | Sproutline (fictional) | Test question |
|---|---|---|---|---|
| **S**ocial currency | People share what makes them look good or in the know | The report makes the engineer who posts it the person who finally found the cause | A first-harvest card with the grower's own photo | Does sharing this make the sharer look competent, generous or early? |
| **T**riggers | Everyday cues bring the product to mind | Every red CI build | Saturday morning; the first frost warning | What recurring event should make people think of you? |
| **E**motion | "When we care, we share" | Awe at a 1-in-200 failure reproduced in 30 seconds; relief | Pride in a first harvest | Does the demo produce a strong, activating feeling? |
| **P**ublic | "Built to show, built to grow" | Pull-request comment, README badge | Shared plan image with a small wordmark | Can non-users see it being used? |
| **P**ractical value | "News you can use" | A guide to the common causes of flaky tests and how to detect each | A printable sowing calendar by frost date | Is there something useful to pass on even to non-users? |
| **S**tories | Information travels inside a narrative | "The test that failed one run in forty" | "From dead seedlings to first salad" | Is there a short true story in which the product is essential to the plot? |

The best evidence is for emotion. Berger and Milkman analysed New York Times articles and found that content evoking high-arousal emotions, positive (awe) or negative (anger, anxiety), is shared more, while low-arousal sadness is shared less ([Berger and Milkman, 2012](https://jonahberger.com/wp-content/uploads/2013/02/ViralityB.pdf); a PDF and paywalled journal, so reported from the abstract as given in search results, not read first-hand). The practical reading: aim for awe and relief, which a strong demo can produce honestly. Anger also spreads, at a cost covered in section 11.

## 5. Remarkability and demo-ability

"Remarkable" in Seth Godin's sense (*Purple Cow*, 2003) means worth making a remark about. For a launch that is a property of the first minute of use, not of the roadmap (heuristic).

- **Fifteen-second test (heuristic):** can the core value be shown in a clip or GIF of 15 seconds or less, with no narration, to someone in the segment? If not, change the demo or the first-run experience, not the caption.
- **Sources of remarkability you can build:** a result that looks impossible (the intermittent failure reproduced on demand); a before-and-after; an order-of-magnitude difference with a reproducible method; a constraint ("single binary, no account"); a playground that needs no install.
- **What does not count:** more features, adjectives or a longer list of integrations.
- Build the demo first and the product page around it: [Launch video and demos](../03-assets/02-launch-video-and-demos.md).

## 6. Shareable artifacts

An artifact is an object that normal use produces and that carries value to someone who has never heard of you, plus a way back.

| Product | Artifact | Why a recipient cares | Way back |
|---|---|---|---|
| Flakehound (fictional) | A self-contained flake report: failing test, reproduction command, diagnosed cause | It is the fix for their blocked merge | Footer with the name and install line |
| Sproutline (fictional) | A bed-plan image and a "this week in my garden" card | It is pretty and answers "what are you growing?" | Small wordmark and a short link |

Design rules (heuristic):

1. Valuable without an account or install.
2. Carries the name and a short URL in the artifact itself, not only in the post around it.
3. Unfurls properly in chat and social apps: title, description and preview image set.
4. One action to copy or share, at the moment the artifact is created.
5. Makes its creator look good (section 7).
6. **Private by default.** Test logs can contain secrets and garden plans contain home locations. Redact, and make publishing an explicit choice.

## 7. Status and identity

People share to say something about themselves; that is what social currency means in practice. Levers (heuristic):

- **Insider status:** early access, a founding-user or contributor credit, a numbered place on a waitlist ([Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)). Peak Capital lists exclusivity among recurring viral features ([Peak Capital](https://peak.capital/virality-handbook/)). Overused artificial scarcity irritates; use it only when capacity really is limited.
- **Identity labels:** let the product express an identity people already hold ("we don't retry, we fix"; "no-dig gardener") instead of inventing one.
- **Recognition:** credit contributors in release notes, feature users' work, reply publicly to people who share. For open source, see [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md).
- **Competence signalling:** artifacts and benchmarks the sharer can use to win an argument at work.

## 8. Dark social: where most recommendations travel

Alexis Madrigal coined "dark social" in 2012 for sharing through private channels that analytics cannot attribute ([The Atlantic](https://www.theatlantic.com/technology/archive/2012/10/dark-social-we-have-the-whole-history-of-the-web-wrong/263523/); the page refused automated fetching). SparkToro's 2023 experiment sent more than 1,000 visits through 11 networks and checked what Google Analytics recorded: "100% of all visits from TikTok, Slack, Discord, Mastodon, and WhatsApp were marked as 'direct'", as were 75% of visits from Facebook Messenger ([SparkToro](https://sparktoro.com/blog/new-research-dark-social-falsely-attributes-significant-percentages-of-web-traffic-as-direct/)). Team chats and group messages are exactly where a colleague recommends a tool.

**Measure what you can:**

- Ask "How did you hear about us?" as an optional free-text question at sign-up, on first run or in the welcome email (heuristic). It is the only window into private sharing.
- Use unique URLs per promotion, which SparkToro recommends, and treat "direct" as "unknown", not as "typed the address".
- Watch branded search and direct visits after a spike: both rising together suggests word of mouth (inference). Tooling is in [Analytics, attribution and tooling](../08-measurement/02-analytics-attribution-and-tooling.md).

**Design for the paste (heuristic):** a short name and domain; one sentence that survives being copied without context; an install command that fits on one line; link previews that explain the product inside the chat window. Do not cut a channel because analytics shows no referrals from it.

## 9. Seeding: many ordinary, relevant people beat a few stars

The "influentials" idea, that a few special people drive adoption, is weaker than its popularity suggests.

- **Watts and Dodds (2007)** simulated influence networks and concluded that large cascades are driven mostly by "a critical mass of easily influenced individuals" and not by influentials ([Watts and Dodds](https://www.researchgate.net/publication/23547393_Influentials_Networks_and_Public_Opinion_Formation); publisher and repository pages refused automated fetching, so this is from the abstract as reported in search results). It is a simulation result, not field data.
- **Bakshy et al. (2011)** tested it on Twitter. Larger accounts did produce the largest cascades on average, but individual predictions were unreliable, so "word-of-mouth diffusion can only be harnessed reliably by targeting large numbers of potential influencers, thereby capturing average effects"; under "a wide range of plausible assumptions the most cost-effective performance can be realized using 'ordinary influencers'" ([Bakshy et al.](https://www.microsoft.com/en-us/research/publication/everyones-an-influencer-quantifying-influence-on-twitter/)). The data is from 2009 Twitter; the logic of cost per unit of reach still holds (inference).
- **Centola (2010)** found in an online experiment that a behaviour spread farther and faster through clustered networks, where people see several contacts adopt, than through random ones ([Centola](https://www.science.org/doi/10.1126/science.1185231); abstract not re-read for this file). Adopting a tool is a behaviour, not a retweet: it usually takes more than one exposure (inference).

A seeding plan that follows the evidence (heuristic):

1. **Make the seed big:** owned audience, the communities where the segment gathers, and one to three spike channels in the same window ([Channel map](../04-channels/00-channel-map-and-prioritization.md)).
2. **Ask 50–150 relevant ordinary people individually:** beta users, peers, people who complained about the problem in public. Ask for an honest try and, if they like it, an honest mention. Never ask for votes or upvotes; several platforms ban it. See [Supporter and relationship mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md).
3. **Seed clusters, not scatter:** one team, one community, one city or one subreddit at a time, so members meet the product from several peers. This is the same logic as a beachhead ([Audience, ICP and beachhead](04-audience-icp-and-beachhead.md)).
4. **Treat large accounts as upside.** Brief them and make sharing easy, but do not let the plan depend on one of them. Paid or gifted endorsements must be disclosed ([Influencers and creators](../04-channels/amplification/influencers-and-creators.md)).

## 10. Build in public

Building in public means sharing progress, decisions and numbers before and after launch. The evidence for it is anecdote and survivorship, so treat it as a cheap way to enlarge the seed, not as a growth engine (heuristic).

- **Why it can work (inference):** it supplies stories and triggers on a schedule, gives early followers social currency for having been there first, and builds an owned audience before T0.
- **How:** post on a fixed cadence, weekly at minimum. Order of value: insights about the problem, working demos, decisions and trade-offs, then milestones. Point every post at one capture asset (list, repository, waitlist).
- **Risks:** an audience of fellow builders who will never buy; time taken from the product; performative metrics; signalling plans to competitors (usually the smallest risk for an unknown product). If your buyers are not on the channel where you build in public, it is a hobby.
- Stealth versus public is a launch-shape decision: [Launch types, timing and cadence](07-launch-types-timing-and-cadence.md).

## 11. Controversy and its risks

What the research says:

- **More controversy is not more conversation.** Chen and Berger report that controversy raises the likelihood of discussion up to a moderate level and lowers it beyond that, because interest rises but so does discomfort ([Chen and Berger, 2013](https://academic.oup.com/jcr/article-pdf/40/3/580/7939483/40-3-580.pdf); a PDF, reported from the abstract as given in search results).
- **Negative publicity helps only the unknown.** "Whereas a negative review in the New York Times hurt sales of books by well-known authors ... it increased sales of books that had lower prior awareness", through awareness alone ([Berger, Sorensen and Rasmussen, 2010](https://www.gsb.stanford.edu/faculty-research/publications/positive-effects-negative-publicity-when-negative-reviews-increase)). That describes a one-off sale. A tool people must trust and keep using is a different case (inference).
- **Feeds reward anger, novelty and exaggeration.** On Twitter, false news stories were "70 percent more likely to be retweeted than true stories", which the authors link to novelty ([MIT News on Vosoughi, Roy and Aral, 2018](https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308)); moral-emotional wording has been reported to raise sharing of political messages by about a fifth per word ([Brady et al., 2017](https://www.pnas.org/doi/10.1073/pnas.1618923114); the journal refused automated fetching, so this is as reported in search results). The algorithm's incentive is not yours: you need trust after the spike.

Usable forms (heuristic): a clear, defensible opinion about a practice ("retries are a bug report you are ignoring"); a benchmark with a published, reproducible method; criticism of the old way, not of people.

Do not: attack named people, projects or communities; post rage-bait or staged "leaks"; exaggerate claims; pay for or organise fake grassroots support, fake reviews or vote rings. These break platform rules and, in many places, the law: [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md) (not legal advice).

Four-question test before posting an edgy take (heuristic): Is it true and checkable? Is the target a practice, not a person? Would you defend it calmly, with evidence, to the best-informed critic in the thread? Will you stand behind it in a year? If a thread turns against you anyway, use [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md).

## 12. Playbook: raise the odds

1. **P0: choose the mechanism.** Pick one virality type (section 3) and score the product against STEPPS (section 4). Write down the one artifact (section 6).
2. **P1: build and test it.** Ship the artifact and the share action to beta users. Measure share rate and what recipients do. Fix the demo until it passes the fifteen-second test.
3. **P1: prepare the seed.** List the clusters and the 50–150 individuals (section 9). Prepare paste-ready copy and link previews (section 8).
4. **P2: fire a big seed in a compressed window** so that people meet the product from several directions ([Master timeline](../05-launch-execution/01-master-timeline.md)).
5. **P2–P3: shorten the cycle.** Reply fast, reshare users' artifacts, put the share prompt at the moment of value, remove any sign-up wall in front of shared links.
6. **P3: capture.** Convert whatever spike arrives into owned assets ([Converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)) and build the loop into the product ([Growth loops and product-led distribution](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)).
7. **P4: take more shots.** Each channel, format and launch is another draw. If each had an independent 3% chance of breaking out, 10 attempts would give about a 26% chance of at least one hit and 30 attempts about 60% (inference: 1 − 0.97ⁿ; real attempts are neither independent nor equally likely, so read this as direction, not forecast). This is the case for continuous launching: [Relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md).

## 13. Metrics and realistic expectations

| Metric | How to get it | Read it as |
|---|---|---|
| Share rate | Artifacts or invite links created ÷ activated users | Whether the mechanism is used at all |
| K, 30-day, by cohort | Attributed new activated users ÷ cohort size | A floor; private sharing is missing |
| Cycle time | Median days from a user's activation to their first referred activation | Skok's main lever; shorter is better |
| "How did you hear about us?" | One optional free-text question | The only view of dark social |
| Organic mentions | Weekly search for the name on X, Reddit, Hacker News, GitHub, YouTube and in newsletters | Trend, not total |
| Branded search and direct visits | Search Console and analytics | Rising together after a spike suggests word of mouth (inference) |

Expect K well below 1 and be pleased with anything that makes the seed measurably larger; Skok's own framing is that true viral growth is "an elusive goal". Most launches that looked viral from outside were a large broadcast plus some sharing (section 1). Metric definitions are in [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md).

## 14. Mistakes that kill it

1. Bolting "invite five friends" onto a product nobody yet recommends unprompted.
2. Making one large influencer the plan.
3. Counting views, stars or downloads as the result when the goal is people "actually using it".
4. Forcing shares behind gates or auto-posting on a user's behalf: it reads as spam and burns trust.
5. Incentives that attract reward-hunters or fraud instead of the segment.
6. Outrage or fake-scarcity stunts on a product that needs long-term trust.
7. Cutting channels that show no referrals when the sharing is in private chats.
8. One shot. Odds improve with attempts, not with hope ([Anti-patterns and myths](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md)).

## Related

- [First principles of launch](01-first-principles-of-launch.md) — power laws, cumulative advantage, thresholds
- [The Launch Equation and master framework](02-launch-equation-and-master-framework.md) — the Referral term
- [Audience, ICP and beachhead](04-audience-icp-and-beachhead.md) — which clusters to seed
- [Positioning, narrative and messaging](05-positioning-narrative-and-messaging.md) — the sentence people repeat
- [Launch types, timing and cadence](07-launch-types-timing-and-cadence.md) — repeated shots, stealth versus public
- [Beta, seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md) · [Supporter and relationship mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md)
- [Discord, Slack and Telegram communities](../04-channels/social/discord-slack-telegram-communities.md) — where dark social happens
- [Growth loops and product-led distribution](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources

- [Goel, Anderson, Hofman and Watts — The Structural Virality of Online Diffusion (Microsoft Research page, abstract)](https://www.microsoft.com/en-us/research/publication/the-structural-virality-of-online-diffusion/) — a billion Twitter diffusion events; structural virality is typically low; popularity driven by the largest broadcast
- [Goel, Watts and Goldstein — The Structure of Online Diffusion Networks (2012, PDF)](https://www.dangoldstein.com/papers/goel_watts_goldstein_diffusion_ec2012.pdf) — most cascades are small and shallow (not read first-hand)
- [Bakshy, Hofman, Mason and Watts — Everyone's an Influencer (Microsoft Research page, abstract)](https://www.microsoft.com/en-us/research/publication/everyones-an-influencer-quantifying-influence-on-twitter/) — unreliable cascade predictions; "ordinary influencers" and cost-effectiveness
- [Watts and Peretti — Viral Marketing for the Real World (HBR, May 2007)](https://hbr.org/2007/05/viral-marketing-for-the-real-world) — difficulty of designing virality; big-seed marketing
- [Salganik, Dodds and Watts — Experimental Study of Inequality and Unpredictability in an Artificial Cultural Market (Science, 2006)](https://www.science.org/doi/10.1126/science.1121066) — MusicLab; unpredictability of hits (not re-read for this file)
- [Nielsen — Beyond martech: building trust with consumers (2021)](https://www.nielsen.com/insights/2021/beyond-martech-building-trust-with-consumers-and-engaging-where-sentiment-is-high/) — 88% trust recommendations from people they know
- [David Skok — Lessons Learned: Viral Marketing](https://www.forentrepreneurs.com/lessons-learnt-viral-marketing/) — viral coefficient, viral cycle time, worked figures
- [Josh Elman — The Five Types of Virality](https://joshelman.medium.com/the-five-types-of-virality-8ba42051928d) — the taxonomy (primary; page refused automated fetching)
- [Peak Capital — Virality Handbook](https://peak.capital/virality-handbook/) — summary of Elman's five types and his "actually using it" caution; exclusivity
- [Dropbox Help — Earn space by referring friends](https://help.dropbox.com/storage-space/earn-space-referring-friends) — current two-sided referral rewards
- [Jonah Berger — Contagious (book page)](https://jonahberger.com/books/contagious/) — source of STEPPS
- [Business Explained — STEPPS framework](https://business-explained.com/blog/stepps-framework/) — secondary list of the six principles
- [Berger and Milkman — What Makes Online Content Viral? (2012, PDF)](https://jonahberger.com/wp-content/uploads/2013/02/ViralityB.pdf) — high-arousal emotions and sharing (not read first-hand)
- [Alexis Madrigal — Dark Social: We Have the Whole History of the Web Wrong (The Atlantic, 2012)](https://www.theatlantic.com/technology/archive/2012/10/dark-social-we-have-the-whole-history-of-the-web-wrong/263523/) — origin of the term (not read first-hand)
- [SparkToro — Dark social falsely attributes significant percentages of web traffic as "direct" (2023)](https://sparktoro.com/blog/new-research-dark-social-falsely-attributes-significant-percentages-of-web-traffic-as-direct/) — attribution experiment across 11 networks
- [Watts and Dodds — Influentials, Networks, and Public Opinion Formation (2007)](https://www.researchgate.net/publication/23547393_Influentials_Networks_and_Public_Opinion_Formation) — cascades driven by easily influenced individuals (not read first-hand)
- [Centola — The Spread of Behavior in an Online Social Network Experiment (Science, 2010)](https://www.science.org/doi/10.1126/science.1185231) — behaviours spread better in clustered networks (not re-read for this file)
- [Chen and Berger — When, Why, and How Controversy Causes Conversation (2013, PDF)](https://academic.oup.com/jcr/article-pdf/40/3/580/7939483/40-3-580.pdf) — moderate controversy and discussion (not read first-hand)
- [Berger, Sorensen and Rasmussen — Positive Effects of Negative Publicity (Stanford GSB abstract)](https://www.gsb.stanford.edu/faculty-research/publications/positive-effects-negative-publicity-when-negative-reviews-increase) — negative reviews help unknown products and hurt known ones
- [MIT News — Study: On Twitter, false news travels faster than true stories (2018)](https://news.mit.edu/2018/study-twitter-false-news-travels-faster-true-stories-0308) — 70% more retweets for false news; novelty
- [Brady et al. — Emotion shapes the diffusion of moralized content in social networks (PNAS, 2017)](https://www.pnas.org/doi/10.1073/pnas.1618923114) — moral-emotional language and sharing (not read first-hand)
