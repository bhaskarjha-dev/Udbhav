# Awesome Lists and Curated Collections

> **Phase:** P1, P3–P4 · **Outcomes:** O2, O7, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- Awesome lists are human-gatekept, compounding channels: a merged entry is a durable link in a place developers check when choosing tools. They are not a launch-day channel. Serious lists require age, activity or adoption first: from 14 days to 5 months, and 20 to 100 stars or download evidence.
- Read each list's own rules and follow them literally. Examples in their words: awesome-go wants "at least 5 months of history"; awesome-selfhosted wants software "first released more than 4 months ago"; awesome-nodejs "more than 30 days old and ... at least 100 stars"; awesome-python caps every use case at 5 entries and decides "primarily by PyPI download counts rather than GitHub stars".
- The door is closing on machine-made submissions. sindresorhus/awesome says "Fully AI-generated pull requests are not accepted" and, on 2026-11-28, showed pull requests as "temporarily disabled"; awesome-selfhosted requires that "The submission was done by a human, not a machine/LLM"; awesome-cli-apps says "AI-generated PRs are not welcome."
- Etiquette is mechanical: one entry per pull request, the list's exact format, an objective one-line description, the position the list specifies (bottom in some, alphabetical in others), evidence in the PR body, and patience.
- No public data exists on acceptance rates or referral traffic (unverified). Expect slow, uncertain review and a trickle, not a spike; entries are removed when projects go quiet.
- Beyond awesome-*: GitHub's curated Topics and Collections, ecosystem trackers such as Best of JS, alternatives sites, and niche directories. Several sell expedited review. Pay for speed if you must, never for a promise of inclusion.

## Scorecard

*Editorial judgment, not measurement.*

| Dimension | Assessment |
|---|---|
| Allocators | Human gatekeepers (volunteer list maintainers, site editors) · platforms and ecosystems · search and AI answer engines that read the lists (heuristic) |
| Class | Earned (awesome lists) · Borrowed (directories and alternatives sites) · partly Paid (expedited or featured listings) |
| Spike or compounding | Compounding. There is no launch-day spike |
| Impact (1–5) | 3 for open-source developer tools and self-hosted apps, 4 where one list is the ecosystem's default reference · 2 for SaaS · 1 otherwise |
| Effort (1–5) | 2 per submission · 3 to earn the prerequisites |
| Cost | $0 for lists · alternatives sites sell faster review (one publishes +$29 for 48 hours) |
| Time-to-result | Review takes days to months; visits accrue over months to years |
| Best for | Open-source libraries, CLIs, self-hosted software, MCP servers, developer services with a real free tier |
| Poor fit | Closed, paid-only products (several lists reject them) and projects younger than a month |

## How it really works (as of Nov 2026)

### The ecosystem

- The root list, [sindresorhus/awesome](https://github.com/sindresorhus/awesome), showed 544k stars and 38.7k forks on 2026-11-28. Its topic pages listed 21,286 public repositories under [`awesome-list`](https://github.com/topics/awesome-list) and 13,794 under [`awesome`](https://github.com/topics/awesome) the same day.
- GitHub's topic page defines the genre: "An awesome list is a list of awesome things curated by the community."
- The [awesome manifesto](https://github.com/sindresorhus/awesome/blob/main/awesome.md) sets the standard every serious list inherits: "it's a curation, not a collection", and "Only put stuff on the list that you or another contributor can personally recommend. You should rather leave stuff out than include too much."

### Who decides and what they want

The allocator is a human gatekeeper: usually one to a few unpaid maintainers whose goal is a short, accurate, low-maintenance list. Their own words explain most rejections:

- awesome-python: "awesome-python is a shortlist, not a catalog. Each use case lists only its obvious choices, and most rejections mean 'the use case is full', not 'your project is bad'."
- awesome-rust: "The maintainers of this repo are not responsible for making your project popular, only for making more people aware of those projects."
- awesome-go: "the maintainers do not work full-time on the project, meaning that we do not have a set periodicity for reviewing contributions".
- awesome-claude-code: "Too many people think like this: (i) Build something awesome; (ii) Submit to Awesome Claude Code; (iii) Get accepted, because of being awesome; (iv) Get users. However, a more likely chain of events is: (i) Build something awesome; (ii) Get users; (iii) Submit it". It adds: "If 'getting on the list' is any part of a promotional strategy for your project, you should be prepared to have a backup plan."

The consequence for sequencing: lists are a lagging indicator of adoption. They belong in Compound, after Seed and Ignite have produced users, releases and stars ([GitHub discovery and Trending](github-discovery-and-trending.md) explains how stars gate lists).

### Contribution criteria, quoted from the lists

Read on 2026-11-28. Rules change; re-read the file before you submit. "None stated" means none in the portion read.

| List | Gates, in the list's words | Format and process | Human-authorship rule |
|---|---|---|---|
| [awesome-go](https://github.com/avelino/awesome-go/blob/HEAD/CONTRIBUTING.md) | "at least 5 months of history, an open source license, a `go.mod`, and at least one SemVer release"; coverage "≥80% for non-data packages, ≥90% for data packages"; "issues and PRs are responded to within ~2 weeks" | "One PR adds, removes, or changes only one item"; "correct category and in alphabetical order"; description "concise, non-promotional, and ends with a period"; PR body links to pkg.go.dev and a coverage report | None stated |
| [awesome-python](https://github.com/vinta/awesome-python/blob/HEAD/CONTRIBUTING.md) | "Active: Commits within the last 12 months"; "Stable: Production-ready, not alpha/beta/experimental"; "Established: Repository at least 1 month old"; "Hard maximum: 5 entries per use case" | "once a use case is at its cap, the only way in is to name the entry your project replaces"; decided "primarily by PyPI download counts rather than GitHub stars" | None stated |
| [awesome-rust](https://github.com/rust-unofficial/awesome-rust/blob/main/CONTRIBUTING.md) | "at least 50 stars on GitHub, 2000 downloads on crates.io, or an equivalent level of other popularity metrics (which should be specified in the PR)" | Fixed entry template; "please pay attention to the alphabetical ordering" | None stated |
| [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/.github/PULL_REQUEST_TEMPLATE.md) | "first released more than 4 months ago"; "actively maintained"; "working installation instructions" | One YAML file per project; "Submit one item per pull request"; "merged at least ~1 week after approval"; removal after "no development activity for 6-12 months" ([guide](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/CONTRIBUTING.md)) | "The submission was done by a human, not a machine/LLM." The guide also tells AI agents not to open pull requests or write entries |
| [awesome-nodejs](https://github.com/sindresorhus/awesome-nodejs/blob/main/contributing.md) | "more than 30 days old and the repo should have at least 100 stars"; "SDKs and deploy tools for SaaS' are not accepted" | "Additions should be added to the bottom of the relevant category"; "Descriptions should not be marketing taglines"; for overlaps "argue how it's better"; no draft pull requests | None stated |
| [awesome-cli-apps](https://github.com/agarrharr/awesome-cli-apps/blob/HEAD/contributing.md) | "Have a free and open source license"; "Be more than 3 months old"; "Have more than 20 stars (if it is hosted on GitHub.)" | "Add the app at the bottom of the relevant category"; one PR per app titled `Add APP_NAME`; use the template or "the PR will be closed without being looked at" | "AI-generated PRs are not welcome." |
| [awesome-vue](https://github.com/vuejs/awesome-vue/blob/HEAD/.github/contributing.md) | "Just useful is not enough, especially if its for niche use cases"; a mostly paid product is "seen as an advertisement" | "Always add your items to the end of a list" | AI-built projects need "at least 3 updates published with a minimum of a month between first and last release" |
| [awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code/blob/HEAD/CONTRIBUTING.md) | "at least 14 days old" with "signs of active development", or "at least 100 stars"; "You may not recommend more than one resource at a time." | Issue form only: "Do not open a PR. Just fill out the form."; "no guarantee is made as to whether you will receive a response" | "resource recommendations must be created by human beings" |
| [awesome-mcp-servers](https://github.com/punkpeye/awesome-mcp-servers/blob/HEAD/CONTRIBUTING.md) | A "public GitHub repository — something you install and run yourself"; "PRs must include a backlink to your https://glama.ai/mcp/servers MCP server listing" | "Maintain alphabetical order within each category"; one server per line | None stated |
| [public-apis](https://github.com/public-apis/public-apis/blob/HEAD/CONTRIBUTING.md) | "full, free access or at least a free tier"; "Pull requests that are identified as marketing attempts will not be accepted." | Fixed table row: description, auth, HTTPS, CORS | None stated |
| [free-for-dev](https://github.com/ripienaar/free-for-dev) | "a service must offer a free tier, not just a free trial. The free tier must be for at least a year if it is time-bucketed." | Pull request; scope limited to what infrastructure developers find useful | None stated |

### What the rules have in common

- **An age gate.** From 14 days to 5 months. The clock starts at different events: first commit (awesome-go), first release (awesome-selfhosted), repository creation (awesome-python). Develop in public and tag a release early so every clock is already running.
- **An adoption or quality gate.** Stars, downloads, test coverage, documentation, responsiveness. awesome-python explicitly prefers downloads to stars.
- **One item per pull request,** in a fixed format, with an objective description.
- **A position rule that differs by list.** Bottom of the category in awesome-nodejs, awesome-cli-apps and awesome-vue; alphabetical in awesome-go, awesome-rust and awesome-mcp-servers. Getting it wrong signals you did not read the guide.
- **Limits on commercial entries.** Paid-only products are refused or treated as advertising.
- **Ongoing maintenance.** Inactive projects are removed.
- **A list's own side-conditions.** awesome-mcp-servers ties inclusion to a listing on a separate directory; decide whether that trade suits you.

### The 2025–2026 squeeze: AI-generated submissions

Adding a link takes no compilation, which makes lists an easy target for scripted and agent-written pull requests. The response is visible in the rules above and at platform level:

- In a [GitHub Community post](https://github.com/orgs/community/discussions/185387) dated 27 January 2026, GitHub described "the increasing volume of low-quality contributions that is creating significant operational challenges for maintainers", contributions that "fail to follow project guidelines, are frequently abandoned shortly after submission, and are often AI-generated", and listed remedies including configurable pull request permissions and the ability to delete a pull request from the UI.
- The New Stack headlined the trend "Open source maintainers are drowning in AI-generated pull requests" ([The New Stack](https://thenewstack.io/ai-generated-code-crisis/)).
- The root list's repository description reads "Pull requests are temporarily disabled until I have a chance to catch up with the existing ones" ([sindresorhus/awesome](https://github.com/sindresorhus/awesome), 2026-11-28).

What this means for you: write the entry and the pull request yourself, say in your own words why a human finds the tool useful, and submit to few lists, well. If you use a coding agent, awesome-selfhosted's guide draws the line clearly: the agent may explain the rules and check eligibility, but "producing the submission" is not welcome.

### Other curated collections and alternatives sites

| Collection | What it is | How entries get in | Cost | Checked 2026-11-28 |
|---|---|---|---|---|
| GitHub Topics and Collections ([github/explore](https://github.com/github/explore)) | "community-curated content for GitHub Topics and Collections" | Pull request, one topic or collection each. "Avoid conflicts of interest. These should be of general community interest, not self promotion. If it is self promotion, it's unlikely to be accepted." ([guide](https://github.com/github/explore/blob/main/CONTRIBUTING.md)) | Free | Verified |
| [Best of JS](https://github.com/bestofjs/bestofjs) | "tracks the number of stars of a curated list of about 2000 projects" for the web platform and Node.js | "you can suggest it by creating an issue"; the request checklist asks for web-platform relevance, thorough English documentation and active maintenance ([example](https://github.com/michaelrambeau/bestofjs/issues/574)) | Free | Verified |
| [Track Awesome List](https://www.trackawesomelist.com/) | "We track over 500 awesome list updates" with daily and weekly feeds | Automatic: additions to tracked lists flow into its feeds (inference from its description) | Free | Verified |
| [OpenAlternative](https://openalternative.co/submit/minutes) | Directory of open-source alternatives to proprietary software | Account required. "Standard within 48 hours, Premium within 24 hours and Ultimate within 1 to 12 hours. Free submissions wait in the regular queue." "Free and Standard listings link to your site with rel="nofollow"" | Free queue or paid tiers; prices (unverified) | Text verified |
| [opensourcealternative.to](https://opensourcealternative.to/submit) | A separate site with the same idea | "Submit for 48 hour review (+$29)" or "Submit to waitlist (6+ months)"; "submitting a project does not guarantee it will be featured" | Free or $29 | Verified |
| [European Alternatives](https://european-alternatives.eu/) | Directory of European alternatives to digital products | "Sign up for an account to suggest changes or new products." | Suggesting is free | Sentence verified |
| [selfh.st/apps](https://selfh.st/post/introducing-selfhst-apps/) | Directory covering "a wide range of self-hosted projects (both open- and closed-source)", sortable by stars and last activity, beside a newsletter | Via its [submit page](https://selfh.st/submit/). Reported by [Submit.co](https://submit.co/sites/selfh.st) in October 2026: newly launched projects are steered to the newsletter's launch section, and paid options start at $10 | Free; paid options reported | Partly verified |
| [Privacy Guides](https://www.privacyguides.org/en/about/criteria/) | Non-profit recommendation site with published criteria, such as "Active Development: The tools that we recommend should be actively developed. Unmaintained projects will be removed in most cases." | Editorial. Meet the criteria first; the proposal route is (unverified) | Free | Criteria verified |
| AlternativeTo, SaaSHub, LibHunt, Terminal Trove | Crowdsourced alternatives sites and tool directories | Each has its own route ([AlternativeTo FAQ](https://alternativeto.net/faq/), [SaaSHub](https://www.saashub.com/services/submit), [LibHunt](https://www.libhunt.com/repo/submit), [Terminal Trove](https://terminaltrove.com/)). All four refused automated access during this research, so their current rules, queues and fees are (unverified). Read the page yourself | (unverified) | Not verified |
| OSS Insight collections | Being retired: "OSSInsight shuts down on December 4, 2026" ([notice](https://ossinsight.io/blog/introducing-trending-page)) | Do not invest effort | n/a | Verified |

Two neighbours live in other files: [Console.dev](https://console.dev/), "a free weekly devtools newsletter", belongs with [developer newsletters](developer-newsletters.md); launch boards and "submit your startup" sites are in [launch directories and listing sites](../launch-platforms/launch-directories-and-listing-sites.md).

## Before you post

- [ ] The project meets the list's written gates today: age, stars or downloads, licence, release, docs, tests.
- [ ] Pull requests are open and the list is alive: a merge within the last three months (heuristic).
- [ ] You searched open and closed pull requests and issues for your project's name. awesome-selfhosted's template makes you confirm it.
- [ ] You know the category, the position rule and the exact entry format.
- [ ] If similar tools are listed, you can state honestly how yours differs; for awesome-python, which entry it should displace.
- [ ] The repo survives inspection. Readers treat lists as a filter, then "still check the tool repo, issues, docs, and recent activity" ([daily.dev](https://daily.dev/blog/github-awesome-lists-discover-developer-tools/)). See [GitHub repo and README](../../03-assets/03-github-repo-and-readme.md).
- [ ] You wrote the entry and the pull request text yourself.
- [ ] Each target is logged in the [channel submission tracker](../../12-checklists/channel-submission-tracker.md).

## Playbook

T is your public launch or first release.

1. **T-14 to T0 · build the target sheet (Tier S, one to two hours).** Search GitHub for `awesome` plus your category, language and use case; browse the root list and the `awesome-list` topic. For each candidate record: stars, date of last merge, open pull request count, gates, format, position rule, competitors already listed. Keep five to fifteen that fit.
2. **T0 · start every clock.** Make the repo public, tag a release and add a licence so age gates begin counting. Submit nothing yet.
3. **T0 onward · alternatives sites.** These generally have no age gate, but queues are long (one states a 6+ month free waitlist). Submit early; attach yourself only to incumbents you truly replace.
4. **T+14 to T+30 · earn the prerequisites.** Close install bugs, publish a second release, write docs, add tests. Collect the evidence lists ask for: download counts, coverage report, package-registry page.
5. **Submit as each gate opens,** one list at a time, spaced about a week apart (heuristic):

| When | Gate you can now meet | Example |
|---|---|---|
| T+14 | "at least 14 days old" with "signs of active development" | awesome-claude-code |
| T+30 | "Repository at least 1 month old"; "more than 30 days old" plus 100 stars | awesome-python; awesome-nodejs |
| T+90 | "Be more than 3 months old" plus more than 20 stars | awesome-cli-apps |
| T+120 | "first released more than 4 months ago" | awesome-selfhosted |
| T+150 | "at least 5 months of history" | awesome-go |
| When the metric is met | 50 stars or 2,000 crates.io downloads | awesome-rust |

6. **Open the pull request properly.** Use the template in full. Title it `Add NAME`. Change one line. State what the tool does, why it fits this category, the evidence for each gate, and that you are the author.
7. **Respond within a day or two, then wait.** Fix requested changes in the same pull request. Do not bump, do not ping maintainers elsewhere. awesome-selfhosted merges "at least ~1 week after approval"; others promise nothing.
8. **On rejection, thank and ask once** what evidence would change the answer. Record it and return when you have it. A "use case is full" answer is about the list, not you.
9. **After a merge,** add the optional "Mentioned in Awesome" badge the manifesto provides, and note the date for measurement.
10. **Every six months (P4),** check each entry: still present, link live, description accurate. Update lists after a rename, a licence change or a major pivot.

## Copy and format examples

All examples use Flakehound, the knowledge base's **fictional** running example; the URLs are illustrative.

Entry in the awesome-rust template:

```markdown
[flakehound-dev/flakehound](https://github.com/flakehound-dev/flakehound) [[flakehound](https://crates.io/crates/flakehound)] - Detect, reproduce and explain flaky tests locally and in CI
```

Entry in the awesome-cli-apps style (capital first, full stop, no redundant "CLI"):

```markdown
[Flakehound](https://github.com/flakehound-dev/flakehound) - Detect, reproduce and explain flaky tests.
```

Descriptions that get closed, and why:

```text
The #1 AI-powered flaky test platform!      marketing tagline
A CLI tool for flaky tests                  starts with "A", redundant "CLI", no full stop
flakehound                                  no description
```

Pull request body:

```markdown
Title: Add Flakehound

**What it is:** A Rust CLI that detects, reproduces and explains flaky tests locally and in CI.
**Why this category:** Testing → Test runners and utilities. Closest existing entry is <name>; Flakehound differs by replaying the failing seed locally.
**Gates:** first release 2026-06-02 (more than 4 months ago) · MIT · last release 2026-11-10 · install docs: flakehound.dev/docs/install
**Disclosure:** I am the author. I wrote this submission myself and have read the contributing guide.
```

## After you post

- **Stay reachable.** Watch the pull request thread and answer quickly; unanswered review comments get pull requests closed.
- **Do not campaign.** No thumbs-up brigades from friends, no reposting after a close, no complaints on social media. Maintainers talk to each other.
- **Use the proof sparingly.** One line under "Featured in" on your site or README is enough. The manifesto's badge is "totally optional".
- **Feed the loop.** A list inclusion is evidence for the next gatekeeper: newsletter editors, other list maintainers and directory reviewers.
- **Keep earning the place.** Lists prune: awesome-selfhosted removes software with "no development activity for 6-12 months", and awesome-go expects issues answered "within ~2 weeks".

## Metrics and realistic expectations

- **No base rates.** No list examined publishes acceptance rates or traffic figures, and no quantified case study turned up (unverified). Anyone quoting a typical star gain per list is guessing.
- **What practitioners say.** A first-hand write-up of AFFiNE's growth to 33,000+ stars describes the benefit as "a permanent backlink and a steady stream of discovery traffic", gained by starting "with smaller, niche lists before targeting high-traffic ones" ([Gingiris growth blog](https://gingiris.github.io/growth-tools/blog/2026/03/27/github-star-growth-10-proven-tactics-that-got-us-33k-stars/)). No numbers are given. Treat it as a trickle that persists, not a spike (heuristic).
- **Review time.** Days to months. Some lists never answer.
- **Measuring it is hard.** GitHub's Traffic view covers 14 days and lets you click through to "referring sites, excluding search engines and GitHub itself" ([docs](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)), so visits from a list hosted on GitHub blend into GitHub's own referrals (inference). Compare stars and clones per day for the two weeks before and after each merge, and watch referrals from list-backed websites.
- **Do not assume SEO value.** OpenAlternative states that its free and Standard listings are nofollow. Check each link's `rel` attribute before counting it as link equity; the dependable value is human and AI discovery ([SEO and content marketing](../amplification/seo-and-content-marketing.md), [AI and LLM discovery](ai-and-llm-discovery.md)).
- **Track:** submissions, merges, rejections with reasons, days to decision, and the before-and-after baselines ([metrics and KPIs](../../08-measurement/01-metrics-and-kpis.md)).

## Mistakes that kill it

- Submitting on launch day, before any age or adoption gate is met.
- Pasting the same promotional entry into dozens of lists. Beyond annoying maintainers, GitHub's [Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) prohibit "bulk distribution of promotions and advertising" and state "You may not advertise in other Users' Accounts".
- Marketing copy in the description; wrong position; several items in one pull request; an unfilled template.
- Letting an agent write or submit the entry where the list requires a human.
- Opening a draft pull request to "reserve a place".
- Arguing with a rejection or reopening the same request.
- Paying anyone who sells guaranteed inclusion in an awesome list. Entries are editorial; awesome-vue asks would-be advertisers to "open an issue first so we can work towards an agreement" instead of using the contribution route.
- Creating your own "awesome" list that mostly features your product. It breaks the manifesto's first rule and fools nobody.
- Listing yourself as an alternative to an incumbent you do not replace.
- Forgetting the entry after a rename or licence change, then being removed as unmaintained.

## Advanced / Tier M–L tactics

- **Maintain the definitive list for your niche (Tier M).** If none exists, a genuinely neutral list that includes competitors is a compounding owned asset and makes you the category's gatekeeper. Follow the manifesto and run [awesome-lint](https://github.com/sindresorhus/awesome-lint) (`npx awesome-lint`).
- **Getting that list into the root list.** The [requirements](https://github.com/sindresorhus/awesome/blob/main/pull_request_template.md) are strict: the list "Has been around for at least 30 days", you "have to review at least 4 other open pull requests", the title must read `Add Name of List`, the licence must be Creative Commons (a code licence "is not acceptable"), and there are to be "No blockchain-related lists". As of 2026-11-28 pull requests there are temporarily disabled, so plan for a wait.
- **Curate a GitHub Topic or Collection (Tier M)** through github/explore, only where it serves the whole category.
- **Monitor the lists (Tier M).** Track Awesome List's feeds show what your category's lists add each week: competitor arrivals, new sub-categories, gaps you could fill.
- **Buy speed, openly (Tier M–L).** Where a directory sells expedited review or a featured slot, treat it as advertising and budget it under [paid advertising and sponsorships](../amplification/paid-advertising-and-sponsorships.md).
- **Own the comparison (Tier L).** Publish honest "alternative to" and comparison pages on your own site so searchers find your framing as well as the directories' ([SEO and content marketing](../amplification/seo-and-content-marketing.md)).

## Related

- [GitHub discovery and Trending](github-discovery-and-trending.md)
- [Package registries and marketplaces](package-registries-and-marketplaces.md)
- [Developer newsletters](developer-newsletters.md)
- [AI and LLM discovery](ai-and-llm-discovery.md)
- [Launch directories and listing sites](../launch-platforms/launch-directories-and-listing-sites.md)
- [SEO and content marketing](../amplification/seo-and-content-marketing.md)
- [GitHub repo and README](../../03-assets/03-github-repo-and-readme.md)
- [Converting spikes into compounding assets](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [Channel submission tracker](../../12-checklists/channel-submission-tracker.md)
- [Ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Scenario: solo developer open-source tool](../../09-scenarios/01-solo-developer-open-source-tool.md)

## Sources

- [sindresorhus/awesome](https://github.com/sindresorhus/awesome) — root list, star and fork counts, pull-requests-disabled note
- [The awesome manifesto](https://github.com/sindresorhus/awesome/blob/main/awesome.md) — curation standard, badges
- [sindresorhus/awesome pull request template](https://github.com/sindresorhus/awesome/blob/main/pull_request_template.md) — requirements for adding a list, AI rule
- [awesome-lint](https://github.com/sindresorhus/awesome-lint) — linter for awesome lists
- [GitHub topic: awesome-list](https://github.com/topics/awesome-list) and [GitHub topic: awesome](https://github.com/topics/awesome) — repository counts and definition
- [awesome-go contributing guide](https://github.com/avelino/awesome-go/blob/HEAD/CONTRIBUTING.md) — age, licence, release, coverage and format rules
- [awesome-python contributing guide](https://github.com/vinta/awesome-python/blob/HEAD/CONTRIBUTING.md) — shortlist policy, caps, displacement, download evidence
- [awesome-rust contributing guide](https://github.com/rust-unofficial/awesome-rust/blob/main/CONTRIBUTING.md) — star and download thresholds
- [awesome-selfhosted pull request template](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/.github/PULL_REQUEST_TEMPLATE.md) and [contributing guide](https://github.com/awesome-selfhosted/awesome-selfhosted-data/blob/master/CONTRIBUTING.md) — release-age, human-submission, removal and AI-agent rules
- [awesome-nodejs contributing guide](https://github.com/sindresorhus/awesome-nodejs/blob/main/contributing.md) — age and star gate, format
- [awesome-cli-apps contributing guide](https://github.com/agarrharr/awesome-cli-apps/blob/HEAD/contributing.md) — age and star gate, AI rule
- [awesome-vue contributing guide](https://github.com/vuejs/awesome-vue/blob/HEAD/.github/contributing.md) — position rule, AI-built projects, commercial products
- [awesome-claude-code contributing guide](https://github.com/hesreallyhim/awesome-claude-code/blob/HEAD/CONTRIBUTING.md) — ground rules, issue-form process, maintainer's view of promotion
- [awesome-mcp-servers contributing guide](https://github.com/punkpeye/awesome-mcp-servers/blob/HEAD/CONTRIBUTING.md) — scope and backlink requirement
- [public-apis contributing guide](https://github.com/public-apis/public-apis/blob/HEAD/CONTRIBUTING.md) — marketing and free-access rules
- [free-for-dev](https://github.com/ripienaar/free-for-dev) — free-tier eligibility
- [github/explore](https://github.com/github/explore) and its [contributing guide](https://github.com/github/explore/blob/main/CONTRIBUTING.md) — curated Topics and Collections, self-promotion rule
- [Exploring Solutions to Tackle Low-Quality Contributions on GitHub (GitHub Community discussion 185387)](https://github.com/orgs/community/discussions/185387) — GitHub's January 2026 statement on low-quality and AI-generated contributions
- [Open source maintainers are drowning in AI-generated pull requests. Enterprise teams are next. (The New Stack)](https://thenewstack.io/ai-generated-code-crisis/) — headline on the trend
- [GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) — bulk promotion and advertising in others' accounts
- [Best of JS](https://github.com/bestofjs/bestofjs) and an [example add-project request](https://github.com/michaelrambeau/bestofjs/issues/574) — how the tracker works and what it asks for
- [Track Awesome List](https://www.trackawesomelist.com/) — tracker of awesome-list updates
- [OpenAlternative submission tiers](https://openalternative.co/submit/minutes) — queue, paid tiers, nofollow statement
- [opensourcealternative.to submit page](https://opensourcealternative.to/submit) — $29 expedite, waitlist length
- [European Alternatives](https://european-alternatives.eu/) — suggestion route
- [Introducing selfh.st/apps, a Directory of Self-Hosted Software](https://selfh.st/post/introducing-selfhst-apps/), [selfh.st submit page](https://selfh.st/submit/) and [Submit.co on selfh.st](https://submit.co/sites/selfh.st) — directory scope; reported submission and pricing details
- [Privacy Guides criteria](https://www.privacyguides.org/en/about/criteria/) — published inclusion criteria
- [AlternativeTo FAQ](https://alternativeto.net/faq/), [SaaSHub submit](https://www.saashub.com/services/submit), [LibHunt submit](https://www.libhunt.com/repo/submit), [Terminal Trove](https://terminaltrove.com/) — submission routes; content not verified because the sites refused automated access
- [We Built a GitHub Trending Page That Actually Uses Data (OSS Insight blog)](https://ossinsight.io/blog/introducing-trending-page) — shutdown notice
- [Console.dev](https://console.dev/) — newsletter description
- [GitHub awesome lists: the underrated way to discover developer tools (daily.dev)](https://daily.dev/blog/github-awesome-lists-discover-developer-tools/) — how readers use lists
- [AFFiNE GitHub Stars: How We Grew to 33,000+, 10 Tactics with Real Data (Gingiris growth blog)](https://gingiris.github.io/growth-tools/blog/2026/03/27/github-star-growth-10-proven-tactics-that-got-us-33k-stars/) — practitioner account of awesome-list value
- [Viewing traffic to a repository (GitHub Docs)](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository) — referrer and 14-day limits
