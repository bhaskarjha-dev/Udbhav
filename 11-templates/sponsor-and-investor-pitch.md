# Sponsor and Investor Pitch

> **Phase:** P1–P4 · **Outcomes:** O4, O5, O9 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- **Corporate sponsor pitch:** when a company's engineers depend on your project, or your audience is a company's customers. Send after launch, when you have usage evidence (P3–P4).
- **Sponsor tiers:** publish on your sponsor page (GitHub Sponsors, Open Collective or similar) before launch day so the money path exists before the traffic ([PLAYBOOK](../PLAYBOOK.md), step on money).
- **Grant application outline:** when a foundation or public programme funds work like yours (security, infrastructure, digital commons, research).
- **Investor blurb:** the paragraph a mutual contact forwards. Use when you are raising, or want investors to know you before you raise.
- **Monthly investor update:** from the first cheque, or for "pre-investors" you want to warm up.

Strategy: [open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md), [fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md), [monetization models](../07-monetization-and-funding/01-monetization-models.md).

## Rules in 60 seconds

1. **Proof before pitch.** Sponsors and investors respond to usage, retention and named users; the cascade puts this pitch after launch results ([PLAYBOOK](../PLAYBOOK.md)) `(heuristic)`.
2. **Sell what the sponsor gets**: risk reduction for a dependency they use, maintainer time on issues that affect them, recruiting reach, visibility to developers. Not charity.
3. **Platform terms:** GitHub Sponsors and Open Collective each have their own eligibility, fee and payout terms; read them before publishing tiers. To the author's knowledge GitHub charges no fee on personal-account sponsorships — verify on GitHub Docs. See [open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md).
4. **No pay-for-roadmap you can't honour.** Tier benefits must be deliverable by you; never sell control of the licence or security disclosures.
5. **Grants:** answer the funder's criteria in their order and words; respect deadlines and eligibility (some require a fiscal host or legal entity).
6. **Investors:** every number in a blurb or update must be true and defined (what counts as "active"). Fundraising is regulated; general solicitation and forward-looking statements have legal rules. Not legal or securities advice.
7. **Updates are consistent:** same metrics every month, good and bad.

## Template 1: Corporate sponsor pitch

```text
Subject: [Project] at [Company] — sponsorship proposal

Hi [Name],

[Company] uses [project] in [where: repos, product, CI — evidence: public dependency, issue, a conversation]. [Project] is maintained by [me / N people] in [spare time / partly funded].

What sponsorship funds over the next [6/12] months:
- [Concrete work item that benefits them — e.g. support for X, faster Y]
- [Security: response SLA, audits, signed releases]
- [Maintenance: issue triage within N days]

What [Company] gets (tier "[name]", [amount]/month):
- [Logo in README and docs / acknowledgement in release notes]
- [Quarterly call on roadmap input — input, not control]
- [Priority triage of issues filed by your engineers]

Proof: [downloads/installs, dependents, known users — sourced].

Could we talk for 20 minutes in the next two weeks? Sponsor page: [URL]. I can also invoice directly.

[Name]
```

## Template 2: Sponsor tiers

```text
| Tier | Price / month | For | Benefits |
|---|---|---|---|
| Supporter | [$5] | Individuals | Name in SPONSORS.md; thanks in releases |
| Backer | [$25] | Individuals, freelancers | Above + sponsor-only update every month |
| Team | [$100] | Small teams | Small logo in README; priority issue labelling |
| Company | [$500] | Companies relying on it | Logo in README and docs; quarterly roadmap call |
| Infrastructure | [$2,000+] | Companies with critical dependency | Above + security contact, response target, named in release notes |
Benefits never include: control of licence, private security embargoes beyond standard policy, or guaranteed features.
```

## Template 3: Grant application outline

```text
1. Summary (≤150 words): problem, who is affected, what you will build, amount, duration.
2. Problem and evidence: who depends on it (dependents, downloads, users) and what goes wrong without the work.
3. Fit with funder: quote the funder's stated priority and map each to your work.
4. Work plan: 3–6 milestones, each with deliverable, date, amount, and how completion is verified.
5. Budget: hours × rate per milestone; other costs; fiscal host fee if any.
6. Team: who, relevant past work (links).
7. Sustainability: what happens after the grant (sponsors, paid tier, foundation).
8. Openness: licence, where outputs are published, accessibility.
9. Risks and mitigations.
10. Reporting: how and when you will report progress.
```

## Template 4: One-paragraph investor blurb

```text
[Company] builds [product], a [category] for [whom] that [does what] — [the insight that makes it possible now]. Since [launch date], [traction fact with definition: N weekly active users / $X MRR / N paying teams], growing [Y% month over month over Z months]. [One named customer or proof point.] [Founder] previously [credible relevant fact]. We are raising [amount, round] to [use of funds]; [lead/commitments if any].
```

## Template 5: Monthly investor update

```text
Subject: [Company] update — [Month YYYY]: [one-line headline]

TL;DR: [one sentence: best news, worst news]

Metrics (same every month; definitions in footnote)
| Metric | This month | Last month | Change |
|---|---|---|---|
| [Primary metric, e.g. weekly active teams] | | | |
| [Revenue / MRR] | | | |
| [Burn] / [Runway in months] | | | |

Highlights: [2–4 bullets, concrete]
Lowlights: [1–3 bullets, honest; what you're doing about each]
Product: [shipped, next]
Team: [hires, departures]
Asks: [specific intros: "a platform engineering lead at a company with 500+ engineers", hiring help]

Thanks — [Name]
```

## Worked examples: Flakehound (fictional)

*Flakehound and "Flakehound Cloud" are fictional; every figure is an **example value**, not a real result.*

**Sponsor pitch (to a company whose public repos use the Flakehound GitHub Action)**

> Subject: Flakehound at [Company] — sponsorship proposal
>
> Hi [Name], 14 of [Company]'s public repositories *(example value)* run the Flakehound GitHub Action. I maintain Flakehound alone, in the evenings. A Company tier at $500/month *(example value)* would fund: Bazel support (your most-requested issue), a 72-hour security response target, and signed releases. You'd get your logo in the README and docs, a quarterly roadmap call (input, not control) and priority triage for issues your engineers file. Twenty minutes in the next two weeks?

**Investor blurb (one year later, if Flakehound Cloud exists)**

> Flakehound builds Flakehound Cloud, a team dashboard on top of the open-source Flakehound CLI, which detects and explains flaky tests. The CLI has 9,000 GitHub stars and 1,200 weekly active repositories *(example values)*; since the paid tier launched in [month], 38 teams pay *(example value)*, growing 15% month over month for four months *(example value)*. We are raising [amount] to hire two engineers. — Numbers must be real before this is sent.

**Monthly update headline:** "Flakehound — March: first $5k MRR month *(example value)*; churn rose after the pricing change".

## Variations

- **Non-developer product (fictional "Pantrywise" meal-planning app):** the "sponsor" is a brand partner (a grocery delivery service). Pitch audience fit and a co-marketing offer, disclose any paid placement to users, and replace the GitHub metrics with active households and retention.
- **Research project:** grant outline dominates; replace dependents with citations and datasets; see [research scenario](../09-scenarios/05-research-breakthrough-or-paper.md).
- **Crowdfunding (hardware, games):** tiers become reward levels; see [hardware scenario](../09-scenarios/07-hardware-or-physical-product.md).
- **Accelerator application:** reuse the blurb and the update metrics table; see [accelerators, programmes and credits](../07-monetization-and-funding/04-accelerators-programs-and-credits.md).

## Pre-flight checklist

- [ ] Sponsor page live with tiers before T0.
- [ ] Every benefit is something you can deliver for 12 months.
- [ ] Usage evidence defined and sourced (downloads, dependents, active users).
- [ ] Grant answers mapped to the funder's stated criteria; eligibility confirmed.
- [ ] Investor numbers defined consistently; nothing rounded up.
- [ ] Legal review for any fundraising communication (Tier M/L) — not legal advice.
- [ ] Update metrics chosen once and kept.

## Common mistakes

- Asking for sponsorship as charity rather than offering value.
- Tiers that promise roadmap control or features you can't build.
- Generic grant text that ignores the funder's priorities.
- Vanity metrics (stars, page views) in an investor blurb without usage or revenue.
- Updates that stop when the news is bad.

## Related

- [Open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [Fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)
- [Monetization models](../07-monetization-and-funding/01-monetization-models.md)
- [Partnerships, integrations and co-marketing](../04-channels/amplification/partnerships-integrations-and-comarketing.md)
- [Templates index](README.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md), [monetization models](../07-monetization-and-funding/01-monetization-models.md), [PLAYBOOK](../PLAYBOOK.md).
- Tier prices and grant structure are illustrative `(heuristic)`, not market data.

**Verify before relying on this:**

- GitHub Sponsors fees, eligibility and payout terms — check "GitHub Sponsors" in GitHub Docs (docs.github.com).
- Open Collective and fiscal-host fees — check opencollective.com and the chosen host's terms.
- Whether a grant programme requires a legal entity or fiscal host — check the funder's official call page.
- Rules on general solicitation and forward-looking statements when fundraising — check with counsel and, in the US, sec.gov.
- Disclosure rules for paid brand partnerships in consumer variations — check the FTC Endorsement Guides on ftc.gov.
