# Open Source Sponsorship and Grants

> **Phase:** P1–P4 · **Outcomes:** O4, O5 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **Expect coffee money from individuals and real money only from organisations and grants.** In Tidelift's 2024 survey [60% of maintainers were unpaid and 12% earned most or all of their income from maintenance](https://forum.fossunited.org/t/opinionated-summary-of-tidelift-state-of-open-source-maintainer-report/4066). GitHub Sponsors has paid [more than $100 million to over 70,000 maintainers and organisations](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/) since 2019: about $1,400 per recipient over seven years if it were spread evenly, which it is not (inference).
- **Organisations move the needle.** GitHub reports each organisation-funded sponsorship is worth ["nearly 15x more than the average individual sponsorship"](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/). Build company tiers, an invoice path and a one-page pitch, and start with companies that already have a budget line: [Open Source Pledge](https://opensourcepledge.com/join/) members commit $2,000 per developer per year, and employee-nominated funds such as [Microsoft's](https://github.com/microsoft/foss-fund) need one insider to put your name forward.
- **Launch-day set-up takes about an hour:** GitHub Sponsors ([no fee on sponsorships from personal accounts, up to 6% from organisations](https://docs.github.com/en/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes)), `FUNDING.yml`, a `funding.json` manifest and a sponsor page. Add a fiscal host ([Open Source Collective 10%](https://docs.oscollective.org/welcome-and-introduction-to-osc/fees), [SPI 5%](https://www.spi-inc.org/projects/associated-project-howto/), [Conservancy 10%](https://sfconservancy.org/projects/apply/)) when companies need invoices and contracts or when more than one person shares the money.
- **Grants are the best-paid hours you will spend, and the slowest.** NLnet (€5,000–€50,000, a deadline every two months), Sovereign Tech Fund (work above €50,000, up to 18 weeks of review), FLOSS/fund ($10,000–$100,000, quarterly), GitHub Secure Open Source Fund ($10,000), Alpha-Omega (quarterly seasons), NSF PESOSE (up to $1.5M). Apply before you need the money.
- **Check status before you plan: many well-known programmes changed in 2025–2026.** NGI Zero Commons Fund, Google Season of Docs, CZI's EOSS, NSF POSE, RIPE's Community Projects Fund and Polar's sponsorship features have ended or been replaced; Mozilla's MOSS and OTF's FOSS Sustainability Fund are closed to applications.
- **Sponsorware works only with an audience, and bounties are a tool for scoped work, not an income.** curl ended its bug bounty in January 2026 when [fewer than 5% of submissions were real vulnerabilities](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/).
- Not legal or tax advice: sponsorship income is taxable, and grants and fiscal hosts come with contracts.

## What changed in 2025–2026

| Was | Status as of Nov 2026 | Use instead |
|---|---|---|
| NGI Zero Commons Fund (NLnet, [€21.6 million](https://ngi.eu/ngi-zero-eu-investment/)) | ["The thirteenth and final call ... closed on June 1st 2026"](https://nlnet.nl/commonsfund/) | NLnet's Open Internet Stack funds (Restack, CodeSupply, open call); deadlines moved to the 3rd of odd months ([NLnet](https://nlnet.nl/news/2026/20260903-call.html)) |
| Google Season of Docs | ["has concluded after six great years"](https://developers.google.com/season-of-docs) (2019–2024) | Sovereign Tech Fellowship (covers technical writers), grants with a documentation work package |
| CZI Essential Open Source Software for Science | [Cycle 6 closed](https://chanzuckerberg.com/eoss/); [193 grants over six funding cycles](https://chanzuckerberg.com/blog/open-source-software-science-impact/) | [Open Source for Science Fund](https://os4science.org/news/open-source-for-science-fund-launch/), launched 4 May 2026 |
| NSF POSE | [Archived](https://www.nsf.gov/funding/opportunities/pose-pathways-enable-open-source-ecosystems/505982/nsf24-606): "See NSF 26-506" | [PESOSE (NSF 26-506)](https://www.nsf.gov/funding/opportunities/pesose-pathways-enable-secure-open-source-ecosystems/nsf26-506/solicitation), posted 19 February 2026 |
| RIPE NCC Community Projects Fund (€250,000 a year) | [Discontinued](https://www.ripe.net/community/community-initiatives/cpf/) by board decision, March 2025 | NLnet, SIDN Fonds (Netherlands) |
| Mozilla Open Source Support (MOSS) | Applications closed: ["on indefinite hiatus"](https://www.mozilla.org/en-US/moss/) since 2020 | Mozilla Foundation [Incubator and Fellowships](https://www.mozillafoundation.org/en/what-we-do/grantmaking/) |
| OTF FOSS Sustainability Fund | ["Not currently accepting applications"](https://www.opentech.fund/funds/free-and-open-source-software-sustainability-fund/) | Watch the page; Sovereign Tech Fund for similar infrastructure work |
| Polar issue funding and donations | Polar is now a merchant of record for selling software; its [documentation index](https://polar.sh/docs/llms.txt) no longer mentions donations, sponsorship or issue funding (checked 28 Nov 2026) | GitHub Sponsors, Open Collective. Polar's current product is covered in [01-monetization-models.md](01-monetization-models.md) |
| Bountysource | Treat as defunct: an open issue on its own repository reports [cash-outs unpaid since 2023](https://github.com/bountysource/core/issues/1586) | See the bounties section |
| Tidelift (independent) | [A Sonar company](https://www.sonarsource.com/open-source-maintainers/) since the acquisition announced on [17 December 2024](https://www.sonarsource.com/company/press-releases/sonar-to-acquire-tidelift/); still pays maintainers | Unchanged for maintainers |
| Open Collective (venture-backed company) | The platform has been run by the non-profit [OFi Consortium since October 2024](https://opencollective.com/pricing); hosts moved from a 15% revenue share to [activity-based subscriptions from March 2026](https://documentation.opencollective.com/why-open-collective/pricing) | Unchanged for projects: you still pay your host's fee |

New since late 2024: the Open Source Pledge, FLOSS/fund, the GitHub Secure Open Source Fund, the Sovereign Tech Fellowship, the Open Source Endowment, Alpha-Omega's seasonal grants and a pilot for an EU Sovereign Tech Fund. All are covered below.

## Sponsorship platforms

Fees and terms as of 28 November 2026, read from each platform's own pages unless marked.

| Platform | What it is | What it costs you | Availability and conditions |
|---|---|---|---|
| **GitHub Sponsors** | Recurring and one-time sponsorship on your profile and repositories | [0% on sponsorships from personal accounts; up to 6% on those from organisation accounts (3% card processing + 3% GitHub), 3% when the organisation pays by invoice](https://docs.github.com/en/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes) | [Anyone who contributes to open source and lives in a supported region](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/about-github-sponsors-for-open-source-contributors) (103 regions; waitlist elsewhere). Payout to your own Stripe Connect account or a supported fiscal host. [Up to 10 monthly and 10 one-time tiers, maximum $12,000 a month; a tier can unlock a private repository](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/managing-your-sponsorship-tiers) |
| **Open Collective** with a fiscal host | Public budget page; the host holds the money, pays expenses and signs contracts | The host's fee ([Open Source Collective: 10% of incoming funds](https://docs.oscollective.org/welcome-and-introduction-to-osc/fees)) plus payment-processor fees; donors may add an optional platform tip | You need a host or your own legal entity. Open Source Collective is a US 501(c)(6) hosting [more than 2,500 projects](https://oscollective.org/) |
| **Liberapay** | Recurring donations; non-profit, based in France | [No platform cut; payment-processing fees only](https://liberapay.com/about/faq) | Donations only, with no rewards or contract. [Capped at $100 per week per donor](https://en.liberapay.com/about/). [Stripe payouts in 41 countries; PayPal in more than 100](https://liberapay.com/about/payment-processors) |
| **Ko-fi** | Tips, memberships, shop, commissions | [0% on simple tips; 5% service fee on other payment types, or $12 a month (Gold) for 0%; card processing on top](https://ko-fi.com/gold) | Changed: "You no longer need Ko-fi Gold" to use every feature |
| **Buy Me a Coffee** | Tips, memberships, digital sales | [5% platform fee, plus Stripe's 2.9% + $0.30, 0.5% for payouts, +1% international and +0.5% on subscription payments](https://help.buymeacoffee.com/en/articles/8105744-how-to-calculate-charges-on-your-payment) | Bank payouts in supported countries |
| **Patreon** | Memberships | A standard platform fee, 10% according to search results, for creators who launch after 4 August 2025; payment processing on top (unverified first-hand: [Patreon's help article](https://support.patreon.com/hc/en-us/articles/36426991446797-A-standard-platform-fee-for-new-creators-effective-after-August-4-2025) refuses automated access) | Can be linked so that Patreon members count as GitHub sponsors |
| **thanks.dev** | A donor funds its whole dependency tree; you receive your share | Fee not published on a page I could read (unverified) | Log in with GitHub or GitLab; donations trickle "3 levels deep" through the dependency tree ([reported by gritt.io](https://www.gritt.io/company/thanks-dev/)) |
| **Tidelift** | Pays "lifters" to keep their packages to enterprise standards | Earned income, not a donation; amounts depend on subscriber usage and are not published ([reported by OSS.Fund](https://www.oss.fund/tidelift/)) | Package ecosystems its customers use; you apply per package |
| **ecosyste.ms Funds** | Pooled funds per language ecosystem, distributed to dependencies | Nothing to set up beyond funding links | Small so far: the largest fund listed shows [$48,193 donated to 1,535 projects](https://funds.ecosyste.ms/) |
| **Open Source Endowment** | An endowment whose returns fund critical projects | Nomination, not application | New: [$777K fund, 117 donors, 4 grants distributed](https://endowment.dev/) |

Notes:

- **Start with GitHub Sponsors.** It has the lowest fee, sits where your users already are, and the sponsor button accepts every other platform: `FUNDING.yml` supports [GitHub, Patreon, Open Collective, Ko-fi, Tidelift, Liberapay, IssueHunt, Polar, Buy Me a Coffee, thanks.dev and up to four custom URLs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository).
- **Use Liberapay when your users distrust commercial platforms** or you are in a country GitHub Sponsors does not serve. Be realistic about scale: its whole network [moved $25,362 in its last weekly payday, among 16,651 users](https://liberapay.com/about/stats).
- **Ko-fi, Buy Me a Coffee and Patreon are creator tools.** They fit when you also sell content or memberships to a non-developer audience; companies rarely pay through them (heuristic).
- **Do not spread across five platforms.** One primary link converts better than a menu, and every extra platform is another tax form and payout threshold (heuristic).

## Launch-day set-up

Tier S, about an hour. Do it before launch day so that the spike finds a working button ([README and repo](../03-assets/03-github-repo-and-readme.md)).

- [ ] Decide who receives the money: you, an organisation account, or a fiscal host. On GitHub Sponsors [the fiscal-host choice can only be made at sign-up](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/using-a-fiscal-host-to-receive-github-sponsors-payouts).
- [ ] Create the GitHub Sponsors profile with a goal and three to six tiers, including at least two priced for companies.
- [ ] Add `.github/FUNDING.yml`.
- [ ] Publish a [`funding.json`](https://fundingjson.org/) manifest, "an open JSON manifest for describing FOSS funding requirements". FLOSS/fund requires it, and it makes your needs machine-readable.
- [ ] Add a "Sponsor" page that says what the money buys, who uses the project, and how a company gets an invoice.
- [ ] Add the sponsor link to the README, docs footer and release notes, and to the funding field of your package registry where one exists (heuristic).
- [ ] Write down what sponsors do not get: control of the roadmap, private security disclosures, or undisclosed promotion ([ethics and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).

## How to win corporate sponsors

1. **Know what they are buying.** GitHub's documentation lists why organisations sponsor: ["Sustaining specific libraries that your organization's work depends on"](https://docs.github.com/en/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes), investing in an ecosystem, brand awareness, and thanks. Sentry's founder is blunter: membership of the Pledge ["gives us ROI in two major ways: brand marketing, and securing our supply chain"](https://opensourcepledge.com/). Sell reduced risk and visibility. A maintainer who studied this concluded that ["Businesses are used to exchanging value for money"](https://vadimdemedes.com/posts/generating-income-from-open-source) and will not add an expense "out of goodwill".
2. **List 20–50 companies that already depend on you** (heuristic): employers of issue authors and contributors, public "used by" data, companies that mention you in engineering posts ([GitHub discovery](../04-channels/developer-ecosystem/github-discovery-and-trending.md)).
3. **Mark the ones with a budget line.**
   - *Open Source Pledge members* commit to ["Pay $2,000 per full-time equivalent developer on staff directly to any Open Source maintainers or foundations"](https://opensourcepledge.com/join/) each year and to publish who they paid. Only [cash counts](https://opensourcepledge.com/about/). Their reports are a prospect list: Zerodha's shows [$823,281 paid in 2025](https://zerodha.com/open-source/2025-report/).
   - *Employee-nominated funds.* Microsoft's FOSS Fund distributes ["up to $12,500 USD"](https://github.com/microsoft/foss-fund) each quarter; "Any employee or intern at Microsoft can nominate a project", the project needs a way to receive funds ("GitHub Sponsors is preferred!") and cannot be owned by a Microsoft employee. Spotify's fund began in 2022 with [100K EUR and engineers nominating projects](https://engineering.atspotify.com/2022/04/announcing-the-spotify-foss-fund). Indeed published the [framework](https://github.com/indeedeng/FOSS-Contributor-Fund) other companies copy.
   - *Companies already sponsoring similar projects*, visible on those projects' sponsor lists.
4. **Find the insider.** In every mechanism above, an engineer who uses your project is the nominator, the voter or the internal champion. Ask that person which route their company uses and who approves it (heuristic).
5. **Remove procurement friction.** GitHub's pitch to sponsors is that ["Corporations like Microsoft like it because all their payments go out as a single invoice"](https://github.com/open-source/sponsors), and invoiced billing saves the organisation the 3% card fee. If a company cannot pay through GitHub, a fiscal host can issue the invoice and sign the contract. Offer an annual amount as well as a monthly one.
6. **Price tiers for budgets, not for gratitude** (heuristic ladder; adjust to your users):

   | Tier | Price | Buyer | What they get |
   |---|---|---|---|
   | Supporter | $5–$25 a month | Individuals | Thanks, sponsor badge |
   | Team | $100–$250 a month | Small companies | Name in the sponsors file, quarterly update |
   | Sponsor | $500–$1,000 a month | Companies with you in production | Logo in README and docs, labelled as sponsorship |
   | Partner | $2,500 a month and up | Companies for whom you are critical | Priority issue triage, a scheduled call, early access through a tier-linked private repository |

7. **Send a one-page pitch** ([template](../11-templates/sponsor-and-investor-pitch.md)): evidence of their use, the risk if maintenance stops, what the money buys in hours and outcomes, the tier you propose, and the payment path. Ask for a specific amount (heuristic).
8. **Report.** Send sponsors a short monthly update and publish an annual funding report. Pledge members must publish their payments every year; give them something worth citing (heuristic).
9. **Be findable by automated funders.** GitHub says a Sponsors profile means ["You will automatically appear in worldwide recommendations to partners who are eager to invest in their open source dependencies"](https://github.com/open-source/sponsors). Dependency-based funds read the funding links you publish.

Timing: ask when attention is high, at launch, a major release, a security fix or a public incident. When Tailwind's layoffs became public in January 2026, the Open Source Pledge published ["You Have No Excuse for Tailwind"](https://opensourcepledge.com/blog/you-have-no-excuse-for-tailwind/) within days. A crisis does bring sponsors; do not make it the plan (inference).

## Sponsorware

Sponsorware releases something to sponsors first and to everyone later. Caleb Porzio's definition: ["Build and release the package exclusively to people who sponsor me on GitHub, but after reaching a certain number of sponsors, make the package fully open-source and available to all."](https://calebporzio.com/sponsorware)

How to run it:

1. Pick a self-contained addition: a plugin, an integration, a CLI subcommand. Never withhold the core or a security fix.
2. Announce three things together: what it does, the tier that unlocks it, and the sponsor count or date at which it becomes open source.
3. Deliver through a private repository attached to a GitHub Sponsors tier.
4. When the threshold is reached, open it, thank the sponsors by name, and announce the next item.

What it produced: Porzio had 23 sponsors and $573 a month, set a threshold of 75 sponsors, reached it the next evening and was at $1,560 a month ([February 2020](https://calebporzio.com/sponsorware)). Four months later his run-rate was $112,680 a year, but he wrote that sponsor-only screencasts, not sponsorware, were ["where the VAST majority of my sponsorships came from"](https://calebporzio.com/i-just-hit-dollar-100000yr-on-github-sponsors-heres-how-i-did-it), and that sponsorware "requires me to have a constant stream of new ideas".

Variants:

- **Sponsor-only education**: screencasts, deep dives, office hours. This was Porzio's durable driver.
- **Early access**: sponsors get builds or features some weeks before the public release.
- **Maintenance fee**: the source stays open; companies pay for binaries and for taking part in issues and pull requests. WiX Toolset charges [$10 a month for companies of up to 20 people, rising to $60 for 100 or more, and had 64 sponsors including Microsoft](https://blog.pragmaticengineer.com/creative-ways-to-fund-open-source-projects/) (reported by The Pragmatic Engineer). The model's site calls it ["not a support contract and not a license fee"](https://opensourcemaintenancefee.org/).

Honest limits: every public success had an audience first (survivorship); sponsors often cancel once the item is public (heuristic); and each release becomes something you maintain for ever. The models are compared with other ways to charge in [01-monetization-models.md](01-monetization-models.md).

## Grants and funds

Grants pay for defined work over months. Most want infrastructure that others build on, a concrete work plan, and an open licence. Eligibility, amounts and dates below are as of November 2026.

### Infrastructure and public-interest funds

| Programme | Who can apply | Amount | Cadence and timing | Notes |
|---|---|---|---|---|
| [NLnet](https://nlnet.nl/propose/): Restack, CodeSupply, open call (EU "Open Internet Stack", successor to NGI Zero) | Individuals and organisations. EU-supported funds "require a strong European dimension; usually this means applicants should (mostly) be from Horizon Europe-eligible countries" | "Between € 5 000 and € 50 000 for a first grant" | Deadline every two months, now on the 3rd of odd months; next 3 January 2027, 12:00 CET | Technical development only; open licences; proposals "should be made by humans, not AI". Volume is high: [44, 57, 67, 60 and 47 projects](https://nlnet.nl/news/) were announced in the 2026 rounds. [CodeSupply](https://nlnet.nl/codesupply/) reserves €400,000 for open calls on supply-chain metadata; [Restack](https://nlnet.nl/restack/) covers the wider stack |
| [Sovereign Tech Fund](https://www.sovereign.tech/programs/fund) (Germany's Sovereign Tech Agency) | Projects worldwide that develop or maintain "open digital base technologies": libraries, package managers, protocols, developer tools | The work must cost more than €50,000 | Applications through its platform; checks and review "can take up to 10 weeks", scoping and expert consultation "up to 8 weeks", then contracting | Not eligible if another public body already funds the same activities |
| [Sovereign Tech Fellowship](https://www.sovereign.tech/programs/fellowship) | Maintainers, community managers and technical writers of critical infrastructure | Freelance: 3–12 months, 6–32 hours a week, negotiated hourly rate. Employment (Germany): €64,000–€82,000 a year full-time, two years | One round a year so far; 2026 applications closed on 6 April for up to twelve fellows | The rare programme that pays for maintenance itself rather than a project |
| [FLOSS/fund](https://floss.fund/) (Zerodha, India) | "Individuals, projects, groups, communities, or organisations" anywhere, for "existing, widely used, and impactful projects" | [Up to $100,000 a year per project; requests of $10,000 minimum, then multiples of $25,000](https://floss.fund/faq/); $1 million a year in total | Publish a `funding.json` and submit its URL; the committee decides "at the end of every quarter"; paperwork "can take up to 4 weeks" | First tranche: $325k to 9 projects (May 2025) |
| [GitHub Secure Open Source Fund](https://github.com/open-source/github-secure-open-source-fund) | Individual maintainers or small teams of projects with real adoption | $10,000 per project ($6,000 during the programme, $2,000 at the 6- and 12-month check-ins) plus $10,000 in Azure credits | Rolling applications, cohort sessions; 20 hours in total, including a three-week security programme | Paid through GitHub Sponsors. Sessions so far covered 71, 67 and 50 projects. Launched with [$1.25 million for 125 projects](https://github.blog/news-insights/company-news/announcing-github-secure-open-source-fund/) |
| [OpenSSF Alpha-Omega](https://alpha-omega.dev/grants/how-to-apply/) | Maintainers of critical projects, for security work | Varies; a [$250,000 grant to the CPAN Security Group](https://alpha-omega.dev/) is a recent example | Four seasons a year; each a 12-week cycle: submission in month 1, co-designed statement of work in month 2 | Judged on security impact |
| [Mozilla Foundation](https://www.mozillafoundation.org/en/what-we-do/grantmaking/) | Builders of public-interest technology | The [Incubator](https://www.mozillafoundation.org/en/what-we-do/grantmaking/incubator/) offers "significant, non-dilutive funding" to working technologies; fellowship terms were not verifiable first-hand (unverified) | Open calls; check the page | More than $35 million invested over the last decade across all programmes |
| [Open Source Endowment](https://endowment.dev/) | Nominated critical projects | Four grants so far | Nomination | A US 501(c)(3) with a $777K fund |
| [Prototype Fund](https://www.prototypefund.de/en/faq) (Germany) | Public-interest open-source prototypes | Up to €47,500 per person for six months and up to €95,000 for small teams, with longer options (unverified: figures from a search summary; the site refuses automated access) | Themed rounds | [Prototype Fund Switzerland](https://prototypefund.opendata.ch/en/) runs a separate 2026–2027 edition on responsible and sustainable AI |

In preparation: an **EU Sovereign Tech Fund**. A pilot ["led by the Sovereign Tech Agency, as part of the Digital Commons EDIC"](https://digital-commons-edic.eu/news/2026-11-10-eu-sovereign-tech-fund-survey/) and co-funded by the EU is collecting evidence through a survey that closes on 30 November 2026; campaigners want a full fund in [the EU's 2028–2034 budget](https://archive.fosdem.org/2026/schedule/event/KES3TH-funding_europes_open_digital_infrastructure_a_detailed_case_for_an_eu_sovereign_/). There is nothing to apply for yet.

### Science and research funders

| Programme | Who | Amount | Timing |
|---|---|---|---|
| [Open Source for Science Fund](https://os4science.org/news/open-source-for-science-fund-launch/) (Renaissance Philanthropy; seeded by Biohub and Wellcome) | Contributors and maintainers of software behind data-intensive and AI-driven life-science research | $20 million in anchor funding for the fund | First call in 2026; letters of intent from 11 May 2026 |
| [NSF PESOSE](https://www.nsf.gov/funding/opportunities/pesose-pathways-enable-secure-open-source-ecosystems/nsf26-506/solicitation) (US) | Organisations building a managing organisation or security capacity around an existing open-source product; needs three to five letters from outside users | Track 1 up to $300,000 for one year; Tracks 2 and 3 up to $1,500,000 for two years; $40 million expected across 40–60 awards | First Tuesday in September and in March each year; next 2 March 2027 |
| [Alfred P. Sloan Foundation](https://sloan.org/programs/digital-technology/open-source-in-science), Open Source in Science | Research institutions and projects on tooling, institutions and incentives, "rather than funding individual open source development projects" | By proposal | [A two-page letter of inquiry](https://sloan.org/programs/digital-technology) by email |
| [NumFOCUS Small Development Grants](https://numfocus.org/programs/small-development-grants) | Only NumFOCUS sponsored and affiliated projects | Microgrants | Several rounds a year. NumFOCUS is [not considering new project applications](https://numfocus.org/projects-overview) while it updates its systems |

Research-specific launch tactics are in [05-research-breakthrough-or-paper.md](../09-scenarios/05-research-breakthrough-or-paper.md).

### Mentoring programmes: the money goes to contributors, not to you

- **Google Summer of Code.** Stipends for 2026 ran from [$750 to $6,600 depending on project size and country](https://developers.google.com/open-source/gsoc/help/student-stipends) and are paid to contributors, who are ["independent developers receiving a stipend"](https://developers.google.com/open-source/gsoc/faq). An organisation needs an active project and at least two mentors. In 2026 organisations applied from [19 January to 3 February](https://developers.google.com/open-source/gsoc/timeline); expect a similar window each year. What you gain is funded contributor time and a pipeline of future maintainers ([community and contributors](../06-post-launch-growth/02-community-and-contributors.md)).
- **Outreachy.** Interns receive a [$7,000 stipend for three months](https://www.outreachy.org/), in cohorts that start in May and in December.
- **Google Season of Docs** has ended (see the table above).

### Regional and thematic funds

- **India:** [FOSS United](https://fossunited.org/grants) gives project and event grants to Indian FOSS and reports disbursing "over INR 3 crores".
- **Canada:** [CIRA Net Good Grants](https://www.cira.ca/en/grants/) offer $100,000 grants to Canadian non-profits, charities, academics and Indigenous communities; the next window runs from 25 January to 10 March 2027.
- **Netherlands:** [SIDN Fonds](https://www.sidnfonds.nl/excerpt) funds projects with "impact on Dutch society"; its Pioneers track accepts applications all year.
- **Bitcoin and privacy tooling:** [OpenSats](https://opensats.org/) reports $21,646,000 allocated to 252 grantees in 40 countries.
- **Everything else:** [OSS.Fund](https://www.oss.fund/) is an independent directory that lists 43 funding options and records when each was last verified. More regional channels are in [global-and-regional-channels.md](../04-channels/international/global-and-regional-channels.md); credits and accelerators are in [04-accelerators-programs-and-credits.md](04-accelerators-programs-and-credits.md).

### How to apply well

1. **Fit first.** Read two or three funded projects before writing. NLnet funds technical work packages, the Sovereign Tech Fund funds base technologies, Alpha-Omega funds security outcomes, Sloan funds institutions. A good project in the wrong programme is rejected.
2. **Write a work plan, not a mission.** Break the request into milestones with a price each; NLnet's form asks for ["a breakdown clarifying how the requested budget would be used"](https://nlnet.nl/propose/). Keep it short and in your own words.
3. **Bring evidence of use**: dependents, downloads, named adopters. PESOSE requires letters from users; other funders weigh the same evidence informally. Launch traction is exactly this evidence, which is why a grant application belongs in the first 90 days after a launch (inference).
4. **Sort out who receives the money.** Many grants need an organisation. A fiscal host can be the recipient, but ["we need to be involved from the early stages of your application"](https://docs.oscollective.org/for-hosted-member-projects/applying-for-and-accepting-grants.md), and a 501(c)(6) host cannot receive grants restricted to 501(c)(3) organisations.
5. **Check for double funding.** The Sovereign Tech Fund excludes activities another public body already pays for.
6. **Plan for the calendar.** NLnet decides in two-month cycles, FLOSS/fund quarterly, the Sovereign Tech Fund over four months or more. Apply in parallel to programmes that fund different work.

Honest odds: few programmes publish acceptance rates. The published volumes are the best guide: NLnet funds roughly 45–65 projects a round, the Sovereign Tech Fellowship up to twelve people a year, PESOSE 40–60 awards from $40 million.

## Bounties

A bounty pays for one issue. It suits well-specified work with a clear acceptance test, and it has become harder to run since AI-generated submissions arrived.

| Option | Status as of Nov 2026 | Terms |
|---|---|---|
| [Opire](https://opire.dev/home) | Active: "Anyone can create bounties in open-source projects"; each funder pays their share after approving the pull request | Fee not found on its home page (unverified) |
| [Algora](https://algora.io/) | Still runs GitHub bounties, but its home page now leads with recruiting ("Hire your competitors' best engineers") | 9% fee on bounties for organisations ([reported by OSS.Fund](https://www.oss.fund/algora/)) |
| [IssueHunt](https://issuehunt.io/) | Now "#1 Bug Bounty Platform in Japan": security bounties, "mainly" for Japanese companies | Not an issue-funding tool for open-source projects any more |
| [HackerOne Community Edition](https://www.hackerone.com/company/open-source-community) | Free vulnerability-reporting programme for eligible OSI-licensed, non-commercial projects at least three months old | 5% payment-processing fee if you pay cash bounties |
| [Sovereign Tech Resilience](https://www.sovereign.tech/programs/resilience) | Includes a "bug & fix bounty platform" and security audits for critical infrastructure | By selection |
| Bountysource | Defunct in practice. elementary left in 2020 after a terms change under which [unclaimed bounties would "be retained by Bountysource"](https://blog.elementary.io/goodbye-bountysource-hello-github-sponsors/); users later reported [unpaid cash-outs](https://github.com/bountysource/core/issues/1586) | Remove old badges and links |

The cautionary case is curl. Its bounty ran from April 2019 with ["87 confirmed vulnerabilities and over 100,000 USD paid"](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/), funded by the Internet Bug Bounty. Then "we saw an explosion in AI slop reports"; the confirmed rate fell from "north of 15%" to "below 5%", and the programme stopped on 31 January 2026.

Rules if you use bounties (heuristics): put one only on issues with a written acceptance test; require contributors to claim an issue before working on it; state in `CONTRIBUTING.md` that unreviewable, machine-generated submissions are closed without comment; and never let a bounty replace your review. A bounty is your expense or a sponsor's. It is not maintainer income.

## Fiscal hosts

A fiscal host is a legal entity that receives money for your project, pays expenses, issues invoices, signs contracts and files the paperwork, for a share of the income. You need one when a company requires an invoice or contract you cannot issue as an individual, when a grant requires an organisation, or when several maintainers share funds. A solo maintainer receiving small amounts does not need one (heuristic).

| Host | Fee | Form | Fit and conditions |
|---|---|---|---|
| [Open Source Collective](https://oscollective.org/) | [10% of incoming funds](https://docs.oscollective.org/welcome-and-introduction-to-osc/fees); no set-up or recurring charges; no discounts | US 501(c)(6) | Fastest route for most projects; handles "accounting, taxes, invoices, contracts, employment"; budgets are public on Open Collective |
| [Software in the Public Interest](https://www.spi-inc.org/projects/associated-project-howto/) | 5% of donations, plus transaction costs | US 501(c)(3) | Holds funds, assets and trademarks; [does not assist with fundraising](https://www.spi-inc.org/projects/services/) |
| [Software Freedom Conservancy](https://sfconservancy.org/projects/apply/) | 10% of the revenue it processes | US non-profit; projects become part of Conservancy | Rolling applications decided over "many months"; more services, including licence enforcement. Its own advice: "most FOSS fiscal sponsors require at least 10%" |
| [Hack Club HCB](https://hackclub.com/fiscal-sponsorship) | 7% of revenue | US 501(c)(3) | General non-profit host with its own banking software; a supported GitHub Sponsors fiscal host |
| [Commonhaus Foundation](https://www.commonhaus.org/) | Not stated on the pages read (unverified) | Non-profit | Established libraries and frameworks; "minimum viable governance"; a fiscal host connected to GitHub Sponsors and Open Collective |
| [NumFOCUS](https://numfocus.org/projects-overview) | Not stated on the pages read (unverified) | US non-profit | Scientific computing; new applications paused as of Nov 2026 |
| [Code for Science & Society](https://www.codeforsociety.org/fsp) | Not stated on the pages read (unverified) | US non-profit | Public-interest technology projects |

GitHub Sponsors can pay directly into [Hack Club, NumFOCUS, Open Collective Europe, Open Source Collective, the Python Software Foundation and Software in the Public Interest](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/using-a-fiscal-host-to-receive-github-sponsors-payouts), among others.

Before you sign, ask: what the fee is charged on; who owns the trademark and domain; how you leave and what moves with you; whether the host's status fits the grants you want; and how fast expenses are paid. One host on the Open Collective platform, the Open Collective Foundation, [shut down in 2024](https://blog.opencollective.com/the-open-collective-platform-is-moving-to-a-community-governed-non-profit/): hosts are dependencies too. Foundations such as Apache, Eclipse and the Linux Foundation are a different decision, because they take on governance and usually the trademark, not only the money.

## What maintainers actually earn

Read these as base rates. The success stories elsewhere in this knowledge base are the exceptions.

- **Most earn nothing.** Tidelift's 2024 survey of 437 maintainers found [60% unpaid, a figure that "mirrors the stats from last year"](https://socket.dev/blog/the-unpaid-backbone-of-open-source); 12% earned most or all of their income from maintenance, 24% were semi-professional, 61% of unpaid maintainers worked alone, and [81% wanted predictable monthly income](https://forum.fossunited.org/t/opinionated-summary-of-tidelift-state-of-open-source-maintainer-report/4066). The sample is self-selected.
- **The largest sponsorship platform averages about $200 a year per recipient.** $100 million over seven years across 70,000 recipients is roughly $1,400 each in total (inference from [GitHub's figures](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/)). The distribution is steeply skewed, so the median is far lower. In 2022 "nearly 40% of sponsorship funding came from organizations".
- **Corporate programmes spread thin.** Sentry ["committed $500,000 to support over 500 open-source maintainers"](https://technical.ly/software-development/open-source-pledge-developer-pay/) in 2023: about $1,000 each (arithmetic).
- **Company money mostly arrives as salaries.** Organisations contribute an estimated [$7.7 billion a year to open source, and "the majority (86%) of contribution value is employee labor"](https://opensourcefundingsurvey2024.com/). The commonest way to be paid for open source is still an employer: ["The most common way to get paid for your time is to talk to your employer"](https://opensource.guide/getting-paid/).
- **Donation networks are small.** Liberapay moves about $25,000 a week in total ([stats](https://liberapay.com/about/stats)); the largest ecosyste.ms fund has collected about $48,000 for more than 1,500 projects ([funds](https://funds.ecosyste.ms/)).
- **What a well-funded donation project looks like.** The Zig Software Foundation spent [$520,748.91 in 2024, 92% of it paying contributors](https://ziglang.org/news/2025-financials/), and still reported donations in "a slow decline" and ran another fundraiser. Half a million dollars a year funds a small core team.
- **The outliers had an audience and a product.** Porzio's $112,680 a year came from paid educational content delivered through sponsorship ([source](https://calebporzio.com/i-just-hit-dollar-100000yr-on-github-sponsors-heres-how-i-did-it)).
- **Ubiquity is not income.** core-js's author measured it on [52% of the top 1,000 websites](https://github.com/zloirock/core-js/blob/master/docs/2023-02-14-so-whats-next.md) and still wrote a long public post about being unable to fund full-time work on it (income details are in the post; not re-verified here). Tailwind, with a commercial arm, [cut 75% of its engineering team](https://github.com/tailwindlabs/tailwindcss.com/pull/2388) in January 2026.
- **Paying maintainers changes outcomes.** Sonar cites Tidelift data that paid maintainers are ["55% more likely to implement critical security and maintenance practices"](https://www.sonarsource.com/company/press-releases/sonar-to-acquire-tidelift/). Use that sentence in your pitch.

What to expect (editorial judgment): donations from individuals cover a few hours a month; one or two company sponsors or one grant fund months of work; a full-time income needs a portfolio of a grant, company sponsors and a paid product or support contract, or an employer who pays you to maintain.

## A realistic funding path

Using the running example *Flakehound* (fictional) and its solo maintainer:

| When | Action | Realistic result |
|---|---|---|
| T-14 | GitHub Sponsors profile, `FUNDING.yml`, `funding.json`, sponsor page | Ready for the spike |
| T0 to T+30 | Sponsor link in the launch post footer and README; reply to every company that opens an issue | A handful of individual sponsors |
| T+30 to T+90 | Pitch the five companies with the most issues or stars from employees; apply to one grant that fits (for a European maintainer, NLnet's open call) | One company tier, one application pending |
| T+90 to T+180 | Sponsorware for the first major add-on; join Open Source Collective when a company asks for a contract | Sponsorship that covers part-time work, if the project is in production use |
| Year 2 | Larger grant (Sovereign Tech Fund or FLOSS/fund once widely used); decide whether a paid product is the real answer | See [01-monetization-models.md](01-monetization-models.md) |

The full scenario is in [01-solo-developer-open-source-tool.md](../09-scenarios/01-solo-developer-open-source-tool.md).

## Mistakes that cost the most

- **A sponsor button and nothing else.** Without tiers for companies, an invoice path and a pitch, you collect tips.
- **Planning around a programme that has ended.** Check the status table above and the programme's own page before you write.
- **Applying after the money runs out.** Review cycles run from two to six months.
- **No legal recipient.** A grant or contract arrives and there is no entity to sign it.
- **Selling influence.** Roadmap control, private vulnerability details or unlabelled promotion in exchange for sponsorship damage trust and may breach disclosure rules.
- **Treating bounties as a contributor programme.** Unscoped bounties attract low-quality and machine-generated submissions.
- **Reading outliers as base rates.** Budget on the median, not on the best case.

## Related

- [01-monetization-models.md](01-monetization-models.md) — the full list of ways to charge, payment infrastructure and licence choices
- [03-fundraising-and-investor-attention.md](03-fundraising-and-investor-attention.md) — equity funding and non-dilutive alternatives
- [04-accelerators-programs-and-credits.md](04-accelerators-programs-and-credits.md) — credits, fellowships and public innovation programmes
- [05-reputation-career-and-ecosystem-capital.md](05-reputation-career-and-ecosystem-capital.md) — getting an employer to pay for maintenance, and other indirect returns
- [03-github-repo-and-readme.md](../03-assets/03-github-repo-and-readme.md) — where the sponsor button and sponsor section go
- [github-discovery-and-trending.md](../04-channels/developer-ecosystem/github-discovery-and-trending.md) — finding the companies that depend on you
- [global-and-regional-channels.md](../04-channels/international/global-and-regional-channels.md) — regional ecosystems and their funders
- [02-community-and-contributors.md](../06-post-launch-growth/02-community-and-contributors.md) — mentoring programmes and contributor pipelines
- [01-solo-developer-open-source-tool.md](../09-scenarios/01-solo-developer-open-source-tool.md) and [05-research-breakthrough-or-paper.md](../09-scenarios/05-research-breakthrough-or-paper.md) — scenario playbooks
- [sponsor-and-investor-pitch.md](../11-templates/sponsor-and-investor-pitch.md) and [readme-template.md](../11-templates/readme-template.md) — templates
- [03-ethics-legal-and-platform-rules.md](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md) — disclosure of sponsorship

## Sources

- [About sponsorships, fees, and taxes (GitHub Docs)](https://docs.github.com/en/sponsors/sponsoring-open-source-contributors/about-sponsorships-fees-and-taxes) — GitHub Sponsors fees, invoiced billing, reasons organisations sponsor
- [About GitHub Sponsors for open source contributors (GitHub Docs)](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/about-github-sponsors-for-open-source-contributors) — eligibility and waitlist
- [Managing your sponsorship tiers (GitHub Docs)](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/managing-your-sponsorship-tiers) — tier limits, maximum price, private repository access
- [Displaying a sponsor button in your repository (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository) — FUNDING.yml platforms
- [Using a fiscal host to receive GitHub Sponsors payouts (GitHub Docs)](https://docs.github.com/en/sponsors/receiving-sponsorships-through-github-sponsors/using-a-fiscal-host-to-receive-github-sponsors-payouts) — supported hosts and sign-up constraint
- [GitHub Sponsors](https://github.com/open-source/sponsors) — invoice billing pitch, recommendations to sponsors
- [$100 million for open source: A milestone built by the community (GitHub Blog, July 2026)](https://github.blog/open-source/maintainers/100-million-for-open-source-a-milestone-built-by-the-community/) — totals, recipients, organisation share
- [Open Source Collective: Fees](https://docs.oscollective.org/welcome-and-introduction-to-osc/fees) — host fee
- [Open Source Collective](https://oscollective.org/) — legal form, services, number of projects
- [Open Source Collective: Applying for and Accepting Grants](https://docs.oscollective.org/for-hosted-member-projects/applying-for-and-accepting-grants.md) — host as grant recipient, 501(c)(6) limits
- [Open Collective pricing](https://opencollective.com/pricing) — OFi Consortium stewardship, end of revenue share
- [Open Collective documentation: Pricing](https://documentation.opencollective.com/why-open-collective/pricing) — March 2026 subscription model
- [The Open Collective Platform is moving to a community governed non-profit](https://blog.opencollective.com/the-open-collective-platform-is-moving-to-a-community-governed-non-profit/) — platform transition, Open Collective Foundation closure
- [Liberapay FAQ](https://liberapay.com/about/faq) — no platform fee, donations only
- [About Liberapay](https://en.liberapay.com/about/) — weekly cap per donor
- [Liberapay payment processors](https://liberapay.com/about/payment-processors) — country coverage
- [Liberapay stats](https://liberapay.com/about/stats) — users and weekly volume
- [Ko-fi Gold](https://ko-fi.com/gold) — Ko-fi fees and the change to Gold
- [How to calculate charges on your payment (Buy Me a Coffee)](https://help.buymeacoffee.com/en/articles/8105744-how-to-calculate-charges-on-your-payment) — platform and processing fees
- [A standard platform fee for new creators effective after August 4, 2025 (Patreon)](https://support.patreon.com/hc/en-us/articles/36426991446797-A-standard-platform-fee-for-new-creators-effective-after-August-4-2025) — official page for the fee change; not readable by the fetch tool
- [thanks.dev profile (gritt.io)](https://www.gritt.io/company/thanks-dev/) — secondary description of how thanks.dev distributes donations
- [Open source maintainers (Sonar / Tidelift)](https://www.sonarsource.com/open-source-maintainers/) — Tidelift's current maintainer programme
- [Sonar to Acquire Tidelift (press release)](https://www.sonarsource.com/company/press-releases/sonar-to-acquire-tidelift/) — acquisition date, paid-maintainer statistic
- [OSS.Fund](https://www.oss.fund/) — independent directory of funding options
- [OSS.Fund: Tidelift](https://www.oss.fund/tidelift/) — secondary summary of Tidelift terms
- [OSS.Fund: Algora](https://www.oss.fund/algora/) — secondary report of Algora's fee
- [Polar documentation index](https://polar.sh/docs/llms.txt) — absence of sponsorship features
- [ecosyste.ms Funds](https://funds.ecosyste.ms/) — fund sizes
- [Open Source Endowment](https://endowment.dev/) — fund size, donors, grants
- [Open Source Pledge](https://opensourcepledge.com/) — Sentry founder's quote
- [Open Source Pledge: Join](https://opensourcepledge.com/join/) — membership terms
- [Open Source Pledge: About](https://opensourcepledge.com/about/) — cash-only rule, launch date
- [You Have No Excuse for Tailwind (Open Source Pledge, 2026)](https://opensourcepledge.com/blog/you-have-no-excuse-for-tailwind/) — call for sponsors after the Tailwind layoffs
- [How open-source software devs got corporations to pledge $1.3M (Technical.ly, 2024)](https://technical.ly/software-development/open-source-pledge-developer-pay/) — Pledge launch, Sentry's 2023 funding
- [Zerodha open source report 2025](https://zerodha.com/open-source/2025-report/) — a member's annual payments
- [Microsoft FOSS Fund](https://github.com/microsoft/foss-fund) — employee-nominated fund rules
- [Announcing the Spotify FOSS Fund (2022)](https://engineering.atspotify.com/2022/04/announcing-the-spotify-foss-fund) — fund size and nomination
- [FOSS Contributor Fund (Indeed)](https://github.com/indeedeng/FOSS-Contributor-Fund) — framework for employee-voted funds
- [Generating income from open source (Vadim Demedes, 2023)](https://vadimdemedes.com/posts/generating-income-from-open-source) — why companies do not donate
- [funding.json](https://fundingjson.org/) — manifest format
- [Introducing Sponsorware (Caleb Porzio, 2020)](https://calebporzio.com/sponsorware) — definition and first results
- [I Just Hit $100k/yr On GitHub Sponsors (Caleb Porzio, 2020)](https://calebporzio.com/i-just-hit-dollar-100000yr-on-github-sponsors-heres-how-i-did-it) — screencasts as main driver, limits
- [Creative ways to fund open source projects (The Pragmatic Engineer)](https://blog.pragmaticengineer.com/creative-ways-to-fund-open-source-projects/) — WiX maintenance fee
- [Open Source Maintenance Fee](https://opensourcemaintenancefee.org/) — model definition
- [NLnet: Apply for a grant](https://nlnet.nl/propose/) — amounts, requirements, funds, next deadline
- [NGI Zero Commons Fund (NLnet)](https://nlnet.nl/commonsfund/) — final call closed
- [NGI0 Commons Fund: European Commission's €21.6 Million Investment (NGI)](https://ngi.eu/ngi-zero-eu-investment/) — size of the closed fund
- [Apply for funding before November 3rd 2026 (NLnet)](https://nlnet.nl/news/2026/20260903-call.html) — move to Open Internet Stack, new deadline cycle
- [NLnet news 2026](https://nlnet.nl/news/) — funded-project counts per round
- [Restack (NLnet)](https://nlnet.nl/restack/) — fund scope and call dates
- [CodeSupply (NLnet)](https://nlnet.nl/codesupply/) — fund scope and open-call budget
- [Sovereign Tech Fund](https://www.sovereign.tech/programs/fund) — requirements, minimum, review timeline
- [Sovereign Tech Fellowship](https://www.sovereign.tech/programs/fellowship) — contract types, pay, 2026 round
- [Sovereign Tech Resilience](https://www.sovereign.tech/programs/resilience) — bounty platform and audits
- [EU Sovereign Tech Fund Survey (Digital Commons EDIC, 2026)](https://digital-commons-edic.eu/news/2026-11-10-eu-sovereign-tech-fund-survey/) — pilot status
- [Funding Europe's Open Digital Infrastructure (FOSDEM 2026)](https://archive.fosdem.org/2026/schedule/event/KES3TH-funding_europes_open_digital_infrastructure_a_detailed_case_for_an_eu_sovereign_/) — campaign for an EU fund
- [FLOSS/fund](https://floss.fund/) — fund size and tranches
- [FLOSS/fund FAQ](https://floss.fund/faq/) — eligibility, amounts, process
- [GitHub Secure Open Source Fund](https://github.com/open-source/github-secure-open-source-fund) — amount, tranches, time commitment
- [Announcing GitHub Secure Open Source Fund (GitHub Blog, 2024)](https://github.blog/news-insights/company-news/announcing-github-secure-open-source-fund/) — launch size
- [Alpha-Omega: How to Apply](https://alpha-omega.dev/grants/how-to-apply/) — seasonal grant cycle
- [Alpha-Omega](https://alpha-omega.dev/) — example grant
- [Mozilla Foundation grantmaking](https://www.mozillafoundation.org/en/what-we-do/grantmaking/) — current programmes and total invested
- [Mozilla Foundation Incubator](https://www.mozillafoundation.org/en/what-we-do/grantmaking/incubator/) — incubator terms
- [Mozilla Open Source Support Awards](https://www.mozilla.org/en-US/moss/) — hiatus notice
- [Prototype Fund FAQ](https://www.prototypefund.de/en/faq) — official page; not readable by the fetch tool
- [Prototype Fund Switzerland](https://prototypefund.opendata.ch/en/) — 2026–2027 edition
- [Open Source for Science Fund launch](https://os4science.org/news/open-source-for-science-fund-launch/) — fund size, backers, first call
- [Essential Open Source Software for Science (CZI)](https://chanzuckerberg.com/eoss/) — closed status and cycle count
- [How Open Source Software Is Transforming Biomedicine (CZI)](https://chanzuckerberg.com/blog/open-source-software-science-impact/) — number of EOSS grants
- [NSF 26-506: PESOSE solicitation](https://www.nsf.gov/funding/opportunities/pesose-pathways-enable-secure-open-source-ecosystems/nsf26-506/solicitation) — tracks, amounts, deadlines
- [NSF POSE (archived)](https://www.nsf.gov/funding/opportunities/pose-pathways-enable-open-source-ecosystems/505982/nsf24-606) — replacement notice
- [Sloan Foundation: Open Source in Science](https://sloan.org/programs/digital-technology/open-source-in-science) — what the programme funds
- [Sloan Foundation: Technology](https://sloan.org/programs/digital-technology) — how to apply
- [NumFOCUS Small Development Grants](https://numfocus.org/programs/small-development-grants) — eligibility
- [NumFOCUS projects overview](https://numfocus.org/projects-overview) — applications paused
- [Open Technology Fund: FOSS Sustainability Fund](https://www.opentech.fund/funds/free-and-open-source-software-sustainability-fund/) — not accepting applications
- [RIPE NCC Community Projects Fund](https://www.ripe.net/community/community-initiatives/cpf/) — discontinued
- [Google Season of Docs](https://developers.google.com/season-of-docs) — programme concluded
- [Google Summer of Code: Contributor Stipends for 2026](https://developers.google.com/open-source/gsoc/help/student-stipends) — stipend range
- [Google Summer of Code FAQ](https://developers.google.com/open-source/gsoc/faq) — who is paid, organisation requirements
- [Google Summer of Code timeline](https://developers.google.com/open-source/gsoc/timeline) — 2026 dates
- [Outreachy](https://www.outreachy.org/) — stipend and cohorts
- [FOSS United grants](https://fossunited.org/grants) — India grants
- [CIRA Net Good Grants](https://www.cira.ca/en/grants/) — Canada grants and dates
- [SIDN Fonds](https://www.sidnfonds.nl/excerpt) — Netherlands scope
- [OpenSats](https://opensats.org/) — allocation totals
- [The end of the curl bug-bounty (Daniel Stenberg, 2026)](https://daniel.haxx.se/blog/2026/01/26/the-end-of-the-curl-bug-bounty/) — bounty totals and AI-slop rates
- [Opire](https://opire.dev/home) — bounty mechanics
- [Algora](https://algora.io/) — current positioning
- [IssueHunt](https://issuehunt.io/) — current positioning
- [HackerOne for the Open Source Community](https://www.hackerone.com/company/open-source-community) — community edition terms
- [Goodbye, Bountysource (elementary, 2020)](https://blog.elementary.io/goodbye-bountysource-hello-github-sponsors/) — terms change
- [Bountysource issue #1586](https://github.com/bountysource/core/issues/1586) — user reports of unpaid cash-outs
- [SPI: Associated project howto](https://www.spi-inc.org/projects/associated-project-howto/) — 5% overhead
- [SPI: Services offered to associated projects](https://www.spi-inc.org/projects/services/) — scope of services
- [Software Freedom Conservancy: Applying](https://sfconservancy.org/projects/apply/) — 10% fee, process, sector norms
- [Hack Club fiscal sponsorship (HCB)](https://hackclub.com/fiscal-sponsorship) — 7% fee
- [Commonhaus Foundation](https://www.commonhaus.org/) — positioning
- [Code for Science & Society: fiscal sponsorship](https://www.codeforsociety.org/fsp) — programme
- [The Unpaid Backbone of Open Source (Socket, 2024)](https://socket.dev/blog/the-unpaid-backbone-of-open-source) — Tidelift survey findings
- [Opinionated summary of Tidelift State of Open Source Maintainer report (FOSS United forum)](https://forum.fossunited.org/t/opinionated-summary-of-tidelift-state-of-open-source-maintainer-report/4066) — further survey figures
- [2024 Open Source Software Funding Survey (GitHub, Linux Foundation, Harvard)](https://opensourcefundingsurvey2024.com/) — organisational contribution estimate
- [Getting paid for open source work (Open Source Guides)](https://opensource.guide/getting-paid/) — employer funding
- [Zig Software Foundation 2025 financial report](https://ziglang.org/news/2025-financials/) — spending and donation trend
- [So, what's next? (core-js, 2023)](https://github.com/zloirock/core-js/blob/master/docs/2023-02-14-so-whats-next.md) — usage figures and funding problem
- [Pull request #2388, tailwindlabs/tailwindcss.com](https://github.com/tailwindlabs/tailwindcss.com/pull/2388) — Tailwind layoffs
