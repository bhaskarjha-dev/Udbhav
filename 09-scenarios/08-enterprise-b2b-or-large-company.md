# Scenario: Enterprise B2B or Large-Company Launch

> **Phase:** P0–P4 (T-180 → T+180) · **Outcomes:** O4, O9, O2, O6, O7, O10 · **Tiers:** L (notes for M) · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

This is the plan for launching a product to business buyers, either as an established B2B vendor or as a large company with many products. It covers launch tiering, internal enablement, analyst relations, lighthouse customers and references, keynote launches, the path from private preview to general availability, partner and marketplace co-sell, and long sales cycles. The worked example, *Northvane*, is **fictional**, as are all its numbers.

## TL;DR

- **Tier every launch.** Not every release deserves a keynote. A tiering rubric (Tier 1 to Tier 3) decides how much budget, executive time and channel weight each launch gets, and stops the calendar from being clogged with "big" launches nobody notices (heuristic).
- **The first audience is internal.** Sales, solutions engineers, support and partners must be able to explain, demo and price the product before customers hear of it. Under-enabled field teams are the most common reason enterprise launches stall (heuristic).
- **Proof beats volume.** Buyers ask "who else like us uses it?". Recruit lighthouse customers in private preview and turn them into named references, case studies and keynote speakers by general availability.
- **Stage the release:** private preview → public preview → general availability (GA). Each stage is a launch moment with its own audience, terms and success gate.
- **Borrow the partner ecosystem.** Cloud marketplaces, systems integrators and resellers already own procurement relationships. Co-sell and marketplace listings shorten buying cycles and can draw down committed cloud spend (verify each programme's terms).
- **Measure in quarters.** The launch's value shows up as pipeline created, win rate and deal velocity over two to four quarters, not as day-one traffic.

## Who this is for and what winning looks like

You sell to organisations, with deals that involve several stakeholders (users, an economic buyer, security, procurement, legal). You have a marketing team, a field sales organisation or a partner channel, and probably analyst and press relationships. Your risk is internal: too many launches, misaligned teams, messaging written by committee, and a product that ships to GA before anyone can sell it.

Outcomes ranked for a typical enterprise launch (rank your own with the [outcome map](../01-foundations/03-objectives-and-outcome-map.md)):

| Rank | Outcome | Winning at T+180 (heuristic planning targets) |
|---|---|---|
| 1 | O4 Revenue | Pipeline created and closed against the launch business case; win rate in target segment |
| 2 | O9 Partnerships | Marketplace listing live; at least one SI or reseller practice actively selling |
| 3 | O2 Adoption | Preview-to-GA conversion; active use inside paying accounts, not only licences sold |
| 4 | O7 Reputation | Analyst inclusion or positive mention; references willing to take calls |
| 5 | O6 Media | Trade and business press coverage at the keynote moment |
| 6 | O10 Discoverability | Category pages, docs and comparisons that search and AI assistants cite ([AI discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)) |
| 7 | O3 Advocacy | Customers presenting at your event or theirs |
| 8 | O1 Attention | Keynote and launch reach in the target segment |
| 9 | O8 Community | User group or practitioner community with peer answers |

## Launch Equation diagnosis

The usual bottleneck is **Resonance and Conversion inside the buying process** (heuristic). Reach is purchasable through events, ads and the field. What fails is a message that does not answer the buyer's business problem, and a path to value that requires months of procurement before anyone sees the product.

| Term | Typical enterprise failure | Fix |
|---|---|---|
| Product truth | GA declared before lighthouse customers are in production | GA gate includes production use at named customers |
| Reach | Fine in aggregate; wrong people (no economic buyers) | Account-based targeting; partner channels |
| Resonance | Feature lists, internal code names, committee messaging | One message house per launch with buyer-specific proof ([positioning](../01-foundations/05-positioning-narrative-and-messaging.md)) |
| Conversion | No trial; security review takes a quarter | Sandbox or guided trial, published security documentation, marketplace procurement |
| Retention | Licences sold, not deployed | Customer success onboarding plan; adoption metrics in QBRs |
| Referral | References overused or absent | Reference programme with rewards and rotation |

## Launch tiering

Use a rubric scored by product marketing and agreed with product and sales leadership (heuristic; adapt the criteria).

| Tier | Typical trigger | Treatment |
|---|---|---|
| Tier 1 | New product, new category, major platform change, big revenue bet | Keynote or dedicated event, press and analyst briefings, full enablement, paid campaign, partner co-launch, executive spokespeople |
| Tier 2 | Significant feature, new edition, major integration, new region | Blog post, customer email, sales enablement session, analyst inquiry update, partner note, social |
| Tier 3 | Incremental improvements | Release notes, in-product announcement, changelog, support article |

Score candidates on revenue impact, market differentiation, number of customers affected, competitive urgency and readiness. Cap Tier 1 launches at a handful per year so each gets full weight (heuristic). Bundle Tier 2 and 3 items into recurring moments (a quarterly release, an event "what's new") so they reach people ([launch types and cadence](../01-foundations/07-launch-types-timing-and-cadence.md), [continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md)).

## Internal enablement

Sequence enablement so the field is ready at GA, not after (heuristic):

1. **Launch brief** (T-120): problem, target segments and personas, positioning, pricing and packaging, competitive landscape, success metrics, owner.
2. **Message house and FAQ** (T-90): one-liner, three pillars with proof, objection handling, what not to say.
3. **Sales kit** (T-45): pitch deck, demo script and environment, battlecards, discovery questions, pricing calculator, ROI model, first-call email templates.
4. **Training** (T-30 to T-14): live session, recorded version, certification or quiz for sellers and solutions engineers; separate sessions for support and partners.
5. **Systems** (T-14): SKUs in the quoting system, CRM campaign and product fields, support routing, documentation published behind a flag.
6. **Internal launch** (T-7 to T-1): all-hands announcement so employees can share on launch day (see [LinkedIn](../04-channels/social/linkedin.md): launch through people, but avoid scripted identical posts and engagement pods).
7. **Feedback loop** (T+14 onward): win/loss notes and field questions flow to product and product marketing; update the kit monthly.

Spokesperson readiness also belongs here: media training, approved claims, and a disclosure check with legal and, for public companies, investor relations (material information has disclosure rules; this is not legal advice).

## Analyst relations

Industry analysts (firms such as Gartner, Forrester and IDC, and smaller specialists) influence enterprise shortlists through research, inquiry calls with buyers and evaluations such as Gartner's Magic Quadrant and Forrester's Wave.

- **Brief before launch:** pre-briefings under NDA or embargo, typically weeks ahead, so analysts can answer client inquiries on day one. Check each firm's briefing process: briefings for vendors are usually free; access to research and inquiry is generally paid.
- **Bring proof:** customer references the analyst can contact, a demo, roadmap, and how you differ.
- **Evaluation cycles:** research cycles run on the firm's schedule, often with inclusion criteria based on revenue, customers or capability. Learn the criteria for the reports in your category well before the cycle opens.
- **Use citations correctly:** firms have strict quotation and reprint policies; get approval before quoting a report in marketing.
- **Tier M note:** smaller vendors can still do free vendor briefings and target boutique analysts and influential practitioners.

## Lighthouse customers and references

1. **Select** 3–10 lighthouse customers in the target segment who feel the problem acutely, have an executive sponsor, and can move fast (heuristic).
2. **Agree terms:** preview access, roadmap input, dedicated engineering contact, commercial incentive; in exchange, structured feedback, success metrics, and the right to name them with approval. Logo and quote rights need written consent; many customers have communications policies that forbid endorsement.
3. **Define success metrics together** at the start so the case study has a measured result, not adjectives.
4. **Graduate references:** quote → logo → case study → reference call → keynote or webinar speaker. Track every request in a reference database and rotate so no customer is overused.
5. **Thank and reward:** early access, advisory boards, speaking slots, executive relationships. Never pay for undisclosed endorsements.

## From private preview to general availability

| Stage | Who | Terms | Launch moment | Gate to next stage |
|---|---|---|---|---|
| Private preview (alpha) | Invited lighthouse customers | NDA, preview terms, limited or no SLA, often free | None public, or a quiet "available by invitation" note | Core use cases work; first production-like deployments |
| Public preview (beta) | Anyone who opts in | Preview terms, no or limited SLA, pricing may be announced | Often the Tier 1 keynote moment | Reliability, support readiness, security and compliance reviews, pricing final |
| General availability | All customers | Standard contract, SLA, full support, published pricing | Tier 1 or 2 launch; references and case studies published | — |

Rules (heuristic): announce GA only when sales can quote it, support can handle it and at least some lighthouses run it in production. Say clearly which stage a feature is in; buyers notice when "launched" means "waitlist". Pair preview announcements with a sign-up that qualifies interest (company, use case) and feeds pipeline.

## Keynote launches

Large companies often launch Tier 1 products at their own conference or a major industry event.

- **Plan backwards from the keynote** (T-180 for a flagship): product readiness, customer speaker, demo rehearsals, press and analyst schedule, partner announcements.
- **Live demos fail;** rehearse with a recorded fallback ready.
- **A customer on stage** with a measured result is worth more than any feature list (heuristic).
- **The keynote is the ignition, not the launch.** The surround sound matters: embargoed press and analyst briefings before the event, executive posts, a blog post per announcement, session content, a post-event "everything we announced" page, and field follow-up with every attendee within days ([events](../04-channels/amplification/events-conferences-and-talks.md), [press](../04-channels/amplification/press-and-media-relations.md)).
- **Avoid announcement overload:** dozens of announcements on one day drown each other; reserve the keynote for one to three stories and publish the rest across the event and the following weeks.

## Partner and marketplace co-sell

Detail: [partnerships, integrations and co-marketing](../04-channels/amplification/partnerships-integrations-and-comarketing.md) and [package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md).

- **Cloud marketplaces** (AWS Marketplace, Microsoft's commercial marketplace, Google Cloud Marketplace): buyers procure through their existing cloud account and, under some programmes, purchases count toward committed spend agreements. Private offers allow negotiated terms. Marketplaces take a listing fee as a percentage of transactions; check the current rate on each.
- **Co-sell programmes:** the big clouds run programmes in which their sellers are rewarded for helping close eligible partner deals (for example, AWS ISV Accelerate and Microsoft's co-sell programme). Eligibility requirements change; verify on each provider's partner pages.
- **Systems integrators and resellers:** recruit a few partners with practices in your category, train them like your own field, give them margin or referral fees and deal registration, and co-launch with them.
- **Technology partners:** announce integrations jointly; get listed in the partner's ecosystem directory; co-author a solution brief.
- **Plan partner launch timing** with the partner's own calendar; their approvals take weeks.

## Long sales cycles

- **Expect revenue two to four quarters after a Tier 1 launch** for enterprise segments (heuristic). Set leadership expectations in the launch brief.
- **Report leading indicators** monthly: target accounts engaged, meetings, preview sign-ups, opportunities created, stage progression, partner-sourced deals.
- **Nurture the buying committee:** different content for user, technical evaluator, security, finance and executive sponsor; an ROI model; security documentation ready; a procurement FAQ.
- **Account-based marketing** for named accounts: coordinated ads, direct mail or events, and seller outreach around the launch.
- **Second and third waves:** case studies at T+60 and T+120, an analyst mention, a webinar with a lighthouse customer, keep the launch alive through the cycle.

## Channel stack

| Priority | Channel | Role |
|---|---|---|
| Must | Field sales, solutions engineers and partners | Conversion |
| Must | Owned customer base: email, in-product, customer success, user groups ([email](../04-channels/amplification/email-and-owned-audience.md)) | Seed + expansion |
| Must | Launch blog, product page, docs and trust/security pages ([landing page](../03-assets/01-website-and-landing-page.md), [docs](../03-assets/04-docs-quickstart-and-onboarding.md)) | Capture |
| Must | Analyst briefings | Shortlist influence |
| Should | Keynote or event launch ([events](../04-channels/amplification/events-conferences-and-talks.md)) | Ignite |
| Should | Trade and business press ([press](../04-channels/amplification/press-and-media-relations.md)) | Amplify |
| Should | Executive and employee posts on [LinkedIn](../04-channels/social/linkedin.md) | Amplify |
| Should | Cloud marketplaces and co-sell | Borrowed + conversion |
| Could | Paid: LinkedIn ads, ABM, sponsorships ([paid](../04-channels/amplification/paid-advertising-and-sponsorships.md)) | Amplify |
| Could | Developer channels ([Hacker News](../04-channels/launch-platforms/hacker-news.md), [YouTube](../04-channels/social/youtube.md)) if practitioners adopt bottom-up | Ignite for technical products |
| Could | Podcasts and webinars | Second wave |

## Timeline

| When | What |
|---|---|
| T-180 | Tier assigned; business case; lighthouse recruitment; keynote slot reserved if Tier 1 |
| T-120 | Launch brief; private preview running; analyst plan; partner conversations |
| T-90 | Message house tested with buyers; pricing and packaging draft; reference requests begin |
| T-60 | Public preview decision; press and analyst briefing list; marketplace listing in review; content production |
| T-45 | Sales kit; demo environment; case-study drafts approved by customers |
| T-30 | Training; systems ready; analyst pre-briefings |
| T-14 | Press briefings under embargo; readiness review ([scorecard](../12-checklists/launch-readiness-scorecard.md)); go/no-go |
| T-7 | Internal launch; final rehearsals; support staffed |
| T0 | Launch-day sequence below |
| T+1 to T+30 | Field follow-up with all leads; events and webinars; win/loss notes; fix field questions in the kit |
| T+31 to T+180 | Case studies, analyst updates, partner campaigns, GA if T0 was preview; quarterly pipeline reviews |

## Launch-day sequence

Adapt with the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

1. Embargo lifts or keynote begins; press release and blog posts publish; product pages and docs flip live.
2. Customer email and in-product announcement go out; account teams send personal notes to named accounts.
3. Executives post; employees share in their own words; partners publish their posts and listings.
4. Analysts receive the final materials; spokespeople take interviews.
5. Sales and partners start outreach with the approved templates; support monitors queues.
6. End of day: metrics snapshot (sign-ups, demo requests, coverage, social reach), issues log, next-day plan.

## Budget by tier

| Item | Tier M (smaller B2B vendor) | Tier L (large company) |
|---|---|---|
| Event | Launch at an industry conference booth or a webinar | Own conference keynote |
| Analysts | Free vendor briefings | Research subscription and inquiry access plus briefings |
| PR | Freelance or boutique agency | Retained agency, global coverage |
| Enablement | Recorded training, shared deck | Formal certification, enablement platform |
| Paid | Targeted LinkedIn and ABM tests | Integrated multi-channel campaign |

Heuristic: protect enablement, references and docs before paid media.

## Monetization and funding path

Enterprise launches monetize through contracts: published list pricing or "contact sales" tiers, annual commitments, expansion within accounts, and marketplace private offers ([monetization models](../07-monetization-and-funding/01-monetization-models.md)). Inside a large company, the "funding" is internal: the launch business case, headcount and next year's budget depend on showing pipeline and adoption against the plan.

## Metrics and honest expectations

- **Primary:** pipeline created and won attributable to or influenced by the launch, win rate, deal cycle length, average contract value, adoption inside paying accounts ([metrics](../08-measurement/01-metrics-and-kpis.md)).
- **Leading:** preview sign-ups qualified, meetings, field certification completion, references available, analyst sentiment, share of voice in target press.
- **Expect** day-one numbers to look small compared with consumer launches; enterprise success is slow and compounding. Attribution across a multi-touch buying cycle is imprecise; agree the model in advance ([analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).

## Pitfalls specific to this scenario

- **Everything is Tier 1:** no launch stands out.
- **GA before sellable:** no SKU, no pricing, untrained field.
- **Internal names and jargon** in external copy.
- **Reference fatigue:** the same three customers asked for everything.
- **Quoting analysts without permission** or overstating a placement.
- **Material information** disclosed in a product launch before investor relations clears it (public companies).
- **Scripted employee advocacy** and engagement pods: platform rule breaches ([ethics and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- **Keynote overload:** too many announcements, none remembered.

## Worked example (fictional)

*Northvane* is a **fictional** mid-size software company selling data-governance tools to regulated industries. It is launching *Northvane Lineage*, a new product that maps how sensitive data moves across a company's systems. Every name and number below is illustrative.

- **Tier:** Tier 1 (new product, new revenue line). Business case: a defined pipeline target over four quarters.
- **Private preview (T-180 to T-60):** six lighthouse customers in banking and healthcare; four reach production-like use; three agree to be named, one to speak on stage.
- **Enablement:** message house built on one pillar per buyer (compliance lead: audit evidence; data engineer: automated mapping; CISO: risk reduction); sellers certified by T-10; two systems-integrator partners trained.
- **Analysts:** pre-briefings with the firms covering data governance at T-30, with two lighthouse references offered.
- **Keynote (T0):** public preview announced at Northvane's annual customer conference; a lighthouse bank's data lead presents a measured reduction in audit preparation time; embargoed trade-press briefings lift at keynote start; listing on one cloud marketplace published the same day with private offers enabled.
- **T+1 to T+90:** follow-up with every attendee who visited the demo booth; webinar with a healthcare lighthouse; case study at T+60; GA at T+120 once support and pricing are final.
- **Illustrative result at T+180:** pipeline at 80% of plan, with marketplace private offers and SI-sourced deals outperforming direct; reference demand concentrated on the bank, so the reference programme recruits two more customers. The next Tier 2 moment is a new connector bundle announced with a partner.

## Related

- [VC-backed startup](03-vc-backed-startup.md)
- [Partnerships, integrations and co-marketing](../04-channels/amplification/partnerships-integrations-and-comarketing.md)
- [Events, conferences and talks](../04-channels/amplification/events-conferences-and-talks.md)
- [Press and media relations](../04-channels/amplification/press-and-media-relations.md)
- [LinkedIn](../04-channels/social/linkedin.md)
- [Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)
- [Master launch checklist](../12-checklists/master-launch-checklist.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It relies on these repository files: [LinkedIn](../04-channels/social/linkedin.md) (people over company pages, pods banned), [master timeline](../05-launch-execution/01-master-timeline.md), [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md), [launch types and cadence](../01-foundations/07-launch-types-timing-and-cadence.md) and [package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md). Canonical references named in the text: Gartner Magic Quadrant, Forrester Wave, AWS Marketplace and ISV Accelerate, Microsoft commercial marketplace and co-sell, Google Cloud Marketplace. All Northvane details are fictional.

**Verify before relying on this:**

- Cloud marketplace transaction fees, and which purchases count toward committed-spend agreements: check AWS Marketplace seller documentation at [aws.amazon.com/marketplace](https://aws.amazon.com/marketplace), Microsoft's commercial marketplace documentation on [learn.microsoft.com](https://learn.microsoft.com/) and Google Cloud Marketplace partner documentation at [cloud.google.com](https://cloud.google.com/).
- Eligibility and benefits of co-sell programmes (AWS ISV Accelerate, Microsoft co-sell): check each provider's partner programme pages.
- That vendor briefings with major analyst firms are free while research access and inquiry are paid, and each firm's quotation and reprint policy: check [gartner.com](https://www.gartner.com/) and [forrester.com](https://www.forrester.com/) vendor and citation policy pages.
- Inclusion criteria and cycle timing for the Magic Quadrant or Wave in your category: check the firms' methodology pages.
- Disclosure rules for material information in product announcements by public companies (in the US, Regulation FD): check [sec.gov](https://www.sec.gov/) and your counsel.
- The heuristic that enterprise revenue from a Tier 1 launch arrives two to four quarters later: check against your own historical cohort data.
