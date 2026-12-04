# Monetization Models

> **Phase:** P0–P4 · **Outcomes:** O4, O5 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **Choose the model from the buyer's pain, not from what you built.** Software earns money in a handful of ways: you run it for people (hosted), organisations need controls (open core, enterprise features), their lawyers need different terms (dual licence), they want certainty (support), they consume a metered resource (usage), or they want to learn from you or reach your audience (education, ads). Goodwill is the weakest source: GitLab tried everything from ["donations to consultancy to single-tenant service, but none of them worked"](https://about.gitlab.com/blog/five-ways-resist-service-wrapping-buyer-based-open-core/) before settling on open core.
- **Decide the paid boundary before launch and publish it.** The expensive failures are retroactive. Redis's CEO wrote that its March 2024 relicensing ["hurt our relationship with the Redis community"](https://redis.io/blog/agplv3/), and Redis added an OSI-approved licence back a little over 13 months later. RedMonk's study of public companies found ["there does not seem to be a clear link"](https://redmonk.com/rstephens/2024/08/26/software-licensing-changes-and-their-impact-on-financial-outcomes/) between leaving open source and company value.
- **Do not let revenue depend on people reading your docs.** In January 2026 Tailwind's founder reported docs traffic "down about 40% from early 2023" and revenue "down close to 80%" while usage was at a record, because [the docs were "the only way people find out about our commercial products"](https://github.com/tailwindlabs/tailwindcss.com/pull/2388) and developers now ask AI assistants instead. Put the paid path inside the product, the CLI, the account and the invoice.
- **Payment plumbing changed in 2026.** Lemon Squeezy [takes no new sign-ups and shuts down on 31 March 2027](https://www.lemonsqueezy.com/pricing); Stripe sells its own merchant of record ([Managed Payments: 3.5% on top of payment fees](https://stripe.com/pricing)); Polar put new accounts on [5% + 50¢, with paid plans from $20/month](https://polar.sh/docs/merchant-of-record/fees); Google Play [split its fee into a 10–25% service fee plus a 5% billing fee](https://support.google.com/googleplay/android-developer/answer/112622) in the US, UK and EEA.
- **Tier S default:** sell through a merchant of record (roughly 5–9% of a $30 sale, all in) so that worldwide sales-tax registration is someone else's job. **Tier M–L:** move to Stripe direct plus a tax product once volume pays for an accountant.
- **Launch pricing:** charge from day one for anything closed-source, price against the buyer's alternative rather than your costs, cap every "unlimited", and revisit prices quarterly ([Stripe Atlas pricing guide](https://stripe.com/guides/atlas/saas-pricing)). Time-box launch discounts; never sell lifetime access to something with a per-user running cost.
- Nothing here is legal, tax or accounting advice. Licence terms and tax registration need a professional in your jurisdiction.

## The models

Each row is a way to be paid, not a company type; most durable businesses combine two or three. Examples are sourced; "how it fails" is the base-rate problem to plan for.

| # | Model | How the money arrives | Suits | Sourced example | How it fails |
|---|---|---|---|---|---|
| 1 | **Hosted / cloud** | You operate the software; self-hosting stays free | Anything stateful or tedious to run: analytics, data stores, CI, publishing | [Plausible](https://plausible.io/blog/open-source-saas): $1M ARR in June 2022 with a team of four, 7,000+ paying subscribers and no paid advertising. [Ghost](https://ghost.org/about/): a non-profit whose live counter showed $11.1M ARR and about 30,000 customers on 28 Nov 2026, earned by its Ghost(Pro) hosting | A bigger host resells your code ("service-wrapping"); self-hosters never convert; your margin is your cloud bill |
| 2 | **Open core / enterprise features** | Core is open source; features organisations need are paid: SSO, audit logs, roles, compliance, clustering, SLAs | Tools adopted bottom-up by developers, then bought by a team lead or security buyer | GitLab's ["buyer-based open core"](https://about.gitlab.com/blog/five-ways-resist-service-wrapping-buyer-based-open-core/): tiers "based on what each buyer persona needs". [Sidekiq](https://sidekiq.org/): OSS (LGPL) free, Pro $99/month or $995/year, Enterprise from $269/month per 100 threads | The paid line cuts through features individuals need; the community re-implements the paid feature; "SSO tax" resentment ([sso.tax](https://sso.tax/)); large users stay on the free edition |
| 3 | **Dual licence** | Same code under copyleft (GPL/LGPL/AGPL) and under a paid commercial licence | Libraries and engines embedded in customers' proprietary products | [Qt](https://www.qt.io/development/qt-framework/qt-licensing): Community Edition under LGPL/GPL, Commercial Qt "to build scalable, proprietary products". Sidekiq: LGPL versus commercial | Works only where the buyer's legal team fears copyleft; needs full copyright ownership or a contributor agreement; SaaS use of GPL code never triggers it |
| 4 | **Support, services, training** | Retainers, SLAs, long-term-support builds, migration and consulting days | Critical infrastructure; first revenue before a product exists | The first open-source business model (Red Hat, MySQL), but in that era ["the value of open source companies paled in comparison to their proprietary counterparts"](https://a16z.com/open-source-from-community-to-commercialization/) | Revenue scales with your hours; better software needs less support. Cockroach Labs found mature workloads ran ["with minimal operator overhead and support requirements"](https://www.cockroachlabs.com/blog/enterprise-license-announcement/) |
| 5 | **Usage-based and hybrid** | Per call, event, GB, build minute, token or credit; usually a platform fee with included usage plus overage | APIs, infrastructure and AI products where every request has a real cost | Bain (2026): ["most usage-based pricing is capacity-based pricing with overages"](https://www.bain.com/insights/ai-pricing-a-reality-check-on-effort-usage-and-outcomes/), and about one in five AI-native companies still relies mostly on seats. Kyle Poyar: ["Seat pricing doesn't scale with the value of automation"](https://www.growthunhinged.com/p/the-state-of-usage-based-pricing) | Bill shock and churn; volatile revenue; metering bugs become billing disputes; free-tier abuse |
| 6 | **Paid plugins, extensions, marketplace apps** | Free core, paid add-ons sold direct or through a marketplace that supplies distribution | Ecosystem products: e-commerce apps, CMS plugins, IDE and CI integrations | Shopify app developers keep [100% of the first $1M of lifetime revenue and 85% above it](https://shopify.dev/docs/apps/launch/distribution/revenue-share); GitHub Marketplace [retains 5%](https://docs.github.com/en/apps/github-marketplace/selling-your-app-on-github-marketplace/receiving-payment-for-app-purchases) | The platform changes rules, ranking or fees; support load per sale; GPL add-ons get redistributed |
| 7 | **Sponsorware, early access, maintenance fee** | Sponsors get it first, or companies pay for binaries and issue-tracker access while the source stays open | Maintainers with an audience; build tools used inside companies | Caleb Porzio went [from $573 to $1,560 a month in two days](https://calebporzio.com/sponsorware). WiX Toolset's maintenance fee runs $10–$60/month by company size and had 64 sponsors including Microsoft ([reported by The Pragmatic Engineer](https://blog.pragmaticengineer.com/creative-ways-to-fund-open-source-projects/)) | Needs an existing audience; Porzio: ["it requires me to have a constant stream of new ideas"](https://calebporzio.com/i-just-hit-dollar-100000yr-on-github-sponsors-heres-how-i-did-it); anyone may rebuild the binaries |
| 8 | **One-time licence, paid upgrades, lifetime deals** | Pay once per major version, or once "for life" through a deals marketplace | Desktop and local software with near-zero cost per user | [Sublime Text](https://www.sublimehq.com/store/text): a personal licence is "a once off purchase" with 3 years of updates; business seats are $65/seat/year for the first 10. AppSumo: you keep [95% of sales you bring and 70% of its returning customers](https://sell.appsumo.com/g/getting-paid) | Revenue stops when new-buyer growth stops; lifetime users cost support and servers for ever |
| 9 | **Donations and sponsorship** | Voluntary recurring payments | Widely used libraries with no product surface | Platforms, grants and honest income data are in [02-open-source-sponsorship-and-grants.md](02-open-source-sponsorship-and-grants.md) | ["Businesses won't add another recurring expense out of goodwill"](https://vadimdemedes.com/posts/generating-income-from-open-source); income is unrelated to usage |
| 10 | **Education and content** | Courses, books, screencasts, workshops, certification | Frameworks with a learning curve; creators with an audience | Porzio: sponsor-only screencasts were where "the VAST majority" of a [$112,680/year](https://calebporzio.com/i-just-hit-dollar-100000yr-on-github-sponsors-heres-how-i-did-it) sponsorship run-rate came from. Adam Wathan financed Tailwind with ["a big bankroll from Refactoring UI"](https://adamwathan.me/tailwindcss-from-side-project-byproduct-to-multi-mullion-dollar-business/), a book | Content ages; every launch spikes and decays; AI assistants now answer how-to questions for free (inference from the Tailwind case) |
| 11 | **Ads and sponsor slots** | Docs or site ads; README, release and newsletter sponsorships | Projects with heavy documentation traffic | EthicalAds: publishers see ["around $2.50 per 1,000 pageviews"](https://www.ethicalads.io/publishers/) with a $50 minimum payout, so 100,000 monthly pageviews is about $250 | Pennies below six-figure traffic; ad blockers; AI answers remove the page view |
| 12 | **Source-available / fair-source licence** | Not revenue in itself: a fence around models 1 and 2 | SaaS companies whose main risk is a hosted clone and who want a single edition | [FSL](https://fsl.software/) (Sentry, 2023) "converts to Apache 2.0 or MIT after two years". [BSL](https://mariadb.com/bsl-faq-adopting/): non-production use is free and the code later becomes open source. n8n's [Sustainable Use License](https://docs.n8n.io/sustainable-use-license/): internal business use only | You may not call it open source ([OSI on the SSPL](https://opensource.org/blog/the-sspl-is-not-an-open-source-license)); adopting it after building a community invites a fork (see the licence section) |
| 13 | **Proprietary subscription** | Recurring fee per seat, workspace or plan, with a trial or a free tier | Closed-source SaaS and apps | The default for closed products; see launch pricing | A free tier with no upgrade trigger; seat pricing for work that automation does |

Consumer apps, games and hardware monetise through store purchases, subscriptions and unit margin. Their fees are in the payments section; their playbooks are in [06-consumer-mobile-app.md](../09-scenarios/06-consumer-mobile-app.md), [10-games.md](../09-scenarios/10-games.md) and [07-hardware-or-physical-product.md](../09-scenarios/07-hardware-or-physical-product.md). Grants and credits are non-dilutive income rather than a business model: see [02-open-source-sponsorship-and-grants.md](02-open-source-sponsorship-and-grants.md) and [04-accelerators-programs-and-credits.md](04-accelerators-programs-and-credits.md).

### Notes that decide whether a model works

- **Hosted.** Your defences are the licence, the name and your shipping speed. Plausible moved from MIT to AGPLv3 in October 2020 so that the change would ["affect corporations that want to take our code and use it to create and sell proprietary tools that directly compete with us"](https://plausible.io/blog/open-source-licenses), and stayed OSI-approved. Give self-hosters everything except the operational work you sell (heuristic).
- **Open core.** Draw the line by buyer, not by engineering difficulty: what an individual contributor needs is free; what a manager, director or security officer asks for is paid. GitLab lists [five defences against being resold](https://about.gitlab.com/blog/five-ways-resist-service-wrapping-buyer-based-open-core/): "Insert proprietary functionality in a majority of your use cases. Offer many proprietary features. Offer interaction through a user interface, rather than through APIs. Cater to price-insensitive buyers. Attract users that rarely contribute to open source." Honest caveat: small open-core vendors rarely publish revenue. Sidekiq's $2.9M ARR (December 2024) is [reported by an aggregator, Startup Founder Stories](https://startupfounderstories.com/stories/mike-perham-sidekiq-open-source-to-millions), not by a primary source.
- **Dual licence.** You can only sell an alternative licence to code you own. Decide on a contributor agreement before you accept the first outside pull request (not legal advice).
- **Usage-based.** Use one metric the customer can predict, an included allowance, and hard caps with alerts switched on by default; sell AI features as prepaid credits so that cost never runs ahead of revenue (heuristic). Bain's finding that ["capacity, rather than consumption, is emerging as the preferred model"](https://www.bain.com/insights/ai-pricing-a-reality-check-on-effort-usage-and-outcomes/) is the same advice from the buyer's side: budgets want predictability. Metering is included in Stripe Billing, which costs [0.7% of billing volume on pay-as-you-go](https://stripe.com/billing/pricing).
- **Maintenance fee.** The [Open Source Maintenance Fee](https://opensourcemaintenancefee.org/) describes itself as "not a support contract and not a license fee": the licence is untouched, and the fee buys convenience (binaries) and participation (issues, pull requests).
- **AI-era exposure (inference).** Rank models by how much they depend on a human page view. Ads, docs-driven upsell and tutorial content are the most exposed; hosted, usage-based and licence-key models are the least, because the money is collected where the software runs. If your funnel runs through documentation, add a second path now: in-product prompts, one line of CLI output, account-gated features, and pricing in plain text that an agent can read ([ai-and-llm-discovery.md](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).

## Decision table by product type

Editorial judgment, built from the cases in this file. Start with one primary model; add the second only when the first has paying customers.

| Product type | Start with | Add later | Avoid | Playbook |
|---|---|---|---|---|
| Solo open-source library or CLI (Tier S) | Sponsor button, company sponsorship tiers, paid support retainer, grants | Sponsorware or maintenance fee; a hosted team product if teams share state | Relying on donations; relicensing later | [Scenario 01](../09-scenarios/01-solo-developer-open-source-tool.md), [sponsorship and grants](02-open-source-sponsorship-and-grants.md) |
| Open-source infrastructure with a company behind it | Hosted cloud plus buyer-based enterprise features | Support SLAs, cloud-marketplace listings | Permissive licence, single-vendor control and no moat, then a licence change | [Scenario 03](../09-scenarios/03-vc-backed-startup.md) |
| Indie or bootstrapped SaaS (closed source) | Subscription from day one, monthly and annual, two or three plans | Usage add-ons, a higher tier, annual prepay | Free-for-ever with no upgrade trigger; lifetime deals on anything with running costs | [Scenario 02](../09-scenarios/02-indie-saas-or-bootstrapped-product.md) |
| VC-backed developer tool | Free tier or open source for adoption, team plan, enterprise plan (SSO, audit, SLA) | Usage overages, marketplaces | Postponing the first paid plan until after the next round | [Scenario 03](../09-scenarios/03-vc-backed-startup.md), [fundraising](03-fundraising-and-investor-attention.md) |
| AI product, API, agent or model | Hybrid: platform fee, included credits, metered overage, hard caps | Capacity commitments for large customers | Flat "unlimited" plans; seat-only pricing for automated work | [Scenario 04](../09-scenarios/04-ai-product-model-or-agent.md) |
| Research software or paper artefact | Grants, fellowships, consulting | Dual licence or a hosted service if industry adopts it | Expecting donations to fund maintenance | [Scenario 05](../09-scenarios/05-research-breakthrough-or-paper.md), [reputation capital](05-reputation-career-and-ecosystem-capital.md) |
| Consumer mobile app | Subscription or in-app purchase with a trial, through the stores | Web checkout where store rules allow; ads on the free tier | Lifetime unlock for server-backed features; ignoring store fees in the price | [Scenario 06](../09-scenarios/06-consumer-mobile-app.md) |
| Hardware | Pre-orders or crowdfunding, then unit margin | Accessories, a paid software tier | Selling at cost and hoping for subscriptions | [Scenario 07](../09-scenarios/07-hardware-or-physical-product.md) |
| Enterprise B2B | Annual contracts by seat or capacity; paid pilots | Marketplace private offers, services | Self-serve pricing only | [Scenario 08](../09-scenarios/08-enterprise-b2b-or-large-company.md) |
| Book, course or content | One-time purchase in tiers (solo, complete, team licence) with a launch window | Membership or cohort | Permanent discounting | [Scenario 09](../09-scenarios/09-creator-content-book-or-course.md) |
| Game | Premium price, DLC or in-game purchases through the stores | Bundles and seasonal sales | Pricing before you know the store's cut | [Scenario 10](../09-scenarios/10-games.md) |

## When to switch monetisation on

Monetisation has three switches. Throw them at different times.

| Switch | When | Why |
|---|---|---|
| **Declare** what is free for ever and what will be paid | Before launch (P0), on the pricing page and in the README | Launch-day expectations become the baseline that every later restriction is judged against |
| **Capture** intent: sponsor button, "Teams" waitlist, commercial-support address, pricing page | Launch day (T0) | Launch traffic is the largest you will have for months; a waitlist of named companies is your pricing research ([converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)) |
| **Charge** | Closed source: at T0. Open source: when the triggers below appear | Paying customers are the only reliable signal of willingness to pay ([validation](../02-pre-launch/05-validation-and-message-testing.md)) |

Triggers to start charging around an open-source project (heuristic): companies ask, unprompted, for an invoice, SSO, an SLA, a security questionnaire or a hosted version; several users arrive from one company domain; commercial users' support requests take more than a few hours a week.

What the cases show:

- **Charging early does not block adoption.** Plausible [switched on paid subscriptions months after its public beta, earning $64 MRR that month](https://plausible.io/blog/open-source-saas), was at $1,055 MRR a year later and at $1M ARR about three years after the first payment. Growth came from content and word of mouth, not from being free.
- **An audience compresses the timeline.** Tailwind's first commercial product shipped ["a bit under two years after the very first Tailwind CSS release"](https://adamwathan.me/tailwindcss-from-side-project-byproduct-to-multi-mullion-dollar-business/) and was "about to cross $2 million in revenue" five months later. Survivorship warning: the founders already had a book audience and a framework with 10 million installs.
- **The first idea is usually wrong.** GitLab went through donations, consultancy and single-tenant hosting before open core ([GitLab](https://about.gitlab.com/blog/five-ways-resist-service-wrapping-buyer-based-open-core/)). Keep the first paid offer cheap to change.
- **A working model can stop working.** Tailwind's model held for several years and then lost close to 80% of revenue when discovery moved from documentation to AI assistants; the company [laid off 75% of its engineering team in January 2026](https://socket.dev/blog/tailwind-css-announces-layoffs). Review the funnel, not only the price, every year.

Order of operations for a solo open-source tool, using the running example *Flakehound* (fictional):

1. **T-30.** Write the boundary: "The CLI is MIT and stays free. Flakehound Cloud (team dashboard, history across CI runs, SSO) will be paid." Add `FUNDING.yml`, a pricing page with a Teams waitlist, and a commercial-support address ([README and repo](../03-assets/03-github-repo-and-readme.md), [landing page](../03-assets/01-website-and-landing-page.md)).
2. **T0 to T+30.** Capture. Group waitlist sign-ups by company domain and reply to each company personally.
3. **First company request.** Sell a support retainer or a company sponsorship tier, with an invoice ([sponsor pitch template](../11-templates/sponsor-and-investor-pitch.md)).
4. **Once you have an audience.** Ship the next major feature as sponsorware or early access.
5. **When enough teams ask for the hosted product** (heuristic: a few dozen that have taken a call). Pre-sell annual plans to design partners, then build ([beta seeding](../02-pre-launch/03-beta-seeding-and-social-proof.md)).
6. **At every stage.** Put the offer in the product path: one line of CLI output on CI runs, shown once and easy to silence. Never nag individuals.

## Launch pricing

1. **Pick the value metric first.** Seat, repository, project, environment, event or credit: choose the unit that grows when the customer gets more value. Patrick McKenzie's test from the Stripe Atlas guide: ["You want to charge for your costs. I don't want to pay you more for concierging longer; I want to pay you more for concierging more efficiently."](https://stripe.com/guides/atlas/saas-pricing)
2. **Set the first price against the buyer's alternative**: the engineer-hours, the incumbent tool or the incident it prevents, not your hosting bill (heuristic). Real anchors as of Nov 2026: Sidekiq Pro at [$99/month](https://sidekiq.org/), Sublime Text business seats at [$65/year](https://www.sublimehq.com/store/text), WiX's maintenance fee at [$10–$60/month](https://blog.pragmaticengineer.com/creative-ways-to-fund-open-source-projects/).
3. **Package into two or three plans named for the buyer.** The same guide: "Lite / Standard / Premium are weak names for SaaS plans because they don't help a user make an instant decision on which plan is right for them", and "I'd generally advise against having Unlimited anything available for $999."
4. **Offer monthly and annual from day one.** Annual prepay funds a bootstrapped launch; a common discount is two months free (heuristic).
5. **Mind the fixed fee.** On a $5 sale, a 5% + 50¢ processor takes 15%; on $30 it takes 6.7% (arithmetic from the fee table below). Price low-ticket products at $10 or more, bundle them, or bill annually.
6. **Choose one launch offer and give it a real deadline** (heuristics):
   - *Founding-customer price*: the launch price stays for as long as the subscription stays active. This rewards early buyers without creating a lifetime liability.
   - *Launch-week discount*: ends at T+7 and is not extended. A deadline that moves teaches buyers to wait.
   - *Design-partner pricing*: a deep discount in exchange for a case study, a logo and a monthly feedback call.
   - *Usage credits*: for metered products, free credits that expire, rather than a lower unit price.
7. **Treat lifetime deals as a financing tool.** AppSumo's terms as of Nov 2026: listing is free; you keep [95% of revenue from buyers you bring and 70% from returning AppSumo customers it brings; payouts are processed 60 days after the end of each month because of a 60-day refund policy](https://sell.appsumo.com/g/getting-paid); the strike-through price is "12 months of usage at the lowest price available"; curated campaigns [negotiate the split with each partner](https://appsumo.com/blog/appsumo-myths). Use one only when the marginal cost per user is near zero, the plan has fixed limits, AI and other metered features are excluded, and the number of codes is capped (heuristic).
8. **Revisit quarterly.** "The tendency of most SaaS companies is to set prices without much consideration and leave them alone for years at a time. I'd encourage you to revisit them quarterly." ([Stripe Atlas](https://stripe.com/guides/atlas/saas-pricing)) When you raise prices, keep existing customers on their price for a stated period and change the amount, not the mechanism: Unity cancelled its per-install Runtime Fee on 12 September 2024, conceding that price increases ["needn't come in a novel and controversial new form"](https://unity.com/blog/unity-is-canceling-the-runtime-fee), and went back to seat subscriptions with an 8% increase for Unity Pro.

Copy for the pricing page is in [landing-page-copy.md](../11-templates/landing-page-copy.md); the metrics to watch (conversion to paid, expansion, churn) are in [metrics-and-kpis.md](../08-measurement/01-metrics-and-kpis.md).

## Payment and merchant-of-record infrastructure

A **payment processor** (Stripe Payments) moves money; you remain the seller and owe sales tax, VAT or GST wherever your sales create an obligation. A **merchant of record (MoR)** is the legal seller: it registers, collects and remits tax, issues invoices and takes chargebacks, then pays you. One vendor's guide summarises the exposure: in the EU "VAT applies from the first sale", and in the US crossing a state's sales threshold can create a registration obligation ([Polar](https://polar.sh/perspectives/merchant-of-record-sell-globally-without-tax-registrations); a seller's summary, not tax advice).

### What changed in 2025–2026

- **Lemon Squeezy is closing.** Its site states that it "is no longer accepting new sign-ups and will shut down on March 31, 2027" ([pricing page](https://www.lemonsqueezy.com/pricing)). Its founder's update points sellers to Stripe Managed Payments and admits to ["slower support responses and less frequent product updates"](https://www.lemonsqueezy.com/blog/2026-update) since Stripe acquired it in 2024. A competitor's review dates the sign-up closure to 16 November 2026 and Managed Payments' general availability to April 2026 ([reported by Dodo Payments](https://dodopayments.com/blogs/lemonsqueezy-review)).
- **Stripe is now an MoR option.** [Managed Payments](https://docs.stripe.com/payments/managed-payments) covers tax, fraud, disputes and transaction support for digital products. [Eligibility](https://docs.stripe.com/payments/managed-payments/eligibility) is restricted: digital products only (no physical goods, professional services or in-person events), direct integrations only (no Connect platforms), a business in a supported location, and an eligibility review.
- **Polar repriced.** Organisations created on or after 27 May 2026 start on Starter at 5% + 50¢; older ones keep 4% + 40¢ until they change plan ([Polar fees](https://polar.sh/docs/merchant-of-record/fees)).
- **Gumroad became an MoR** on 1 January 2025 ([Gumroad](https://gumroad.com/pricing)).
- **Google Play split and lowered its fees** in the US, UK and EEA on 30 June 2026 and in Australia and Japan on 30 September 2026 ([Play Console Help](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en), [Android Developers Blog](https://android-developers.googleblog.com/2026/06/play-expanded-billing.html)).
- **Apple allows external purchase links in US apps** after its [1 May 2025 guideline update](https://developer.apple.com/news/?id=9txfddzf); what commission it may charge on them was still before the court on 11 November 2026 ([reported by Payments Playbook](https://payments-playbook.com/guides/app-store-fees)).

### Fees as of 28 November 2026

Read from each provider's own page unless marked. US-dollar pricing; other regions differ.

| Provider | Role | Headline fee | Surcharges and conditions |
|---|---|---|---|
| [Stripe Payments](https://stripe.com/pricing) | Processor (you are the seller) | 2.9% + 30¢ on domestic cards | +1.5% international cards; +1% currency conversion; +0.5% manually entered cards; $15 per dispute |
| [Stripe Billing](https://stripe.com/billing/pricing) | Subscriptions and metering | 0.7% of billing volume (pay as you go) | Monthly plans available |
| [Stripe Tax](https://stripe.com/tax/pricing) | Tax calculation and filing | Tax Complete from $90/month | Tax Basic covers calculation only |
| [Stripe Managed Payments](https://stripe.com/pricing) | MoR | 3.5% per transaction on top of the payment fees | Digital products; eligibility limits above |
| [Paddle](https://www.paddle.com/pricing) | MoR | 5% + 50¢ per checkout transaction | No monthly fee |
| [Polar](https://polar.sh/docs/merchant-of-record/fees) | MoR | Starter 5% + 50¢ (free); Pro $20/month, 3.8% + 40¢; Growth $100/month, 3.6% + 35¢; Scale $400/month, 3.4% + 30¢ | +1.5% for cards issued outside the US; $15 per dispute; fees apply to the total including tax. Pro pays for itself above about $1,379 of monthly sales |
| [Creem](https://www.creem.io/pricing) | MoR | 3.9% + 40¢ | Advertises no international card fee |
| [Dodo Payments](https://dodopayments.com/pricing) | MoR | 4% + 40¢ | +1.5% international and +0.5% on subscriptions ([its own comparison](https://dodopayments.com/blogs/cheapest-merchant-of-record)) |
| [Gumroad](https://gumroad.com/pricing) | MoR | 10% + 50¢ direct; 30% on Discover marketplace sales | No monthly fee |
| [Freemius](https://freemius.com/pricing/) | MoR for software and WordPress products | 3.8% + 50¢ plus gateway fees | +2.3% for WordPress plugins and themes |
| [Lemon Squeezy](https://www.lemonsqueezy.com/pricing) | MoR | 5% + 50¢ | Closed to new sellers; ends 31 March 2027 |

What a $30 sale on a US card costs (arithmetic from the published rates, before tax and other surcharges): Stripe Payments $1.17 (3.9%); Stripe with Managed Payments $2.22 (7.4%), or $2.67 (8.9%) on an international card; Paddle or Polar Starter $2.00 (6.7%); Polar Pro $1.54 (5.1%) plus the $20 monthly fee; Creem $1.57 (5.2%); Dodo $1.60 (5.3%); Gumroad $3.50 (11.7%).

How to choose (heuristics):

- **Tier S, selling software or digital goods worldwide:** use an MoR. The 2–4 points you pay over Stripe are cheaper than registering for tax in every market.
- **Tier M–L, B2B invoices, large contracts, marketplaces or physical goods:** Stripe direct with Stripe Tax or an accountant; MoRs do not cover every case, and Stripe's own MoR excludes platforms and physical goods.
- **Before you commit, check** your country is supported for payouts, your product category is allowed, how reserves and refunds work, and whether you can export customers, subscriptions and payment tokens. Lemon Squeezy's shutdown is the reminder that the vendor is a dependency.
- **Donations and sponsorships are a different product.** Use the platforms in [02-open-source-sponsorship-and-grants.md](02-open-source-sponsorship-and-grants.md).

### Stores and marketplaces

| Channel | Cut as of Nov 2026 | Notes |
|---|---|---|
| Apple App Store | 30% standard; 15% in the [Small Business Program](https://developer.apple.com/app-store/small-business-program/) (up to $1M in proceeds in the prior calendar year; you must enrol) | EU: one set of business terms from 1 October 2026 replaced the Core Technology Fee and related fees ([reported by FunnelFox](https://blog.funnelfox.com/apple-app-store-fees-2026-eu-dma/)); the standard rate there is 26% ([reported by Payments Playbook](https://payments-playbook.com/guides/app-store-fees)). Confirm against your developer agreement |
| [Google Play](https://support.google.com/googleplay/android-developer/answer/112622), US, UK, EEA, Australia, Japan | Service fee: 10% on auto-renewing subscriptions and on the first $1M of annual earnings; otherwise 20% for new installs and 25% for existing installs, or 20% through external web links. Programme participants: 15% and 20%, or 15% through links. Plus a 5% billing fee only when Google Play Billing is used | Other markets, until the rollout reaches them: 15% on the first $1M a year, 30% above, 15% on subscriptions |
| [Shopify App Store](https://shopify.dev/docs/apps/launch/distribution/revenue-share) | 0% on the first $1M of lifetime revenue earned from 1 January 2025, then 15% | Plus 2.9% processing; $19 one-time registration |
| [GitHub Marketplace](https://docs.github.com/en/apps/github-marketplace/selling-your-app-on-github-marketplace/receiving-payment-for-app-purchases) | 5% | Paid out once monthly revenue reaches $500 |
| [AppSumo](https://sell.appsumo.com/g/getting-paid) | 5% on buyers you bring; 30% on its returning customers | Payouts 60 days after month end |

Registry and marketplace launch tactics are in [package-registries-and-marketplaces.md](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md); store and tax rules are in [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Licence changes and community backlash

Licence and packaging changes are monetisation moves, and communities judge them as such. The pattern in the record: restricting something that used to be free, with little notice, produces a fork or a revolt within weeks.

| When | Who | Change | What followed |
|---|---|---|---|
| Oct 2018 | MongoDB | AGPL to SSPL, because ["it is too easy for large cloud vendors to capture all the value"](https://www.mongodb.com/legal/licensing/server-side-public-license/faq) | The OSI called the SSPL ["fauxpen"](https://opensource.org/blog/the-sspl-is-not-an-open-source-license), not open source. MongoDB is the one company in RedMonk's sample whose value grew strongly afterwards |
| Oct 2020 | Plausible | MIT to AGPLv3, at about $6.4k MRR | Still OSI-approved, done early and [explained in public](https://plausible.io/blog/open-source-licenses); $1M ARR by 2022 |
| Jan 2021, 2024 | Elastic | Apache 2.0 to SSPL and Elastic License; AGPL added back in 2024 | AWS forked the code as OpenSearch, now a [Linux Foundation project with 700M+ downloads](https://www.linuxfoundation.org/press/linux-foundation-announces-opensearch-software-foundation-to-foster-open-collaboration-in-search-and-analytics). Elastic's founder: ["while it was painful, it worked"](https://www.elastic.co/blog/elasticsearch-is-open-source-again), because Amazon moved to its own name |
| Apr 2021 | Grafana Labs | Apache 2.0 to [AGPLv3](https://grafana.com/blog/grafana-loki-tempo-relicensing-to-agplv3/) for Grafana, Loki and Tempo | Chose an OSI-approved copyleft licence after watching peers go source-available |
| 2019, Nov 2023 | Sentry | BSD-3 to BSL, then to its own [Functional Source License](https://blog.sentry.io/introducing-the-functional-source-license-freedom-without-free-riding/) | Drafted in the open over two months; became the basis of the [Fair Source](https://fair.io/) label |
| 2022 | Akka (Lightbend) | Apache 2.0 to BSL: ["the Apache 2.0 model becomes increasingly risky when a small company solely carries the maintenance effort"](https://akka.io/blog/why-we-are-changing-the-license-for-akka) | A community fork of the last Apache-licensed version followed (unverified here) |
| Aug 2023 | HashiCorp | MPL 2.0 to BSL 1.1 ["with little or no advance notice"](https://opentofu.org/manifesto/) | Six weeks later the Linux Foundation launched OpenTofu with [pledges from 140+ organisations and 600+ individuals](https://www.linuxfoundation.org/press/announcing-opentofu). RedMonk: HashiCorp "struggled and seen their valuations drop". [IBM completed its acquisition](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform) in February 2025 |
| Mar 2024, May 2025 | Redis | BSD to [RSALv2/SSPLv1](https://redis.io/blog/redis-adopts-dual-source-available-licensing/); AGPLv3 added with Redis 8 | Eight days later the Linux Foundation announced [Valkey](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community), backed by AWS, Google Cloud, Oracle, Ericsson and Snap. Redis's creator: the SSPL ["failed to be accepted by the community"](https://antirez.com/news/151) |
| Aug–Nov 2024 | Cockroach Labs | Retired the free Core edition; [one Enterprise licence, free below $10M annual revenue, telemetry required on the free tier](https://www.cockroachlabs.com/enterprise-license-update/) | Prompted RedMonk's study ("Another day, another rug pull") |
| Feb 2024 | Buoyant (Linkerd) | No licence change: it stopped publishing open-source stable releases | Needed a [post of "clarifications"](https://www.buoyant.io/blog/clarifications-on-linkerd-2-15-stable-announcement) days later. Release policy is read like a licence |
| By Nov 2026 | MinIO | Community edition became ["distributed as source code only"](https://github.com/minio/minio); the repository now reads "THIS REPOSITORY IS NO LONGER MAINTAINED" and points to its AIStor products | Self-hosters must build from source or migrate |

What the evidence says:

- **No visible financial payoff.** RedMonk compared MongoDB, Elastic, HashiCorp and Confluent before and after: ["we see revenue grow post-license change, [but] we don't see a notable change in the rate of growth"](https://redmonk.com/rstephens/2024/08/26/software-licensing-changes-and-their-impact-on-financial-outcomes/). The sample is four companies and RedMonk discloses that three are clients.
- **Forks end up broader than the original.** Dawn Foster's study of OpenSearch, Valkey and OpenTofu found the forks ["have more organizational diversity than the original projects, especially when the forks are created under a neutral foundation"](https://arxiv.org/abs/2411.04739).
- **It can move a cloud provider off your name, at a price.** Redis's CEO: ["This achieved our goal—AWS and Google now maintain their own fork—but the change hurt our relationship with the Redis community."](https://redis.io/blog/agplv3/) Both Elastic and Redis later returned to an OSI licence; the forks stayed.

Decide before launch, when it costs nothing:

1. **Match the licence to the model** (inference). Permissive (MIT, Apache) when the money comes from something the code cannot give away: your hosting brand, proprietary add-ons, your time. AGPL when a hosted clone is the main threat and you want to remain open source (Plausible, Grafana). FSL or BSL when you want one edition and accept that you cannot use the words "open source" (Sentry).
2. **Settle contributor terms on day one.** You can only relicense or dual-license code you hold rights to (not legal advice).
3. **Publish a stewardship statement**: what stays free, which kinds of features will be paid, and how much notice any change will get.
4. **Protect the name.** Elastic's stated problem was ["market confusion"](https://www.elastic.co/blog/elasticsearch-is-open-source-again) around another company's offering. A trademark is the one asset a fork cannot copy (inference; not legal advice).

If you must change terms later:

1. Apply the change to future versions only and say so in the first sentence.
2. Give notice and a comment period. Sentry drafted its licence in public; HashiCorp's lack of notice is the manifesto's first complaint.
3. Define who is affected with examples. ["What if HashiCorp changes how they interpret 'competitive'?"](https://opentofu.org/manifesto/) is the question a vague clause invites.
4. Prefer restricting new enterprise features over relicensing the core, and prefer an OSI copyleft licence over a custom one.
5. Assume a fork if cloud providers or vendors build on you, and decide in advance whether you can live with it.
6. Prepare the response as a launch in reverse: FAQ, direct messages to the largest users and distributors, a named person answering in public ([crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)).

## Mistakes that cost the most

- **No declared boundary at launch**, then a restriction later. Every case in the table above began this way.
- **One funnel.** Tailwind sold through its documentation alone; when that traffic fell, revenue followed.
- **Waiting for scale to charge.** You learn nothing about willingness to pay from free users.
- **"Unlimited" on a product with marginal cost**, especially AI features.
- **Lifetime deals on hosted products.** The cash arrives once; the support and server bills do not stop.
- **Ignoring the fixed fee and the store's cut** when setting a low price.
- **Building on a payment vendor you cannot leave.** Check export and migration before the first sale.
- **Reading survivor stories as base rates.** The examples here are the ones that published numbers; most projects that tried the same models did not.

## Related

- [02-open-source-sponsorship-and-grants.md](02-open-source-sponsorship-and-grants.md) — sponsorship platforms, grants, bounties, fiscal hosts and what maintainers actually earn
- [03-fundraising-and-investor-attention.md](03-fundraising-and-investor-attention.md) — when revenue is not the plan yet
- [04-accelerators-programs-and-credits.md](04-accelerators-programs-and-credits.md) — credits and programmes that cut costs
- [05-reputation-career-and-ecosystem-capital.md](05-reputation-career-and-ecosystem-capital.md) — indirect returns
- [04-audience-icp-and-beachhead.md](../01-foundations/04-audience-icp-and-beachhead.md) — who the buyer is
- [ai-and-llm-discovery.md](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) — keeping a commercial path when agents read your docs
- [package-registries-and-marketplaces.md](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) — marketplace distribution
- [launch-directories-and-listing-sites.md](../04-channels/launch-platforms/launch-directories-and-listing-sites.md) — deal and listing sites
- [04-crisis-and-failure-recovery.md](../05-launch-execution/04-crisis-and-failure-recovery.md) — handling a pricing or licence backlash
- [03-activation-retention-and-feedback-loops.md](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md) — retention before monetisation
- [01-open-source-and-developer-tools.md](../10-case-studies/01-open-source-and-developer-tools.md) and [05-failed-and-troubled-launches.md](../10-case-studies/05-failed-and-troubled-launches.md) — longer case studies
- [sponsor-and-investor-pitch.md](../11-templates/sponsor-and-investor-pitch.md) and [landing-page-copy.md](../11-templates/landing-page-copy.md) — templates

## Sources

- [5 Ways to resist the threat of service-wrapping with buyer-based open core (GitLab, 2019)](https://about.gitlab.com/blog/five-ways-resist-service-wrapping-buyer-based-open-core/) — buyer-based open core, failed earlier models, five defences
- [Redis is now available under the AGPLv3 open source license (Redis, 2025)](https://redis.io/blog/agplv3/) — CEO's account of the 2024 change and the AGPL addition
- [Redis Adopts Dual Source-Available Licensing (Redis, 2024)](https://redis.io/blog/redis-adopts-dual-source-available-licensing/) — the March 2024 change
- [Redis is open source again (antirez, 2025)](https://antirez.com/news/151) — creator's view of the SSPL
- [Linux Foundation Launches Open Source Valkey Community (2024)](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community) — fork date, licence and backers
- [Software Licensing Changes and Their Impact on Financial Outcomes (RedMonk, 2024)](https://redmonk.com/rstephens/2024/08/26/software-licensing-changes-and-their-impact-on-financial-outcomes/) — revenue and valuation before and after relicensing
- [The New Dynamics of Open Source: Relicensing, Forks, & Community Impact (Dawn Foster, arXiv 2411.04739)](https://arxiv.org/abs/2411.04739) — organisational diversity of forks
- [Pull request #2388, tailwindlabs/tailwindcss.com](https://github.com/tailwindlabs/tailwindcss.com/pull/2388) — Adam Wathan's statements on traffic, revenue and layoffs
- [Tailwind CSS Announces 75% Layoffs as LLMs Reshape OSS Business Models (Socket, 2026)](https://socket.dev/blog/tailwind-css-announces-layoffs) — timeline and context
- [Tailwind CSS: From Side-Project Byproduct to Multi-Million Dollar Business (Adam Wathan, 2020)](https://adamwathan.me/tailwindcss-from-side-project-byproduct-to-multi-mullion-dollar-business/) — early Tailwind UI revenue and book funding
- [How we built a $1M ARR open source SaaS (Plausible, 2022)](https://plausible.io/blog/open-source-saas) — MRR timeline, team size, subscribers
- [Open source licensing and why we're changing Plausible to the AGPL license (Plausible, 2020)](https://plausible.io/blog/open-source-licenses) — reason for MIT to AGPL
- [About Ghost](https://ghost.org/about/) — non-profit structure, live ARR and customer count
- [Sidekiq](https://sidekiq.org/) — licence and price of each edition
- [Mike Perham, Sidekiq (Startup Founder Stories)](https://startupfounderstories.com/stories/mike-perham-sidekiq-open-source-to-millions) — secondary report of Sidekiq revenue
- [The SSO Wall of Shame](https://sso.tax/) — resentment of SSO-gated plans
- [Qt licensing](https://www.qt.io/development/qt-framework/qt-licensing) — dual licensing in practice
- [Open Source: From Community to Commercialization (a16z)](https://a16z.com/open-source-from-community-to-commercialization/) — history of support and open-core eras
- [Evolving our self-hosted offering and license model (Cockroach Labs, 2024)](https://www.cockroachlabs.com/blog/enterprise-license-announcement/) — why Core was retired
- [CockroachDB enterprise licence update](https://www.cockroachlabs.com/enterprise-license-update/) — $10M threshold and telemetry terms
- [AI Pricing: A Reality Check on Effort, Usage, and Outcomes (Bain & Company)](https://www.bain.com/insights/ai-pricing-a-reality-check-on-effort-usage-and-outcomes/) — seats, capacity and usage in AI pricing
- [The state of usage-based pricing in SaaS (Kyle Poyar, Growth Unhinged)](https://www.growthunhinged.com/p/the-state-of-usage-based-pricing) — why seats fit automation and AI poorly
- [Shopify revenue share](https://shopify.dev/docs/apps/launch/distribution/revenue-share) — app store terms
- [Receiving payment for app purchases (GitHub Docs)](https://docs.github.com/en/apps/github-marketplace/selling-your-app-on-github-marketplace/receiving-payment-for-app-purchases) — GitHub Marketplace cut and payout threshold
- [Introducing Sponsorware (Caleb Porzio, 2020)](https://calebporzio.com/sponsorware) — sponsorware mechanics and first results
- [I Just Hit $100k/yr On GitHub Sponsors (Caleb Porzio, 2020)](https://calebporzio.com/i-just-hit-dollar-100000yr-on-github-sponsors-heres-how-i-did-it) — screencasts as the main driver; limits of sponsorware
- [Creative ways to fund open source projects (The Pragmatic Engineer)](https://blog.pragmaticengineer.com/creative-ways-to-fund-open-source-projects/) — WiX maintenance fee terms and uptake
- [Open Source Maintenance Fee](https://opensourcemaintenancefee.org/) — definition of the model
- [Buy Sublime Text](https://www.sublimehq.com/store/text) — one-time licence and business pricing
- [AppSumo: Getting paid](https://sell.appsumo.com/g/getting-paid) — revenue share, payout schedule, comparison pricing
- [Does AppSumo Really Take 70% of Revenue? (AppSumo)](https://appsumo.com/blog/appsumo-myths) — negotiated splits for curated deals
- [Generating income from open source (Vadim Demedes, 2023)](https://vadimdemedes.com/posts/generating-income-from-open-source) — why company donations rarely materialise
- [EthicalAds for publishers](https://www.ethicalads.io/publishers/) — CPM and minimum payout
- [FSL: Functional Source License](https://fsl.software/) — terms and conversion period
- [Introducing the Functional Source License (Sentry, 2023)](https://blog.sentry.io/introducing-the-functional-source-license-freedom-without-free-riding/) — Sentry's licence history
- [Fair Source](https://fair.io/) — the fair-source label
- [Adopting and Developing BSL Software (MariaDB)](https://mariadb.com/bsl-faq-adopting/) — Business Source License terms
- [n8n Sustainable Use License](https://docs.n8n.io/sustainable-use-license/) — fair-code restrictions
- [Server Side Public License FAQ (MongoDB)](https://www.mongodb.com/legal/licensing/server-side-public-license/faq) — rationale for the SSPL
- [The SSPL is Not an Open Source License (OSI)](https://opensource.org/blog/the-sspl-is-not-an-open-source-license) — OSI position
- [Pricing low-touch SaaS (Stripe Atlas)](https://stripe.com/guides/atlas/saas-pricing) — value metric, plan names, "unlimited", quarterly review
- [Unity is canceling the Runtime Fee (Unity, 2024)](https://unity.com/blog/unity-is-canceling-the-runtime-fee) — reversal of a pricing-mechanism change
- [Merchant of Record: Sell Globally Without Tax Registrations (Polar)](https://polar.sh/perspectives/merchant-of-record-sell-globally-without-tax-registrations) — what an MoR takes on
- [Stripe pricing](https://stripe.com/pricing) — payment, dispute and Managed Payments fees
- [Stripe Billing pricing](https://stripe.com/billing/pricing) — billing fee
- [Stripe Tax pricing](https://stripe.com/tax/pricing) — tax product pricing
- [Stripe Managed Payments](https://docs.stripe.com/payments/managed-payments) — scope of the MoR product
- [Managed Payments eligibility (Stripe)](https://docs.stripe.com/payments/managed-payments/eligibility) — product, integration and location limits
- [Lemon Squeezy pricing](https://www.lemonsqueezy.com/pricing) — fee and shutdown notice
- [2026 Update: Lemon Squeezy + Stripe Managed Payments](https://www.lemonsqueezy.com/blog/2026-update) — founder's update
- [Lemon Squeezy Review 2026 (Dodo Payments)](https://dodopayments.com/blogs/lemonsqueezy-review) — competitor's account of closure dates
- [Paddle pricing](https://www.paddle.com/pricing) — fee
- [Polar fees](https://polar.sh/docs/merchant-of-record/fees) — plans, surcharges, Early Member terms
- [Creem pricing](https://www.creem.io/pricing) — fee
- [Dodo Payments pricing](https://dodopayments.com/pricing) — fee
- [Cheapest merchant of record (Dodo Payments)](https://dodopayments.com/blogs/cheapest-merchant-of-record) — Dodo's surcharges
- [Gumroad pricing](https://gumroad.com/pricing) — fees and MoR status
- [Freemius pricing](https://freemius.com/pricing/) — fees
- [App Store Small Business Program (Apple)](https://developer.apple.com/app-store/small-business-program/) — 15% rate and eligibility
- [Updates to the App Review Guidelines for the United States storefront (Apple, 1 May 2025)](https://developer.apple.com/news/?id=9txfddzf) — external links in US apps
- [App store fees in 2026 (Payments Playbook)](https://payments-playbook.com/guides/app-store-fees) — secondary summary of Apple rates and US litigation status
- [App Store fees in 2026 (FunnelFox)](https://blog.funnelfox.com/apple-app-store-fees-2026-eu-dma/) — secondary account of Apple's EU terms
- [Service fees (Play Console Help)](https://support.google.com/googleplay/android-developer/answer/112622) — Google Play fee table
- [Understanding Google Play's lower service fees](https://support.google.com/googleplay/android-developer/answer/16954621?hl=en) — announcement and rollout
- [Expanded billing choice and lower fees on Google Play (Android Developers Blog, 2026)](https://android-developers.googleblog.com/2026/06/play-expanded-billing.html) — billing choice programme
- [Elasticsearch Is Open Source. Again! (Elastic, 2024)](https://www.elastic.co/blog/elasticsearch-is-open-source-again) — why Elastic changed and returned
- [Linux Foundation Announces OpenSearch Software Foundation (2024)](https://www.linuxfoundation.org/press/linux-foundation-announces-opensearch-software-foundation-to-foster-open-collaboration-in-search-and-analytics) — fork's scale and governance
- [Grafana, Loki, and Tempo will be relicensed to AGPLv3 (Grafana Labs, 2021)](https://grafana.com/blog/grafana-loki-tempo-relicensing-to-agplv3/) — AGPL as the alternative
- [Why we are changing the license for Akka](https://akka.io/blog/why-we-are-changing-the-license-for-akka) — rationale for BSL
- [OpenTofu manifesto](https://opentofu.org/manifesto/) — objections to the HashiCorp change
- [Linux Foundation Launches OpenTofu (2023)](https://www.linuxfoundation.org/press/announcing-opentofu) — fork launch and pledges
- [IBM Completes Acquisition of HashiCorp (2025)](https://newsroom.ibm.com/2025-02-27-ibm-completes-acquisition-of-hashicorp,-creates-comprehensive,-end-to-end-hybrid-cloud-platform) — acquisition date
- [Clarifications on the Linkerd 2.15 stable release announcement (Buoyant, 2024)](https://www.buoyant.io/blog/clarifications-on-linkerd-2-15-stable-announcement) — reaction to a release-policy change
- [minio/minio README](https://github.com/minio/minio) — source-only distribution and maintenance status
