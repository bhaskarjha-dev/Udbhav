# GitHub Discovery and Trending

> **Phase:** P1–P4 · **Outcomes:** O1, O2, O8, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- GitHub publishes almost nothing about ranking. What it does document: stars count ("Many of GitHub's repository rankings depend on the number of stars a repository has"), repository search reads only the name, description and topics unless the searcher adds `in:readme`, a repo may carry at most 20 topics, and watchers can subscribe to releases only. The Trending formula is unpublished; everything said about it is community inference and is labelled that way below.
- Trending rewards a compressed burst of real stars measured against that day's field, and its order is not simply "most stars today". Snapshot on 2026-11-28: all-languages daily entries showed 146–1,608 "stars today" while language lists reached single digits (Rust 7–224, TypeScript 2–822, Zig 0–47). Aim at your language list first.
- Stars are social proof and a gate, not usage. Three of four surveyed developers consider stars before using or contributing to a project, yet only 36.7% of starrers said they starred because they use it. Always report installs, dependents or retained users next to stars.
- Never buy, swap or incentivise stars. GitHub's Acceptable Use Policies ban "rank abuse, such as automated starring or following"; the StarScout study (ICSE 2026) found about 6 million suspected fake stars, a promotional effect that fades within two months and is about 5x weaker than real stars, and deletion rates of up to 90% among the repos and accounts it flagged.
- Releases are the only recurring notification GitHub hands you. Ship tagged releases with readable notes on a steady cadence and ask users to choose Watch → Custom → Releases.
- GitHub's programme map has changed. The Release Radar submission repo was archived on 2025-03-26 and the Accelerator site still shows its 2024 cohort; the Secure Open Source Fund ($10,000 per project), GitHub Stars, Maintainer Month, Open Source Friday, Universe and the MCP Registry were live when checked on 2026-11-28.

## Scorecard

*Editorial judgment, not measurement.*

| Dimension | Assessment |
|---|---|
| Allocators | Ranking algorithms (Trending, search, topic pages, home feed) · platforms and ecosystems · social graphs (followers see activity) · human gatekeepers (GitHub staff, list maintainers who apply star thresholds) · AI agents that read repos |
| Class | Borrowed (GitHub's surfaces) plus Owned (your repo, releases and watchers) |
| Spike or compounding | Trending is a spike (hours to about a week); topics, search, releases and dependents compound |
| Impact (1–5) | 5 for open-source developer tools and libraries · 3 for closed products with a genuinely useful public repo (SDK, examples, MCP server) · 1 for products with no code artefact |
| Effort (1–5) | 2 to set up · 3 to sustain a release cadence |
| Cost | $0 |
| Time-to-result | Hours for Trending during a launch · weeks to months for search, topics and dependents |
| Best for | Solo OSS developers, AI and model labs, researchers shipping code, open-core startups |
| Poor fit | Consumer apps, hardware, any product whose repo would be a marketing shell |

## How it really works (as of Nov 2026)

### What GitHub officially documents

| Surface | What GitHub says | What to do with it |
|---|---|---|
| Stars | "Many of GitHub's repository rankings depend on the number of stars a repository has. In addition, Explore GitHub shows popular repositories based on the number of stars they have." Users star "to keep track of projects you find interesting and discover related content in your news feed" ([docs](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars)). | Stars are a ranking input by GitHub's own statement. Earn them from real users. |
| Trending | The page describes itself as "See what the GitHub community is most excited about today." It has Repositories and Developers tabs and filters for spoken language, programming language and date range: Today, This week, This month ([Trending](https://github.com/trending)). The docs add only that you can "browse popular repositories of the day by visiting Trending" ([docs](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github)). **No formula is published.** | Treat every "how the algorithm works" claim as a hypothesis. |
| Explore | Tabs for Topics, Trending, Collections, Events and GitHub Sponsors under "Here's what's popular on GitHub today..." ([Explore](https://github.com/explore)). Active users get "personalized recommendations for projects and good first issues based on your past contributions, stars, and other activities" ([docs](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github)). | Recommendations are personalised, so accurate topics and a relevant early audience matter more than volume (inference). |
| Topics | "Use lowercase letters, numbers, and hyphens. Use 50 characters or less. Add no more than 20 topics." GitHub also "analyzes public repository content and generates suggested topics that repository admins can accept or reject" ([docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)). | Use the slots: category, problem, ecosystem and language terms. |
| Topic pages | Every topic has a public page. Featured topics and Collections are curated by pull request in [github/explore](https://github.com/github/explore). Observed, not documented: on 2026-11-28 the sort control on [github.com/topics/cli](https://github.com/topics/cli) read "Most stars" across 170,943 public repositories. | In a huge topic you are invisible. Add narrower topics where page one is reachable (inference). |
| Repository search | "When you omit this qualifier, only the repository name, description, and topics are searched." README text is matched only with `in:readme` ([docs](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories)). Results sort "by relevance, number of stars, number of forks, and how recently the items were updated" ([docs](https://docs.github.com/en/search-github/getting-started-with-searching-on-github/sorting-search-results)). | Put the words people type into the name, description and topics, not only the README. |
| Good first issues | "GitHub uses an algorithm to determine the most approachable issues in each repository and surface them in various places on GitHub. Adding the good first issue label can increase the likelihood that your issues are surfaced." ([docs](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels)). Searchers can filter with `good-first-issues:>n` and `help-wanted-issues:>n` ([docs](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories)). | Keep a few well-scoped labelled issues open at launch. |
| Language | Linguist determines repository language statistics, which "update after you push changes to your default branch" ([docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-repository-languages)). Override with `.gitattributes` using `linguist-documentation`, `linguist-language`, `linguist-vendored`, `linguist-generated` and `linguist-detectable` ([Linguist](https://github.com/github-linguist/linguist/blob/main/docs/overrides.md)). | Make the language bar show the language whose Trending list and search filter you want. That Trending's language filter uses this statistic is inference. |
| Home feed | The feed is "designed to help you discover relevant content from projects you follow, keep up with your friends and community members, and track recent activity in your communities"; the new feed is "in public preview and subject to change" ([docs](https://docs.github.com/en/account-and-profile/get-started/personal-dashboard-quickstart)). | The maintainers' own followers are a small owned audience on GitHub (inference). |
| Dependents | "The dependency graph shows the dependencies and dependents of your repository"; "GitHub currently only determines dependents for public repositories" ([docs](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies)). | Publish a package so public dependents accumulate: visible proof of use. |
| Traffic | Anyone with push access sees "full clones (not fetches), visitors from the past 14 days, referring sites, and popular content"; data uses UTC ([docs](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)). | Export weekly. The window is 14 days and it does not come back. |

### What GitHub does not document: Trending

The claims below come from maintainers, growth practitioners and one peer-reviewed study. None is confirmed by GitHub.

| Claim | Source | Status |
|---|---|---|
| Rank depends on star velocity against the repo's own baseline, not raw daily stars | Replies in a [GitHub Community discussion](https://github.com/orgs/community/discussions/163970) opened by a maintainer whose project gained 19 stars in a day and did not place where raw counts predicted | Speculation by community members; consistent with the snapshot below |
| Stars from one source are not enough; stars, forks, contributions and clones from several sources are needed | [Nevo David's account of Novu's run](https://gitroom.com/blog/everything-know-github-trending-feed) on the Gitroom blog (Mar 2024): "almost 3k stars in a week" from one source "and didn't trend". The author calls the explanation "all theoretical" | Anecdote |
| The list refreshes around 00:00 UTC; launch 4–6 hours before or about 5 hours after a refresh; avoid weekends | Same post | (unverified) |
| Thresholds of about 80–150 stars a day for all languages and 30–60 for a language list | [Iris Wei, ex-COO of AFFiNE](https://tools.gingiris.com/blog/2026/04/06/how-to-get-on-github-trending/), labelled as estimates from AFFiNE's 2022 launch: 28 Trending appearances in 5 months, row seven of all languages on "approximately 200+ stars in a single day". A [sibling post](https://gingiris.github.io/growth-tools/blog/2026/03/27/github-star-growth-10-proven-tactics-that-got-us-33k-stars/) on the Gingiris growth blog says "By day five, we were #1 on GitHub Trending All Languages", so the two accounts conflict on the rank | Estimates from 2022; the Nov 2026 snapshot differs in both directions |
| Trending screens out most artificially inflated repos | [StarScout](https://arxiv.org/html/2412.13459v2): 78 (0.42%) of the repos with fake-star campaigns appeared in the Trending archive studied (five languages only, so an undercount), which "suggests that the GitHub trending algorithm is effective at filtering out most superficially-popular repositories" | Peer-reviewed measurement |

**A first-hand snapshot.** Counts shown on [github.com/trending](https://github.com/trending) and its language pages (for example [Rust](https://github.com/trending/rust?since=daily)) on Saturday 2026-11-28 at about 04:40 UTC:

| List | Entries showing a count | Lowest | Highest | Count on the first-listed entry |
|---|---|---|---|---|
| All languages, today | 16 | 146 | 1,608 | 1,608 |
| Python, today | 24 | 5 | 1,608 | 1,608 |
| TypeScript, today | 18 | 2 | 822 | 243 |
| Rust, today | 14 | 7 | 224 | 48 |
| Zig, today | 14 | 0 | 47 | 11 |
| All languages, this week | 15 | 296 | 5,072 | 1,596 |
| All languages, this month | 19 | 4,912 | 51,428 | 24,421 |

Read it carefully: it is one moment on one day, and floors move daily.

- The all-languages list is out of reach for most launches; language lists are reachable with tens of stars in a day, and small-language lists with fewer.
- Order does not follow the displayed count. The Rust list was led by a repo showing 48 stars while others showed 163–224. Something besides raw daily stars is in the ranking; what, GitHub does not say.
- Check the live page for your language the day before you launch. It beats any rule of thumb.

Third-party trackers: [Trendshift](https://trendshift.io/) publishes a "daily momentum ranking" with weekly, monthly and yearly views, [Star History](https://www.star-history.com/) charts star growth, and [GH Archive](https://www.gharchive.org/) holds the public event timeline. OSS Insight is not a long-term option: its site states "OSSInsight shuts down on December 4, 2026. The site becomes a read-only archive, the API stops, and the dataset will be available to download" ([OSS Insight](https://ossinsight.io/blog/introducing-trending-page)).

### The star snowball

A star is a small public vote that both GitHub and people reuse, which is why early stars pull in later ones.

```mermaid
flowchart LR
  A["Ignite channels: HN, Reddit, X, newsletters"] --> B["Burst of real stars in 24-48 h"]
  B --> C["Language Trending list"]
  C --> D["All-languages Trending, Explore, followers' feeds"]
  D --> E["GitHub-native visitors"]
  E --> B
  B --> F["Thresholds met: awesome lists, newsletters, press hooks"]
  F --> G["Compounding discovery: topics, search, lists, AI answers"]
  G --> E
```

Evidence for each link:

- **Platform:** stars feed rankings and Explore, by GitHub's own documentation (table above).
- **People:** "three out of four developers consider the number of stars before using or contributing to a GitHub project" in a survey of 791 developers ([Borges and Valente, 2018](https://arxiv.org/abs/1811.07643)).
- **Momentum:** StarScout's models found fake stars attract later real stars at an effect "about 5x smaller than that of real stars", meaning real stars predict more real stars over the following two months ([StarScout](https://arxiv.org/html/2412.13459v2)).
- **Amplifier:** Nevo David reports that Novu held the top Trending spot "for almost a week and got around 7000 stars" ([Gitroom](https://gitroom.com/blog/everything-know-github-trending-feed)). That is a best case; survivorship bias applies.
- **Gatekeepers:** curated lists use stars as an admission test: awesome-rust asks for "at least 50 stars on GitHub, 2000 downloads on crates.io, or an equivalent" ([awesome-rust](https://github.com/rust-unofficial/awesome-rust/blob/main/CONTRIBUTING.md)), awesome-nodejs for "at least 100 stars" ([awesome-nodejs](https://github.com/sindresorhus/awesome-nodejs/blob/main/contributing.md)). See [awesome lists](awesome-lists-and-curated-collections.md).

The practical rule: concentrate. The same stars spread over a month help the monthly view and nothing else (inference from the three date ranges and the practitioner accounts above). The loop amplifies attention, not use, and it decays within days unless you capture it.

### Fake stars: the research and the rules

**The research.** StarScout, by researchers at Carnegie Mellon and collaborators (He, Yang, Burckhardt, Kapravelos, Vasilescu and Kästner; [arXiv 2412.13459](https://arxiv.org/abs/2412.13459), accepted at ICSE 2026), scanned all public GitHub event data from July 2019 to December 2024.

- **Scale:** "6.0 million fake stars and 18,617 repositories with fake star campaigns", with 301k accounts in the cleaned campaign dataset. At the July 2024 peak, 16.66% of repositories that received at least 50 stars that month (3,499 repos) had a fake-star campaign ([full text](https://arxiv.org/html/2412.13459v2)).
- **Who uses them:** "the majority of fake stars are used to promote short-lived phishing malware repositories"; the rest mostly promote AI/LLM, blockchain, tool and tutorial repos. Merchants sell "in batches of (usually) 50 or 100 stars".
- **Effect:** fake stars "only have a promotion effect in the short term (i.e., less than two months) and become a liability in the long term".
- **Enforcement signal:** flagged repos and accounts had an "anomalously high deletion ratio, up to 90%, 16x higher compared to random GitHub repositories and accounts" as of January 2025.
- **Definition:** the authors treat "purchased, exchanged, or incentivized GitHub stars" as fake.
- **Caveats:** the tool finds *suspected* fakes and the authors acknowledge false positives. They also found that "many highly popular repositories get a relatively small amount of fake stars" because fake accounts star popular repos to hide. A few odd stargazers on your repo prove nothing.
- **Their advice:** "we recommend against buying fake stars for growth hacking", and "star counts should not be used for high-stakes decisions by themselves".

**The rules.** Section 4 of [GitHub's Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) prohibits "automated excessive bulk activity and coordinated inauthentic activity", including "inauthentic interactions, such as fake accounts and automated inauthentic activity", "rank abuse, such as automated starring or following", "creation of or participation in secondary markets for the purpose of the proliferation of inauthentic activity", and activity "incentivized by (or incentivizes inauthentic engagement with) rewards such as cryptocurrency airdrops, tokens, credits, gifts or other give-aways". The same page says "You may not advertise in other Users' Accounts, such as by posting monetized or excessive bulk content in issues."

**The law (not legal advice).** The US FTC's 2024 rule on fake reviews "prohibits anyone from selling or buying fake indicators of social media influence, such as followers or views generated by a bot or hijacked account", where the buyer knew or should have known they were fake and used them "for a commercial purpose" ([FTC](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials)). Whether GitHub stars count as such indicators is untested here (inference); see [ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

| Tactic | Verdict | Why |
|---|---|---|
| Buying stars from a merchant | Prohibited | "Rank abuse" and "secondary markets" in the AUP |
| Star-for-star exchange groups | Prohibited | "Exchanged" stars are fake by StarScout's definition; coordinated inauthentic activity under the AUP |
| Give-aways, raffles, swag, credits or tokens for stars | Prohibited | The AUP names engagement incentivised by "gifts or other give-aways" |
| Gating docs, downloads or features behind a star | Avoid | An incentive in substance (inference) |
| Telling a whole company or chat group to star at 09:00 | Grey | Real people, but a synchronised burst from accounts that have not used the tool resembles what detectors look for (inference). Ask only people who have tried it, without scripting the timing |
| Asking a user to star at the moment they got value | Clean | An authentic appreciation, use or bookmark |
| One modest "star us" line in the README or docs | Clean | No incentive, no coordination |

### Releases as recurring notifications

A star notifies nobody. Repository notifications follow watch settings, and GitHub lets people opt into one event type: "You can receive notifications when new releases are published in a repository without receiving notifications about other updates to the repository" ([about releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)); the watch menu covers "issues, pull requests, releases, security alerts, or discussions" ([notifications](https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications)). Whether a release also appears in stargazers' home feeds is not documented (unverified).

What you control when publishing ([managing releases](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository), [generated notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes)):

- **Pre-release flag:** "to notify users that the release is not ready for production and may be unstable, select This is a pre-release".
- **Latest label:** set it by hand; otherwise "the latest release label will automatically be assigned based on semantic versioning".
- **Discussion:** "if GitHub Discussions is enabled for the repository, create a discussion for the release", which gives reactions one home.
- **Generated notes:** they "include a list of merged pull requests, a list of contributors to the release, and a link to a full changelog", and labels can group them into categories.

How to use it:

1. Tag a release on day one. Curated lists read release history: awesome-go wants "at least one SemVer release" and awesome-selfhosted counts four months from your first release (see [awesome lists](awesome-lists-and-curated-collections.md)).
2. Batch changes into meaningful releases every two to six weeks (heuristic). Each release pings watchers; a stream of trivial patches teaches them to unsubscribe.
3. Title the release with the version and one user benefit. Put what changed for the user, upgrade notes and contributor thanks on the first screen; let generated notes carry the long tail.
4. Mark unstable builds as pre-releases so "Latest" stays trustworthy.
5. Treat each minor or major release as a small launch: see [relaunching and continuous launching](../../05-launch-execution/05-relaunching-and-continuous-launching.md).

### GitHub's own programmes and editorial surfaces

Verified on 2026-11-28. These change often; re-check before planning around one.

| Surface | Status | How you get in |
|---|---|---|
| [Trending](https://github.com/trending), [Explore](https://github.com/explore) | Live | Algorithmic; see above |
| Curated Topics and [Collections](https://github.com/collections) | Live, maintained in [github/explore](https://github.com/github/explore) | Pull request, one topic or collection per PR. The guide says "Avoid conflicts of interest. These should be of general community interest, not self promotion", and that merged updates "won't immediately appear" ([contributing guide](https://github.com/github/explore/blob/main/CONTRIBUTING.md)) |
| Release Radar | **Closed to submissions.** [github/release-radar](https://github.com/github/release-radar) "was archived by the owner on Mar 26, 2025. It is now read-only." Its README says the showcase was "published on the GitHub blog until January 2024" and on DEV from February 2024; it only ever featured major version releases ([FAQ](https://github.com/github/release-radar/blob/main/faq.md)) | No replacement found. Whether the DEV series still runs is (unverified); dev.to refused automated access |
| [GitHub Blog, open source section](https://github.blog/open-source/) | Live, with a Maintainers category "Spotlighting open source maintainers" | Editorial; no public submission route found (unverified) |
| [The ReadME Project](https://github.com/readme) | Page online with maintainer stories; current publishing cadence (unverified) | Editorial |
| Open Source Friday | Listed on GitHub's [open source hub](https://github.com/open-source): "Join us to hear from maintainers on Open Source Friday" | Guest selection process (unverified); approach GitHub's developer relations staff with a demo-ready project (heuristic) |
| [Maintainer Month](https://maintainermonth.github.com/) | Site shows Maintainer Month 2026, May | Community events and spotlights; watch the site in spring |
| [GitHub Universe](https://githubuniverse.com/) | 2026 edition ran October 28–29 in San Francisco; recordings online | Annual; see [events, conferences and talks](../amplification/events-conferences-and-talks.md) |
| [GitHub Stars](https://stars.github.com/program) | Live. Recognises people, not repos | Nomination only: "Anyone can nominate anyone, but you can't nominate yourself"; each nominator may name "up to three active GitHub users" ([nominate](https://stars.github.com/nominate)) |
| [Secure Open Source Fund](https://github.com/open-source/github-secure-open-source-fund) | Live with an Apply button. "It is $10,000 per project", paid as "$6,000 during program, $2,000 at 6 month check-in, and $2,000 at 12 month check-in", around a three-week security programme. Typelevel reports graduating from Session 4 in 2026 and that "Applications are open for the next round" ([Typelevel](https://typelevel.org/blog/github-soss-fund-2026.html)) | Application; suited to "individual maintainers or small teams". Details in [open-source sponsorship and grants](../../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md) |
| [GitHub Accelerator](https://accelerator.github.com/) | Site still presents "GitHub Accelerator 2024" (10 projects, 10 weeks). No newer cohort announced there; treat as dormant (inference) | See [accelerators, programs and credits](../../07-monetization-and-funding/04-accelerators-programs-and-credits.md) |
| GitHub Fund, GitHub Sponsors, Maintainer community, Security Lab | Listed on the [open source hub](https://github.com/open-source), which also says "280,000+ maintainers already have access to GitHub benefits" | Funding detail lives in [07-monetization-and-funding](../../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md) |
| [MCP Registry](https://github.com/mcp) | Live: "Servers and tools from the community that connect models to files, APIs, databases, and more" | See [package registries and marketplaces](package-registries-and-marketplaces.md) |

### How stars do and do not convert to users

- **What a star means.** Asked why they starred, surveyed developers answered: appreciation 52.5%, bookmarking 51.1%, usage 36.7%, third-party recommendation 4.6% ([Borges and Valente, full text](https://arxiv.org/html/1811.07643)). Most stars are likes and bookmarks.
- **Stars versus installs.** StarScout's literature review notes that "the number of GitHub stars does not correlate highly with the number of downloads and actual installations", citing [Koch et al., 2024](https://madweb.work/papers/2024/madweb24-koch.pdf) (that PDF was not machine-read for this file).
- **No mechanism.** The StarScout authors conclude "there is no plausible mechanism to convert stars into real, sustained adoption, even if a high star count may increase project visibility in the short term".
- **What stars do buy.** Short-term visibility, eligibility for curated lists, and a credibility shortcut for people who will not read the code. Sophisticated readers discount them.

Conversion happens in the repo, not in the counter: time-to-first-value in the README and quickstart ([repo and README](../../03-assets/03-github-repo-and-readme.md), [docs and quickstart](../../03-assets/04-docs-quickstart-and-onboarding.md)), then Capture ([converting spikes](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)). Measure the whole funnel:

| Stage | Signal | Where to read it |
|---|---|---|
| Attention | Unique visitors, referring sites | Insights → Traffic (14 days) |
| Interest | Stars with timestamps, watchers, forks | Stargazers API with the `application/vnd.github.star+json` media type, which "Includes a timestamp of when the star was created" ([REST docs](https://docs.github.com/en/rest/activity/starring)) |
| Trial | Clones, release downloads, registry downloads | Traffic; release assets; your registries ([package registries](package-registries-and-marketplaces.md)) |
| Use | Public dependents, issues and questions from strangers | Dependency graph → Dependents; issue tracker |
| Advocacy | External pull requests, mentions, list inclusions | [Community and contributors](../../06-post-launch-growth/02-community-and-contributors.md) |

## Before you post

- [ ] Description is one plain sentence saying what it does and for whom, containing the phrase people search for.
- [ ] Eight to twenty accurate topics: category, problem, ecosystem, language.
- [ ] Language bar is right; `.gitattributes` overrides are committed if docs, vendored or generated files distort it.
- [ ] README passes the five-second test and the install path works from a clean machine ([repo and README](../../03-assets/03-github-repo-and-readme.md)).
- [ ] Licence file present; at least one tagged release with notes.
- [ ] Social preview image set ([docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)).
- [ ] Three to five open `good first issue` issues (heuristic for the number); issue templates or Discussions for questions.
- [ ] Capture links at the top of the README: site, newsletter, community.
- [ ] Baselines recorded: stars, watchers, forks, Traffic export.
- [ ] No star incentives anywhere in the launch plan.

## Playbook

1. **T-30 to T-14 · make the repo findable (Tier S, two to three hours).** Set description, topics and language. Search GitHub for your three main phrases and note which repos rank; their topics show which topic pages matter.
2. **T-14 to T-7 · tag a real release.** Publish your honest first version with notes. The date starts clocks that curated lists check later.
3. **T-7 to T-1 · seed without touching the counter.** Give beta users the repo and ask for issues and blunt feedback, not stars ([beta seeding](../../02-pre-launch/03-beta-seeding-and-social-proof.md)). Queue your Ignite channels for one 24–48 hour window ([channel map](../00-channel-map-and-prioritization.md)).
4. **T-1 · take baselines.** Export Traffic. Open Trending for your language and note the lowest "stars today" on the list: a rough size for the burst you need (inference; order is not purely by count).
5. **T0 · publish, then point everything at the repo.** Cut the launch release first, then fire [Hacker News](../launch-platforms/hacker-news.md), [Reddit](../launch-platforms/reddit.md), [X](../social/x-twitter.md) and newsletters. Pick a weekday (heuristic). Ask people to try it, not to star it. Hour-by-hour sequencing is in the [launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md).
6. **T0 to T+2 · stay in the repo.** Answer every issue within hours, merge small pull requests, fix install breakages at once. Visitors arriving from Trending inspect maintainer activity before they install (heuristic).
7. **T+1 to T+3 · check and cite.** Look at daily and weekly lists for your language and for all languages. If listed, screenshot with date and position and reuse it in Amplify posts.
8. **T+1 to T+7 · capture.** While traffic is high, add the Watch → Custom → Releases prompt and owned-audience links to the top of the README ([email and owned audience](../amplification/email-and-owned-audience.md)).
9. **T+7 to T+30 · ship the follow-up release.** Turn launch feedback into a release within two to three weeks (heuristic). It notifies release watchers and proves the project is alive. Start [awesome-list](awesome-lists-and-curated-collections.md) submissions as each list's age or star gate is met.
10. **T+31 onward · keep a cadence.** Export Traffic weekly, review star timestamps monthly against events, and apply to the programmes above that fit.

## Copy and format examples

All examples use Flakehound, the knowledge base's **fictional** running example.

Description, weak then strong:

```text
Flakehound - the next-generation AI-powered testing platform
Find, reproduce and explain flaky tests locally and in CI. Rust CLI and GitHub Action.
```

Topics:

```text
flaky-tests testing test-automation ci continuous-integration github-actions cli rust developer-tools pytest jest junit
```

`.gitattributes` so the language bar reflects the code:

```gitattributes
docs/** linguist-documentation
third_party/** linguist-vendored
tests/fixtures/** linguist-generated
```

Release notes skeleton:

```markdown
## Flakehound v0.4.0: reproduce a flake in one command

**Why upgrade:** `flakehound repro <test>` now replays the failing seed locally (was CI-only).

### New
### Fixed
### Upgrade notes
### Thanks
@first-time-contributor and everyone who filed launch-week issues.

Install: `brew upgrade flakehound` · `cargo install flakehound` · Docs: flakehound.dev/docs
```

README lines for capture and an honest star ask:

```markdown
> Want release notes only? Click **Watch → Custom → Releases** at the top of this page.
> If Flakehound saved you a debugging session, a star helps the next person find it.
```

Full README structure is in the [README template](../../11-templates/readme-template.md).

## After you post

- **Reply fast, in public.** Issues and Discussions are the comment section of this channel. A thoughtful answer to a hostile issue is read by everyone who arrives later.
- **If you reach Trending:** freeze risky merges, keep the default branch installable, pin an issue welcoming newcomers with the three best first tasks, and cite the placement in other channels the same day.
- **If you do not:** nothing is lost. Topics, search, releases and lists keep working. Most repos never trend; plan for the compounding surfaces.
- **Convert stargazers:** the next release is your only broadcast to watchers, so make its notes worth opening and link the quickstart.
- **Log what happened:** date, channel, stars that day, Trending position if any, Traffic referrers. Fourteen days later the referrer data is gone.

## Metrics and realistic expectations

- **Base rate.** No published figure exists for the share of launches that reach Trending (unverified). Each list showed only 14–24 repos in the snapshot above, against a field of every public repo in that language, so treat a placement as a bonus, not a plan (inference).
- **Reachable target for Tier S.** One to three days on a language list. In the snapshot, mid-size language lists included entries with tens of stars that day.
- **Best cases are outliers.** Novu's roughly 7,000 stars in a week at the top spot and AFFiNE's 28 appearances in five months are reported by the people who ran them; no failed launches write such posts.
- **Stars overstate use.** Expect far fewer users than stars: only 36.7% of surveyed starrers cited usage.
- **The field is noisy.** With one in six repos that gained 50+ stars in July 2024 carrying a fake-star campaign, careful evaluators already discount raw counts.
- **Report pairs.** In every update pair stars with one usage number: installs, dependents or weekly active users (heuristic). Definitions are in [metrics and KPIs](../../08-measurement/01-metrics-and-kpis.md) and tooling in [analytics and attribution](../../08-measurement/02-analytics-attribution-and-tooling.md).

## Mistakes that kill it

- Buying, swapping or incentivising stars. The upside lasts under two months; the downside is deletion and a permanent reputational mark.
- Spreading the launch over weeks so no single day carries a burst.
- Keywords only in the README, with an empty or jokey description and no topics: default search will not match you.
- A language bar dominated by docs, notebooks or vendored code, which files you under the wrong language.
- Launching with a broken install path. Trending traffic is cold and leaves at the first error.
- Asking for stars in launch posts instead of asking people to try the tool; several communities punish it (see the channel files).
- Advertising in other people's issues or repos, which the AUP forbids.
- Many trivial releases, which train watchers to mute you, or no releases, which leaves you no broadcast at all.
- Quoting star counts as traction to investors or press with no usage metric beside them.
- Planning around Release Radar or the Accelerator without checking that they still run.

## Advanced / Tier M–L tactics

- **Multiply entry points (Tier M).** A GitHub Action, an MCP server or a published package each adds a GitHub-native listing and public dependents ([package registries and marketplaces](package-registries-and-marketplaces.md)).
- **Automate release hygiene (Tier M).** Label pull requests so generated notes sort themselves; publish from CI so every release has assets and checksums.
- **Curate, do not self-promote (Tier M).** If your category lacks a curated topic page, propose one through github/explore that serves the whole category; a self-serving pull request is "unlikely to be accepted".
- **People programmes (Tier M–L).** Ask respected users to nominate your lead maintainer for GitHub Stars; apply to the Secure Open Source Fund if others depend on your code.
- **Staff advocacy done cleanly (Tier L).** Employees who use the product can star and share it; do not issue star quotas or synchronised campaigns. Put the effort into employees answering issues well.
- **Keep the open repo real (Tier L).** An enterprise "open-source" repo holding only a README and a sales link earns hostile issues and no dependents.
- **Plan for AI readers.** Coding agents and answer engines read descriptions, topics, READMEs and release notes; see [AI and LLM discovery](ai-and-llm-discovery.md).

## Related

- [Awesome lists and curated collections](awesome-lists-and-curated-collections.md)
- [Package registries and marketplaces](package-registries-and-marketplaces.md)
- [Developer newsletters](developer-newsletters.md)
- [AI and LLM discovery](ai-and-llm-discovery.md)
- [GitHub repo and README](../../03-assets/03-github-repo-and-readme.md)
- [Hacker News](../launch-platforms/hacker-news.md)
- [Channel map and prioritization](../00-channel-map-and-prioritization.md)
- [Converting spikes into compounding assets](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [Relaunching and continuous launching](../../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [Open-source sponsorship and grants](../../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [Ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Scenario: solo developer open-source tool](../../09-scenarios/01-solo-developer-open-source-tool.md)
- [Case studies: open source and developer tools](../../10-case-studies/01-open-source-and-developer-tools.md)

## Sources

- [Saving repositories with stars (GitHub Docs)](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars) — stars feed rankings and Explore; starring and the news feed
- [Finding ways to contribute to open source on GitHub (GitHub Docs)](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github) — the only doc text on Trending; personalised Explore recommendations
- [GitHub Trending](https://github.com/trending) — page description, filters, and the 2026-11-28 snapshot of counts
- [GitHub Trending, Rust, daily](https://github.com/trending/rust?since=daily) — language-list snapshot
- [Explore GitHub](https://github.com/explore) — Explore tabs
- [Classifying your repository with topics (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) — topic rules, suggested topics
- [Topic page: cli](https://github.com/topics/cli) — observed default sort and repository count
- [github/explore](https://github.com/github/explore) and its [contributing guide](https://github.com/github/explore/blob/main/CONTRIBUTING.md) — how curated topics and collections are edited; self-promotion rule
- [GitHub Collections](https://github.com/collections) — collections surface
- [Searching for repositories (GitHub Docs)](https://docs.github.com/en/search-github/searching-on-github/searching-for-repositories) — default search fields, `in:readme`, good-first-issue qualifiers
- [Sorting search results (GitHub Docs)](https://docs.github.com/en/search-github/getting-started-with-searching-on-github/sorting-search-results) — sort options
- [Encouraging helpful contributions to your project with labels (GitHub Docs)](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels) — good first issue algorithm
- [About repository languages (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-repository-languages) — Linguist language statistics
- [Linguist overrides](https://github.com/github-linguist/linguist/blob/main/docs/overrides.md) — `.gitattributes` attributes
- [Personal dashboard quickstart (GitHub Docs)](https://docs.github.com/en/account-and-profile/get-started/personal-dashboard-quickstart) — home feed description and preview status
- [Exploring the dependencies of a repository (GitHub Docs)](https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/secure-your-dependencies/explore-dependencies) — dependents
- [Viewing traffic to a repository (GitHub Docs)](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository) — 14-day traffic window, referrers, clones
- [REST API endpoints for starring (GitHub Docs)](https://docs.github.com/en/rest/activity/starring) — star timestamps media type
- [Customizing your repository's social media preview (GitHub Docs)](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) — social preview image
- [About releases (GitHub Docs)](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) — release-only notifications
- [Configuring notifications (GitHub Docs)](https://docs.github.com/en/subscriptions-and-notifications/get-started/configuring-notifications) — watch event types
- [Managing releases in a repository (GitHub Docs)](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) — pre-release, latest label, release discussions
- [Automatically generated release notes (GitHub Docs)](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes) — contents of generated notes
- [GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) — spam and inauthentic activity, rank abuse, incentives, advertising in others' accounts
- [Six Million (Suspected) Fake Stars in GitHub (arXiv 2412.13459)](https://arxiv.org/abs/2412.13459) and [full text, v2](https://arxiv.org/html/2412.13459v2) — StarScout scale, effects, deletion rates, Trending prevalence, recommendations
- [What's in a GitHub Star? (Borges and Valente, arXiv 1811.07643)](https://arxiv.org/abs/1811.07643) and [full text](https://arxiv.org/html/1811.07643) — survey of 791 developers; reasons for starring
- [The Fault in Our Stars (Koch et al., MADWeb 2024, PDF)](https://madweb.work/papers/2024/madweb24-koch.pdf) — stars versus downloads, cited through StarScout's summary
- [Federal Trade Commission Announces Final Rule Banning Fake Reviews and Testimonials (FTC press release)](https://www.ftc.gov/news-events/news/press-releases/2024/08/federal-trade-commission-announces-final-rule-banning-fake-reviews-testimonials) — fake indicators of social media influence
- [Curious about trending repos calculations (GitHub Community discussion 163970)](https://github.com/orgs/community/discussions/163970) — maintainer observation and community speculation
- [Everything I know about the GitHub trending feed (Nevo David, Gitroom blog)](https://gitroom.com/blog/everything-know-github-trending-feed) — Novu anecdotes, refresh-time and multi-source claims
- [How to Get on GitHub Trending: The Algorithm, the Tactics, and the Real Data (Iris Wei)](https://tools.gingiris.com/blog/2026/04/06/how-to-get-on-github-trending/) — AFFiNE appearances and threshold estimates
- [AFFiNE GitHub Stars: How We Grew to 33,000+, 10 Tactics with Real Data (Gingiris growth blog)](https://gingiris.github.io/growth-tools/blog/2026/03/27/github-star-growth-10-proven-tactics-that-got-us-33k-stars/) — conflicting account of AFFiNE's Trending rank
- [We Built a GitHub Trending Page That Actually Uses Data (OSS Insight blog)](https://ossinsight.io/blog/introducing-trending-page) — shutdown notice dated for December 4, 2026
- [Trendshift](https://trendshift.io/), [Star History](https://www.star-history.com/), [GH Archive](https://www.gharchive.org/) — third-party tracking tools
- [github/release-radar](https://github.com/github/release-radar) and its [FAQ](https://github.com/github/release-radar/blob/main/faq.md) — archive notice, publication history, major-version rule
- [GitHub open source hub](https://github.com/open-source) — programme list, Open Source Friday, maintainer count
- [GitHub Secure Open Source Fund](https://github.com/open-source/github-secure-open-source-fund) — funding amount, tranches, format
- [GitHub Secure Open Source Fund (Typelevel blog)](https://typelevel.org/blog/github-soss-fund-2026.html) — Session 4 graduate report, next round open
- [GitHub Accelerator](https://accelerator.github.com/) — 2024 cohort still displayed
- [GitHub Stars program](https://stars.github.com/program) and [nomination page](https://stars.github.com/nominate) — nomination rules
- [Maintainer Month](https://maintainermonth.github.com/) — 2026 edition
- [GitHub Universe](https://githubuniverse.com/) — 2026 dates and location
- [GitHub MCP Registry](https://github.com/mcp) — registry exists
- [The ReadME Project](https://github.com/readme) and [GitHub Blog open source section](https://github.blog/open-source/) — editorial surfaces
- [awesome-rust contributing guide](https://github.com/rust-unofficial/awesome-rust/blob/main/CONTRIBUTING.md) and [awesome-nodejs contributing guide](https://github.com/sindresorhus/awesome-nodejs/blob/main/contributing.md) — star thresholds used by curated lists
