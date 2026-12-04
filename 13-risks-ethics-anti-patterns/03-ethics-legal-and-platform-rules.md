# Ethics, Legal and Platform Rules

> **Phase:** P0–P4 · **Outcomes:** O1–O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

> [!IMPORTANT]
> **Not legal advice.** This file summarises rules as the author understands them for planning purposes. Laws differ by country and change; platform rules change faster. Before acting on anything with legal, securities, tax or regulatory consequences, read the official text and talk to a qualified lawyer in your jurisdiction.

## TL;DR

- **Never manufacture signals.** Every major venue (Hacker News, Product Hunt, Reddit, GitHub, X, LinkedIn, the app stores) bans coordinated or paid votes, fake accounts, fake stars and fake reviews, and detects them. The penalty is usually silent: a buried post, a removed listing, a banned account. The clean alternative is always the same: tell people the thing exists and let them decide.
- **Disclose every material connection.** If you paid, gave free product, employ, invest in, or are related to someone who endorses you, the endorsement must say so clearly. In the US, the FTC Endorsement Guides apply, and the FTC's 2024 rule on consumer reviews and testimonials allows civil penalties for fake reviews, buying reviews and suppressing negative ones.
- **Email needs a lawful basis and an exit.** US CAN-SPAM is opt-out with honest headers, a postal address and a working unsubscribe; the EU/UK (GDPR plus ePrivacy/PECR) and Canada (CASL) are largely opt-in for marketing email. Never email a scraped or bought list.
- **Clear your name, honour licences, substantiate claims.** Search trademarks before you pick a name; comply with the licences of everything you ship; keep evidence for every performance, benchmark or comparative claim; label AI-generated content where rules or reasonable expectations require it.
- **Announcing a fundraise is a securities matter.** Do not publicly solicit investment unless you are using an exemption that allows it; announcing a closed round is generally fine, asking the public to invest is not.
- **The canonical platform rules are in `04-channels/`.** This file states the principles and the law; for exact current platform wording, follow the channel files linked in section 1.

## 1. Platform manipulation and self-promotion rules

Principle across all venues: **the allocator wants authentic signals from real people acting independently.** Anything that fakes, buys, trades or coordinates those signals is manipulation, whatever it is called.

| Venue | What is banned (summary) | Self-promotion norm | Canonical file |
|---|---|---|---|
| **Hacker News** | Asking anyone to upvote or comment (friends, users, colleagues, Discord, newsletter); voting rings; sock-puppet accounts; generated or AI-edited comment text (per the channel file) | Show HN for things people can try now; participate as a genuine member, not only to promote | [hacker-news.md](../04-channels/launch-platforms/hacker-news.md) |
| **Product Hunt** | Paying for upvotes, vote exchanges, fake accounts, mass-messaging strangers to upvote | Telling your own community you have launched is normal; asking specifically for upvotes is against the spirit and risks penalties — check the current wording | [product-hunt.md](../04-channels/launch-platforms/product-hunt.md) |
| **Reddit** | Vote manipulation (asking for votes, multiple accounts, vote brigading), ban evasion, spam; Reddit's sitewide rules plus each subreddit's own rules | Many subreddits restrict self-promotion; a common long-standing community norm is that most of your activity should not be promotion `(heuristic)`; disclose that you made the thing | [reddit.md](../04-channels/launch-platforms/reddit.md) |
| **GitHub** | Fake stars (purchased, star-for-star exchanges, bot accounts), inauthentic activity, spam issues or PRs to promote a project; GitHub's Acceptable Use Policies cover inauthentic interactions | Stars must come from people who chose to star; asking users to "star if useful" in a README is common and tolerated; paying or trading for stars is not | [github-discovery-and-trending.md](../04-channels/developer-ecosystem/github-discovery-and-trending.md) |
| **X** | Platform manipulation and spam: coordinated inauthentic behaviour, fake engagement, multiple accounts to amplify, automated bulk replies/DMs | Paid partnerships must be disclosed (X has a paid-partnership label) | [x-twitter.md](../04-channels/social/x-twitter.md) |
| **LinkedIn** | Fake profiles, engagement pods and automated engagement tools, scraping, bulk unsolicited messaging | Brand partnerships should be disclosed; LinkedIn's Professional Community Policies apply | [linkedin.md](../04-channels/social/linkedin.md) |
| **Apple App Store / Google Play** | Incentivised or fake ratings and reviews, review manipulation, misleading metadata, keyword stuffing, impersonation; Apple restricts custom review prompts to its own API | Use the platform's own review-request mechanisms; metadata must describe the app accurately | [package-registries-and-marketplaces.md](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) |
| **Package registries, awesome lists, newsletters** | Typosquatting, dependency spam, PR spam to lists, misrepresenting popularity | Follow each list's contribution guide; one honest PR | [awesome-lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) |

### 1.1 Clean alternatives to common grey tactics

| Tempting tactic | Why it fails | Clean alternative |
|---|---|---|
| "Please upvote our HN/PH post" to your list | Banned; detection downweights or kills the post; voters arriving from one link look like a ring | Tell your list it is live and link to the product, not the vote; let interested people engage |
| Buying GitHub stars | Against GitHub policy; star-farm accounts are detectable and purged; researchers and journalists analyse fake-star patterns; credibility damage outlasts the stars | Ship a useful README with a GIF; list in registries and awesome lists; star prompts after first value |
| Engagement pods on LinkedIn/X | Platforms classify coordinated engagement as manipulation; reach collapses when detected | Ask colleagues to share *if they find it useful*, in their own words |
| Founders posting as "a happy user" | Astroturfing; deceptive under consumer-protection law; exposed users remember | Post as yourself, saying "I built this" |
| Incentivised reviews without disclosure | Violates store rules and FTC rules | Ask all users (not only happy ones) for honest reviews, with no reward conditional on sentiment |
| Mass DMs to strangers | Spam rules; account restrictions | Personal, relevant outreach to people you have a reason to contact ([supporter mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md)) |

## 2. Endorsements, influencers and reviews

### 2.1 United States: FTC

- **Endorsement Guides** (16 CFR Part 255, revised in 2023): if there is a *material connection* between you and an endorser (payment, free product, employment, family, investment, affiliate commission, a chance to win something), the endorsement must disclose it **clearly and conspicuously**, in the endorsement itself, in language the audience understands ("Ad", "Sponsored", "I was paid by Flakehound", "Thanks to Flakehound for the free licence"). A disclosure hidden behind "see more", in a profile bio, or only as a hashtag cloud is not enough. Endorsements must reflect honest opinions and actual use. The FTC's plain-language guide for influencers, "Disclosures 101 for Social Media Influencers", is the practical reference.
- **Rule on the Use of Consumer Reviews and Testimonials** (16 CFR Part 465, finalised in 2024, effective late 2024): prohibits, among other things, fake or AI-generated reviews and testimonials that misrepresent who wrote them or their experience; buying or selling reviews; conditioning incentives on positive (or negative) sentiment; undisclosed insider reviews by officers, managers or employees in certain circumstances; company-controlled "independent" review sites; suppressing negative reviews through threats or unfounded legal claims; and buying or selling fake indicators of social-media influence (fake followers or views) for commercial purposes. Violations can bring civil penalties `(verify current penalty amounts on the FTC site)`.
- **Practical rule for launches:** a free beta in exchange for an *honest* review is acceptable if disclosed; a free beta in exchange for a *positive* review is not.

### 2.2 United Kingdom

- The **Digital Markets, Competition and Consumers Act 2024** (DMCC Act) added fake reviews and concealed incentivised reviews to the list of banned commercial practices, with the CMA able to impose fines directly; the consumer-protection provisions began applying in 2025 `(verify commencement date)`.
- The **CAP Code** (advertising codes administered by the ASA) requires marketing communications to be obviously identifiable; influencer posts with a commercial relationship are typically labelled "Ad". The ASA and CMA publish joint influencer guidance.

### 2.3 European Union

- The **Unfair Commercial Practices Directive**, as amended by the **Omnibus Directive** (applying since 2022), bans fake reviews and requires traders who publish reviews to say whether and how they check that reviews come from real customers. Hidden advertising is a blacklisted practice.
- The **Digital Services Act** requires platforms to label ads and lets users identify commercial content from influencers; national rules (for example France's 2023 influencer law) add stricter disclosure.

## 3. Email and messaging law

| Regime | Consent model for marketing email | Key obligations |
|---|---|---|
| **US CAN-SPAM Act** | Opt-out: you may send commercial email without prior consent | Honest From/To/subject lines; identify the message as an ad where required; a valid physical postal address; a clear unsubscribe that works and is honoured promptly (the FTC's guidance states within 10 business days); you remain responsible for vendors sending on your behalf |
| **EU GDPR + ePrivacy Directive** (national implementations) | Generally prior opt-in consent for marketing email to individuals; a limited "soft opt-in" for existing customers for similar products in many member states | Lawful basis; records of consent; easy withdrawal; privacy notice; data-subject rights; processor agreements with your email provider |
| **UK GDPR + PECR** | Opt-in for individuals, with soft opt-in for existing customers; corporate subscribers treated differently | ICO guidance is the reference; the Data (Use and Access) Act 2025 amended parts of PECR `(verify scope)` |
| **Canada CASL** | Express or implied consent required before sending a commercial electronic message | Identify sender; contact info; unsubscribe within 10 business days; keep proof of consent; significant penalties |

**Launch implications:** build your own opt-in list from waitlist sign-ups ([email and owned audience](../04-channels/amplification/email-and-owned-audience.md)); record when and how each person consented; never import contacts scraped from GitHub commits, LinkedIn or event attendee lists into a marketing sequence; one-to-one personal outreach is lower risk than bulk mail but still needs relevance and an easy way to say no `(inference)`.

## 4. Trademark and naming

1. **Search before you commit** (by T-60): the USPTO trademark search, the EUIPO's eSearch / TMview, the UK IPO search, plus GitHub, package registries, app stores and domain availability. Search for the name in your class of goods and services (software is typically Nice class 9 and services class 42).
2. **Avoid confusing similarity** with an existing mark in a related field; distinctive names (invented or arbitrary words) are easier to protect than descriptive ones.
3. **Do not use others' marks** in your product name, logo or domain ("GitHub-Flakehound", "GPT-Something") without checking the owner's brand guidelines; many companies (OpenAI, GitHub, Apple, Google) publish rules on how their names may be used. Nominative use ("works with GitHub Actions") is generally acceptable if accurate and not implying endorsement.
4. **Consider filing** in your main markets once the name is chosen (Tier M–L); open-source projects can hold marks through a foundation.
5. **Reserve handles** on every platform the same day.

## 5. Open-source licence compliance

- **Ship a licence** (no licence means all rights reserved; nobody may legally use it). Pick a standard OSI-approved licence ([GitHub repo and README](../03-assets/03-github-repo-and-readme.md)).
- **Inventory dependencies** before launch (an SBOM tool or your package manager's licence report). Check compatibility: permissive (MIT, BSD, Apache-2.0) dependencies are easy; copyleft (GPL, AGPL, LGPL, MPL) carries obligations that depend on how you link and distribute, and AGPL extends obligations to network use.
- **Keep notices:** retain copyright and licence texts; Apache-2.0 requires carrying the NOTICE file and stating changes.
- **Don't call it open source if it isn't.** Source-available licences (BSL, SSPL, "fair source", licences with field-of-use restrictions, many open-weight model licences) are not OSI open source; describe them accurately, or expect the community to correct you publicly.
- **Contributions:** decide early between a DCO sign-off and a CLA; relicensing later without one is hard.
- **AI models and datasets:** check the licence and acceptable-use policy of base models and training data you redistribute.

## 6. Substantiating claims, benchmarks and comparative advertising

- **US standard:** objective claims ("3× faster", "finds 90% of flaky tests", "most accurate") need a *reasonable basis* before you make them; the FTC and the National Advertising Division (BBB National Programs) enforce this. Claims about AI capabilities are an FTC enforcement focus.
- **Benchmarks checklist:** publish the method, hardware, versions, configuration and dataset; run competitors at their recommended settings; include runs where you lose; date the result; keep the raw data; let others reproduce it. "Fastest" without qualification is a superlative claim you must be able to defend.
- **Comparative advertising** is lawful in the US if truthful and not misleading. In the EU and UK it is allowed under conditions (the Misleading and Comparative Advertising Directive; UK Business Protection from Misleading Marketing Regulations 2008): compare like with like, objectively and verifiably, without denigrating the competitor or exploiting its trademark's reputation.
- **Testimonials:** the results shown must be typical, or you must clearly disclose what results are generally expected.

## 7. Announcing a fundraise: general-solicitation basics

- In the US, **Regulation D Rule 506(b)** prohibits general solicitation; **506(c)** permits it, but only accredited investors may buy and you must take reasonable steps to verify their status. **Regulation Crowdfunding** and **Regulation A** have their own rules for public offerings.
- **Announcing a completed round** ("we raised $3M led by X") is generally treated as factual news, not an offer; avoid language that invites readers to invest in an ongoing round, and avoid sharing terms publicly unless your counsel confirms the exemption allows it.
- Other countries have their own prospectus and financial-promotion rules (for example the UK financial-promotion regime under FSMA). See [fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md). **Not legal advice: speak to securities counsel before any public mention of a live raise.**

## 8. AI-generated content and disclosure

- **EU AI Act:** transparency obligations (Article 50) require that people be told when they interact with an AI system and that certain synthetic content (deepfakes, AI-generated text published to inform the public on matters of public interest) be disclosed or marked; these obligations apply from August 2026 per the Act's timetable `(verify)`.
- **Platforms:** YouTube, TikTok, Meta and others require labelling of realistic synthetic or altered media; Hacker News' rules on generated text are in its channel file; app stores have AI-content rules.
- **FTC:** AI-generated fake reviews are covered by the 2024 rule; exaggerated AI capability claims are deceptive advertising.
- **Default:** disclose AI-generated voices, faces and testimonials; never fabricate a user, quote or demo result with AI; label demos that are sped up, scripted or simulated ([launch video and demos](../03-assets/02-launch-video-and-demos.md)).

## 9. Privacy, security and accessibility basics

Publish a privacy notice describing analytics and telemetry (opt-in telemetry is the norm expected by developer audiences `(heuristic)`); use a cookie consent mechanism where ePrivacy/PECR requires it; provide a security contact (`SECURITY.md`); honour children's privacy laws (COPPA in the US) if minors may use the product.

## 10. Pre-launch compliance checklist

- [ ] No tactic in the plan asks for votes, stars or reviews in exchange for anything, or coordinates engagement. Must · S/M/L
- [ ] Every paid, gifted or affiliated endorsement carries a clear disclosure in the post itself. Must · S/M/L
- [ ] Email list is opt-in with recorded consent; unsubscribe and postal address present. Must · S/M/L
- [ ] Trademark and handle searches done; no confusing similarity found. Must · S/M/L
- [ ] Licence file present; dependency licences checked; "open source" used accurately. Must · S/M/L
- [ ] Every numeric or comparative claim has a dated, reproducible basis on file. Must · S/M/L
- [ ] No public solicitation of an ongoing investment round without counsel sign-off. Must · M/L
- [ ] Synthetic media and sped-up demos labelled. Should · S/M/L
- [ ] Privacy notice and security contact live. Must · S/M/L

## Related

- [Why launches fail](01-why-launches-fail.md) · [Anti-patterns and myths](02-anti-patterns-and-myths.md)
- [Channel map](../04-channels/00-channel-map-and-prioritization.md) · [Influencers and creators](../04-channels/amplification/influencers-and-creators.md) · [Paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md)
- [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03. Not legal advice.

Repository files relied on: the channel files in [04-channels/](../04-channels/00-channel-map-and-prioritization.md), especially [Hacker News](../04-channels/launch-platforms/hacker-news.md), which are canonical for platform rules.

Canonical references named in the text: FTC Endorsement Guides (16 CFR 255) and "Disclosures 101 for Social Media Influencers"; FTC Trade Regulation Rule on the Use of Consumer Reviews and Testimonials (16 CFR 465); CAN-SPAM Act and the FTC compliance guide ([FTC](https://www.ftc.gov/)); UK DMCC Act 2024, CMA guidance, CAP Code ([ASA](https://www.asa.org.uk/)), ICO PECR guidance ([ICO](https://ico.org.uk/)); EU UCPD/Omnibus Directive, GDPR, ePrivacy Directive, Digital Services Act, AI Act ([EUR-Lex](https://eur-lex.europa.eu/)); CASL ([CRTC](https://crtc.gc.ca/)); [USPTO](https://www.uspto.gov/), [EUIPO](https://euipo.europa.eu/); [Open Source Initiative](https://opensource.org/); SEC Regulation D ([SEC](https://www.sec.gov/)); GitHub Acceptable Use Policies; Reddit sitewide rules; Product Hunt, X, LinkedIn, Apple App Review Guidelines and Google Play Developer Program Policies.

**Verify before relying on this:**

- The prohibitions, effective date and civil-penalty amount of the FTC's 2024 Consumer Reviews and Testimonials rule (16 CFR 465) — [FTC](https://www.ftc.gov/) rule page.
- CAN-SPAM's 10-business-day unsubscribe deadline and postal-address requirement — FTC "CAN-SPAM Act: A Compliance Guide for Business" at [FTC](https://www.ftc.gov/).
- The commencement date of the UK DMCC Act's fake-review ban and CMA fining powers — CMA guidance on GOV.UK.
- The application date of EU AI Act Article 50 transparency obligations — the AI Act text on [EUR-Lex](https://eur-lex.europa.eu/).
- CASL's consent and unsubscribe requirements — [CRTC](https://crtc.gc.ca/) CASL guidance.
- Current Product Hunt wording on asking for upvotes — Product Hunt's posting guidelines (see [product-hunt.md](../04-channels/launch-platforms/product-hunt.md)).
- GitHub's policy on fake stars and inauthentic activity — GitHub Acceptable Use Policies in GitHub Docs.
- Rule 506(b) vs 506(c) general-solicitation rules — [SEC](https://www.sec.gov/) Regulation D pages.
