# Analytics, Attribution and Tooling

> **Phase:** P1–P4 · **Outcomes:** O1, O2, O3, O8, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Set up measurement at T-14, not T0.** Install analytics, define UTMs, start archiving GitHub traffic and registry downloads, and record a two-week baseline before any spike.
- **One UTM convention, written down, lowercase, used everywhere.** `utm_source` = the site, `utm_medium` = the channel class, `utm_campaign` = the launch, `utm_content` = the specific post or asset.
- **Privacy-friendly analytics (Plausible, Fathom, Umami, Simple Analytics, self-hosted Matomo) are enough for most launches** and avoid cookie banners in many setups; add a product-analytics tool (PostHog, Amplitude, Mixpanel) only when you need activation funnels and cohorts. Check current prices on each vendor's pricing page.
- **GitHub keeps repository traffic data for a short rolling window (believed to be 14 days). Archive it daily from launch week** via the REST API, or it is gone.
- **Registry downloads are trends, not users.** Each registry counts differently and CI inflates all of them.
- **Dark social is most of word of mouth.** Ask "How did you hear about us?" as a free-text field at signup or first run; it is the only reliable attribution for DMs, Slack and group chats.
- **Keep a launch log:** every post, change and incident with a timestamp, so you can explain every bump in the charts.

## 1. UTM naming convention

### Rules

1. All lowercase, hyphens not spaces, no personal data.
2. `utm_source` = the specific site or sender (`hackernews`, `producthunt`, `reddit`, `x`, `linkedin`, `youtube`, `newsletter-name`, `github`).
3. `utm_medium` = channel class: `social`, `community`, `launch-platform`, `email`, `newsletter`, `video`, `paid`, `partner`, `referral`, `docs`, `readme`.
4. `utm_campaign` = launch identifier with date: `launch-2027-01` or `v1-launch`.
5. `utm_content` = the asset or variant: `show-hn`, `thread-1`, `sub-rust`, `cta-footer`, `video-desc`.
6. `utm_term` only for paid keywords.
7. Keep a sheet of every generated URL in the launch log. Use a short link on your own domain where the full URL looks spammy.

**Do not add UTMs where the platform frowns on them or they look like tracking** (for example the main Show HN URL: many authors post the clean URL and rely on the referrer; see [Hacker News](../04-channels/launch-platforms/hacker-news.md)). Never put UTMs on internal links between your own pages: that overwrites the original source.

### Examples per channel (Flakehound, fictional)

| Channel | Example URL |
|---|---|
| Hacker News (if used at all) | `https://flakehound.dev/?utm_source=hackernews&utm_medium=launch-platform&utm_campaign=v1-launch&utm_content=show-hn` |
| Product Hunt | `https://flakehound.dev/?utm_source=producthunt&utm_medium=launch-platform&utm_campaign=v1-launch&utm_content=listing` |
| Reddit | `...?utm_source=reddit&utm_medium=community&utm_campaign=v1-launch&utm_content=sub-rust` |
| X thread | `...?utm_source=x&utm_medium=social&utm_campaign=v1-launch&utm_content=thread-1` |
| LinkedIn | `...?utm_source=linkedin&utm_medium=social&utm_campaign=v1-launch&utm_content=founder-post` |
| YouTube | `...?utm_source=youtube&utm_medium=video&utm_campaign=v1-launch&utm_content=demo-desc` |
| Newsletter sponsorship or feature | `...?utm_source=newsletter-name&utm_medium=newsletter&utm_campaign=v1-launch&utm_content=issue-123` |
| Own email list | `...?utm_source=list&utm_medium=email&utm_campaign=v1-launch&utm_content=announce` |
| README link to site | `...?utm_source=github&utm_medium=readme&utm_campaign=evergreen&utm_content=hero-link` |
| Partner blog | `...?utm_source=partner-name&utm_medium=partner&utm_campaign=v1-launch&utm_content=guest-post` |

For CLIs, pass the equivalent into install docs: a distinct quickstart page per channel (`/start/hn`) is cleaner than a UTM on a shell command.

## 2. Analytics tools

Pricing changes often; the notes below describe the model, not a checked price. Confirm on each vendor's pricing page.

| Tool | Type | Privacy posture | Pricing model (check) | Best for |
|---|---|---|---|---|
| [Plausible](https://plausible.io) | Web analytics | Cookieless, EU-hosted, open source (self-hostable) | Paid hosted plans by monthly pageviews; free if self-hosted | Tier S–M sites and docs |
| [Fathom](https://usefathom.com) | Web analytics | Cookieless | Paid plans by pageviews | Simple hosted alternative |
| [Umami](https://umami.is) | Web analytics | Cookieless, open source | Free self-hosted; hosted cloud tier | Developers comfortable self-hosting |
| [Simple Analytics](https://simpleanalytics.com) | Web analytics | Cookieless, EU | Paid plans | Privacy-first teams |
| [Matomo](https://matomo.org) | Web analytics | Self-hosted, full data ownership | Free self-hosted; paid cloud | Organisations needing control |
| Google Analytics 4 | Web analytics | Cookies; consent banners required in many jurisdictions | Free standard tier | Teams already in Google's ad stack |
| [PostHog](https://posthog.com) | Product analytics, session replay, flags | Cloud (US/EU) or self-host | Usage-based with a free allowance | Activation funnels and cohorts for SaaS |
| Amplitude, Mixpanel | Product analytics | Cloud | Free tiers plus paid | Larger product teams (Tier M–L) |
| Cloudflare Web Analytics | Web analytics | Cookieless | Free | Zero-effort baseline |

**Choose:** Tier S → one cookieless tool on site and docs plus registry and GitHub data. Tier M → add product analytics for activation. Tier L → warehouse plus BI, with consent management reviewed by counsel (not legal advice).

**CLI telemetry:** if you add any, make it opt-in or clearly documented with an environment variable to disable, anonymous, and listed in the README; record only counts needed for the north star ([metrics and KPIs](01-metrics-and-kpis.md)).

## 3. GitHub traffic data and how to archive it

GitHub's Insights → Traffic page shows views, unique visitors, clones, unique cloners, top referrers and popular content. To my knowledge it covers only the **last 14 days** and older data is discarded, so a launch spike vanishes two weeks later unless saved. Verify the window in GitHub Docs ("Viewing traffic to a repository").

Archive procedure (Tier S, 20 minutes to set up):

1. Create a fine-grained token with read access to the repository's administration/traffic data (traffic endpoints require push access to the repository; check the REST docs for the exact permission).
2. Call the REST traffic endpoints daily: `GET /repos/{owner}/{repo}/traffic/views`, `/traffic/clones`, `/traffic/popular/referrers`, `/traffic/popular/paths`.
3. Run it from a scheduled GitHub Actions workflow (cron once a day) that appends JSON or CSV to a separate private repository or a storage bucket. Merge by date so overlapping windows de-duplicate.
4. Also record daily stargazer count, forks, open issues and the "Used by" dependents count.
5. Start at T-14 to capture a baseline. Keep running indefinitely; it costs nothing.

Several open-source "github traffic archive" Actions exist; inspect any you use before giving it a token.

## 4. Download statistics sources and caveats

| Registry | Where to read stats | Caveats |
|---|---|---|
| npm | Package page weekly downloads; the public npm downloads API (`api.npmjs.org/downloads/...`) for daily ranges | Counts registry fetches including CI, mirrors and transitive installs; no unique users |
| PyPI | PyPI's public BigQuery dataset of downloads (official); [pypistats.org](https://pypistats.org) and pepy.tech as front-ends | Mirrors and CI dominate; `pip` caching hides repeat users; filter by installer and Python version in BigQuery |
| crates.io | Crate page shows total and recent downloads and a per-version graph; crates.io API | Includes CI and docs builds; cargo caching reduces repeats |
| Homebrew | Opt-out install analytics published at [formulae.brew.sh](https://formulae.brew.sh) (30/90/365-day install counts for core formulae) | Only for formulae in homebrew-core/casks; taps you host are not covered; users can opt out |
| Docker Hub | Repository page pull count | Cumulative pulls, counts every pull including CI and automated redeploys; rate limits and mirrors distort it |
| GitHub Releases | `download_count` per release asset via REST API | Only for assets attached to releases |
| GitHub Action | Marketplace listing; code search for `uses: owner/action` | Approximate; private repos invisible |

Rules: plot 7-day rolling series; compare with peer packages read from the same source; annotate CI-heavy events (a big adopter adding you to CI can create a step change that is one user).

## 5. Star history tools

- [star-history.com](https://star-history.com) charts stargazers over time for any public repository and is embeddable in READMEs.
- The GitHub REST API `GET /repos/{owner}/{repo}/stargazers` with the `application/vnd.github.star+json` media type returns `starred_at` timestamps, so you can rebuild the curve yourself (paginated; large repos hit page limits).
- Track star velocity per hour on launch day to read whether a spike is building, and compare against installs ([metrics](01-metrics-and-kpis.md) section 4). Sudden bursts from new, empty accounts suggest fake stars: report them, do not celebrate them.

## 6. Mention monitoring

| Need | Tool options (verify current availability and price) |
|---|---|
| Hacker News mentions | HN's Algolia search ([hn.algolia.com](https://hn.algolia.com)) for your name and domain; alert services built on it |
| Reddit | Reddit search; keyword-alert tools (several exist; check terms) |
| Web, news, blogs | Google Alerts (free); paid tools such as Brand24, Mention, Talkwalker for Tier M–L |
| X, Bluesky, Mastodon, LinkedIn | Native search saved queries; paid social listening for Tier L |
| GitHub | Code search for your package name or Action; "Used by" dependents |
| AI answer engines | A fixed list of 10–20 target prompts run monthly in ChatGPT, Gemini, Claude and Perplexity; record whether and how you appear ([AI discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)) |

Log every meaningful mention in the launch log with URL, sentiment and whether you replied.

## 7. Dark-social and self-reported attribution

Messaging apps, Slack, email clients and many mobile apps strip referrers, so word-of-mouth shows up as "direct" (the SparkToro research cited in [objectives](../01-foundations/03-objectives-and-outcome-map.md)). Fix it with self-report:

1. **"How did you hear about us?"** at signup, checkout, waitlist or first CLI run (`flakehound init` can print a one-line optional prompt or link). Make it **free text**, optional, one field. Free text surfaces names of people, podcasts and Slack groups that a dropdown hides.
2. Code answers weekly into categories: person/colleague, HN, Reddit, X, YouTube, newsletter, search, AI assistant, podcast, conference, other.
3. **Compare self-report with software attribution.** Where they disagree, trust self-report for the first touch and software for the last click.
4. Other signals: branded-search volume (Google Search Console), direct traffic lifts minutes after a known post, vanity URLs or codes spoken in podcasts and talks (`flakehound.dev/podcast`), channel-specific quickstart pages, and asking in onboarding calls.
5. Community spaces: a `#how-you-found-us` prompt in the welcome message of Discord ([community and contributors](../06-post-launch-growth/02-community-and-contributors.md)).

## 8. Dashboard layout

One page, refreshed daily in P2, weekly afterwards. Tier S can do this in a spreadsheet.

| Row | Panels |
|---|---|
| 1. Headline | North star (weekly), guardrails, days since T0 |
| 2. Reach | Unique visitors per day by `utm_source`/referrer; GitHub views and referrers (archived); mentions count |
| 3. Conversion | Visit → install/signup by channel; activation rate; TTFV median |
| 4. Retention | Launch-cohort day-7 / week-4 retention vs. pre-launch cohorts |
| 5. OSS | Stars/day, registry downloads (7-day rolling), dependents, new outside issues, first-time and repeat contributors |
| 6. Capture | Email subscribers, community members, followers gained |
| 7. Revenue | Trials, paid conversions, sponsorship |
| 8. Attribution | Self-reported "how did you hear" breakdown vs. software attribution |
| 9. Annotations | Launch-log events plotted as vertical markers |

## 9. Launch-log template

Keep one file or sheet per launch. Freeze metric definitions at the top.

```markdown
# Launch log: <product> <launch name>  (T0 = YYYY-MM-DD)

## Definitions (frozen at T-7)
- North star: ...
- Activation: ...
- Launch cohort: accounts/installs created T0..T+7
- Baseline window: T-14..T-1

## Baseline (T-14..T-1, daily averages)
| metric | value |
|---|---|

## Event log
| timestamp (UTC) | phase | type (post/change/incident/mention/metric) | channel | link | what happened | owner | follow-up |
|---|---|---|---|---|---|---|---|
| 2027-01-12 13:05 | P2 | post | hackernews | <url> | Show HN submitted | me | reply to comments for 6 h |

## Daily snapshot
| date | visitors | installs/signups | activation % | stars | downloads (7d) | subscribers | issues | notes |
|---|---|---|---|---|---|---|---|---|

## Retro (T+7 and T+30)
- What moved the north star:
- Which channel produced retained users:
- What we would not do again:
- Next launch hypothesis:
```

Worked example (Flakehound, fictional): at T+3 the log shows an HN post at 13:05 UTC, a 40× visitor spike, stars +900, but activation 18%. The annotation "quickstart failed on Windows (issue #41)" at 15:30 explains the drop; the fix at 18:10 lifts activation for later visitors. Without the log the chart is unreadable.

## Related

- [Metrics and KPIs](01-metrics-and-kpis.md)
- [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md)
- [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [Master timeline](../05-launch-execution/01-master-timeline.md)
- [Virality and word-of-mouth mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

- Repository files relied on: [objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md) (SparkToro dark-social research, fake stars), channel files linked above.
- Canonical references named: GitHub Docs and REST API (traffic, stargazers, releases), npm downloads API, PyPI BigQuery public dataset, crates.io, Homebrew analytics, Docker Hub, vendor home pages linked in section 2. No prices are given because none were verified.

**Verify before relying on this:**

- GitHub traffic data retention window (believed 14 days) and permissions needed for the traffic API — GitHub Docs, "Viewing traffic to a repository" and REST API "Repository traffic".
- Stargazer `starred_at` media type and pagination limits — GitHub REST API docs, "Starring".
- npm downloads API endpoints and what counts as a download — npm documentation and the `api.npmjs.org` README.
- PyPI download data via the official BigQuery dataset — Python Packaging User Guide, "Analyzing PyPI package downloads".
- Homebrew analytics scope, opt-out and published windows — Homebrew documentation "Anonymous Analytics" and formulae.brew.sh.
- Docker Hub pull-count semantics and rate limits — Docker documentation.
- Current pricing and free tiers of Plausible, Fathom, Umami, Simple Analytics, Matomo, PostHog, Amplitude, Mixpanel — each vendor's pricing page.
- Whether cookieless analytics avoids consent requirements in your jurisdiction — your counsel and the regulator's guidance (not legal advice).
