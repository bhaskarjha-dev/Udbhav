# Channel Submission Tracker

> **Phase:** P1–P4 · **Outcomes:** O1, O2, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- [channel-submission-tracker.csv](channel-submission-tracker.csv) lists 138 venues: launch platforms, aggregators, registries, curated lists, directories, Reddit communities, newsletters, social networks, international sites and amplification venues. Each has a URL, what it is best for, cost, how to submit, one key rule, timing, priority and tier.
- Copy the CSV into a spreadsheet. Delete the rows that do not fit your product, then fill in `status`, `date_submitted` and `result_notes` as you go.
- **Must** rows are the stocked shelves (registries, your repository, search consoles) plus one to three ignition venues. **Should** rows are second-wave venues. **Could** rows are only worth doing if they fit your audience exactly.
- The rules and costs in the CSV are short reminders written from the author's knowledge. Read each venue's current rules page before you submit. The web-researched channel files linked below are the authority.
- Never post the same text everywhere. Write one piece for each venue on its own terms, and space your Reddit and community posts out ([Reddit](../04-channels/launch-platforms/reddit.md)).

## How to use the tracker

1. **Filter (P0, about 30 minutes).** Open the CSV in a spreadsheet. Using the `best_for` column, delete every row that does not match your audience and product type. A solo Rust CLI such as the fictional *Flakehound* keeps crates.io, Homebrew, the GitHub Marketplace, Show HN, Lobsters, r/rust, r/commandline, r/devops, Terminal Trove, This Week in Rust and Console.dev, and drops the App Store, Steam, G2 and the consumer AI subreddits.
2. **Re-prioritise.** The `priority` column is a generic default (editorial judgment). For your product, mark at most three venues as ignition channels ([channel map](../04-channels/00-channel-map-and-prioritization.md)). Everything else either stocks a shelf (registries, directories) or amplifies the result (newsletters, lists, podcasts).
3. **Schedule.** Use the `when` column to place each row on the [master timeline](../05-launch-execution/01-master-timeline.md). Anything with review delays (app stores, browser extension stores, HackerNoon, JetBrains) goes in at T-21 to T-14. Registries go live before T0, because people who see the launch will try to install it immediately.
4. **Read the rules on the day.** Before each submission, open the venue's rules page or sidebar and check the `key_rule` against it. Update the cell if it has changed.
5. **Log as you go.** Use these `status` values: `todo`, `drafted`, `submitted`, `live`, `rejected`, `skipped`. Put the ISO date in `date_submitted`. In `result_notes`, record rank or placement, visits (from tagged links), sign-ups or stars attributed, and what you would change.
6. **Review at T+7 and T+30.** Sort by result. Venues that worked go into your relaunch plan ([relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)). Venues that removed your post go on a do-not-repeat note with the reason.

### Column guide

| Column | Meaning |
|---|---|
| `venue` | Name of the site, community or list |
| `category` | One of the groups in the summary below |
| `url` | Home page or official page (no guessed deep links) |
| `best_for` | Product types and audiences that fit |
| `cost` | Free, paid or freemium; any fee is marked "verify" |
| `submission_method` | How a listing or post gets there |
| `key_rule` | The one rule most likely to get you removed or rejected |
| `when` | Phase or T-offset |
| `priority` | Must / Should / Could (generic default; "(AI)", "(CLI)" and similar narrow it) |
| `tier` | Resource tiers for which the venue is worth the effort |
| `status`, `date_submitted`, `result_notes` | Left blank for you to fill in |

## Summary by category

| Category | Rows (approx.) | What it does in the cascade | Detail |
|---|---|---|---|
| Launch platform | 2 | Ignite: Show HN and Product Hunt | [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Product Hunt](../04-channels/launch-platforms/product-hunt.md) |
| Aggregator | 2 | Ignite or amplify for technical audiences (Lobsters, daily.dev) | [Lobsters and tech aggregators](../04-channels/launch-platforms/lobsters-and-tech-aggregators.md) |
| Maker community | 7 | Seed and feedback: Indie Hackers, monthly HN and weekly Lobsters threads, hackathons | [Maker and indie communities](../04-channels/launch-platforms/maker-and-indie-communities.md) |
| Developer blogging | 7 | Amplify and compound: DEV, Hashnode, Medium, HackerNoon, DZone, freeCodeCamp, Substack | [Developer blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md) |
| Registry | 25 | Stock the shelves before T0: GitHub, package managers, extension and app stores, Hugging Face | [Package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) · [GitHub discovery](../04-channels/developer-ecosystem/github-discovery-and-trending.md) |
| Curated list | 8 | Compound: awesome lists, Best of JS, selfh.st | [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) |
| Directory | 10 | Compound: AlternativeTo, SaaSHub, Terminal Trove, BetaList, AI directories, B2B review sites | [Launch directories](../04-channels/launch-platforms/launch-directories-and-listing-sites.md) |
| Reddit | 40 | Ignite in one or two exact-fit subreddits, then spread out over days | [Reddit](../04-channels/launch-platforms/reddit.md) |
| Newsletter | 9 | Amplify at T+1 to T+14 by citing the launch result | [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) |
| Social | 10 | Ignite and capture followers: X, LinkedIn, YouTube, short video, Bluesky, Mastodon, Threads, Discord, Slack | [X](../04-channels/social/x-twitter.md) · [LinkedIn](../04-channels/social/linkedin.md) · [YouTube](../04-channels/social/youtube.md) · [Short-form video](../04-channels/social/short-form-video.md) · [Bluesky, Mastodon, Threads](../04-channels/social/bluesky-mastodon-threads.md) · [Communities](../04-channels/social/discord-slack-telegram-communities.md) |
| International | 8 | Second-wave reach in other languages: Qiita, Zenn, V2EX, Juejin, Habr, Telegram, Devfolio, Peerlist | [Global and regional channels](../04-channels/international/global-and-regional-channels.md) |
| AI discovery | 5 | Compound presence in AI answers: search consoles, MCP directory, Stack Overflow, Wikipedia (only if notable) | [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) |
| Amplification | 5 | Press, podcasts, talks, funding pages | [Press](../04-channels/amplification/press-and-media-relations.md) · [Podcasts](../04-channels/amplification/podcasts-and-interviews.md) · [Events](../04-channels/amplification/events-conferences-and-talks.md) · [Sponsorship](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md) |

Re-count after you edit the file: `python3 -c "import csv,collections;print(collections.Counter(r['category'] for r in csv.DictReader(open('12-checklists/channel-submission-tracker.csv'))))"`.

## Worked example: the fictional Flakehound launch

| Venue | Priority for Flakehound | When | Why |
|---|---|---|---|
| crates.io, Homebrew tap, npm (npx wrapper), PyPI (uvx), Docker Hub, GitHub Marketplace | Must | T-7 | Every install path in the README must work before anyone sees the launch |
| Google Search Console | Must | T-14 | Get flakehound.dev indexed |
| Show HN | Must (ignite) | T0 | Free, tryable, technical: an exact fit |
| r/rust, then r/devops two days later | Should | T0, T+2 | Exact-fit audiences; different post for each |
| X thread with a 30-second demo | Should | T0 | Captures followers |
| Lobsters (via a member who actually uses it, or the author if a member) | Should | T+1 | Never ask anyone to submit for you |
| This Week in Rust, Console.dev, Changelog | Should | T+3 to T+14 | Newsletters cite the HN result |
| awesome-rust, Terminal Trove | Could | T+30 | Lists reward maturity and traction |
| Product Hunt | Could | Later relaunch | Better for the future Flakehound Cloud dashboard |

## Rules that apply to every row

- **No vote or star manipulation.** Do not ask for upvotes, do not run vote rings and do not buy stars. Hacker News, Product Hunt, Reddit and GitHub all prohibit it ([ethics and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- **Disclose that you made it** in every community post and answer.
- **Respect per-community self-promotion limits.** Many subreddits and Discord servers confine promotion to set threads or channels.
- **Tag every link** (`?ref=` or UTM) so that `result_notes` hold real numbers ([analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).
- **Answer every comment on launch day** ([launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)).

## Related

- [Master launch checklist](master-launch-checklist.md) · [Launch-day checklist](launch-day-checklist.md) · [Readiness scorecard](launch-readiness-scorecard.md)
- [Channel map and prioritisation](../04-channels/00-channel-map-and-prioritization.md)
- [Solo developer open-source scenario](../09-scenarios/01-solo-developer-open-source-tool.md)
- [Templates](../11-templates/README.md)

## Sources and verification

This file and its CSV were written from the author's knowledge, without web verification. Venue names came from the tables in the web-researched `04-channels/` files. URLs are home pages or official pages of well-known sites, except deep links already present in those files.

Repository files relied on: [channel map](../04-channels/00-channel-map-and-prioritization.md), [Reddit](../04-channels/launch-platforms/reddit.md), [maker communities](../04-channels/launch-platforms/maker-and-indie-communities.md), [awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md), [blogging platforms](../04-channels/developer-ecosystem/developer-blogging-platforms.md), [AI discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md), [registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md), [PLAYBOOK](../PLAYBOOK.md).

**Verify before relying on this:**

- The Show HN rule that a post must be something people can try, with no sign-up wall: check the [Show HN guidelines](https://news.ycombinator.com/showhn.html).
- When the Product Hunt launch day starts and how featuring works: check the Product Hunt help centre at [producthunt.com](https://www.producthunt.com/).
- Developer fees for the Chrome Web Store, Apple Developer Program, Google Play and Steam Direct: check each store's official developer pages.
- The testing requirement for new personal Google Play developer accounts: check the Play Console Help.
- Homebrew-core's notability requirements: check the Acceptable Formulae page in the Homebrew docs at [brew.sh](https://brew.sh/).
- Self-promotion rules for each subreddit in the CSV: check each subreddit's sidebar and rules page.
- Listing prices for AI tool directories (There's An AI For That, Futurepedia) and sponsorship terms for TLDR and Ben's Bites: check each site's submission or advertising page.
- Which regions are eligible for GitHub Sponsors and what Open Collective fiscal hosts charge: check [GitHub Sponsors](https://github.com/sponsors) and [Open Collective](https://opencollective.com/).
