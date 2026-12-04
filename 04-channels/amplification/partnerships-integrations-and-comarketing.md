# Partnerships, Integrations and Co-marketing

> **Phase:** P0–P4 · **Outcomes:** O2, O4, O9, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Borrowed distribution means putting your product where a bigger audience already works:** inside a platform's marketplace, on a partner's integrations page, in a foundation's landscape, in a customer's case study. It compounds because the shelf stays up after launch day.
- **Integrate first, ask second.** A working integration with a popular tool earns a listing, a co-announcement and search traffic; a partnership request without one usually earns silence. (heuristic)
- **Pick launch partners whose users have your problem and whose team gains something visible** (a new capability, a story for their own changelog). Give them a ready-made kit and a fixed date.
- **Affiliate and reseller programmes pay off once there is a proven paid product,** not at a free launch. Use standard tooling and clear terms.
- **Foundations (CNCF, Apache, Linux Foundation, others) bring neutrality and trust, not instant users.** Join when vendor-neutral governance is what adopters are waiting for; read each foundation's own entry criteria.
- **Every platform you build on can change its rules, prices or API.** Keep an owned channel and a portability plan; platform risk is the cost of borrowed reach.

## Scorecard

*Editorial judgment.*

| Tactic | Allocators | Class | Spike / compounding | Impact 1–5 | Effort 1–5 | Cost | Time to result | Best for | Poor fit |
|---|---|---|---|---|---|---|---|---|---|
| Build on a bigger platform (extension, plugin, app) | 6, 1 | Borrowed | Compounding | 5 | 3–4 | Dev time; possible revenue share | Weeks to months | Tools that live inside a host product | Standalone products with no host |
| Integration launch with a partner | 6, 4, 2 | Borrowed | Spike then compounding | 4 | 3 | Dev time | Days | Tools that connect to popular services | Products with nothing to integrate |
| Launch partners (co-announcement on T0) | 4, 3 | Borrowed | Spike | 4 | 3 | Time; favours | Same day | Tier M–L, B2B, infrastructure | Tier S with no relationships |
| Showcase and "built with" pages | 6, 1, 7 | Borrowed | Compounding | 3 | 1–2 | Free | Weeks | Anything built on a framework or platform | — |
| Affiliate programme | 5, 3 | Paid / borrowed | Compounding | 3 | 3 | Commission | Months | Paid SaaS, courses, consumer goods | Free tools |
| Reseller and channel partners | 6, 2 | Borrowed | Compounding | 4 for enterprise | 4–5 | Margin | Quarters | Enterprise B2B, regional markets | Self-serve developer tools |
| Bundles and deals | 5, 6 | Borrowed | Spike | 2–3 | 2 | Discount | Days | Indie tools, creator products | Enterprise |
| Foundations and standards bodies | 2, 6 | Earned / borrowed | Compounding | 3–5 for infrastructure | 5 | Time; membership fees for companies | Months to years | Infrastructure, protocols, multi-vendor projects | Early, single-vendor products |
| Customer co-marketing | 2, 3, 7 | Earned | Compounding | 4 for B2B | 3 | Time | Weeks | B2B with logos | Consumer |

## How it really works

**Platforms and ecosystems are the sixth attention allocator** ([STRUCTURE.md](../../STRUCTURE.md)). A platform shows your work to its users when doing so makes the platform more valuable: more use cases covered, more stickiness, a story for its own marketing. Every partnership move succeeds or fails on one question: *what does the partner gain, visibly, this quarter?* (inference)

**Three currencies partners respond to:**

1. **Coverage for their users.** Your integration lets their customers do something they asked for. Feature-request threads, community forums and public roadmaps on the partner's side are your evidence.
2. **Content for their channels.** Partner marketing teams need stories for blogs, newsletters, changelogs, events and social posts. A ready-written, accurate co-announcement is a gift.
3. **Revenue or pipeline.** Marketplaces take a revenue share; resellers take margin; cloud marketplaces let buyers spend committed cloud budgets on third-party products, which is why enterprise vendors list there.

**Gatekeepers on the partner side** are usually a developer-relations or partnerships manager (for integrations and showcases), a marketplace review team (for listings, with written requirements), and a partner-marketing manager (for co-announcements, often planned a quarter ahead at large companies). Small companies decide in days; large ones in months (heuristic).

## Before you post

1. **Map your hosts.** List the 5–10 tools your users have open when they feel the problem. For Flakehound (fictional): GitHub Actions, GitLab CI, CircleCI, Buildkite, Jest, pytest, cargo, VS Code, Slack, Datadog. Rank by user overlap × ease of integration × partner openness.
2. **Build one integration properly.** Native-feeling, documented, with a quickstart. See [docs and quickstart](../../03-assets/04-docs-quickstart-and-onboarding.md).
3. **List it on every shelf the host offers:** marketplace, integrations directory, community plugins list, awesome list ([awesome lists](../developer-ecosystem/awesome-lists-and-curated-collections.md)), and registries ([package registries and marketplaces](../developer-ecosystem/package-registries-and-marketplaces.md), which is canonical for marketplace mechanics).
4. **Read the partner's programme terms:** naming and logo use, trademark guidelines, review requirements, revenue share, data-handling obligations.
5. **Prepare a partner kit:** one-paragraph description, three bullet benefits for *their* users, screenshots or a 30-second clip, a suggested post for each of their channels, a quote you would like from them (they edit it), links with their UTM tags, the date and embargo time.

## Playbook

### Building on bigger platforms

1. Choose platforms where discovery happens inside the host: VS Code Marketplace, JetBrains Marketplace, GitHub Marketplace and Actions, Slack apps, Shopify App Store, Figma Community, Chrome Web Store, Zapier, Salesforce AppExchange, cloud marketplaces (AWS, Google Cloud, Azure), model and agent hubs such as Hugging Face, and agent tool registries ([AI and LLM discovery](../developer-ecosystem/ai-and-llm-discovery.md)).
2. Ship a version whose first run delivers value in under a minute inside the host.
3. Optimise the listing like a landing page: name with the category keyword, first sentence states the outcome, screenshots of the result, short demo.
4. Earn early reviews honestly by asking real users after a success moment; never buy or trade reviews.
5. Announce the listing on your own channels and ask the platform's developer-relations team whether they feature new or notable entries (many marketplaces have "featured" or "new and noteworthy" slots chosen by staff).

### Integration launches

1. **T-45:** build and test the integration; open a friendly conversation with the partner's developer-relations or partnerships contact; share a demo.
2. **T-30:** agree a date, the partner's channels (integrations page listing, changelog, newsletter, social post, blog), and approval process for names and logos.
3. **T-14:** send the partner kit; get the quote approved.
4. **T0:** publish together. Both sides link to each other; your post names the partner's users as the beneficiaries.
5. **T+7:** send the partner early usage data (installs, a user quote). This earns the next joint piece.

### Launch partners on launch day (Tier M–L)

Line up 3–10 companies or projects that use or integrate your product to post on T0 ("we use X for Y"). Give each a specific angle so posts are not identical, and never ask them to vote on ranked platforms ([launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md)). Supporter outreach messages: [supporter mobilization messages](../../11-templates/supporter-mobilization-messages.md).

### Showcase and "built with" pages

Many frameworks, hosting platforms and tool makers maintain showcase or customer galleries, template galleries and "built with" pages. Submit your project with a clean screenshot and a one-line description; for developer tools, add a "Built with" or "Works with" badge and section to your README ([GitHub repo and README](../../03-assets/03-github-repo-and-readme.md)). These pages are crawled by search engines and AI answer engines, helping durable discoverability (O10).

### Affiliate and reseller programmes

- **Affiliates:** creators, bloggers and customers earn a commission on paid conversions. Typical SaaS structures are a recurring percentage for a fixed period or a one-off bounty (heuristic; commission levels vary widely). Tooling the author knows of includes Rewardful, FirstPromoter, PartnerStack, Tolt, and the built-in affiliate features of Lemon Squeezy and Paddle; check each for current pricing and integrations with your billing provider. Write terms that forbid bidding on your brand name in search ads, spam and undisclosed promotion; require affiliates to disclose. Payouts trigger after the refund window.
- **Referral programmes** for existing users (credit for both sides) belong to product-led loops: see [growth loops](../../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md).
- **Resellers and channel partners** (value-added resellers, systems integrators, consultancies, regional distributors) matter for enterprise and non-English markets. Start with one partner who already serves your ICP, give a margin or referral fee, train them, and supply a demo environment. Expect quarters before revenue (heuristic). See [enterprise scenario](../../09-scenarios/08-enterprise-b2b-or-large-company.md).

### Bundles and deals

Bundles of indie tools, creator-product bundles, and lifetime-deal marketplaces (AppSumo is the best known) can bring a spike of buyers. Lifetime deals bring cash and users but also support load from customers who never pay again; cap quantities and limit plans (heuristic). See [monetization models](../../07-monetization-and-funding/01-monetization-models.md).

### Foundations and standards bodies

Read each foundation's own documentation before deciding; summaries from the author's knowledge:

- **[CNCF](https://www.cncf.io/)** (part of the Linux Foundation): projects enter at **Sandbox**, then may move to **Incubating** and **Graduated**. Sandbox is an early-stage entry with a lightweight application reviewed by the Technical Oversight Committee (TOC); higher levels require evidence of production adopters, a healthy committer base from more than one organisation, and for graduation a security audit and adherence to governance and best-practice criteria. Trademarks and IP are transferred to the foundation. Check the TOC's process documentation on GitHub and the CNCF project-maturity pages.
- **[Apache Software Foundation](https://www.apache.org/)**: projects enter through the **Apache Incubator** as "podlings" with a proposal, a Champion and mentors from the ASF, and must demonstrate "The Apache Way" (community-led, consensus decision-making, diverse committers, Apache License 2.0, clean IP) before graduating to a top-level project. Check the Incubator's site for the proposal and graduation requirements.
- **[Linux Foundation](https://www.linuxfoundation.org/)**: hosts many project-specific foundations and directed funds, commonly funded by company memberships; projects typically arrive with corporate backers, and structures vary per project. Check the LF's project-hosting pages.
- **Others to consider by domain:** the Eclipse Foundation, the OpenJS Foundation, the Python Software Foundation (which does not host projects in the same way), the OpenSSF for security, the LF AI & Data Foundation, and standards bodies such as the IETF, W3C and ECMA for protocols and formats. A standards track is a multi-year commitment.

**When to join:** when large adopters say vendor-neutral governance is what stops them, when several companies want to contribute, or when you are proposing a standard. **When not to:** before you have users, or if you need to move fast and control the roadmap alone (inference). See [community and contributors](../../06-post-launch-growth/02-community-and-contributors.md).

### Customer co-marketing

1. Identify users with a measurable result (time saved, incidents cut, cost reduced).
2. Ask for permission in tiers: logo on site → quote → written case study → joint webinar or conference talk → reference calls.
3. Draft everything yourself; let them approve. Get written approval for logos and numbers; their legal team may take weeks.
4. Publish on both sides; pitch the story to their industry press and community ([press and media relations](press-and-media-relations.md)) and propose a joint talk ([events and talks](events-conferences-and-talks.md)).

## Copy and format examples

Partner outreach (fictional):

```text
Subject: Flakehound + Buildkite integration — ready for review

Hi <name>, I built a Buildkite plugin for Flakehound (MIT-licensed CLI that finds and explains flaky tests). It annotates failed builds with the likely flaky test and cause; demo (40s): <link>. Three Buildkite users have tested it, including <user, with permission>. We launch on <date>. Would you consider listing it in the plugins directory and a line in your changelog? I've drafted copy and screenshots you can edit: <link>.
```

Co-announcement line: "Buildkite users can now see why a build flaked, right in the build page — with the new Flakehound plugin."

## After you post

- Thank partners publicly and privately; send them usage numbers at T+7 and T+30.
- Keep listings current with every release; stale marketplace listings lose ranking and trust (heuristic).
- Add each new integration to a page on your site; each is also an SEO page ([SEO and content marketing](seo-and-content-marketing.md)).
- Track partner-sourced signups with UTM tags per partner.

## Metrics and realistic expectations

- Installs and activations per marketplace or integration; partner-sourced signups; affiliate revenue and refund rate; number of live integrations; listing ratings.
- Base rate (heuristic): most integration listings bring a trickle; one or two hosts usually produce most of the value. Large partners say yes to co-marketing far less often than to a simple listing.

## Mistakes that kill it

- Asking for partnership before building anything.
- Using a partner's name or logo without permission or against their trademark guidelines.
- Integrations that break on the host's next release with nobody watching.
- Affiliate terms that allow brand bidding, spam or undisclosed promotion.
- Joining a foundation as a marketing move before there is a community.
- Building the whole business on a single platform with no owned channel.

## Advanced / Tier M–L tactics

### Platform risk: examples to learn from

These are widely reported cases from the author's knowledge; read primary accounts before citing details.

- **Twitter/X API changes in 2023:** the end of free API access and new paid tiers shut down many third-party clients (including Tweetbot and Twitterrific) and research tools.
- **Reddit API pricing in 2023:** new API charges led to the closure of popular third-party apps such as Apollo, and to widespread subreddit protests.
- **Facebook platform changes:** from the early 2010s to 2018, changes to News Feed and app permissions sharply cut reach for apps and publishers that depended on Facebook distribution (Zynga's dependence is a frequently cited example).
- **Licence changes on the host side:** HashiCorp's 2023 move of Terraform to the Business Source License led to the OpenTofu fork under the Linux Foundation, showing how ecosystems react when terms change.
- **Marketplace policy and fee changes**, such as app-store review rejections or commission changes, can remove or reprice a product overnight.

**Mitigations:** keep an email list and website as your home ([email and owned audience](email-and-owned-audience.md)); support at least two hosts once the first works; avoid storing your users' only copy of data inside someone else's platform; read and diff partner terms each quarter; keep a contingency plan (what you would do if the API cost tripled or the listing vanished). Crisis handling: [crisis and failure recovery](../../05-launch-execution/04-crisis-and-failure-recovery.md).

### Other Tier M–L moves

- Join the formal partner programmes of cloud providers and major SaaS platforms for co-selling, marketplace listing and joint events.
- Co-host a launch event or webinar with a partner and split the registrant list where both privacy notices permit.
- Propose a joint open specification with peers in your category; neutral standards can expand the market for everyone.

## Related

- [Package registries and marketplaces](../developer-ecosystem/package-registries-and-marketplaces.md)
- [AI and LLM discovery](../developer-ecosystem/ai-and-llm-discovery.md)
- [Paid advertising and sponsorships](paid-advertising-and-sponsorships.md)
- [Influencers and creators](influencers-and-creators.md)
- [Growth loops and product-led distribution](../../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)
- [Open-source sponsorship and grants](../../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [Channel map and prioritization](../00-channel-map-and-prioritization.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [channel map](../00-channel-map-and-prioritization.md), [package registries and marketplaces](../developer-ecosystem/package-registries-and-marketplaces.md), [awesome lists](../developer-ecosystem/awesome-lists-and-curated-collections.md), [launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md).

Official pages named: [CNCF](https://www.cncf.io/), [Apache Software Foundation](https://www.apache.org/), [Linux Foundation](https://www.linuxfoundation.org/); the Apache Incubator site; the CNCF TOC repository on GitHub; programme pages of the marketplaces and affiliate tools named in the text.

**Verify before relying on this:**

- CNCF Sandbox, Incubating and Graduated entry and graduation criteria, including the security-audit requirement — CNCF TOC process documentation and CNCF project-maturity pages.
- Apache Incubator proposal, Champion and mentor requirements, and graduation criteria — Apache Incubator website.
- Linux Foundation project-hosting models and membership-funded structure — Linux Foundation project-hosting pages.
- Affiliate tooling (Rewardful, FirstPromoter, PartnerStack, Tolt, Lemon Squeezy, Paddle) current availability and pricing — each vendor's site.
- Platform-risk cases: 2023 X API changes and third-party client shutdowns, 2023 Reddit API pricing and Apollo's closure, Terraform BSL change and OpenTofu joining the Linux Foundation — primary announcements from X, Reddit, HashiCorp and the OpenTofu project.
- Marketplace "featured" slots and listing review requirements (VS Code, GitHub Marketplace, Slack, Shopify) — each marketplace's publisher documentation.
