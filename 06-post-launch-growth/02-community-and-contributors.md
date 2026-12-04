# Community and Contributors

> **Phase:** P1–P4 · **Outcomes:** O3, O8, O9, O7 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Community is a retention and referral engine, not a launch channel.** Start one only when you can answer questions within a day; an empty, unanswered Discord signals a dead project (heuristic).
- **Recruit the first 100 members by hand,** one conversation at a time, from beta users, issue reporters and people who already talk about the problem. Do not wait for them to arrive from the launch.
- **Design a contributor ladder** (user → reporter → contributor → regular → maintainer) with an explicit, documented step up at each rung and a person who helps people climb it, following the users → contributors → maintainers funnel referenced in [objectives](../01-foundations/03-objectives-and-outcome-map.md).
- **Write governance early and short:** licence, CODE_OF_CONDUCT, CONTRIBUTING, SECURITY, and a GOVERNANCE file that says who decides and how that changes as the project grows.
- **Recognise publicly and specifically:** release notes credits, all-contributors tables, maintainer titles, swag only after substance.
- **Burnout is the default failure mode of successful open source.** Set boundaries before the launch spike: response-time expectations, triage rotation, automation, the right to say no, and funding ([sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)).

## 1. Decide whether and where to host a community

| Option | Strength | Weakness | Choose when |
|---|---|---|---|
| GitHub Discussions | Next to the code, indexed by search engines, low effort | Less real-time | Default for Tier S OSS |
| Discord | Real-time, popular with developers and gamers | Content not indexed by search; noisy; history hard to search | You can staff it daily and want live help or events |
| Slack | Familiar to B2B users | Free-plan history limits (check Slack's pricing page) | Enterprise or B2B audiences |
| Discourse forum | Searchable, structured, durable | Hosting or fee | Q&A-heavy products with long-lived answers |
| Matrix / Zulip | Open, threaded (Zulip) | Smaller audience | Communities valuing openness |

Rule (heuristic): start with **one** space. Searchable Q&A (Discussions or Discourse) compounds into [durable discoverability](../04-channels/amplification/seo-and-content-marketing.md); chat does not. See [Discord, Slack and Telegram communities](../04-channels/social/discord-slack-telegram-communities.md) for platform mechanics.

## 2. The first 100 members

Procedure (P1 through P3):

1. **List 150 names** before launch: beta users ([beta seeding](../02-pre-launch/03-beta-seeding-and-social-proof.md)), people who starred or opened issues, people who complained about the problem publicly, supporters ([supporter mobilisation](../02-pre-launch/04-supporter-and-relationship-mobilization.md)).
2. **Invite personally**, one message each, naming why you thought of them. Mass invites convert poorly (heuristic).
3. **Seed content before opening:** a welcome post, five real FAQ threads answered, a roadmap thread, a "show what you built" thread.
4. **Welcome each new member by name in the first 24 hours** and ask one question: what are you trying to do? (Also ask how they heard about you; see [dark-social attribution](../08-measurement/02-analytics-attribution-and-tooling.md).)
5. **Answer everything within a day** during P2–P3. Fast first replies are the strongest early retention lever for a community (heuristic).
6. **Do things that do not scale:** pair on setup over a call, fix the bug they hit and tag them in the release note, feature their use case.
7. **Turn members into helpers:** when someone answers another member's question, thank them publicly and invite them to the contributor track.
8. **Measure** weekly active posters, median time to first reply, share of questions answered by non-maintainers ([metrics](../08-measurement/01-metrics-and-kpis.md)).

**Flakehound (fictional):** the developer DMs 40 beta testers and 60 people who posted about flaky tests in the last year, opens GitHub Discussions with five seeded threads, and runs a weekly 30-minute "flaky test clinic" call in P3, where users bring a failing suite.

## 3. The contributor ladder

| Rung | What they do | What you provide to move them up | Signal to invite them up |
|---|---|---|---|
| User | Uses the tool | Quickstart, docs, clear issue templates ([docs](../03-assets/04-docs-quickstart-and-onboarding.md)) | Opens a good issue |
| Reporter | Files issues, answers questions | Labels, thanks, "would you like to fix this?" | Suggests a fix |
| First-time contributor | First PR (docs, tests, small fix) | `good first issue` labels with context, CONTRIBUTING, dev container, fast review (within days) | Second PR |
| Regular contributor | Repeat PRs, reviews others | Mentoring, design discussions in public, credit in releases | Reviews others well, sustained for months |
| Triager / committer | Labels, merges in an area | Triage permissions, area ownership | Good judgment, trusted |
| Maintainer | Owns releases, direction | Governance seat, share of funding | Chosen by existing maintainers per governance |

Practices:

- Keep 5–10 `good first issue` items open with the files to touch, the expected change and how to test (heuristic).
- Review first-time PRs within 48–72 hours; a slow first review loses most newcomers (heuristic).
- Write down how to become a committer and maintainer. Unwritten paths favour insiders.
- Offer non-code rungs: docs, translations, design, community moderation, talks, examples.

## 4. Governance

Minimum files at launch (see [GitHub repo and README](../03-assets/03-github-repo-and-readme.md)):

- `LICENSE` — an OSI-approved licence; decide before launch, relicensing later is costly and can split the community ([case studies](../10-case-studies/01-open-source-and-developer-tools.md)).
- `CODE_OF_CONDUCT.md` — the Contributor Covenant is the common default; name a real contact and enforce it.
- `CONTRIBUTING.md` — setup, tests, style, PR process, DCO or CLA choice (DCO is lighter; a CLA lets a company relicense and deters some contributors).
- `SECURITY.md` — private reporting channel; GitHub supports private vulnerability reporting.
- `GOVERNANCE.md` — model and decision process.

| Model | How decisions are made | Fits |
|---|---|---|
| BDFL / single maintainer | Founder decides | Tier S at launch; document succession |
| Maintainer council / meritocratic | Maintainers decide by lazy consensus, vote on disputes | Growing projects with several regulars |
| Company-led open source | Company maintainers decide, public roadmap | Startup OSS with a paid product ([monetization](../07-monetization-and-funding/01-monetization-models.md)) |
| Foundation | Neutral foundation (Linux Foundation, CNCF, Apache, OpenJS, Python Software Foundation and others) holds trademarks and process | Standard-setting, multi-vendor adoption (`O9`); the MCP donation in [objectives](../01-foundations/03-objectives-and-outcome-map.md) is an example |

Decide early who owns the trademark and domain; that is what a foundation transfer would move. Not legal advice.

## 5. Recognition

- **Release notes credit** every contributor by handle, every release.
- **All-contributors** style table in the README recognises non-code work.
- **Titles and permissions** are the most valued recognition for serious contributors (heuristic).
- **Spotlights:** monthly "contributor of the month" post, guest posts on your blog, co-presenting talks.
- **Money:** pass through sponsorship to contributors where possible; GitHub Sponsors and Open Collective support this ([sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)).
- **Swag** after real contributions, not as bait. Contribution-for-swag campaigns can flood a repository with low-quality PRs (Hacktoberfest's spam problems led its organisers to make participation opt-in for repositories; verify current rules on the Hacktoberfest site).

## 6. Events

| Event | Cadence | Tier | Purpose |
|---|---|---|---|
| Office hours / clinic call | Weekly or fortnightly | S | Activation help, feedback |
| Community call with roadmap | Monthly | S–M | Transparency, contributor recruitment |
| Release livestream / demo | Per major release | S–M | Re-launch moment ([continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md)) |
| Hackathon or contribution sprint | Quarterly | M | Burst of contributions, integrations |
| Meetup talks, conference booths, own conference | Ad hoc / annual | M–L | Reach and depth ([events and talks](../04-channels/amplification/events-conferences-and-talks.md)) |

Record calls, publish notes, and turn questions into docs.

## 7. Ambassador and champion programmes

Run one only after you have organic advocates (Tier M–L, heuristic: dozens of active members who already recommend you).

1. **Select** people already helping, writing or speaking about you.
2. **Define the exchange:** what you give (early access, a direct line to the team, travel or talk support, swag, credit, a stipend) and what you ask (a talk, posts, answering questions, local meetups) — light and explicit.
3. **Require disclosure** of any compensation or perks when they post about you; undisclosed endorsements break advertising rules in many jurisdictions and platform rules ([ethics](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
4. **Review every six months;** retire inactive ambassadors gracefully.
5. **Measure** talks given, content produced, community answers, and attributed signups.

Long-running examples of champion programmes include Microsoft's MVP programme, GitHub Stars and the Google Developer Experts programme; check each programme's official page for current terms before modelling on them.

## 8. Developer relations

DevRel connects the product to developers through **content, community and product feedback**. Practical shape by tier:

- **Tier S:** the founder is DevRel. Spend a fixed weekly block (for example four hours) on answering, writing one useful post, and turning top questions into docs.
- **Tier M:** a first DevRel hire once there is product truth and a community to serve; measure by activation and community health, not follower counts.
- **Tier L:** DevRel team split into advocacy (talks, content), community (moderation, programmes), and developer experience (docs, SDKs, samples), with a feedback loop into product.

Good DevRel metrics: time to first reply, docs-driven activation, integrations built by the community, share of questions answered by the community. Bad: impressions alone ([metrics](../08-measurement/01-metrics-and-kpis.md)).

## 9. Maintainer burnout and how to prevent it

**What is known (from author knowledge; verify the specific figures before quoting):** Tidelift's annual maintainer surveys repeatedly report that a majority of maintainers are unpaid and that many have considered quitting, citing stress and lack of compensation; [objectives](../01-foundations/03-objectives-and-outcome-map.md) quotes Tidelift's "60% of maintainers are still not paid" headline (marked unverified first-hand there). Nadia Eghbal's *Roads and Bridges* (Ford Foundation, 2016) and *Working in Public* (2020) describe how popular projects concentrate work on very few maintainers while demand from users grows. The 2024 xz-utils backdoor showed the security cost: an overstretched lone maintainer was socially pressured into handing over access. The Linux Foundation and OpenSSF publish further survey work on maintainer sustainability.

Launches make this worse: a spike can bring hundreds of issues in a week to a single maintainer (heuristic).

Prevention playbook:

1. **Set expectations in writing before launch:** a support statement in the README ("best effort; responses within a week; paid support via…").
2. **Templates and automation:** issue forms requiring reproduction, labels, a stale bot used kindly, CI that checks PRs before you look.
3. **Triage windows:** batch issues in fixed sessions instead of reacting all day; turn off notifications outside them.
4. **Say no publicly with a reason:** a "non-goals" section in the README and a polite closing template.
5. **Share the load early:** promote triagers and co-maintainers per section 3; aim for a bus factor of at least two within six months (heuristic).
6. **Enforce the code of conduct:** entitled or abusive users drain more energy than bugs; block and move on.
7. **Fund the work:** sponsorship, grants, paid tiers, or employer time ([sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md), [monetization](../07-monetization-and-funding/01-monetization-models.md)).
8. **Plan exits:** document how to hand over or archive the project; archiving with a clear notice is better than silent abandonment.
9. **Track a guardrail:** maintainer hours per week and open-issue age on the [launch scorecard](../08-measurement/01-metrics-and-kpis.md).

## Related

- [Converting spikes into compounding assets](01-converting-spikes-into-compounding-assets.md)
- [Activation, retention and feedback loops](03-activation-retention-and-feedback-loops.md)
- [Growth loops and product-led distribution](04-growth-loops-and-product-led-distribution.md)
- [Virality and word-of-mouth mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)
- [Solo developer open-source tool scenario](../09-scenarios/01-solo-developer-open-source-tool.md)
- [Open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

- Repository files relied on: [objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md) (contributor funnel, Tidelift headline, MCP foundation donation), [GitHub repo and README](../03-assets/03-github-repo-and-readme.md), [sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md).
- Canonical references named: Nadia Eghbal, *Roads and Bridges* (Ford Foundation, 2016) and *Working in Public* (Stripe Press, 2020); Tidelift State of the Open Source Maintainer reports; Contributor Covenant; the xz-utils incident (CVE-2024-3094).

**Verify before relying on this:**

- Tidelift maintainer-survey figures on pay and quitting — Tidelift's published maintainer survey reports.
- xz-utils backdoor facts (CVE-2024-3094, March 2024) — the NVD entry and OpenSSF write-ups.
- Hacktoberfest opt-in rules for repositories — the official Hacktoberfest site.
- Slack free-plan message-history limits — Slack's pricing page.
- GitHub private vulnerability reporting availability — GitHub Docs, "Privately reporting a security vulnerability".
- Current terms of Microsoft MVP, GitHub Stars and Google Developer Experts — each programme's official page.
- Disclosure rules for compensated ambassadors — the advertising regulator in your jurisdiction (for example the US FTC Endorsement Guides); not legal advice.
