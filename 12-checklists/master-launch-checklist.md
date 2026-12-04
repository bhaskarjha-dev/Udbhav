# Master Launch Checklist

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-11-28)

Each item reads: priority · tiers — action → the file that explains it. **Must** means that skipping it puts a zero in the [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md) or breaks a rule. **Should** raises the odds, so skip it only for a reason. **Could** is for when the rest is done or your scenario calls for it. Tiers: S (solo, about $500 or less), M (small team, $5k to $50k), L (funded or enterprise, $50k and up).

## If you do nothing else: 20 items

This is the minimum effective launch from section 15 of the [playbook](../PLAYBOOK.md), in the same order, as a checklist.

- [ ] **1 · Must · S/M/L** — Write the one-liner (`[Name] is a [category] that [does what] for [whom], [without the usual cost]`) and read it to five people from the first audience. Rewrite until they can repeat it back. → [Positioning](../01-foundations/05-positioning-narrative-and-messaging.md)
- [ ] **2 · Must · S/M/L** — Get first value down to one command or one click, and prove it on a clean machine or a fresh account. → [Readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **3 · Must · S/M/L** — Record a 30 to 60 second demo as a GIF and as a video, and put it at the top of everything. → [Video and demos](../03-assets/02-launch-video-and-demos.md)
- [ ] **4 · Must · S/M/L** — Rewrite the top of the README or product page: one-liner, demo, install, quickstart, why it exists. → [Repository and README](../03-assets/03-github-repo-and-readme.md)
- [ ] **5 · Must · S/M/L** — Put up a one-page site with the same content and an email sign-up. → [Website and landing page](../03-assets/01-website-and-landing-page.md)
- [ ] **6 · Must · S/M/L** — Add the trust files: licence, contribution guide, issue templates, security contact and `FUNDING.yml` (for a closed product: terms, privacy note and a support address). → [Repository and README](../03-assets/03-github-repo-and-readme.md)
- [ ] **7 · Must · S/M/L** — Publish to the registries, package managers, stores and marketplaces your users rely on. → [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)
- [ ] **8 · Must · S/M/L** — Set up analytics and tagged links, and start archiving the traffic data your platforms keep only briefly. → [Analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md)
- [ ] **9 · Must · S/M/L** — Get ten people to try it. Fix what breaks. Ask two of them for a quote you may publish. → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **10 · Must · S/M/L** — Write the launch post on your own domain. → [Launch blog post template](../11-templates/launch-blog-post.md)
- [ ] **11 · Must · S/M/L** — Draft the primary post for your one ignition channel, and your own first comment. → [Show HN template](../11-templates/show-hn-post.md) · [Channel map](../04-channels/00-channel-map-and-prioritization.md)
- [ ] **12 · Must · S/M/L** — Draft the X thread and the LinkedIn post, each with the video uploaded natively. → [X thread template](../11-templates/x-launch-thread.md) · [LinkedIn post template](../11-templates/linkedin-launch-post.md)
- [ ] **13 · Must · S/M/L** — Pick two or three niche communities, read their rules, and draft a post in each one's voice. → [Reddit](../04-channels/launch-platforms/reddit.md) · [Reddit post templates](../11-templates/reddit-posts.md)
- [ ] **14 · Must · S/M/L** — Send a two-line pitch to three newsletter editors. → [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) · [Outreach template](../11-templates/influencer-and-newsletter-outreach.md)
- [ ] **15 · Must · S/M/L** — Write answers to the five objections you can predict. → [Launch content inventory](../03-assets/06-launch-content-inventory.md)
- [ ] **16 · Must · S/M/L** — Launch on a weekday morning in your audience's main time zone (US time for most global tech channels) and stay present all day. → [Launch-day checklist](launch-day-checklist.md)
- [ ] **17 · Must · S/M/L** — Answer everything. Fix and release the same day. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **18 · Must · S/M/L** — Post results and thanks the next day, and follow up every lead. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [ ] **19 · Must · S/M/L** — Submit to curated lists and directories in the second week. → [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) · [Launch directories](../04-channels/launch-platforms/launch-directories-and-listing-sites.md)
- [ ] **20 · Must · S/M/L** — Write a retro and set the date of the next launch. → [Relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)

Two rules sit over all twenty. Never ask for votes or organise them, and on Hacker News do not ask for comments either ([Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)). Give every post exactly one next step into something you own ([Converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).

## How to use the full list

- **Tags.** `Must · S/M/L` is a Must at every tier. `Must L · Should M · Could S` means the priority depends on your tier. A tier that is not named skips the item. Phases, tiers and outcome families are defined in [STRUCTURE](../STRUCTURE.md).
- **Conditions.** An item that opens with *If selling*, *Open source*, *Apps and extensions* or similar applies only in that case.
- **Dates.** "By T-45" is a latest start taken from the [master timeline](../05-launch-execution/01-master-timeline.md). Start earlier whenever you can; only the freezes should not be early.
- **Short plans.** On a six-week plan, do every Must plus the Shoulds for your ignition channels. On a two-week plan, do the Musts and move the rest to P3. A long pole you cannot meet (account history, a store review) removes that channel from the plan; it is never a reason to rush or borrow an account `(heuristic)`.
- **Platform rules** are summarised here in a few words. The channel files under `04-channels/` are the authority inside this knowledge base, and the platforms' own pages override them.
- **Scenarios.** Priorities assume software launched online. Your scenario file re-ranks the channels; see "Scenario add-ons" near the end.
- **Tracking.** Copy the list into your tracker, put an owner and a date on every Must, and record venue-level status in the [channel submission tracker](channel-submission-tracker.md).

## P0 Foundations (before T-90, or the first days of a shorter plan)

*Done when you have one primary objective, a first audience you can name, and a one-liner strangers understand.*

### Understand the game

- [ ] **Should · S/M/L** — Read the playbook end to end once, then the reasoning behind it. → [Playbook](../PLAYBOOK.md) · [First principles of launch](../01-foundations/01-first-principles-of-launch.md)
- [ ] **Must · S/M/L** — Score your product on each term of the Launch Equation and name the weakest. Fix that before you add channels. → [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md)
- [ ] **Must · S/M/L** — Write down the lines you will not cross: no vote requests, no purchased stars or reviews, no sock puppets, no undisclosed paid endorsements, no email to people who did not opt in. → [Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [ ] **Should · S/M/L** — Mark the three failure modes most likely for you and one countermeasure for each. → [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md)
- [ ] **Should · S/M/L** — Strike from your plan anything on the anti-pattern list. → [Anti-patterns and myths](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md)
- [ ] **Could · S/M/L** — Read the two cases nearest your scenario and one failure; note what to copy and what has changed since. → [Case studies](../10-case-studies/README.md): [open source and developer tools](../10-case-studies/01-open-source-and-developer-tools.md) · [startups and SaaS](../10-case-studies/02-startups-and-saas.md) · [AI launches](../10-case-studies/03-ai-launches.md) · [consumer, hardware and crowdfunding](../10-case-studies/04-consumer-hardware-and-crowdfunding.md) · [failed and troubled launches](../10-case-studies/05-failed-and-troubled-launches.md) · [patterns across cases](../10-case-studies/06-patterns-across-cases.md)

### Objective and targets

- [ ] **Must · S/M/L** — Choose one primary outcome family (O1 to O10) and write the others down as guardrails. → [Objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md)
- [ ] **Must · S/M/L** — Set a low, an expected and a high target for the primary outcome at T+7, T+30 and T+90. → [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [ ] **Should · S/M/L** — Decide now what you will do if the result lands at the low value, so that the decision is not made tired. → [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)

### Audience

- [ ] **Must · S/M/L** — Name the beachhead as a role plus a situation ("backend engineers who own a CI suite that fails at random"): the smallest group with the sharpest problem whose members talk to one another. → [Audience, ICP and beachhead](../01-foundations/04-audience-icp-and-beachhead.md)
- [ ] **Must · S/M/L** — List five to ten specific places where they already gather, and enter each in the tracker with its rules. → [Channel submission tracker](channel-submission-tracker.md)
- [ ] **Should · S/M/L** — Interview five to ten of them and keep their exact words for the problem. → [Validation and message testing](../02-pre-launch/05-validation-and-message-testing.md)
- [ ] **Should · M/L** — Map buyer, user, champion and blocker, and the next two segments after the beachhead. → [Audience, ICP and beachhead](../01-foundations/04-audience-icp-and-beachhead.md)

### Positioning and name

- [ ] **Must · S/M/L** — Write the positioning: the alternative you replace (including doing nothing), what only you do, the value, the proof, the category. → [Positioning](../01-foundations/05-positioning-narrative-and-messaging.md)
- [ ] **Should · S/M/L** — Write the narrative (why now, why this, why you) and three message pillars, each with its proof. → [Positioning](../01-foundations/05-positioning-narrative-and-messaging.md)
- [ ] **Must · S/M/L** — Check the name for collisions in trademark registers, package registries, domains and handles, then secure the domain and the handles. Not legal advice. → [Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md) · [Brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)
- [ ] **Should · S/M/L** — Lock the positioning by T-60; everything written later depends on it. → [Master timeline](../05-launch-execution/01-master-timeline.md)

### Shareability

- [ ] **Should · S/M/L** — Decide what a user would show someone else (an output, a result, a badge, an invite) and build one such thing into the product. → [Virality and word of mouth](../01-foundations/06-virality-and-word-of-mouth-mechanics.md) · [Growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)

### Shape, date and plan

- [ ] **Must · S/M/L** — Choose the launch shape. The safe default is a quiet release in a small room first, then the loud launch. → [Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)
- [ ] **Must · S/M/L** — Choose the timeline by what you already have: twelve weeks without audience or account history, six with a beta and some standing, two if it already works for strangers. → [Master timeline](../05-launch-execution/01-master-timeline.md)
- [ ] **Must · S/M/L** — Fix T: a weekday clear of holidays and of events that will hold your audience's attention, with a day of slack after it. → [Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)
- [ ] **Must · S/M/L** — Adopt your scenario's channel stack as the baseline (all ten are listed under "Scenario add-ons"). → [Flagship scenario](../09-scenarios/01-solo-developer-open-source-tool.md)
- [ ] **Must · S/M/L** — Shortlist channels with three tests: the audience is there, you can make the piece it wants, you can be present. Keep one to three for ignition; the rest are second wave. → [Channel map](../04-channels/00-channel-map-and-prioritization.md)
- [ ] **Must · S/M/L** — Write the budget in money and in hours, and name your tier. → [Playbook](../PLAYBOOK.md)
- [ ] **Must · S/M/L** — Decide the money model before the message: free, open core, hosted, paid from day one, sponsorship or services. It shapes the licence, the pricing page and the pitch. → [Monetization models](../07-monetization-and-funding/01-monetization-models.md)
- [ ] **Should · S/M/L** — Sketch the next twelve months: which releases will be launches. → [Relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [ ] **Should · M/L** — Name one launch owner and an owner for each workstream, and keep one plan of record. → [Master timeline](../05-launch-execution/01-master-timeline.md)
- [ ] **Must · L** — Set the launch tier and line up internal sign-offs (legal, security, communications, sales, support) with dates. → [Enterprise B2B](../09-scenarios/08-enterprise-b2b-or-large-company.md)

## P1 Pre-launch (T-90 to T-1)

*Done when first value arrives in minutes, 10 to 100 real people use it, testimonials are collected, the assets are finished and every shelf is stocked.*

### Long poles: start these first, because effort cannot compress them

- [ ] **Must · S/M/L** — By T-90: take part for real, from your own account, on every platform you will ignite on. Hacker News restricts Show HN for accounts without history, and subreddits gate by account age and karma. → [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Reddit](../04-channels/launch-platforms/reddit.md)
- [ ] **Must · S/M/L** — By T-90: record each target community's self-promotion rule, posting gates and moderator contact in the tracker. → [Channel submission tracker](channel-submission-tracker.md)
- [ ] **Must · S/M/L** — T-90 to T-60: start posting about the work on X and LinkedIn; launch-day reach rides on relationships built before it. → [X](../04-channels/social/x-twitter.md) · [LinkedIn](../04-channels/social/linkedin.md)
- [ ] **Must · S/M/L** — By T-90: put a "notify me" or release-notes form live. → [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)
- [ ] **Must · S/M/L** — By T-45: start the beta, because quotes and numbers must exist before copy, video and pitches can cite them. → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **Must · S/M/L** — By T-30: authenticate the sending domain (SPF, DKIM, DMARC), add one-click unsubscribe, and send regularly so that the launch email is not a sudden jump in volume. → [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md)
- [ ] **Must · S/M/L** — *Apps and extensions:* start store reviews at the timeline's latest starts (Google Play closed test T-45, Chrome Web Store T-21, Apple App Store T-10) and leave room for one rejection. → [Master timeline](../05-launch-execution/01-master-timeline.md) · [Consumer mobile app](../09-scenarios/06-consumer-mobile-app.md)
- [ ] **Must · S/M/L** — *If selling:* run one real payment through checkout by T-21; first payouts lag. → [Monetization models](../07-monetization-and-funding/01-monetization-models.md)
- [ ] **Should · S/M/L** — *Open source:* apply for GitHub Sponsors by T-30; applications are reviewed before the profile goes live. → [Sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [ ] **Should · S/M/L** — By T-30: get the site and docs indexed (sitemap, search console, crawlable pages); search and AI answers lag by weeks. → [SEO and content](../04-channels/amplification/seo-and-content-marketing.md) · [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [ ] **Should · S/M/L** — *If Product Hunt is in the plan:* use your own personal account, created well before, and schedule the day between T-30 and T-7. No hunter is needed. → [Product Hunt](../04-channels/launch-platforms/product-hunt.md)
- [ ] **Should · M/L** — T-45 to T-30: book sponsored newsletter, podcast and creator slots; they fill ahead. → [Paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md)
- [ ] **Could · S/M/L** — Plan Lobsters only if you are already an invited member with history; otherwise leave it out. → [Lobsters and tech aggregators](../04-channels/launch-platforms/lobsters-and-tech-aggregators.md)

### Product truth and time-to-first-value

- [ ] **Must · S/M/L** — Define first value as one observable event ("first flaky test explained") and name the activation moment that predicts a return visit. → [Readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md) · [Activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)
- [ ] **Must · S/M/L** — Run the stopwatch test: a stranger, a clean machine or fresh account, the public URL, no help. Record the time and every stumble, and repeat after each fix. → [Readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **Must · S/M/L** — Cut the path to one command or one click, and move sign-up, payment details and configuration behind the first result wherever you can. → [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [ ] **Must · S/M/L** — Fix the three worst frictions your beta users hit before any new feature. → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **Must · S/M/L** — Test every install method and platform you advertise in a clean environment, and stop advertising the ones you cannot test. → [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)
- [ ] **Must · S/M/L** — Make failures actionable: each error says what to do next, and a troubleshooting page covers the common ones. → [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [ ] **Should · S/M/L** — Offer a path with no install and no account: a playground, a hosted demo, sample data or a one-off run command. → [Readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **Should · S/M/L** — Polish the first run: sensible defaults, a sample project, empty states that say what to do. → [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [ ] **Must · S/M/L** — Cut a tagged, versioned release with a changelog; a launch should not point at an unreleased branch. → [Repository and README](../03-assets/03-github-repo-and-readme.md)
- [ ] **Should · S/M/L** — Run a security pass: secrets scan, dependency audit, safe defaults, a security contact. → [Repository and README](../03-assets/03-github-repo-and-readme.md)
- [ ] **Must · S/M/L** — *Hosted and AI products:* set per-user limits, a spending cap, a queue and an honest "at capacity" state. → [AI product, model or agent](../09-scenarios/04-ai-product-model-or-agent.md)
- [ ] **Must · S/M/L** — Lock the launch scope at T-21: what is in, what is cut, what is "next". → [Master timeline](../05-launch-execution/01-master-timeline.md)

### Beta users, proof and message testing

- [ ] **Must · S/M/L** — Recruit 10 to 100 real users by hand, with personal messages to people in the beachhead. → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **Must · S/M/L** — Watch at least five of them use it without helping, and log where they stop. → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **Must · S/M/L** — Collect proof with written permission: two or three named quotes, one before-and-after number or benchmark, one short story of real use. → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **Should · S/M/L** — Publish the method and data behind any benchmark so that others can reproduce it, and claim only what you can show. → [Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [ ] **Should · S/M/L** — Find the 5 to 15 champions who like it enough to be around on the day. → [Supporter and relationship mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md)
- [ ] **Should · S/M/L** — Test two or three titles and headlines in small rooms and keep the one strangers repeat back. → [Validation and message testing](../02-pre-launch/05-validation-and-message-testing.md)
- [ ] **Should · S/M/L** — Open a "who is using this?" thread or page so that proof keeps arriving. → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **Should M/L · Could S** — Sign design partners or lighthouse customers who will go on record, with logo permission in writing. → [VC-backed startup](../09-scenarios/03-vc-backed-startup.md)

### Assets

- [ ] **Must · S/M/L** — Keep one inventory of every asset with its owner, status and where it is used. → [Launch content inventory](../03-assets/06-launch-content-inventory.md)
- [ ] **Must · S/M/L** — README: one-liner, demo, install, quickstart, why it exists, how it compares, project status, licence. → [Repository and README](../03-assets/03-github-repo-and-readme.md) · [README template](../11-templates/readme-template.md)
- [ ] **Must · S/M/L** — Repository hygiene: description, topics, social preview image, licence, contribution guide, code of conduct, issue and pull-request templates, security policy, releases, starter issues. → [Repository and README](../03-assets/03-github-repo-and-readme.md)
- [ ] **Must · S/M/L** — Landing page: the one-liner as headline, the demo above the fold, proof, one primary action, email capture; fast, clean on mobile, on static hosting or a CDN. → [Website and landing page](../03-assets/01-website-and-landing-page.md) · [Landing page copy](../11-templates/landing-page-copy.md)
- [ ] **Must · S/M/L** — Demo: a 30-second GIF or recording and a 30 to 90 second video that shows the result in the first seconds, with captions. → [Video and demos](../03-assets/02-launch-video-and-demos.md) · [Video script](../11-templates/launch-video-script.md)
- [ ] **Must · S/M/L** — Quickstart that reaches first value in minutes, plus install, concepts, common errors and FAQ. → [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [ ] **Must · S/M/L** — Launch post on your own domain: the story, how it works, proof, what is next, one action. → [Launch blog post template](../11-templates/launch-blog-post.md) · [Developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md)
- [ ] **Must · S/M/L** — Written answers to the five to ten objections you can predict: why not X, security, licence, price, "is it maintained?". → [Launch content inventory](../03-assets/06-launch-content-inventory.md)
- [ ] **Should · S/M/L** — Social card images for site, repository and post; check the link preview on each platform before the day. → [Brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)
- [ ] **Should · S/M/L** — Brand basics: name, logo, colours, favicon, matching handles. → [Brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)
- [ ] **Must L · Should M · Could S** — Press kit: one-paragraph description, founder biography, logos, screenshots, video link, fact sheet, contact. → [Brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)
- [ ] **Should · S/M/L** — A searchable tutorial video beside the short demo. → [YouTube](../04-channels/social/youtube.md)
- [ ] **Could · S/M/L** — A vertical cut of the demo for short-form video, if the product is visual or consumer. → [Short-form video](../04-channels/social/short-form-video.md)
- [ ] **Could · M/L** — A produced launch film and customer stories. → [Video and demos](../03-assets/02-launch-video-and-demos.md)
- [ ] **Should · S/M/L** — Draft comparison and "alternative to" pages. → [SEO and content](../04-channels/amplification/seo-and-content-marketing.md)
- [ ] **Should · S/M/L** — State the same clear facts (what it is, who it is for, how to install it, licence, price) on the site, README, docs and listings, in crawlable text. → [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [ ] **Should · S/M/L** — Draft the follow-up pieces for T+1 to T+14 now: how it works inside, a benchmark, lessons. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)

### One native piece per room

Draft from the templates. Never paste one announcement everywhere.

- [ ] **Must · S/M/L** — Start from the template index and draft only for the channels in your plan. → [Templates](../11-templates/README.md)
- [ ] **Must · S/M/L** — *Hacker News:* a plain title, a link to something people can try, and your first comment, all in your own words; generated or AI-edited text is not accepted there. → [Show HN template](../11-templates/show-hn-post.md) · [Hacker News](../04-channels/launch-platforms/hacker-news.md)
- [ ] **Should · S/M/L** — *Product Hunt:* tagline, description, gallery, maker comment, plan for the day. → [Product Hunt kit](../11-templates/product-hunt-kit.md)
- [ ] **Must · S/M/L** — *Reddit and forums:* one post per community, in its voice and inside its rules. → [Reddit post templates](../11-templates/reddit-posts.md)
- [ ] **Must · S/M/L** — *X:* a thread with native video. → [X thread template](../11-templates/x-launch-thread.md)
- [ ] **Should · S/M/L** — *LinkedIn:* a post written for colleagues, employers and buyers. → [LinkedIn post template](../11-templates/linkedin-launch-post.md)
- [ ] **Must · S/M/L** — *Email:* the launch sequence, from the note before the day to the follow-up after it. → [Launch email sequence](../11-templates/launch-email-sequence.md)
- [ ] **Should · S/M/L** — *Editors and creators:* two-line pitches with early access. → [Outreach template](../11-templates/influencer-and-newsletter-outreach.md)
- [ ] **Must L · Should M · Could S** — *Press:* a journalist pitch and, if needed, a press release. → [Press release and journalist pitch](../11-templates/press-release-and-journalist-pitch.md)
- [ ] **Must · S/M/L** — *Supporters:* messages that ask for a look and honest feedback, never for votes. → [Supporter mobilization messages](../11-templates/supporter-mobilization-messages.md)
- [ ] **Could · S/M/L** — *Sponsors and investors:* a one-page pitch, ready for when they reply. → [Sponsor and investor pitch](../11-templates/sponsor-and-investor-pitch.md)
- [ ] **Must · S/M/L** — Lock all copy at T-3, proofread by a second person and staged in one file. → [Master timeline](../05-launch-execution/01-master-timeline.md)

### Audience and allies

- [ ] **Should · S/M/L** — Post progress in public on a steady rhythm (weekly is enough): the problem, demos, lessons. → [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)
- [ ] **Must · S/M/L** — Build the allies list: beta users, peers, maintainers of neighbouring projects, editors, creators, journalists, possible partners. One row each: relationship, ask, status. → [Supporter and relationship mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md)
- [ ] **Must · S/M/L** — Brief supporters with asks every platform allows: look, try it, tell me what breaks. → [Supporter mobilization messages](../11-templates/supporter-mobilization-messages.md) · [Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [ ] **Should · S/M/L** — Run a waitlist only where there is a real constraint. A waitlist is not a launch, and it is off topic as a Show HN. → [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md) · [Hacker News](../04-channels/launch-platforms/hacker-news.md)
- [ ] **Should · S/M/L** — Choose and set up the community home (Discussions, Discord or a forum) with rules, a welcome and someone answering. → [Discord, Slack and Telegram](../04-channels/social/discord-slack-telegram-communities.md) · [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)
- [ ] **Should · S/M/L** — Join three to five existing chat communities in the niche and learn where and when showcases are allowed. → [Discord, Slack and Telegram](../04-channels/social/discord-slack-telegram-communities.md)
- [ ] **Could · S/M/L** — Set up a profile and take part in maker and indie communities. → [Maker and indie communities](../04-channels/launch-platforms/maker-and-indie-communities.md)
- [ ] **Could · S/M/L** — Be present on Bluesky, Mastodon or Threads if your audience is. → [Bluesky, Mastodon and Threads](../04-channels/social/bluesky-mastodon-threads.md)
- [ ] **Should · M/L** — Brief employees and investors on what to post and when, with their affiliation disclosed. → [LinkedIn](../04-channels/social/linkedin.md)
- [ ] **Must · S/M/L** — T-7 to T-1: tell supporters the date and what you would value. → [Supporter and relationship mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md)

### Channels: stock every shelf, prepare every room

- [ ] **Must · S/M/L** — Publish to every registry, package manager, marketplace and store your users search, with complete metadata: the one-liner as description, keywords, links, licence. → [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)
- [ ] **Must · S/M/L** — Reserve the project name on registries and social platforms early. → [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)
- [ ] **Must · S/M/L** — *GitHub projects:* set description, topics and social preview, and learn what Trending rewards. Never buy stars. → [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md)
- [ ] **Must · S/M/L** — Fill the tracker: for each venue, its fit, rule note, native piece, owner, date and time, status. → [Channel submission tracker](channel-submission-tracker.md)
- [ ] **Must · S/M/L** — Fix the ignition sequence: which spike channel on which day. Solo: one per day. Product Hunt gets its own day. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Should · S/M/L** — Keep a backup ignition channel ready in case the first is down or closed to you. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Should · S/M/L** — Write the second-wave schedule for T+1 to T+30 before launch. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [ ] **Should · S/M/L** — Shortlist directories and listing sites and prepare one batch submission for after T0. → [Launch directories](../04-channels/launch-platforms/launch-directories-and-listing-sites.md)
- [ ] **Should · S/M/L** — Find the curated lists that fit and note each one's entry criteria; many want project history. → [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md)
- [ ] **Should · S/M/L** — Plan cross-posts of the launch post with the canonical link pointing home. → [Developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md)
- [ ] **Could · S/M/L** — Pick one or two regional or non-English communities and a local helper. → [Global and regional channels](../04-channels/international/global-and-regional-channels.md)

### Amplifiers: editors, creators, press, partners, paid

- [ ] **Should · S/M/L** — T-14 to T-8: send newsletter editors a two-line pitch with early access. → [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md)
- [ ] **Should · S/M/L** — T-14 to T-8: give three to ten creators who cover the niche early access. Anything paid or gifted is disclosed. → [Influencers and creators](../04-channels/amplification/influencers-and-creators.md)
- [ ] **Must L · Should M · Could S** — Press: find the hook (data, a milestone, funding, a trend), build the media list, decide embargo or exclusive, pre-brief by T-14. → [Press and media relations](../04-channels/amplification/press-and-media-relations.md)
- [ ] **Could · S/M/L** — Pitch five to ten podcasts early; recorded shows publish weeks later. → [Podcasts and interviews](../04-channels/amplification/podcasts-and-interviews.md)
- [ ] **Could · S/M/L** — Submit a meetup or conference talk, or plan a live demo. → [Events, conferences and talks](../04-channels/amplification/events-conferences-and-talks.md)
- [ ] **Should · S/M/L** — Ship one integration with a tool your users already have, and agree a co-marketing ask with its maker. → [Partnerships, integrations and co-marketing](../04-channels/amplification/partnerships-integrations-and-comarketing.md)
- [ ] **Could · M/L** — Plan paid promotion with a budget cap and a stop rule, to start only after the page converts. → [Paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md)
- [ ] **Should · L** — Brief analysts and prepare reference customers. → [Enterprise B2B](../09-scenarios/08-enterprise-b2b-or-large-company.md)

### Operations, trust and legal

- [ ] **Must · S/M/L** — Serve the site and docs from static hosting or a CDN. → [Readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **Should · S/M/L** — Load-test hosted parts at a multiple of expected peak: size for tens of thousands of visitors in a day and plan for almost none. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Turn on uptime and error alerts that reach your phone. → [Readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **Must · S/M/L** — Rehearse a hotfix: you can ship a patch release within the hour and roll back to a known-good one. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Write the incident plan: severity levels, who decides, where status is posted, message templates. → [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)
- [ ] **Must · S/M/L** — Decide where support happens (issues, Discussions, email) and show it everywhere. → [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)
- [ ] **Must · S/M/L** — Write the run-of-show (time, action, owner, link) and open a launch log. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Secure the accounts: two-factor on registrar, DNS, hosting, code host, registries and social; recovery codes at hand; publish tokens scoped. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Clear the legal and trust basics: licence, ownership of code and assets, third-party licence compliance, privacy note, terms if you take data or money. Not legal advice. → [Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [ ] **Must · S/M/L** — Make email lawful: consent, sender identity, a working unsubscribe. → [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md) · [Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [ ] **Must · S/M/L** — Disclose every material connection in an endorsement: payment, free product, employment, investment. → [Ethics, law and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [ ] **Must · S/M/L** — Clear T0 and lighten T+1 to T+3; block three to four uninterrupted hours from ignition. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Should · M/L** — Assign the day's roles: one person per channel, one on fixes, one on numbers, one war room. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · L** — Launch internally first: sales enablement, support training, FAQ, pricing and legal approvals. → [Enterprise B2B](../09-scenarios/08-enterprise-b2b-or-large-company.md)
- [ ] **Should · S/M/L** — Protect the maker: sleep, meals, a stop time. You are the one who runs the second launch. → [Anti-patterns and myths](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md)

### Measurement

- [ ] **Must · S/M/L** — Install analytics on the site and docs, with consent where the law requires it. → [Analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md)
- [ ] **Must · S/M/L** — Make one tagged link per channel and per post, and keep them in one sheet. → [Analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md)
- [ ] **Must · S/M/L** — Track the funnel: visit, sign-up or install, first value, return. → [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [ ] **Should · S/M/L** — Ask "how did you hear about us?" at sign-up or first run. → [Analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md)
- [ ] **Must · S/M/L** — Archive platform statistics daily (repository traffic and referrers, registry downloads, store data); platforms keep them only briefly. → [Analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md) · [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md)
- [ ] **Should · S/M/L** — Record a baseline week before launch. → [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [ ] **Should · S/M/L** — Book the retros for T+7 and T+30. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)

### Money and benefit

- [ ] **Must · S/M/L** — Put the minimum money path live before the traffic: a sponsor link or a pricing or "team plan interest" page, a way to learn who uses it at work, and an updates list. → [Monetization models](../07-monetization-and-funding/01-monetization-models.md) · [Sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [ ] **Must · S/M/L** — *If selling:* pricing page, checkout tested with a real payment, receipts, refund policy, tax handling. Not tax advice. → [Monetization models](../07-monetization-and-funding/01-monetization-models.md)
- [ ] **Should · S/M/L** — *If selling:* decide the launch offer and its end date. → [Indie SaaS](../09-scenarios/02-indie-saas-or-bootstrapped-product.md)
- [ ] **Should · S/M/L** — *Open source:* write sponsor tiers with concrete benefits. → [Sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md) · [Sponsor and investor pitch](../11-templates/sponsor-and-investor-pitch.md)
- [ ] **Could · S/M/L** — List the grant programmes that fit, with their deadlines. → [Sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [ ] **Could · S/M/L** — Apply to accelerators and credit programmes whose credits cut your launch costs. → [Accelerators, programs and credits](../07-monetization-and-funding/04-accelerators-programs-and-credits.md)
- [ ] **Should M/L · Could S** — Investor readiness: a metrics page, a short narrative, an updates list. Before you announce a round, check the rules on public solicitation where you are. Not legal advice. → [Fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)
- [ ] **Should · S/M/L** — Bring your profile, biography and personal site up to date, and plan a write-up and a talk proposal. → [Reputation, career and ecosystem capital](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md)
- [ ] **Must · S/M/L** — Set up one list for leads (companies, editors, investors, contributors) and decide who replies within 24 hours. → [Converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)

### Final two weeks: score, rehearse, freeze

- [ ] **Must · S/M/L** — T-14 to T-8: run the readiness scorecard and decide go, delay or no-go. → [Launch readiness scorecard](launch-readiness-scorecard.md)
- [ ] **Should · S/M/L** — T-14 to T-8: release quietly in one small room and fix what it shows. → [Launch types, timing and cadence](../01-foundations/07-launch-types-timing-and-cadence.md)
- [ ] **Must · S/M/L** — T-7: freeze features; fixes only from here. → [Master timeline](../05-launch-execution/01-master-timeline.md)
- [ ] **Must · S/M/L** — T-7 to T-3: clean-machine install on every platform, link check, preview check, capture-form test. → [Readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **Should · S/M/L** — T-5: dry-run the day from the run-of-show, including a practice hotfix. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — T-1: run go/no-go 1 on the launch-day checklist, lock everything, sleep. → [Launch-day checklist](launch-day-checklist.md)

## P2 Launch (T0 to T+7)

*Done when the spike channels have fired, every comment is answered and capture is working.*

### T0: launch day

- [ ] **Must · S/M/L** — Work from the one-page checklist; the hour-by-hour detail and the time-zone table are in the runbook. → [Launch-day checklist](launch-day-checklist.md) · [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Run go/no-go at T-1 and again 30 minutes before ignition; slip 24 hours if any line is false. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Ignite: the maker posts one native piece per spike channel, by hand. Solo: one channel today. Team: up to three, with one owner per thread. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Ask nobody for votes. On Hacker News ask nobody for comments and do not pass the thread link around; on Product Hunt you may share the link and ask for feedback. → [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Product Hunt](../04-channels/launch-platforms/product-hunt.md)
- [ ] **Must · S/M/L** — Stay in the threads: answer every comment yourself, concede fair criticism, ship fixes (never features) and say what you fixed. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Tell your own audience, pointing at your own URL: launch post, email, X thread, LinkedIn post, personal notes to allies. → [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md)
- [ ] **Should · S/M/L** — Post in the two or three communities where you have standing, spaced out, each in its own words. → [Reddit](../04-channels/launch-platforms/reddit.md) · [Discord, Slack and Telegram](../04-channels/social/discord-slack-telegram-communities.md)
- [ ] **Should · S/M/L** — Pass milestones on, as they happen, to followers and to the editors and creators you pitched. → [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md)
- [ ] **Must · S/M/L** — Capture: one next step per post into something you own, and every lead logged. → [Converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [ ] **Must · S/M/L** — If it breaks or stays quiet, follow the recovery plan; do not delete and repost. → [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)
- [ ] **Must · S/M/L** — Close the day: thanks, log, screenshots, statistics exported, tomorrow's posts queued. → [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)

### T+1 to T+7: launch week

- [ ] **Must · S/M/L** — Publish a thank-you with honest results and what comes next. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [ ] **Must · S/M/L** — Answer every lead within 24 hours. → [Converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [ ] **Must · S/M/L** — Release again within the week (the fixes and the most-asked request) and tell the people who asked. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [ ] **Must · S/M/L** — Compare the funnel with your targets every day and fix the weakest step: views, clicks, installs, return. → [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md) · [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md)
- [ ] **Should · S/M/L** — Fire the next spike channel on its own day. A Product Hunt day starts just after midnight Pacific; attend all of it. → [Product Hunt](../04-channels/launch-platforms/product-hunt.md) · [Product Hunt kit](../11-templates/product-hunt-kit.md)
- [ ] **Should · S/M/L** — Post in the remaining communities one at a time, each with its own piece. → [Reddit](../04-channels/launch-platforms/reddit.md)
- [ ] **Should · S/M/L** — Send editors the result as the hook. → [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md)
- [ ] **Should · S/M/L** — Cross-post the launch post with a canonical link home. → [Developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md)
- [ ] **Should · S/M/L** — Submit the directory batch and record each entry in the tracker. → [Launch directories](../04-channels/launch-platforms/launch-directories-and-listing-sites.md) · [Channel submission tracker](channel-submission-tracker.md)
- [ ] **Should · S/M/L** — Triage daily: label issues, pin known problems, turn repeated questions into docs. → [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [ ] **Should · S/M/L** — Welcome new members and review first contributions fast. → [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)
- [ ] **Could · S/M/L** — Share the story and the numbers in maker communities, on Bluesky, Mastodon and Threads, and in regional communities. → [Maker and indie communities](../04-channels/launch-platforms/maker-and-indie-communities.md) · [Bluesky, Mastodon and Threads](../04-channels/social/bluesky-mastodon-threads.md) · [Global and regional channels](../04-channels/international/global-and-regional-channels.md)
- [ ] **Should · M/L** — Follow up with press, creators and partners using milestone data. → [Press and media relations](../04-channels/amplification/press-and-media-relations.md)
- [ ] **Could · M/L** — Put budget behind the best organic post, only if the funnel converts. → [Paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md)
- [ ] **Must · S/M/L** — T+7: short retro: numbers against targets, the bottleneck term, three changes for the next three weeks. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [ ] **Must · S/M/L** — Take one full day off this week. → [Anti-patterns and myths](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md)

## P3 Sustain (T+8 to T+30)

*Done when newsletters, lists, podcasts and follow-up posts are out, the top issues are fixed and the retro is written.*

- [ ] **Must · S/M/L** — Fix activation: find where new users stop before first value and fix the top three points. → [Activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)
- [ ] **Must · S/M/L** — Talk to five to ten new users and five who left, and keep their words. → [Activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)
- [ ] **Should · S/M/L** — Publish a follow-up with a new angle roughly weekly: how it works inside, a benchmark, lessons, the launch numbers. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [ ] **Should · S/M/L** — Submit to curated lists once you meet each list's criteria. → [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md)
- [ ] **Should · S/M/L** — Pitch podcasts and a second round of newsletters with the result as the hook. → [Podcasts and interviews](../04-channels/amplification/podcasts-and-interviews.md) · [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md)
- [ ] **Should · S/M/L** — Publish comparison and "alternative to" pages, and a docs page for each question the threads raised. → [SEO and content](../04-channels/amplification/seo-and-content-marketing.md)
- [ ] **Should · S/M/L** — Ask the main AI assistants the questions your users ask, note what they say about you, and correct the facts at their sources. → [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [ ] **Should · S/M/L** — Publish the tutorial video under a title people search for. → [YouTube](../04-channels/social/youtube.md)
- [ ] **Should · S/M/L** — Refresh the proof on the site and README: new quotes, adopters, numbers, "as featured in". → [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [ ] **Should · S/M/L** — Send release notes to the new subscribers, and email only people who opted in. → [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md)
- [ ] **Should · S/M/L** — Give the community a contribution path: guide, starter issues, fast review, a regular update. → [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)
- [ ] **Should · S/M/L** — Make the first money asks where proof exists: companies that visibly depend on you, team-plan interest, first customers. → [Monetization models](../07-monetization-and-funding/01-monetization-models.md) · [Sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [ ] **Could · S/M/L** — Apply for grants on each programme's calendar. → [Sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [ ] **Should M/L · Could S** — Send investors an update with the launch metrics; if you are raising, do it while momentum is visible. → [Fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)
- [ ] **Should · S/M/L** — Approach integration partners with usage evidence. → [Partnerships, integrations and co-marketing](../04-channels/amplification/partnerships-integrations-and-comarketing.md)
- [ ] **Should · S/M/L** — Write up the launch on your own site, propose a talk and update your profiles. → [Reputation, career and ecosystem capital](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md) · [Events, conferences and talks](../04-channels/amplification/events-conferences-and-talks.md)
- [ ] **Must · S/M/L** — T+30: full retro: targets against actuals for each channel, hours and money spent, what to repeat and what to stop. → [Launch week and first 30 days](../05-launch-execution/03-launch-week-and-first-30-days.md) · [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [ ] **Must · S/M/L** — Bring the tracker up to date and archive screenshots and data. → [Channel submission tracker](channel-submission-tracker.md)
- [ ] **Must · S/M/L** — If it was quiet, diagnose before you retry: reach, resonance, conversion, product truth or referral. → [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md) · [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)
- [ ] **Must · S/M/L** — Set the date and the theme of the next launch. → [Relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)

## P4 Compound (T+31 onward)

*Done when evergreen assets are live, one loop is running and the next launch has a date. This phase repeats.*

- [ ] **Must · S/M/L** — Keep the docs answering real searches: one page per use case, framework or integration, and a quickstart that is always current. → [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md) · [SEO and content](../04-channels/amplification/seo-and-content-marketing.md)
- [ ] **Should · S/M/L** — Review search queries monthly and add the pages they ask for. → [SEO and content](../04-channels/amplification/seo-and-content-marketing.md)
- [ ] **Should · S/M/L** — Keep the facts consistent across independent sources and re-check AI answers each quarter. → [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [ ] **Should · S/M/L** — Update every registry and marketplace listing with each release. → [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)
- [ ] **Should · S/M/L** — Build an evergreen video library and record any talk you give. → [YouTube](../04-channels/social/youtube.md)
- [ ] **Must · S/M/L** — Run and measure one growth loop inside the product: shareable output, badge, template gallery, integration or invite. → [Growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md) · [Virality and word of mouth](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)
- [ ] **Should · S/M/L** — Add integrations and extension points for the tools your users already have, and list in partner marketplaces. → [Partnerships, integrations and co-marketing](../04-channels/amplification/partnerships-integrations-and-comarketing.md)
- [ ] **Must · S/M/L** — Review activation and retention by cohort monthly, and route support questions into the roadmap. → [Activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)
- [ ] **Should · S/M/L** — Send release notes on a steady rhythm. → [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md)
- [ ] **Should · S/M/L** — Build the contributor ladder: starter issues, fast review, recognition, shared maintenance. → [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)
- [ ] **Should · S/M/L** — Pursue the chosen money path with proof in hand: paid tier, sponsors, services, grants. → [Monetization models](../07-monetization-and-funding/01-monetization-models.md) · [Sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [ ] **Could · S/M/L** — Raise, or apply to an accelerator, when growth, retention and notable adopters make the case; treat a funding announcement as a launch of its own. → [Fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md) · [Accelerators, programs and credits](../07-monetization-and-funding/04-accelerators-programs-and-credits.md)
- [ ] **Should · S/M/L** — Turn the work into standing: talks, write-ups, roles in the ecosystem. → [Reputation, career and ecosystem capital](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md)
- [ ] **Must · S/M/L** — Treat every major release as a launch and rerun this checklist from P1 on a two-to-six-week scale. → [Relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [ ] **Should · S/M/L** — Group features into a launch week once or twice a year, one announcement a day. → [Relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [ ] **Must · S/M/L** — Before any repost or relaunch, read the platform's current rule on it. → [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Product Hunt](../04-channels/launch-platforms/product-hunt.md)
- [ ] **Could · M/L** — Scale paid channels only where payback is measured. → [Paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md)
- [ ] **Could · S/M/L** — Localise the docs and work regional communities where usage shows demand. → [Global and regional channels](../04-channels/international/global-and-regional-channels.md)
- [ ] **Could · S/M/L** — Speak, sponsor or host: conferences, meetups, your own event. → [Events, conferences and talks](../04-channels/amplification/events-conferences-and-talks.md)
- [ ] **Could · S/M/L** — Pitch press and creators again when there is something new: data, a milestone, funding. → [Press and media relations](../04-channels/amplification/press-and-media-relations.md) · [Influencers and creators](../04-channels/amplification/influencers-and-creators.md)
- [ ] **Should · S/M/L** — Each quarter, re-score the Launch Equation, pick the weakest term and review progress against O1 to O10. → [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md) · [Objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md)

## Scenario add-ons

Tick the line for your scenario in P0 and treat its file as the override for channel priorities. Each line names what that scenario adds to the list above.

- [ ] **Must · S/M/L** — *Solo open-source tool:* the repository is the landing page; "watch releases" and the release-notes list are the capture; the sponsor file is in place. → [Solo developer, open-source tool](../09-scenarios/01-solo-developer-open-source-tool.md)
- [ ] **Must · S/M/L** — *Indie SaaS:* checkout live and tested, launch offer set, Product Hunt and directories planned, revenue tracked from day one. → [Indie SaaS or bootstrapped product](../09-scenarios/02-indie-saas-or-bootstrapped-product.md)
- [ ] **Must · M/L** — *VC-backed startup:* embargoed press, a launch week, a hiring page, and the funding announcement planned as a second launch. → [VC-backed startup](../09-scenarios/03-vc-backed-startup.md)
- [ ] **Must · S/M/L** — *AI product, model or agent:* a live demo that survives load, cost caps, stated limitations, an evaluation others can reproduce, listings on the model hubs your users search. → [AI product, model or agent](../09-scenarios/04-ai-product-model-or-agent.md)
- [ ] **Must · S/M/L** — *Research:* check venue embargo and patent timing before any public disclosure; release preprint, project page and code together; accuracy over hype. Not legal advice. → [Research breakthrough or paper](../09-scenarios/05-research-breakthrough-or-paper.md)
- [ ] **Must · S/M/L** — *Consumer mobile app:* complete store listing, review submitted with slack, rating prompt after the value moment and never incentivised, a referral loop. → [Consumer mobile app](../09-scenarios/06-consumer-mobile-app.md)
- [ ] **Must · S/M/L** — *Hardware:* build the pre-launch list before the campaign opens; a working prototype on video; review units out weeks ahead; honest ship dates and a fulfilment plan. → [Hardware or physical product](../09-scenarios/07-hardware-or-physical-product.md)
- [ ] **Must · L** — *Enterprise B2B:* internal launch first, lighthouse customers on record, analyst briefings, sales enablement, launch tiering. → [Enterprise B2B or large company](../09-scenarios/08-enterprise-b2b-or-large-company.md)
- [ ] **Must · S/M/L** — *Book, course or content:* a pre-order page, a launch team with advance copies, a podcast tour booked early, email as the main channel. → [Creator content, book or course](../09-scenarios/09-creator-content-book-or-course.md)
- [ ] **Must · S/M/L** — *Games:* a store page up early to collect wishlists, a playable demo, festivals, keys to streamers before release. → [Games](../09-scenarios/10-games.md)

## Related

- [Launch-day checklist](launch-day-checklist.md): T0 on one page.
- [Launch readiness scorecard](launch-readiness-scorecard.md): the go, delay or no-go decision at T-14 to T-8.
- [Channel submission tracker](channel-submission-tracker.md): every venue, with status columns.
- [Master timeline](../05-launch-execution/01-master-timeline.md): the same work laid out by date and workstream.
- [Templates](../11-templates/README.md): the copy for every channel piece named above.
- [README](../README.md): the full index of this knowledge base.

## Sources and verification

This file was written from the author's knowledge and from files already in this repository, without web verification (2026-11-28).

**Repository files it relies on**

- [Playbook](../PLAYBOOK.md): the phases and their "done when" lines (section 4), the method (section 5), the timeline (section 7), tiers (section 11) and the 20-step minimum launch (section 15).
- [Master timeline](../05-launch-execution/01-master-timeline.md): every latest-start date, the lock order (positioning T-60, scope T-21, code T-7, copy T-3) and the long poles: account history, store reviews, email reputation, payouts, sponsor review.
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md): the two go/no-go points, staging by hand, sizing for load and the rule against soliciting or cross-linking.
- [Hacker News](../04-channels/launch-platforms/hacker-news.md) and [Product Hunt](../04-channels/launch-platforms/product-hunt.md): the rules on votes, comments, accounts, generated text and scheduling.

**Canonical references named in the text**

- [Show HN guidelines](https://news.ycombinator.com/showhn.html) and the [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html), as cited in the playbook.
- Product Hunt's launch guide in its help centre, each app store's review guidelines, each subreddit's own rules page, and your email provider's sender requirements. Read them on the official sites; no deep links are given here.

**Verify before relying on them**

- Every platform rule summarised in an item: Show HN eligibility and the restriction on accounts without history, the bans on asking for votes (and, on Hacker News, comments), Product Hunt's scheduling window and self-hunting, Lobsters' invitation and self-promotion rules. Platforms change these without notice; read the channel file and then the platform's own page in the week you launch.
- Lead times (Google Play closed test, Chrome Web Store and App Store review, first payouts, GitHub Sponsors review, email authentication requirements) are repeated from the master timeline and were not re-checked for this file.
- Numeric ranges without a source (10 to 100 beta users, 5 to 15 champions, three to ten creators, five to ten podcasts, a 24-hour reply to leads, the short-plan rule) are heuristics.
- Legal, tax and securities items are prompts to check, not professional advice.
