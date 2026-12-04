# Influencer, Newsletter and Podcast Outreach

> **Phase:** P1–P3 · **Outcomes:** O1, O2, O3, O7 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- **Creators (YouTube, short video, X, LinkedIn):** when a 30-second demo of your product makes good content for their audience. Earned first; paid only to amplify what already converts.
- **Newsletter editors:** in P2–P3, once you have a public link and ideally a first result ("front page of HN", "used by N teams") that gives them a reason to include you. Many developer newsletters take reader submissions; see [developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md).
- **Podcast hosts:** in P3–P4, when you have a story (why you built it, what you learned, a contrarian view) rather than a feature list. Podcasts book weeks to months ahead `(heuristic)`.
- **Paid sponsorship brief:** when you buy a placement and need terms, deliverables and a disclosure clause in writing.

## Rules in 60 seconds

Canonical detail: [influencers and creators](../04-channels/amplification/influencers-and-creators.md), [podcasts and interviews](../04-channels/amplification/podcasts-and-interviews.md), [developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md), [paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md).

1. **Disclose every material connection.** In the US, the FTC Endorsement Guides (16 CFR Part 255, revised in 2023 to the author's knowledge) require clear and conspicuous disclosure when an endorser has a material connection to the brand: payment, free product, affiliate commission, equity, or a family or employment tie. The FTC's guidance for influencers ("Disclosures 101 for Social Media Influencers" on ftc.gov) says to put the disclosure in the post itself, in plain words such as "ad" or "sponsored", not hidden in a bio or behind "more". The advertiser is responsible too. Other countries have equivalent rules (for example the UK ASA/CAP code). This is not legal advice.
2. **Never script false claims.** You may give facts and talking points; the creator's opinion must be their own, and they must have actually used the product.
3. **Free product is a material connection.** A free licence or hardware sent for review needs disclosure if they post.
4. **Platform tools:** YouTube, Instagram and TikTok have paid-promotion labels; use them in addition to spoken or written disclosure. Check each platform's branded-content policy.
5. **Newsletters follow their own submission rules.** Use their form if they have one; do not email the editor's personal address instead.
6. **One ask per message, no follow-up chain.** One follow-up after five to seven days, then stop `(heuristic)`.

## Template 1: Creator (earned, unpaid)

```text
Subject: [Product] — [the thing their audience will find interesting, in under ~8 words]

Hi [Name],

Your [video/post title] on [topic] is why I'm writing: [one specific thing you liked or used from it].

I built [product], which [does what] for [whom]. The 20-second version: [link to GIF/clip].

I think it could fit a [format they actually make — "tool of the week", a teardown, a short] because [reason tied to their audience].

No ask beyond a look. If you want, I can give you [early access / a walkthrough / a weird edge case worth showing]. If you post about it after receiving anything free from me, please disclose that.

[Name] · [one link]
```

## Template 2: Newsletter editor

```text
Subject: Submission: [product] — [one-line what it does]

Hi [Name],

For [newsletter name]'s [section, e.g. "Tools"]:

[Product] — [one sentence: what it does, for whom]. [One proof fact with a link: release, benchmark, adoption.]
Link: [URL]   Licence/price: [MIT, free / $X]

Suggested blurb (edit freely, ~35 words):
"[Neutral, factual description your editor could paste.]"

Thanks for curating this.
[Name]
```

## Template 3: Podcast host

```text
Subject: Guest idea: [the story or argument, not the product]

Hi [Name],

I enjoyed episode [number/title], especially [specific point]. A topic your listeners might like: [contrarian or story angle, one line].

What I could cover:
- [Point 1 — a lesson with a concrete example]
- [Point 2 — data or a failure story]
- [Point 3 — practical advice listeners can use]

Background: [one line on who you are and what you built]. Previous talks/recordings: [link, if any].

Happy to fit your schedule; I'm in [timezone].
[Name]
```

## Template 4: Paid sponsorship brief (with disclosure clause)

```text
SPONSORSHIP BRIEF — [Product] × [Creator/Newsletter/Podcast]

1. Parties: [Sponsor legal name] ("Sponsor") and [Creator legal name] ("Publisher").
2. Placement: [format — e.g. 60–90 s mid-roll / primary newsletter slot / dedicated video].
   Publish date: [date] ± [days]. Audience: [as stated by Publisher].
3. Fee: [amount, currency], paid [50% on signing, 50% on publication / net 30].
4. Deliverables: [script review window], [link with UTM: URL?utm_source=...&utm_campaign=...],
   [discount code if any], [report of views/clicks/opens at 7 and 30 days].
5. Key facts Publisher may use: [list of true, sourced claims]. Publisher must not make
   claims outside this list about performance, security or pricing without Sponsor approval.
6. Creative control: Publisher's honest opinion. Sponsor may correct factual errors only.
   Publisher confirms they have used the product.
7. DISCLOSURE: Publisher will clearly and conspicuously disclose the paid relationship in
   every placement, in the content itself (spoken in audio/video, and in text at the top of
   written content or before the "more" fold), using plain words such as "Sponsored by" or
   "Paid partnership with [Sponsor]", and will turn on any platform paid-promotion label.
   Disclosure must comply with the FTC Endorsement Guides (16 CFR Part 255) and any law of
   the Publisher's audience's jurisdiction. Sponsor may withhold payment for placements
   without compliant disclosure.
8. Usage rights: Sponsor may [quote / repost] the content for [period] with credit.
9. Cancellation: [terms; kill fee].
10. Signatures and date.
```

Have a lawyer review real contracts; this brief is a starting point, not legal advice.

## Worked examples: Flakehound (fictional)

*All names are placeholders and all figures are **example values**.*

**Creator pitch**

> Subject: A CLI that tells you *why* a test is flaky
>
> Hi [Name], your "CI pipeline that doesn't lie" video is how I fixed our cache keys. I built Flakehound, an open-source CLI that reruns a failing test under controlled variation and prints the condition that breaks it. 20-second clip: [link]. I think it fits your "tool Tuesday" shorts because the before/after is visible in one terminal. No ask beyond a look; if you post after I send anything, please disclose it.

**Newsletter submission**

> Flakehound — open-source CLI (Rust, MIT) that detects, reproduces and explains flaky tests locally and in CI. Reached the Show HN front page on launch day *(example value — include only if true)*. Link: flakehound.dev.
> Suggested blurb: "Flakehound reruns intermittently failing tests under varied ordering, timing and parallelism, then prints the condition that makes them fail plus a one-line repro. Free, installs via brew, cargo, npx or a GitHub Action."

**Podcast pitch**

> Subject: Guest idea: "Flaky tests are bugs, not bad luck"
> Points: how ordering-dependent tests hide real race conditions (with a repro); what 140 beta users' *(example value)* flaky tests had in common; how a solo maintainer launched an OSS tool without an audience.

**Paid brief** — newsletter primary slot, fee $[X] *(get the real rate card from the publisher)*, link `flakehound.dev/?utm_source=[newsletter]&utm_campaign=launch`, disclosure line "Sponsored by Flakehound" at the top of the slot.

## Variations

- **Non-developer product (fictional "Pantrywise" meal-planning app):** pitch food, budgeting and family creators with a recipe-week challenge they can film; send no script, offer a free year *(disclose it)*; newsletter target is a local or budgeting newsletter, with a reader-benefit blurb.
- **Affiliate deal:** add commission rate, cookie window and the line "affiliate link — I earn a commission" to the disclosure clause.
- **Gifted product only:** shorter brief; keep clause 7; drop fee.
- **B2B:** target LinkedIn practitioners and industry podcasts; offer a customer co-guest.
- **Non-US audiences:** add the local regulator's disclosure wording (for example UK CAP code "#ad") — check the regulator's site.

## Pre-flight checklist

- [ ] Each target has used or would plausibly use the product; you have read or watched their recent work.
- [ ] 20–60 second demo clip and press kit linked ([press kit](../03-assets/05-brand-visuals-and-press-kit.md)).
- [ ] Tagged links per creator for attribution ([analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).
- [ ] Disclosure clause in every paid or gifted agreement, and you have checked the live post for it.
- [ ] Key facts list is true and sourced.
- [ ] Newsletter submission forms used where they exist.
- [ ] Paid spend only on placements whose audience matches your beachhead ([audience](../01-foundations/04-audience-icp-and-beachhead.md)).

## Common mistakes

- Paying for reach before the organic message converts.
- Letting a sponsored post run without disclosure, or accepting "#sp" buried among hashtags.
- Pitching a creator a feature list instead of a piece of content.
- Writing the creator's opinion for them.
- Pitching podcasts about your product instead of a story.
- No UTM or code, so you cannot tell which placement worked.

## Related

- [Influencers and creators](../04-channels/amplification/influencers-and-creators.md)
- [Podcasts and interviews](../04-channels/amplification/podcasts-and-interviews.md)
- [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md)
- [Paid advertising and sponsorships](../04-channels/amplification/paid-advertising-and-sponsorships.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Templates index](README.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md), [YouTube](../04-channels/social/youtube.md), [short-form video](../04-channels/social/short-form-video.md), [PLAYBOOK](../PLAYBOOK.md).
- Canonical references named: FTC Guides Concerning the Use of Endorsements and Testimonials in Advertising (16 CFR Part 255); FTC "Disclosures 101 for Social Media Influencers"; UK CAP Code.

**Verify before relying on this:**

- That the FTC Endorsement Guides were last revised in 2023 and still require clear and conspicuous disclosure of material connections, with advertiser liability — check the Endorsement Guides page on [ftc.gov](https://www.ftc.gov/).
- That free product counts as a material connection and that disclosures belong in the content, not only in a bio — check "Disclosures 101 for Social Media Influencers" on [ftc.gov](https://www.ftc.gov/).
- Paid-promotion label requirements on YouTube, Instagram and TikTok — check each platform's branded-content or paid-promotion policy in its help centre.
- UK disclosure wording ("#ad") — check the ASA/CAP guidance at asa.org.uk.
- Whether each target newsletter accepts submissions and how — check [developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) and the newsletter's own site.
