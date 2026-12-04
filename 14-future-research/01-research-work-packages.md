# Research Work Packages

> The research that was paused on 28 November 2026, packaged so that it can be resumed. Thirty packages cover every file that was written from the author's knowledge instead of from web research. Each package is a brief for one researcher, human or agent. The current status of every file is in [03-status-and-claims-by-file.md](03-status-and-claims-by-file.md), which is generated.

## How to use this page

1. Take packages in priority order: Priority 1 first, and top to bottom inside a priority.
2. For each file in a package, begin with the claims its author listed for checking. They are collected in [03-status-and-claims-by-file.md](03-status-and-claims-by-file.md).
3. Follow the method in [04-method-tools-and-lessons.md](04-method-tools-and-lessons.md). To run packages with research agents, pass each package's workflow task to `tools/research_workflow.py`.
4. A file is done when its header says `Last researched`. The status page moves it out of the backlog the next time `tools/build_research_status.py` runs.

## Definition of done, for every package

- Every rule, price, limit, number, date and quotation carries a link to its source where it is stated, and the source is a page that was opened, not a search summary.
- Platform rules come from the platform's own pages. Where a page could not be read, the file says so and labels the claim `(unverified)`.
- Volatile facts are dated. What rests on judgment is labelled `(heuristic)` or `(inference)`.
- The header's "Evidence basis" entry is replaced by `**Last researched:** YYYY-MM-DD`, and the last section is `## Sources`.
- `python3 tools/check_kb.py <file>` reports no errors, and `tools/build_sources.py` and `tools/build_research_status.py` have been run.

## Standing instructions by file type

The briefs below are written to the researcher. These instructions apply to every package of the type named, and are not repeated in each brief.

- **Canonical channel file.** Canonical: every other file defers to yours on these topics, so accuracy beats volume. Follow the channel-file skeleton in [STRUCTURE.md](../STRUCTURE.md), section 4.2.
- **Scenario.** Follow the scenario skeleton at 2,500-4,000 words per file, each with a short worked example invented for that domain and labelled fictional; verify domain mechanics from primary sources.
- **Case studies.** Write 8-12 cases per file following the case-study skeleton, each mapped to the Launch Equation and the seven allocators and each stating the creator's starting advantages (existing audience, funding, employer or parent company, timing). Prefer the creators' own write-ups and post-mortems, original launch threads, reputable reporting and primary data; include 2024-2026 launches; source every number and date where it is stated; be honest about luck and survivorship; end each case with what a reader can copy or avoid.
- **Templates.** Follow the template skeleton in STRUCTURE.md section 4.2. Before writing each template, verify the platform's current rules and limits from official sources and cite the rule source in 'Rules in 60 seconds'. Write copy a sceptical expert would respect: plain, specific, concrete numbers, no hype words, no emoji walls. Every worked example must be consistent with the running example and must never present fictional numbers or testimonials as real: mark invented figures as example values. Include at least one variation for a non-developer product.
- **Depends on channel files.** The files under `04-channels/` are the authority for platform rules, timing and mechanics. Verify any platform fact you restate, link the channel file, and report conflicts you cannot resolve.

## Priority 1: rules, law and numbers

An error here can get a launch penalised, break the law or mislead with a false figure. Do these first.

### RP-01 · Why launches fail, platform rules and the law

- [`13-risks-ethics-anti-patterns/01-why-launches-fail.md`](../13-risks-ethics-anti-patterns/01-why-launches-fail.md)
- [`13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md`](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [`13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md`](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md)

**Priority:** P1 · **Slice:** K2 · **Workflow task:** `K2b` · **Type:** depends on channel files

**Brief.** 01: a failure taxonomy mapped to the Launch Equation, sourced base rates and causes (startup post-mortem analyses and product-launch failure research; the widely repeated claim that 80-95% of new products fail is disputed, so trace what the evidence actually supports), and diagnostics. 03: every rule from primary sources: manipulation and self-promotion rules on Hacker News, Product Hunt, Reddit, GitHub (including fake stars), X, LinkedIn and the app stores; the FTC Endorsement Guides and the FTC's 2024 rule on fake reviews and testimonials; UK and EU equivalents; CAN-SPAM, GDPR/ePrivacy and CASL for email; trademark and naming basics; open-source licence compliance; substantiating claims and benchmarks; comparative advertising; general-solicitation basics when announcing a fundraise; disclosure of AI-generated content; all flagged as not legal advice. 02: at least 25 myths and anti-patterns, each with why it is tempting, the evidence against it, and the alternative.

**Start from.** The rules pages of Hacker News, Product Hunt, Reddit, GitHub (Acceptable Use Policies), X, LinkedIn, the App Store and Google Play. The FTC Endorsement Guides and the FTC's 2024 rule on consumer reviews and testimonials. UK guidance from the CMA and the ASA. The EU Unfair Commercial Practices Directive and Digital Services Act. CAN-SPAM, GDPR and ePrivacy, and Canada's anti-spam law. CB Insights' analyses of startup post-mortems. Castellion and Markham on the myth of the new-product failure rate.

### RP-02 · Core templates: Show HN, X thread, README, Product Hunt kit, Reddit posts

- [`11-templates/show-hn-post.md`](../11-templates/show-hn-post.md)
- [`11-templates/x-launch-thread.md`](../11-templates/x-launch-thread.md)
- [`11-templates/readme-template.md`](../11-templates/readme-template.md)
- [`11-templates/product-hunt-kit.md`](../11-templates/product-hunt-kit.md)
- [`11-templates/reddit-posts.md`](../11-templates/reddit-posts.md)

**Priority:** P1 · **Slice:** K1 · **Workflow task:** `K1a` · **Type:** templates, depends on channel files

**Brief.** Verify in particular the Show HN title format and guidelines, Product Hunt's field limits (name, tagline, description, gallery, first comment) and its rule on asking for upvotes, X character and media limits, and Reddit self-promotion norms.

**Start from.** The Show HN guidelines and the Hacker News guidelines. Product Hunt's launch guide and its submission form, for field limits. The help pages of X and Reddit. The researched channel files for each platform, which these templates must agree with.

### RP-03 · Audience building, supporter mobilisation and validation

- [`02-pre-launch/02-audience-building-and-waitlists.md`](../02-pre-launch/02-audience-building-and-waitlists.md)
- [`02-pre-launch/04-supporter-and-relationship-mobilization.md`](../02-pre-launch/04-supporter-and-relationship-mobilization.md)
- [`02-pre-launch/05-validation-and-message-testing.md`](../02-pre-launch/05-validation-and-message-testing.md)

**Priority:** P1 · **Slice:** B1 · **Workflow task:** `B1b` · **Type:** depends on channel files

**Brief.** In 02 cover waitlist mechanics with sourced cases (for example Robinhood, Superhuman, Dropbox) and current waitlist tools with pricing. In 04 be precise about what each platform lets you ask supporters to do: verify the Hacker News, Product Hunt and Reddit rules from their official pages and show compliant wording. In 05 cover smoke tests, fake-door ethics, five-second tests, pricing tests (for example Van Westendorp), pre-sales, and a pre-mortem procedure with go/no-go criteria.

**Start from.** The founders' own accounts of the Robinhood, Superhuman and Dropbox waitlists. Pricing pages of waitlist and referral tools. The official rules of Hacker News, Product Hunt and Reddit on what supporters may be asked to do. Van Westendorp's price sensitivity method. Gary Klein's article on the pre-mortem.

### RP-04 · Email and SEO

- [`04-channels/amplification/email-and-owned-audience.md`](../04-channels/amplification/email-and-owned-audience.md)
- [`04-channels/amplification/seo-and-content-marketing.md`](../04-channels/amplification/seo-and-content-marketing.md)

**Priority:** P1 · **Slice:** F2 · **Workflow task:** `F2a` · **Type:** canonical channel file

**Brief.** Email: why an owned list is the highest-leverage capture asset, list building, a launch sequence, deliverability (verify the Gmail and Yahoo bulk-sender requirements, SPF, DKIM, DMARC), current email-tool free tiers and pricing, one-to-one personal outreach, in-product and community announcements, sourced benchmarks, and compliance from primary sources (CAN-SPAM, GDPR/ePrivacy, CASL; not legal advice). SEO: keyword strategy for a new product, comparison and 'alternative to' pages, programmatic SEO, docs SEO, links earned from the launch, free tools as marketing, current sourced evidence on how AI Overviews affect click-through, and realistic timelines; link to the AI-discovery file instead of duplicating it.

**Start from.** Google's and Yahoo's sender guidelines for bulk mail. The FTC's CAN-SPAM compliance guide, the GDPR and ePrivacy texts with regulator guidance, and Canada's anti-spam law pages. Pricing pages of the email tools. Google Search Central documentation. Published studies of click-through under AI Overviews.

### RP-05 · Fundraising, accelerators, credits and reputation

- [`07-monetization-and-funding/03-fundraising-and-investor-attention.md`](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)
- [`07-monetization-and-funding/04-accelerators-programs-and-credits.md`](../07-monetization-and-funding/04-accelerators-programs-and-credits.md)
- [`07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md`](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md)

**Priority:** P1 · **Slice:** H · **Workflow task:** `H2`

**Brief.** Verify status and terms as of Nov 2026 and say what changed. 03: the signals investors watch and how they find projects (including sourced indices such as the ROSS Index), inbound versus outbound, investors focused on open source and developer tools, angels, how a launch feeds a raise, announcing funding as a second launch, equity and rewards crowdfunding, non-dilutive options, and the honest case for staying bootstrapped; flag general-solicitation and securities points as not legal advice. 04: accelerators (current terms and cadence for Y Combinator and others), startup programmes and cloud or AI credits (AWS, Google, Microsoft, NVIDIA and others, current amounts), fellowships, competitions and regional public programmes. 05: indirect returns such as personal brand, job and consulting offers, speaking, recognition programmes (GitHub Stars, Google Developer Experts, Microsoft MVP), citations, acquisition interest and immigration-relevant recognition (not legal advice), with deliberate capture tactics.

**Start from.** Y Combinator's own pages for its standard deal and application dates. Runa Capital's ROSS Index. The startup programme pages of AWS, Google Cloud, Microsoft and NVIDIA. The SEC's pages on Regulation D and Regulation Crowdfunding. The programme pages of GitHub Stars, Google Developer Experts and Microsoft MVP.

### RP-06 · Case studies: open source and developer tools

- [`10-case-studies/01-open-source-and-developer-tools.md`](../10-case-studies/01-open-source-and-developer-tools.md)

**Priority:** P1 · **Slice:** J · **Workflow task:** `J1a` · **Type:** case studies

**Brief.** Candidate cases to verify and choose from: Supabase launch weeks, Cal.com, Plausible, PostHog, Bun, Astral (Ruff and uv), Zed, Ghostty, Excalidraw, Tailwind CSS, shadcn/ui, Tauri, Ollama, LangChain, AutoGPT, OpenClaw (2026), Hoppscotch, Appwrite, n8n, Coolify, Dub, Deno, and at least three solo-maintainer projects that began with no audience.

**Start from.** The founders' launch posts and retrospectives, the original Show HN and launch threads, star histories, and funding announcements. Every number and date in the draft was written from memory and needs a source.

### RP-07 · Case studies: startups and SaaS

- [`10-case-studies/02-startups-and-saas.md`](../10-case-studies/02-startups-and-saas.md)

**Priority:** P1 · **Slice:** J · **Workflow task:** `J1b` · **Type:** case studies

**Brief.** Candidate cases to verify and choose from: Dropbox (demo video and waitlist), Superhuman, Notion, Linear, Figma, Slack, Robinhood (waitlist), Loom, Stripe, Airbnb (launched repeatedly), Arc, Raycast, Cursor, Lovable, Bolt.new, Gamma, Perplexity, and at least three bootstrapped indie products with public revenue numbers.

**Start from.** Founders' own accounts in blogs, talks and interviews, company filings and funding announcements, and the public revenue pages of indie products. Every number and date in the draft was written from memory and needs a source.

### RP-08 · Case studies: AI launches

- [`10-case-studies/03-ai-launches.md`](../10-case-studies/03-ai-launches.md)

**Priority:** P1 · **Slice:** J · **Workflow task:** `J2a` · **Type:** case studies

**Brief.** Candidate cases to verify and choose from: ChatGPT (November 2022), DeepSeek R1 (January 2025), Stable Diffusion, Midjourney, GPT-4o image generation (March 2025), Sora, NotebookLM Audio Overviews, Claude Code, Manus, Devin, Llama and other open-weight releases, Suno, ElevenLabs, Google's 'Nano Banana' image model (2025), OpenClaw (2026) and other well-documented 2026 launches; include at least two from small teams or individuals.

**Start from.** The labs' launch posts, executives' public statements about user numbers, and reputable reporting. Every number and date in the draft was written from memory and needs a source.

### RP-09 · Case studies: failures, consumer, hardware and crowdfunding

- [`10-case-studies/05-failed-and-troubled-launches.md`](../10-case-studies/05-failed-and-troubled-launches.md)
- [`10-case-studies/04-consumer-hardware-and-crowdfunding.md`](../10-case-studies/04-consumer-hardware-and-crowdfunding.md)

**Priority:** P1 · **Slice:** J · **Workflow task:** `J2b` · **Type:** case studies

**Brief.** Candidate cases to verify and choose from: For 05 (failed and troubled launches; write factually and fairly, and for each diagnose which term of the Launch Equation was at zero and what a sound plan would have done differently): Humane AI Pin, Rabbit R1, Google Glass, Quibi, Juicero, Google+, Amazon Fire Phone, Coolest Cooler, Clubhouse's decay, Cyberpunk 2077, No Man's Sky (and its recovery), the Google Bard demo error, Windows Recall, the Sonos app relaunch (2024), Friend pendant, Fyre Festival. For 04 (consumer, hardware and crowdfunding): Pebble, Oculus Rift, Tesla Model 3 reservations, the 2007 iPhone keynote, Nothing, Framework Laptop, Playdate, Flipper Zero, reMarkable, Threads, BeReal, Pokemon Go, Wordle, Dollar Shave Club's launch video, Liquid Death.

**Start from.** Campaign pages on Kickstarter and Indiegogo, company post-mortems and shutdown notices, court and regulator documents, and long-form reporting from reputable outlets. Write about failures factually and fairly.

## Priority 2: volatile platform and market facts

Prices, limits, venue lists and programme terms that change within months.

### RP-10 · Launch directories and tech aggregators

- [`04-channels/launch-platforms/launch-directories-and-listing-sites.md`](../04-channels/launch-platforms/launch-directories-and-listing-sites.md)
- [`04-channels/launch-platforms/lobsters-and-tech-aggregators.md`](../04-channels/launch-platforms/lobsters-and-tech-aggregators.md)

**Priority:** P2 · **Slice:** C · **Workflow task:** `C3` · **Type:** canonical channel file

**Brief.** Directories: an assessed table of at least 40 venues (launch platforms, software review sites, open-source directories, AI-tool directories, deal sites) with URL, free or paid, audience and a worth-it rating labelled editorial judgment; flag pay-to-play and low-value listings honestly; a batching strategy; scams to avoid. Aggregators: how each admits content (Lobsters' invitation and self-promotion rules from its own pages, Slashdot, Tildes, daily.dev, DZone, Hacker Noon, Techmeme, Lemmy, Stack Overflow, Quora and similar), verified as of Nov 2026.

**Start from.** Each venue's own submission and pricing page, opened to confirm that it is live and what it charges. Lobsters' about page for its invitation and self-promotion rules.

### RP-11 · Press and creators

- [`04-channels/amplification/press-and-media-relations.md`](../04-channels/amplification/press-and-media-relations.md)
- [`04-channels/amplification/influencers-and-creators.md`](../04-channels/amplification/influencers-and-creators.md)

**Priority:** P2 · **Slice:** F1 · **Workflow task:** `F1a` · **Type:** canonical channel file

**Brief.** Press: what is newsworthy, building a media list, pitch anatomy, embargo versus exclusive, when a press release or wire is worth paying for (current sourced pricing), outlet tiers, the current state of journalist-request services (verify what happened to HARO and Connectively and which alternatives are live in Nov 2026), DIY versus agency costs, awards and lists, Wikipedia's notability, conflict-of-interest and paid-editing policies, analyst relations, and newsletters and independent writers as the new press. Creators: tiers, finding creators by niche, organic seeding, sourced sponsorship price ranges, briefs and contracts, disclosure law from primary sources (FTC Endorsement Guides, UK ASA/CMA, EU rules), affiliate and ambassador programmes, measurement and red flags; name specific creators only if you verified they are active.

**Start from.** Announcements about HARO and Connectively and their successors. Price lists of the press-release wire services. Wikipedia's policies on notability, conflict of interest and paid editing. The FTC Endorsement Guides and their FAQ, and UK guidance from the ASA and the CMA. Published surveys of journalists. Creator rate cards and marketplace benchmark reports.

### RP-12 · YouTube and short-form video

- [`04-channels/social/youtube.md`](../04-channels/social/youtube.md)
- [`04-channels/social/short-form-video.md`](../04-channels/social/short-form-video.md)

**Priority:** P2 · **Slice:** D · **Workflow task:** `D2` · **Type:** canonical channel file

**Brief.** Use YouTube's official creator documentation on search, recommendations and Shorts, and TikTok's and Instagram's official guidance; give current format limits; launch, demo and tutorial video strategy; titles, thumbnails and retention; premieres and live streams; working with creators (link to the influencers file); relevance by product type; and honest expectations for a channel with no subscribers.

**Start from.** YouTube Help and YouTube's creator documentation on search, recommendations and Shorts. TikTok's and Instagram's own creator guidance. Each platform's upload-limit help page.

### RP-13 · Community platforms and open social networks

- [`04-channels/social/discord-slack-telegram-communities.md`](../04-channels/social/discord-slack-telegram-communities.md)
- [`04-channels/social/bluesky-mastodon-threads.md`](../04-channels/social/bluesky-mastodon-threads.md)

**Priority:** P2 · **Slice:** D · **Workflow task:** `D3` · **Type:** canonical channel file

**Brief.** Communities: both launching into existing communities (how to find them, typical showcase-channel rules, regional messaging groups) and building your own (platform choice with current limits and pricing, when to start, onboarding, moderation, events). Bluesky, Mastodon and Threads: who is where with current user numbers from primary sources, discovery mechanics (starter packs, custom feeds, hashtags, boosts), etiquette and cross-posting tools.

**Start from.** The pricing and limits pages of Discord, Slack and Telegram. Official user numbers and documentation for Bluesky, Mastodon and Threads, including starter packs and custom feeds.

### RP-14 · International and regional channels

- [`04-channels/international/global-and-regional-channels.md`](../04-channels/international/global-and-regional-channels.md)

**Priority:** P2 · **Slice:** E2 · **Workflow task:** `E2b` · **Type:** canonical channel file

**Brief.** Per region (China, Japan, Korea, India, Russia/CIS, German-, French-, Spanish- and Portuguese-speaking markets, Southeast Asia, Middle East, Africa) give a table of venues with URL, language, the Western venue each is roughly equivalent to and its submission norms, each verified as active; then localisation priorities, access constraints and a time-zone relay plan.

**Start from.** Each venue's own site, opened to confirm that it is live, what language it uses and how it takes submissions. Candidates named in the draft include V2EX, Juejin, OSChina, Gitee and Zhihu for China; Qiita, Zenn and Hatena Bookmark for Japan; GeekNews and Velog for Korea; Habr for Russian speakers; Heise, Golem and t3n for German speakers; and regional startup press elsewhere.

### RP-15 · Paid advertising and partnerships

- [`04-channels/amplification/paid-advertising-and-sponsorships.md`](../04-channels/amplification/paid-advertising-and-sponsorships.md)
- [`04-channels/amplification/partnerships-integrations-and-comarketing.md`](../04-channels/amplification/partnerships-integrations-and-comarketing.md)

**Priority:** P2 · **Slice:** F2 · **Workflow task:** `F2b` · **Type:** canonical channel file

**Brief.** Paid: when paid helps and when it wastes money at launch; every surface (search, X, LinkedIn, Meta, Reddit, YouTube, TikTok, newsletter sponsorships, podcast ads, developer ad networks such as EthicalAds and Carbon, daily.dev, sponsored creator content, app-store ads, out-of-home stunts) with sourced cost benchmarks; budgets by tier; creative testing; retargeting launch traffic; measurement; startup ad-credit programmes verified as current. Partnerships: building on bigger platforms, integration launches, launch partners, showcase and 'built with' pages, affiliate and reseller programmes with current tooling, bundles, foundations and standards bodies (CNCF, Apache, Linux Foundation entry criteria from their own documentation), customer co-marketing, and platform risk with sourced examples.

**Start from.** The ad platforms' own pages for minimum spend and pricing. EthicalAds and Carbon Ads advertiser pages. Published rate cards for newsletter sponsorships. The project-entry documents of the CNCF, the Apache Software Foundation and the Linux Foundation. Listing documentation for the cloud marketplaces.

### RP-16 · Relaunching, the first 30 days and crisis recovery

- [`05-launch-execution/05-relaunching-and-continuous-launching.md`](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [`05-launch-execution/03-launch-week-and-first-30-days.md`](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [`05-launch-execution/04-crisis-and-failure-recovery.md`](../05-launch-execution/04-crisis-and-failure-recovery.md)

**Priority:** P2 · **Slice:** G1 · **Workflow task:** `G1b` · **Type:** depends on channel files

**Brief.** 05: treat every major release as a launch; launch weeks (source real examples such as Supabase's); the launch tiering used by product-marketing teams; platform rules on reposting and relaunching (verify Hacker News and Product Hunt); a year-one launch calendar. 03: second-wave channels, follow-up content, visible shipping momentum, turning users into proof, and a retro template. 04: flop and crisis scenarios (silence, removal or flagging, outage, security issue, hostile reception, accusation of copying, licence controversy, misinformation), each with a response playbook; a diagnostic tree using the Launch Equation; legitimate relaunch; incident communications; maker wellbeing.

**Start from.** Supabase's own launch-week posts. The Hacker News FAQ on reposts. Product Hunt's rule on relaunching, where sources disagree (six months or two). Public incident-communication guides such as Google's SRE book. The record of documented licence-change controversies.

### RP-17 · Measurement, analytics and community

- [`08-measurement/01-metrics-and-kpis.md`](../08-measurement/01-metrics-and-kpis.md)
- [`08-measurement/02-analytics-attribution-and-tooling.md`](../08-measurement/02-analytics-attribution-and-tooling.md)
- [`06-post-launch-growth/02-community-and-contributors.md`](../06-post-launch-growth/02-community-and-contributors.md)

**Priority:** P2 · **Slice:** G2 · **Workflow task:** `G2b`

**Brief.** 08/01: a north-star metric; a funnel metric tree by phase (P1-P4) and outcome family (O1-O10); per-channel metrics; open-source specifics (stars versus clones versus downloads versus active users, and why each misleads); SaaS specifics; vanity versus actionable; a one-page launch scorecard with target ranges labelled heuristics unless sourced. 08/02: a UTM naming convention with examples per channel; analytics tools including privacy-friendly ones with current pricing; GitHub traffic data and its retention window (verify in GitHub Docs) and how to archive it; download-statistics sources for npm, PyPI, crates.io, Homebrew and Docker Hub with their caveats; star-history tools; mention monitoring; 'how did you hear about us' and other dark-social attribution; a dashboard layout and a launch-log template. 06/02: first 100 members, contributor ladder, governance, recognition, events, ambassador programmes, developer relations, and maintainer burnout (sourced data) with how to prevent it.

**Start from.** GitHub Docs on repository traffic and how long it is kept. The download-statistics documentation of npm, PyPI, crates.io, Homebrew and Docker Hub. Pricing pages of the analytics tools. Tidelift's maintainer survey. The CHAOSS metrics. Contributor-ladder documents of large open-source projects.

### RP-18 · Launch video, content inventory, brand and press kit

- [`03-assets/02-launch-video-and-demos.md`](../03-assets/02-launch-video-and-demos.md)
- [`03-assets/06-launch-content-inventory.md`](../03-assets/06-launch-content-inventory.md)
- [`03-assets/05-brand-visuals-and-press-kit.md`](../03-assets/05-brand-visuals-and-press-kit.md)

**Priority:** P2 · **Slice:** B2 · **Workflow task:** `B2b`

**Brief.** In 02 give script structures for a 30-90 second launch film and a 2-5 minute walkthrough, named tools with current pricing (terminal recorders, screen recorders, interactive-demo tools), DIY-to-agency budget ranges with sources, verified per-platform video length and aspect-ratio limits, and links to real launch videos. In 06 produce the master asset table (asset, spec, channels it serves, owner, due at T-minus), the plan for atomising one core piece into many, and canned replies for predictable objections. In 05 list press-kit contents with real examples.

**Start from.** Each platform's help page for video length, size and aspect ratio. Pricing pages of terminal recorders, screen recorders and interactive-demo tools. Public press kits of well-known companies, as examples.

### RP-19 · Content templates: blog post, LinkedIn, email, landing page, video script

- [`11-templates/launch-blog-post.md`](../11-templates/launch-blog-post.md)
- [`11-templates/linkedin-launch-post.md`](../11-templates/linkedin-launch-post.md)
- [`11-templates/launch-email-sequence.md`](../11-templates/launch-email-sequence.md)
- [`11-templates/landing-page-copy.md`](../11-templates/landing-page-copy.md)
- [`11-templates/launch-video-script.md`](../11-templates/launch-video-script.md)

**Priority:** P2 · **Slice:** K1 · **Workflow task:** `K1b` · **Type:** templates, depends on channel files

**Brief.** Verify in particular LinkedIn's post limits and the email-law basics (sender identity and unsubscribe requirements under CAN-SPAM and GDPR).

**Start from.** LinkedIn's help pages for post limits. The sender-identity and unsubscribe requirements in CAN-SPAM and the GDPR. The researched channel and asset files, which these templates must agree with.

### RP-20 · Outreach templates: press, creators, supporters, sponsors and investors

- [`11-templates/press-release-and-journalist-pitch.md`](../11-templates/press-release-and-journalist-pitch.md)
- [`11-templates/influencer-and-newsletter-outreach.md`](../11-templates/influencer-and-newsletter-outreach.md)
- [`11-templates/supporter-mobilization-messages.md`](../11-templates/supporter-mobilization-messages.md)
- [`11-templates/sponsor-and-investor-pitch.md`](../11-templates/sponsor-and-investor-pitch.md)
- [`11-templates/README.md`](../11-templates/README.md)

**Priority:** P2 · **Slice:** K1 · **Workflow task:** `K1c` · **Type:** templates, depends on channel files

**Brief.** The press file needs a press release, a short journalist pitch, an embargo pitch and a follow-up. The outreach file needs creator, newsletter-editor and podcast-host variants plus a paid-sponsorship brief with a disclosure clause (verify the FTC Endorsement Guides). Supporter messages must be compliant: ask people to look and give honest feedback, never to upvote, and never link directly to a ranked post where the platform forbids it (verify the Hacker News and Product Hunt rules). The sponsor and investor file needs a corporate sponsor pitch, sponsor tiers, a grant-application outline, a one-paragraph investor blurb and a monthly investor-update format. README indexes all fifteen files planned for `11-templates/` in the file tree and maps each to the phase and channel file it serves.

**Start from.** The FTC Endorsement Guides for the disclosure clause. Press-release conventions as published by the wire services. The Hacker News and Product Hunt rules on what supporters may be asked. The submission policies of newsletters that reject machine-written pitches, recorded in the newsletters file.

### RP-21 · Scenarios: indie SaaS and AI products

- [`09-scenarios/02-indie-saas-or-bootstrapped-product.md`](../09-scenarios/02-indie-saas-or-bootstrapped-product.md)
- [`09-scenarios/04-ai-product-model-or-agent.md`](../09-scenarios/04-ai-product-model-or-agent.md)

**Priority:** P2 · **Slice:** I1 · **Workflow task:** `I1b` · **Type:** scenario, depends on channel files

**Brief.** 02 indie SaaS: bootstrapped economics, launch pricing and lifetime deals, Product Hunt and indie communities, build in public, SEO and directories, and sourced public-revenue cases. 04 AI product, model or agent: demos and playgrounds, model hubs, benchmarks and leaderboards (verify which are current and credible), papers, AI communities and newsletters, API launches, the cost and capacity risk of going viral, safety and trust communication, and agent ecosystems such as MCP.

**Start from.** Indie founders' public revenue posts. The terms of lifetime-deal marketplaces. Documentation for model hubs and for the MCP registry. The current leaderboards and benchmarks, checked for which are live and credible.

### RP-22 · Scenarios: VC-backed startup and enterprise B2B

- [`09-scenarios/03-vc-backed-startup.md`](../09-scenarios/03-vc-backed-startup.md)
- [`09-scenarios/08-enterprise-b2b-or-large-company.md`](../09-scenarios/08-enterprise-b2b-or-large-company.md)

**Priority:** P2 · **Slice:** I1 · **Workflow task:** `I1c` · **Type:** scenario, depends on channel files

**Brief.** (For file 08, also read the 'Slice I2' scope bullet in STRUCTURE.md.) 03 VC-backed startup: funding announcements as launches, press exclusives and embargoes, design partners, launch weeks, enterprise pipeline, and hiring as an objective. 08 enterprise B2B or large company: launch tiering, internal enablement, analyst relations, lighthouse customers and references, keynote launches, private preview to general availability, partner and marketplace co-sell, and long sales cycles.

**Start from.** Published accounts of funding announcements and press embargoes. Analyst firms' own pages on briefings. The co-sell programme documentation of AWS, Azure and Google Cloud. Product-marketing frameworks for launch tiers.

### RP-23 · Scenarios: research breakthrough and consumer mobile app

- [`09-scenarios/05-research-breakthrough-or-paper.md`](../09-scenarios/05-research-breakthrough-or-paper.md)
- [`09-scenarios/06-consumer-mobile-app.md`](../09-scenarios/06-consumer-mobile-app.md)

**Priority:** P2 · **Slice:** I2 · **Workflow task:** `I2a` · **Type:** scenario, depends on channel files

**Brief.** 05 research breakthrough or paper: preprint servers and their policies, journal and conference embargo rules, project pages, code and data release, paper threads, institutional press offices and services such as EurekAlert, science journalism, talks, protecting intellectual property before public disclosure (patent novelty and grace-period basics; not legal advice), technology-transfer and spin-out paths, and communicating without overclaiming. 06 consumer mobile app: store optimisation, the official mechanisms for requesting featuring on the App Store and Google Play, creators and short-form video, waitlists, referral loops, paid acquisition and store ads, and ratings and review rules.

**Start from.** The policies of arXiv and bioRxiv. Journal and conference embargo policies. EurekAlert. Patent-office pages on novelty and grace periods. Apple's and Google's official pages for requesting store featuring, and their review and ratings rules.

### RP-24 · Scenarios: hardware, creator products and games

- [`09-scenarios/07-hardware-or-physical-product.md`](../09-scenarios/07-hardware-or-physical-product.md)
- [`09-scenarios/09-creator-content-book-or-course.md`](../09-scenarios/09-creator-content-book-or-course.md)
- [`09-scenarios/10-games.md`](../09-scenarios/10-games.md)

**Priority:** P2 · **Slice:** I2 · **Workflow task:** `I2b` · **Type:** scenario, depends on channel files

**Brief.** 07 hardware: crowdfunding platforms with current fees and rules, pre-launch lists and reservation campaigns, review units, trade shows, retail and marketplace launches, certification basics, fulfilment risk, and sourced failure cases. 09 creator content, book or course: pre-orders and bestseller-list mechanics (verify), launch teams, open-and-close cart launches, podcast tours, affiliates, and platform choices with current fees. 10 games: wishlists, demos and festivals such as Steam Next Fest, storefront visibility mechanics from Steamworks documentation, streamers and key distribution, early access, console and mobile differences, and press and review embargoes.

**Start from.** Fee and rules pages of Kickstarter and Indiegogo. Regulators' pages on product certification. Publishers' statements on how bestseller lists are compiled, and the fee pages of course and book platforms. Steamworks documentation on wishlists, visibility and Next Fest.

## Priority 3: mostly durable method

The method holds without research. Research adds examples, benchmarks and confirmation. The last two packages are syntheses and run after the packages they depend on.

### RP-25 · Launch readiness and beta seeding

- [`02-pre-launch/01-launch-readiness-and-time-to-value.md`](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [`02-pre-launch/03-beta-seeding-and-social-proof.md`](../02-pre-launch/03-beta-seeding-and-social-proof.md)

**Priority:** P3 · **Slice:** B1 · **Workflow task:** `B1a`

**Brief.** Cover the 90 days before launch, concretely for the running example and for non-developer products. In 01 give a measurable readiness bar, a time-to-first-value audit procedure, and how to survive a traffic spike on a static site, a repository and a hosted demo. In 03 give scripts for recruiting the first 10-100 users by hand and for requesting testimonials, with sourced examples of how known products found their first users.

**Start from.** Lenny Rachitsky's research on how companies found their first users. Paul Graham's essays. The limits pages of static hosts and CDNs. Published post-mortems of traffic spikes.

### RP-26 · Post-launch growth: capture, loops and activation

- [`06-post-launch-growth/01-converting-spikes-into-compounding-assets.md`](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [`06-post-launch-growth/04-growth-loops-and-product-led-distribution.md`](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)
- [`06-post-launch-growth/03-activation-retention-and-feedback-loops.md`](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md)

**Priority:** P3 · **Slice:** G2 · **Workflow task:** `G2a`

**Brief.** 06/01: capture mechanisms per channel, nurture, retargeting, turning launch artifacts into evergreen assets, sourced evidence on how fast each spike channel decays, and avoiding the post-launch trough. 06/04: growth-loop theory (cite Reforge and others), embedded virality with sourced examples (badges, shareable outputs, 'made with' marks), templates, plugins and integrations as distribution, referral programmes with sourced results, and open-source-led, product-led and community-led growth. 06/03: activation and aha moments, onboarding, cohort retention with sourced benchmarks, feedback collection including the Sean Ellis product-market-fit survey and its 40% threshold (cite the origin), fast iteration, public roadmap and changelog.

**Start from.** Reforge's essays on growth loops. Sean Ellis's own account of the product-market-fit survey. Published retention benchmarks. Documented referral programmes with sourced results.

### RP-27 · Podcasts and events

- [`04-channels/amplification/podcasts-and-interviews.md`](../04-channels/amplification/podcasts-and-interviews.md)
- [`04-channels/amplification/events-conferences-and-talks.md`](../04-channels/amplification/events-conferences-and-talks.md)

**Priority:** P3 · **Slice:** F1 · **Workflow task:** `F1b` · **Type:** canonical channel file

**Brief.** Podcasts: guesting strategy, finding shows by niche, pitch approach, preparation, repurposing, plus live audio, AMAs, webinars and streams. Events: launching at trade shows, startup stages and developer or research conferences (verify the current formats, dates and costs of any you name), CFP strategy, meetups, hackathons, demo days, hosting your own launch event, and honest cost versus return.

**Start from.** Podcast directories. The event pages of each trade show and conference named, for current formats, dates and costs. Call-for-papers listings.

### RP-28 · Checklists and readiness scorecard

- [`12-checklists/master-launch-checklist.md`](../12-checklists/master-launch-checklist.md)
- [`12-checklists/launch-day-checklist.md`](../12-checklists/launch-day-checklist.md)
- [`12-checklists/launch-readiness-scorecard.md`](../12-checklists/launch-readiness-scorecard.md)

**Priority:** P3 · **Slice:** K2 · **Workflow task:** `K2a` · **Type:** depends on channel files

**Brief.** master-launch-checklist: exhaustive and phase-ordered (P0-P4), every item tagged Must / Should / Could and by tier (S / M / L), each linking to the file in the tree that explains it; open with a 20-item 'if you do nothing else' list. launch-day-checklist: one page. launch-readiness-scorecard: a rubric scoring product truth, time-to-first-value, positioning, assets, audience, proof, channel readiness, operations, measurement and monetisation from 0 to 5 with a description for each score, weights, and go / delay / no-go thresholds labelled editorial judgment. Checklists need few external sources: verify only the platform rules you restate, and spend your effort on completeness against the file tree.

**Start from.** The knowledge base itself: re-derive every checklist item from the researched files once they exist, and confirm each platform rule that a checklist restates.

### RP-29 · Channel submission tracker

- [`12-checklists/channel-submission-tracker.csv`](../12-checklists/channel-submission-tracker.csv)
- [`12-checklists/channel-submission-tracker.md`](../12-checklists/channel-submission-tracker.md)

**Priority:** P3 · **Slice:** K2 · **Workflow task:** `K2c`

**Brief.** Build the venue tracker from the finished channel files. Harvest venues with `grep -h '^|' <file>` on the tables in `04-channels/` (directories, aggregators, maker communities, Reddit, newsletters, registries, international, social, amplification) instead of reading whole files, and include only venues that appear there with a URL or that you verified yourself. The `.csv` needs a header row, standard quoting and at least 120 venues, with the columns `venue,category,url,best_for,cost,submission_method,key_rule,when,priority,tier,status,date_submitted,result_notes` (leave the last three blank). The `.md` explains how to use the tracker and summarises it by category with links to the channel files. Confirm with Python's `csv` module that every row has the same number of columns. Little new web research is needed.

**Start from.** The channel files, once researched. Run after the directories and international packages. Confirm every venue's address with tools/check_links.py.

### RP-30 · Case-study synthesis and index

- [`10-case-studies/06-patterns-across-cases.md`](../10-case-studies/06-patterns-across-cases.md)
- [`10-case-studies/README.md`](../10-case-studies/README.md)

**Priority:** P3 · **Slice:** J · **Workflow task:** `J1c`

**Brief.** Read the five case files in `10-case-studies/` in full first: they are your evidence, so add no new cases and do little new web research. 06 is the cross-case synthesis: recurring patterns ranked by how often they appear, naming the cases that show each; which patterns depend on prior advantages; what the failed launches share; what changed between the 2010s and 2024-2026; and a luck-versus-skill and survivorship caveat. Cite the same sources the case files cite. README indexes every case in the folder with one line each, linking to its file, and explains the method and its limits. If a case file is missing, work from those that exist and say so in `notes`.

**Start from.** The five case files, once researched. Run last among the case-study packages.

## Cross-cutting passes

These are not tied to one package. Each can be done at any time.

| Pass | What to do | Why it was not done |
|---|---|---|
| XP-1 Link check | Run `python3 tools/check_links.py`, then repair or replace every URL reported as gone. | It contacts every cited site, and the owner had asked for no further web activity. |
| XP-2 Pages that refuse automated reading | Open by hand the official pages listed in [02-open-items-in-researched-files.md](02-open-items-in-researched-files.md), and record the date and the exact wording of each rule. | The reading tool stops when a site refuses it, and that was not worked around. |
| XP-3 Consistency audit | Compare facts that appear in more than one file: posting times, base rates, budgets by tier, platform rules, and the running example's numbers. Make the channel file the authority and correct the others. | Files were written in parallel, and the later ones without research. |
| XP-4 Refresh of the researched files | Re-check the volatile facts in the 27 researched files on the schedule in [04-method-tools-and-lessons.md](04-method-tools-and-lessons.md). | Not yet due. |
| XP-5 Original data | Optional. Recompute Show HN base rates from the public Hacker News API, and study the star histories of comparable launches, instead of relying on vendor datasets. | Out of scope for a first pass. |
| XP-6 Your own product | The research only you can do: audience conversations, watering holes, message tests, baseline numbers. See [04-method-tools-and-lessons.md](04-method-tools-and-lessons.md). | Needs your product and your users. |
