# GitHub Repo and README

> **Phase:** P1–P2 · **Outcomes:** O2, O4, O8, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- For an open-source launch the repository is the landing page. Every channel you fire ends on it, so its first screen has to deliver Resonance (what it is, for whom, proof) and Conversion (one copy-paste install) before the visitor scrolls.
- Above the fold: a one-sentence definition, one piece of proof (demo recording or benchmark), a one-line install, and three to five lines of real usage. Copy the structure of [ripgrep](https://github.com/BurntSushi/ripgrep), [uv](https://github.com/astral-sh/uv), [bat](https://github.com/sharkdp/bat) and [lazygit](https://github.com/jesseduffield/lazygit), dissected below.
- Fill in everything GitHub lets you control: description, website, up to 20 topics, and a 1280×640 social preview under 1 MB ([GitHub Docs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)). Without the image, every shared link shows a generic card with your avatar.
- Publish a tagged release with human-readable notes and prebuilt binaries before T0. People can subscribe to releases only, so each release is a small broadcast to an owned audience.
- The baseline is low, so hygiene differentiates: [Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) reports about 63% of public repositories with a README, 5.5% with a contributor guide and 2% with a code of conduct. `LICENSE`, `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`, issue forms, a PR template and `FUNDING.yml` take an afternoon.
- Licence is a go-to-market decision. Permissive (MIT, Apache-2.0) maximises adoption and gives you no leverage over resellers; AGPL keeps the open-source label but is banned outright at some companies; source-available licences protect a hosted business and have triggered well-funded forks (OpenTofu, Valkey). Decide before the first public commit, because relicensing later is the expensive path.
- Never buy, trade or incentivise stars. It violates GitHub's Acceptable Use Policies, and the largest study of fake stars found the promotional effect lasts under two months and then becomes a liability.

## Why the repo page decides the launch

Every open-source channel ([Hacker News](../04-channels/launch-platforms/hacker-news.md), Reddit, newsletters, [GitHub Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md), AI answer engines) sends people to one URL. What they see there, in order, is the repo name and description, the file list, then the README, which GitHub itself calls "often the first item a visitor will see when visiting your repository" ([GitHub Docs: About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)). In Launch Equation terms this one page carries **Resonance** (does the first screen land in five seconds?) and **Conversion** (how many steps from interest to first value?).

Three facts frame how much effort it deserves:

- **The bar is low.** [Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) reports that roughly 63% of public repositories include a README, 5.5% a contributor guide and 2% a code of conduct. A complete repository is already unusual.
- **Typical READMEs answer the wrong questions.** A study that hand-annotated 4,226 README sections from 393 repositories found that "what" and "how" content is very common, "while many README files lack information regarding the purpose and status of a repository" ([Prana et al., 2018](https://arxiv.org/abs/1802.06997)). An evaluator needs exactly those two: why this exists and whether it is alive.
- **Documentation and licence are adoption gates.** In GitHub's Open Source Survey (2017: old, but still the largest primary dataset on the question), 93% of respondents had observed incomplete or outdated documentation, 64% said an open-source licence is very important in deciding whether to use a project and 67% in deciding whether to contribute ([Open Source Survey 2017](https://opensourcesurvey.org/2017/)).

Stars matter mechanically as well: "Many of GitHub's repository rankings depend on the number of stars a repository has" ([GitHub Docs: Saving repositories with stars](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars)). The README is what converts a visitor into a star, a clone or an install. The ranking mechanics are covered in [github-discovery-and-trending.md](../04-channels/developer-ecosystem/github-discovery-and-trending.md).

## README anatomy

### Above the fold: the first screen

Assume the visitor gives you one screen and about five seconds (heuristic). Put these five blocks first, in this order.

| # | Block | Spec | Real example |
|---|---|---|---|
| 1 | Name and one-sentence definition | "X is a [category] that [does what] for [whom]". Plain words; no adjective you cannot prove on the same screen. | ripgrep: "ripgrep is a line-oriented search tool that recursively searches the current directory for a regex pattern". uv: "An extremely fast Python package and project manager, written in Rust." |
| 2 | Proof | One visual or one number: a 10–20 s terminal recording, a screenshot, or a benchmark against the incumbent. Formats and tools: [launch video and demos](02-launch-video-and-demos.md). | uv puts a benchmark chart directly under its tagline; lazygit opens with a demo video. |
| 3 | Install | One copy-paste line for the most common platform, then a link to the rest. | uv: a one-line `curl` installer, then a link to "alternative installation methods". |
| 4 | Quickstart | Three to five lines of real commands that end in visible value. Target under a minute to first result (heuristic); see [launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md). | ripgrep follows its screenshot with "Quick examples comparing tools". |
| 5 | Jump row and badges | Links to docs, website, changelog, community. At most four to six badges that prove life: CI status, latest version, licence ([Shields.io](https://shields.io/) generates them). | bat: "Key Features • How To Use • Installation • Customization". |

### Below the fold, in this order

1. **Why, and why not.** Say who should use it and who should not. ripgrep has both "Why should I use ripgrep?" and "Why shouldn't I use ripgrep?". Stating limits is a trust signal on technical channels (heuristic).
2. **Features with evidence.** Each feature gets a screenshot, a snippet or a number. bat shows a screenshot per feature (syntax highlighting, Git integration); lazygit attaches a short recording to each.
3. **Comparison or benchmarks.** Name the incumbent and publish reproducible numbers. ripgrep prints the exact command for every row and warns that "a single benchmark is never enough"; uv keeps the method in a separate `BENCHMARKS.md`.
4. **Full installation matrix.** Every package manager you support, each tested on a clean machine. Registry mechanics: [package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md).
5. **Documentation links.** The README is the pitch and the quickstart; depth belongs in the docs site ([docs, quickstart and onboarding](04-docs-quickstart-and-onboarding.md)). When it grows, move material out instead of deleting it: "too long is better than too short" ([Make a README](https://www.makeareadme.com/)).
6. **Status and roadmap.** Version, stability promise, what is next. This is the "status" information the README study found missing.
7. **Contributing, community, security.** One line each, linking to `CONTRIBUTING.md`, Discussions or chat, and `SECURITY.md`.
8. **Licence and sponsors.** One line for the licence. Show sponsor logos once you have sponsors; lazygit places its Sponsors block directly under the demo.
9. **Translations (could).** bat links translated READMEs (Chinese, Japanese, Russian and others) from its first screen; see [global and regional channels](../04-channels/international/global-and-regional-channels.md).

### Skeleton (Flakehound, fictional)

```markdown
# Flakehound

Flakehound finds flaky tests, reproduces them locally and tells you why they flake. One binary, any test runner, laptop or CI.

[demo recording here: 15 s, one real flaky test caught, reproduced and explained]

## Install

    brew install flakehound        # macOS and Linux
    cargo install flakehound       # from source

Other options (npx, uvx, Docker, GitHub Action): install page on flakehound.dev

## Quickstart

    flakehound run -- cargo test   # rerun the suite, flag tests whose result changes
    flakehound explain <test-name> # likely cause: ordering, time, network, shared state

## Why Flakehound, and when not to use it
## How it compares
## Documentation · Changelog · Contributing · Security
## Licence

MIT
```

The fill-in version with variants lives in [readme-template.md](../11-templates/readme-template.md).

### Real READMEs worth copying

| README | First screen | Steal this |
|---|---|---|
| [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) | Definition, "Documentation quick links", a screenshot, then benchmark tables with exact commands | Benchmarks anyone can rerun; a "Why shouldn't I use…" section; a direct answer to "Is it really faster than everything else?" |
| [astral-sh/uv](https://github.com/astral-sh/uv) | Tagline, benchmark chart, "Highlights" ("A single tool to replace pip, pip-tools, pipx, poetry, pyenv, twine, virtualenv, and more", "10-100x faster than pip"), one-line installer | Name the tools you replace; quantify the claim; keep install to one line |
| [sharkdp/bat](https://github.com/sharkdp/bat) | "A cat(1) clone with wings.", jump row, translation links, a screenshot per feature | Anchor on a tool everybody knows; visual proof for each feature; exhaustive per-platform install |
| [jesseduffield/lazygit](https://github.com/jesseduffield/lazygit) | Demo video, sponsors, an "Elevator Pitch" written as a rant about everyday Git pain, then one recording per feature | Lead with the user's frustration in the user's words |
| [matiassingers/awesome-readme](https://github.com/matiassingers/awesome-readme) | A curated list of well-made READMEs with a note on what each does well | Read ten from your category before writing yours |

These are famous projects. Their READMEs did not cause their success alone (survivorship bias) and each was refined over years. Copy the structure, not the length.

### Rendering facts that bite

- **Location and precedence.** GitHub surfaces a README from `.github/`, the repository root or `docs/`, and if several exist it chooses in that order ([GitHub Docs: About READMEs](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes)). A stray `.github/README.md` silently replaces your root README on the repo page.
- **Size.** "Any content beyond 500 KiB will be truncated" (same page). You will not hit this with text; you can with inlined data.
- **Outline.** GitHub generates a table of contents from headings (the "Outline" menu), so a hand-written one is optional in a short README (same page).
- **Links and images.** Use relative links and image paths; GitHub rewrites them per branch so they keep working in forks and on tags (same page). Registries that render your README may not resolve relative image paths, so check the rendered page on each registry before launch (heuristic).
- **Video.** Drag-and-drop uploads are capped at 10 MB for videos in repositories on a free plan and 100 MB on a paid plan, and GitHub recommends H.264 for compatibility ([GitHub Docs: Attaching files](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files)).
- **Machines read it too.** Package registries render it and coding agents read it before choosing a tool. uv ships an `AGENTS.md` next to its README; what to put in agent-facing files is covered in [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md).
- **Check it in dark theme and on a phone.** A large share of launch-day visitors arrive from social apps (heuristic).

## Repository metadata

| Field | What GitHub documents | Launch use |
|---|---|---|
| Description | Shown in the About box; no format rules found in GitHub Docs (unverified) | Reuse the README's one-sentence definition; front-load the category keyword (heuristic) |
| Website | URL in the About box | Docs or landing page, never the repo itself |
| Topics | Lowercase letters, numbers and hyphens; 50 characters or less; no more than 20 per repository; GitHub suggests topics for public repositories ([GitHub Docs: Topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics)) | Each topic lists you on its `github.com/topics/` page. Cover language, category, problem and ecosystem. Flakehound (fictional): `rust`, `cli`, `testing`, `flaky-tests`, `ci`, `github-actions`, `developer-tools` |
| Social preview | PNG, JPG or GIF under 1 MB; at least 640×320, 1280×640 for best display; transparent PNG supported, but test it on dark backgrounds ([GitHub Docs: Social preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)) | The image chat apps and social networks show for your repo link. Until you upload one, links show "basic information about the repository and the owner's avatar". Upload it in the repository's Settings under "Social preview". Name plus one-line promise in type large enough to read as a thumbnail (heuristic); design guidance in [brand, visuals and press kit](05-brand-visuals-and-press-kit.md) |
| Licence | Detected from the `LICENSE` file and shown in the sidebar ([GitHub Docs: Licensing](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)) | Missing licence means legally unusable; see the licence section |
| Releases | Sidebar block with the latest release | A recent release is proof of life |
| Sponsor button | Rendered from `FUNDING.yml` | See below |
| Citation | "Cite this repository" link generated from a root `CITATION.cff`, with APA and BibTeX output ([GitHub Docs: CITATION files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files)) | Must for research code; see [research breakthrough or paper](../09-scenarios/05-research-breakthrough-or-paper.md) |

## Releases and changelog

1. **Tag with Semantic Versioning.** Launching at `0.x` is honest: [SemVer](https://semver.org/) reserves major version zero for initial development, when anything may change.
2. **Publish a GitHub Release at T-1 or T0** so the sidebar shows a fresh release on launch day (heuristic). A release packages notes and binaries: up to 1,000 assets per release, each under 2 GiB, with no limit on total size or bandwidth ([GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)). Attach prebuilt binaries for every OS you claim to support, plus checksums.
3. **Write notes for humans.** "Generate release notes" drafts a list of merged pull requests, contributors and a full-changelog link, and `.github/release.yml` groups entries by label and excludes bots ([GitHub Docs: Automatically generated release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes)). Put three bullets on what changed for users above the generated list. From the CLI: `gh release create v0.1.0 --generate-notes`.
4. **Keep a `CHANGELOG.md`** in the [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) format: newest first, ISO dates, an `Unreleased` section, entries grouped as Added, Changed, Deprecated, Removed, Fixed, Security. Its motto is the rule: "Don't let your friends dump git logs into changelogs."
5. **Treat release watchers as an audience.** People can "receive notifications when new releases are published in a repository without receiving notifications about other updates" ([GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)). Mention Watch → Custom → Releases in your launch post; every later release then reaches them with no ranking algorithm in between. Turning releases into repeat launches: [relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md).

## Community health files

GitHub recognises a fixed set of files and wires each into its interface ([GitHub Docs: Default community health files](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file)).

| File | Location | What it does | Launch priority |
|---|---|---|---|
| `LICENSE` | Repository root; "You cannot create a default license file" | Detected, shown in the sidebar, included in clones and packages | Must |
| `README.md` | `.github/`, root or `docs/` | The page itself | Must |
| `CONTRIBUTING.md` | `.github/`, root or `docs/` | Linked automatically when someone opens an issue or pull request ([Open Source Guides](https://opensource.guide/starting-a-project/)) | Must |
| `SECURITY.md` | `.github/`, root or `docs/` | Becomes the repository's security policy ([GitHub Docs: Security policy](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/add-security-policy)) | Must if it runs in CI or production |
| `CODE_OF_CONDUCT.md` | `.github/`, root or `docs/` | Counted by the community profile | Should |
| Issue templates and `config.yml` | `.github/ISSUE_TEMPLATE/` | Structured bug reports, routing of questions | Should |
| Pull request template | Root, `docs/` or `.github/` | Pre-fills the PR description | Should |
| `FUNDING.yml` | `.github/` | Sponsor button | Should |
| `SUPPORT.md` | `.github/`, root or `docs/` | Tells people where to get help | Could |
| Discussion category forms | `.github/DISCUSSION_TEMPLATE/` | Templates for new discussions | Could |
| `ACCESSIBILITY.md` | `.github/`, root or `docs/` | Accessibility goals, known barriers, how to report | Could |
| `VULNERABILITY_REPORT.yml` | `.github/` | Customises the private vulnerability report form | Could |

- **Account-wide defaults.** Put the files in a public repository named `.github` and they apply to every repository you own that lacks its own copy. GitHub looks in the `.github` folder, then the root, then `docs/` (same page). `GOVERNANCE.md` is not on the supported list as of Nov 2026; add one anyway once there is more than one maintainer (heuristic).
- **Check your score.** Insights → Community Standards shows the checklist ([GitHub Docs: Accessing a community profile](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/accessing-a-projects-community-profile)). It checks for README, CODE_OF_CONDUCT, LICENSE and CONTRIBUTING, and counts issue templates only when they sit in `.github/ISSUE_TEMPLATE` with valid `name:` and `about:` keys, or `name:` and `description:` for forms ([GitHub Docs: Community profiles](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories)).
- **`CONTRIBUTING.md`, one page at launch.** How to file a bug, how to set up the environment and run the tests, which contributions you want and which you will decline ([Open Source Guides](https://opensource.guide/starting-a-project/)).
- **`CODE_OF_CONDUCT.md`.** Adopt the [Contributor Covenant](https://www.contributor-covenant.org/), which describes itself as "the most widely adopted open source code of conduct in the world", add a contact address, and "be prepared to enforce" it ([Open Source Guides](https://opensource.guide/starting-a-project/)).
- **`SECURITY.md` and private reporting.** State supported versions and how to report. Then enable private vulnerability reporting, which lets researchers report "securely in the repository" on public repositories ([GitHub Docs: Private vulnerability reporting](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository)); otherwise your first vulnerability may arrive as a public issue on launch day. GitHub points to [Electron's SECURITY.md](https://github.com/electron/electron/blob/main/SECURITY.md) as a model.

## Issue forms, PR template and triage routing

- **Issue forms.** YAML files in `.github/ISSUE_TEMPLATE/` render as web forms with fields "including text inputs, dropdowns, checkboxes, and file uploads"; GitHub Docs still labels the feature "public preview" as of Nov 2026 ([GitHub Docs: Configuring issue templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository)). For Flakehound (fictional) the bug form requires version, OS, CI provider, test runner, the exact command and its output; the feature form asks for the problem before the solution.
- **`config.yml`.** `blank_issues_enabled: false` forces the templates (people with write access still see a blank option), and `contact_links` sends questions and vulnerability reports elsewhere (same page).
- **PR template.** `pull_request_template.md` in the root, `docs/` or `.github/`; several templates go in a `PULL_REQUEST_TEMPLATE/` folder ([GitHub Docs: PR templates](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository)). Keep it to a four- or five-item checklist: tests, docs, changelog entry (heuristic).

```yaml
# .github/ISSUE_TEMPLATE/config.yml (fictional example; replace OWNER/REPO)
blank_issues_enabled: false
contact_links:
  - name: Question or idea
    url: https://github.com/OWNER/REPO/discussions
    about: Ask in Discussions. Issues are for reproducible bugs.
  - name: Security vulnerability
    url: https://github.com/OWNER/REPO/security
    about: Report privately. Do not open a public issue.
```

## Good first issues and labels

"GitHub uses an algorithm to determine the most approachable issues in each repository and surface them in various places on GitHub. Adding the good first issue label can increase the likelihood that your issues are surfaced" ([GitHub Docs: Labels](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels)). GitHub's contributor guidance also tells newcomers to filter on `good first issue` and `help wanted` ([GitHub Docs: Finding ways to contribute](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github)).

1. Before T0, open five to ten issues you would otherwise fix yourself in under an hour each (heuristic).
2. In each, write the expected behaviour, the file to start in and how to test the fix. An issue without those is not a good first issue.
3. Label them `good first issue`; label larger, well-specified work `help wanted`.
4. Answer the first outside pull request within a day (heuristic). The first-contribution experience decides whether you get a second contributor; the long game is in [community and contributors](../06-post-launch-growth/02-community-and-contributors.md).

## Discussions

GitHub Discussions gives you announcements, question-and-answer threads with accepted answers, polls, pinned threads and custom categories without a third-party tool ([GitHub Docs: About discussions](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/about-discussions)).

- **Turn it on at launch if you will answer within 24 hours** (heuristic). An unanswered forum is worse than none.
- **Why it beats chat for a new project:** threads are public and indexable, so an answer keeps working after it scrolls away in a chat room (inference). Add Discord or Slack when you have regulars; see [Discord, Slack and Telegram communities](../04-channels/social/discord-slack-telegram-communities.md).
- **Starter categories:** Announcements (maintainers only), Q&A, Ideas, Show and tell. Pin one "Start here and roadmap" thread.
- **Route with `config.yml`** so questions land in Q&A and the issue tracker stays a list of reproducible bugs.

## `FUNDING.yml` and the Sponsor button

A `FUNDING.yml` file in the `.github` folder of the default branch adds a Sponsor button to the repository, once "Sponsorships" is ticked under Settings → General → Features ([GitHub Docs: Displaying a sponsor button](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository)). As of Nov 2026 the documented keys are:

| Key | Platform | Value |
|---|---|---|
| `github` | GitHub Sponsors | One username, or a list of up to four sponsored developers (one organisation) |
| `open_collective` | Open Collective | Username |
| `patreon` | Patreon | Username |
| `ko_fi` | Ko-fi | Username |
| `liberapay` | Liberapay | Username |
| `tidelift` | Tidelift | `platform-name/package-name` |
| `polar` | Polar | Username |
| `buy_me_a_coffee` | Buy Me a Coffee | Username |
| `thanks_dev` | thanks.dev | `u/gh/USERNAME` |
| `issuehunt` | IssueHunt | Username |
| `community_bridge` | LFX Mentorship (formerly CommunityBridge) | Project name |
| `custom` | Any URL | One link or a list of up to four; quote any URL containing a colon |

```yaml
# .github/FUNDING.yml (Flakehound, fictional)
github: [flakehound-maintainer]
open_collective: flakehound
custom: ["https://flakehound.dev/sponsor"]
```

- **One entry per external platform** and up to four custom URLs. GitHub does not support funding links used for advertising or for political, community or charity causes (same page).
- **Fees.** GitHub Sponsors charges nothing on sponsorships from personal accounts and up to 6% on sponsorships from organisation accounts; organisations avoid the 3% card-processing part by paying by invoice ([GitHub Docs: About GitHub Sponsors](https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors)).
- **Honest expectation.** The button creates visibility, not demand. Most projects receive little or nothing through it until they have real dependants and a specific ask (heuristic). Tiers, pitches, grants and who actually pays are in [open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md).

## Licence choice: adoption versus monetisation

*Not legal advice. For anything beyond a standard licence text (contributor agreements, dual licensing, trademarks) pay a lawyer.*

**No licence means no users.** "Without a license, the default copyright laws apply, meaning that you retain all rights to your source code and no one may reproduce, distribute, or create derivative works from your work" ([GitHub Docs: Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)). A public repository only grants other GitHub users the right to view and fork it ([choosealicense.com: No License](https://choosealicense.com/no-permission/)).

### The four families

| Family | Typical licences | What others may do | Effect on adoption | Effect on monetisation |
|---|---|---|---|---|
| Permissive | MIT, Apache-2.0, BSD | "Almost anything they want with your project, like making and distributing closed source versions" ([choosealicense.com](https://choosealicense.com/)) | Lowest friction and the default expectation for libraries and CLIs. MIT drew 1.53M pageviews on the OSI site in 2025 against 344k for Apache-2.0 and 20k for AGPL-3.0 ([OSI](https://opensource.org/blog/top-open-source-licenses-in-2025)); that measures interest, not usage | No leverage. Anyone, including a cloud vendor, can host or embed it. Revenue comes from a hosted service, support, proprietary add-ons or sponsorship |
| Weak copyleft | MPL-2.0, LGPL | Use inside closed products; changes to the licensed files or library stay open ([choosealicense.com licences](https://choosealicense.com/licenses/)) | Widely accepted by companies (heuristic) | Little leverage; mostly keeps improvements to the core public |
| Strong and network copyleft | GPL-3.0, AGPL-3.0 | Everything "except distributing closed source versions" ([choosealicense.com](https://choosealicense.com/)); AGPL extends the duty to share modifications to software offered over a network | Still open source, but some companies refuse it. Google's public policy: "Code licensed under the GNU Affero General Public License (AGPL) MUST NOT be used at Google" ([Google Open Source](https://opensource.google/documentation/reference/using/agpl-policy)) | Deters closed forks and hosted clones, and makes "AGPL or buy a commercial licence" possible when you hold the rights to all the code |
| Source-available ("Fair Source") | BSL 1.1, SSPL, Elastic License 2.0, FSL | Read, modify and self-host; competing or hosted use is restricted. BSL allows non-production use plus whatever the licensor adds, and each version converts to an open-source licence on its change date or fourth anniversary at the latest ([BSL 1.1](https://mariadb.com/bsl11/)). FSL "converts to Apache 2.0 or MIT after two years" ([FSL](https://fsl.software/)) | Not open source under the [Open Source Definition](https://opensource.org/osd). Expect pushback if you use the term, and expect a fork if large companies already depend on the open version | Strongest protection for a hosted or enterprise business |

### What happened to projects that changed

| When | Project | Change | What followed |
|---|---|---|---|
| Apr 2021 | Grafana, Loki, Tempo | Apache-2.0 → AGPL-3.0; plugins, agents and some libraries stayed Apache | Grafana Labs chose AGPL over SSPL because it "strikes the right balance" while remaining OSI-approved ([Grafana Labs](https://grafana.com/blog/grafana-loki-tempo-relicensing-to-agplv3/)) |
| 2021 → Aug 2024 | Elasticsearch, Kibana | Apache-2.0 → SSPL and Elastic License, "knowing it would result in a fork of Elasticsearch with a different name and a different trajectory" | AWS forked it (OpenSearch). Three years later, with Amazon "fully invested in their fork", Elastic added AGPL so it could say open source again ([Elastic](https://www.elastic.co/blog/elasticsearch-is-open-source-again)) |
| 2023 | Terraform (HashiCorp) | MPL-2.0 → BSL 1.1 | Within weeks the Linux Foundation launched the OpenTofu fork with pledges from 140+ organisations and 600+ individuals and a commitment of at least 18 full-time developers for five years ([Linux Foundation, 20 Sep 2023](https://www.linuxfoundation.org/press/announcing-opentofu)) |
| Mar 2024 → May 2025 | Redis | BSD-3 → RSALv2 and SSPLv1 | The Linux Foundation launched Valkey from Redis 7.2.4 under BSD-3, backed by AWS, Google Cloud, Oracle, Ericsson and Snap ([Linux Foundation, 28 Mar 2024](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community)). Redis's CEO later wrote: "This achieved our goal—AWS and Google now maintain their own fork—but the change hurt our relationship with the Redis community", and added AGPL-3.0 from Redis 8 ([Redis, 1 May 2025](https://redis.io/blog/agplv3/)) |
| 2019 → later | Sentry, Codecov | BSD-3 → BSL → FSL, a licence Sentry wrote | Sentry created FSL after criticism of its use of the term "Open Source" for BSL-licensed Codecov ([Sentry](https://blog.sentry.io/introducing-the-functional-source-license-freedom-without-free-riding/)); the umbrella brand is [Fair Source](https://fair.io/) |

### What the evidence supports

1. **Relicensing does not reliably pay.** RedMonk compared MongoDB, Elastic, HashiCorp and Confluent before and after their switches: revenue kept growing, "but the rate of increase is not materially different", valuations were mixed, and "there does not seem to be a clear link between moving from an open source to proprietary license and increasing the company's value" ([RedMonk, Aug 2024](https://redmonk.com/rstephens/2024/08/26/software-licensing-changes-and-their-impact-on-financial-outcomes/)). Four companies and many confounders, as RedMonk says itself, but it is the best public data.
2. **The motive is real.** MongoDB's stated reason for SSPL: "once an open source project becomes interesting, it is too easy for large cloud vendors to capture all the value but contribute nothing back" ([MongoDB SSPL FAQ](https://www.mongodb.com/legal/licensing/server-side-public-license/faq)). This is a problem of success; a project with no adoption has nothing to protect.
3. **A restrictive switch after adoption funds your competitor.** OpenTofu and Valkey started with more engineers and distribution than most startups ever have (inference from the Linux Foundation announcements above).
4. **AGPL is where several vendors settled** (Grafana in 2021, Elastic in 2024, Redis in 2025), accepting that some enterprises will not touch it.
5. **Start where you intend to stay** (inference). The damage in these cases came from changing terms on people who had already adopted.

### Decision rule (editorial judgment)

| Your situation | Pick | Monetise through |
|---|---|---|
| Library, CLI, SDK or framework where reach, reputation or a later hosted product is the goal (Flakehound, fictional: MIT) | MIT or Apache-2.0. Rust crates conventionally dual-license MIT and Apache-2.0 for ecosystem compatibility ([Rust API Guidelines](https://rust-lang.github.io/api-guidelines/necessities.html)) | Hosted service, support, proprietary add-ons, sponsorship |
| Self-hostable server product; hosted clones are the main threat; you want to remain open source | AGPL-3.0 from day one | Hosted service, plus commercial licences for companies that cannot accept AGPL |
| Same, but protection matters more than the label | FSL or BSL from day one, described as "source-available" or "Fair Source", never as open source | Hosted service and commercial licences |
| Research code | Permissive, plus `CITATION.cff` | Citations, grants, reputation |

Mechanics that keep options open: every outside contributor becomes a copyright holder ([choosealicense.com: No License](https://choosealicense.com/no-permission/)), so relicensing later needs each contributor's consent or a contributor agreement signed from the first pull request (inference; get legal advice before adopting one). Put the SPDX identifier in your package manifest and state in the README which parts, if any, are not under the main licence. Business models are compared in [monetization models](../07-monetization-and-funding/01-monetization-models.md).

## Pre-launch hygiene checklist

- [ ] **Must · S** Scan the full Git history for secrets and rotate anything found. Enable secret scanning and Dependabot alerts, both free for public repositories ([GitHub Docs: Best practices for repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)), and push protection, which "blocks pushes that contain secrets before they reach your repository" ([GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection)).
- [ ] **Must · S** Run every install command in the README on a clean machine or container for each OS you claim (T-7 and again at T-1).
- [ ] **Must · S** `LICENSE` in the root; licence named in the README and the package manifest.
- [ ] **Must · S** First screen complete: definition, proof, install, quickstart. Ask someone outside the project to describe what it does after five seconds; rewrite until they can ([validation and message testing](../02-pre-launch/05-validation-and-message-testing.md)).
- [ ] **Must · S** Description, website, topics and social preview set. Paste the repo URL into a private chat on each platform you will post to and look at the card.
- [ ] **Must · S** Default branch green in CI, tagged release published with notes, binaries and checksums.
- [ ] **Must · S** Every link in the README works, including badges and the demo asset.
- [ ] **Should · S** `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`; private vulnerability reporting enabled.
- [ ] **Should · S** Issue forms, `config.yml` and a PR template; labels created; five to ten good first issues open.
- [ ] **Should · S** Discussions enabled with starter categories and a pinned "Start here and roadmap" thread.
- [ ] **Should · S** `FUNDING.yml` committed and the Sponsor button visible.
- [ ] **Should · S** Insights → Community Standards shows every item complete.
- [ ] **Could · S** `CITATION.cff`, `.github/release.yml` categories, an agent-facing `AGENTS.md`.
- [ ] **Could · M** Translated READMEs for the markets you will launch in.
- [ ] **Must · S** Block the first 48 hours after T0 for issues and pull requests ([launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)).

The cross-asset version of this list is in the [master launch checklist](../12-checklists/master-launch-checklist.md).

## Metrics and honest expectations

- **Traffic tab.** Insights → Traffic shows views, unique visitors, full clones, referring sites and popular content, but only for the past 14 days ([GitHub Docs: Viewing traffic](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository)). Export it weekly from T0 or the launch curve is gone.
- **Funnel proxies.** Unique visitors → stars → clones → release downloads (the Releases API reports "the number of times people download a release asset", per [GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases)) → registry installs. Definitions and targets: [metrics and KPIs](../08-measurement/01-metrics-and-kpis.md).
- **README quality signal.** Count the launch-week questions that the README should have answered and fix the README the same day (heuristic).
- **Stars are a weak proxy.** They feed GitHub's rankings, but researchers flagged six million suspected fake stars, so experienced evaluators also look at release cadence, issue response time and documentation (the count is from [He et al.](https://arxiv.org/abs/2412.13459); the rest is inference).
- **What typically happens.** Most repositories never receive meaningful outside attention, and a polished repo page does not create demand; it only stops you wasting the attention other channels send (heuristic). The examples in this file are survivors.

## Mistakes that kill it

1. **Opening with a logo, a badge wall or the project's history** instead of what it does.
2. **An install that needs a toolchain** when you could ship a binary. Every prerequisite is a conversion step.
3. **No licence**, or a licence added after people asked. Companies cannot evaluate what they cannot legally use.
4. **Calling source-available code "open source".** Sentry's experience with Codecov shows how that conversation goes on technical channels.
5. **Changing the licence after adoption.** See OpenTofu and Valkey.
6. **Buying, trading or rewarding stars.** GitHub prohibits "rank abuse, such as automated starring or following", "inauthentic interactions, such as fake accounts and automated inauthentic activity", and activity incentivised by "rewards such as cryptocurrency airdrops, tokens, credits, gifts or other give-aways" ([GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies)). The fake-star study found such stars "only have a promotion effect in the short term (i.e., less than two months) and become a liability in the long term" ([He et al.](https://arxiv.org/abs/2412.13459)). The clean alternative is to ask real users once, at the moment the tool has just worked for them. More in [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).
7. **A red CI badge or dead links on launch day.**
8. **An empty issue tracker with no labels and no roadmap**, which tells would-be contributors there is nothing for them (heuristic).
9. **Silence in the first 48 hours.** Unanswered launch-day issues are public and permanent.
10. **A demo asset that breaks**: a recording hosted on a third-party site that rate-limits, or one too large to load on mobile data.

## Related

- [Website and landing page](01-website-and-landing-page.md) · [Launch video and demos](02-launch-video-and-demos.md) · [Docs, quickstart and onboarding](04-docs-quickstart-and-onboarding.md) · [Brand, visuals and press kit](05-brand-visuals-and-press-kit.md)
- [README template](../11-templates/readme-template.md) · [Master launch checklist](../12-checklists/master-launch-checklist.md)
- [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md) · [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) · [Awesome lists and curated collections](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) · [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md) · [Relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [Monetization models](../07-monetization-and-funding/01-monetization-models.md) · [Open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [Scenario: solo developer open-source tool](../09-scenarios/01-solo-developer-open-source-tool.md) · [Case studies: open source and developer tools](../10-case-studies/01-open-source-and-developer-tools.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources

- [GitHub Docs: About the repository README file](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) — README locations and precedence, 500 KiB truncation, outline, relative links
- [GitHub Docs: Customizing your repository's social media preview](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview) — image formats, size limit, dimensions, default card
- [GitHub Docs: Classifying your repository with topics](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) — topic format rules, 20-topic limit, suggested topics
- [GitHub Docs: Displaying a sponsor button in your repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/displaying-a-sponsor-button-in-your-repository) — `FUNDING.yml` location, keys, limits, permitted use
- [GitHub Docs: About GitHub Sponsors](https://docs.github.com/en/sponsors/getting-started-with-github-sponsors/about-github-sponsors) — fees on personal and organisation sponsorships
- [GitHub Docs: Licensing a repository](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) — consequences of no licence, licence detection
- [GitHub Docs: About CITATION files](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-citation-files) — `CITATION.cff` and the "Cite this repository" link
- [GitHub Docs: Creating a default community health file](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/creating-a-default-community-health-file) — supported files, locations, precedence, no default licence
- [GitHub Docs: About community profiles for public repositories](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/about-community-profiles-for-public-repositories) — what the checklist checks
- [GitHub Docs: Accessing a project's community profile](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/accessing-a-projects-community-profile) — Insights → Community Standards
- [GitHub Docs: Encouraging helpful contributions to your project with labels](https://docs.github.com/en/communities/setting-up-your-project-for-healthy-contributions/encouraging-helpful-contributions-to-your-project-with-labels) — how `good first issue` is surfaced
- [GitHub Docs: Finding ways to contribute to open source on GitHub](https://docs.github.com/en/get-started/exploring-projects-on-github/finding-ways-to-contribute-to-open-source-on-github) — newcomers filter on `good first issue` and `help wanted`
- [GitHub Docs: Configuring issue templates for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/configuring-issue-templates-for-your-repository) — issue forms, `config.yml`, `blank_issues_enabled`, `contact_links`
- [GitHub Docs: Creating a pull request template for your repository](https://docs.github.com/en/communities/using-templates-to-encourage-useful-issues-and-pull-requests/creating-a-pull-request-template-for-your-repository) — template locations
- [GitHub Docs: Adding a security policy to your repository](https://docs.github.com/en/code-security/how-tos/report-and-fix-vulnerabilities/configure-vulnerability-reporting/add-security-policy) — `SECURITY.md`
- [GitHub Docs: Configuring private vulnerability reporting for a repository](https://docs.github.com/en/code-security/security-advisories/working-with-repository-security-advisories/configuring-private-vulnerability-reporting-for-a-repository) — private reporting on public repositories
- [GitHub Docs: About discussions](https://docs.github.com/en/discussions/collaborating-with-your-community-using-discussions/about-discussions) — Discussions features
- [GitHub Docs: About releases](https://docs.github.com/en/repositories/releasing-projects-on-github/about-releases) — release limits, release-only notifications, download counts
- [GitHub Docs: Automatically generated release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/automatically-generated-release-notes) — generated notes and `.github/release.yml`
- [GitHub Docs: Saving repositories with stars](https://docs.github.com/en/get-started/exploring-projects-on-github/saving-repositories-with-stars) — stars feed GitHub's rankings
- [GitHub Docs: Viewing traffic to a repository](https://docs.github.com/en/repositories/viewing-activity-and-data-for-your-repository/viewing-traffic-to-a-repository) — traffic data and the 14-day window
- [GitHub Docs: Attaching files](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/attaching-files) — video size limits and codec advice
- [GitHub Docs: Best practices for repositories](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories) — free security features for public repositories
- [GitHub Docs: Push protection](https://docs.github.com/en/code-security/concepts/secret-security/push-protection) — blocking pushes that contain secrets
- [GitHub Acceptable Use Policies](https://docs.github.com/en/site-policy/acceptable-use-policies/github-acceptable-use-policies) — rules against rank abuse, inauthentic activity and incentivised engagement
- [GitHub Octoverse 2025](https://github.blog/news-insights/octoverse/octoverse-a-new-developer-joins-github-every-second-as-ai-leads-typescript-to-1/) — share of repositories with README, contributor guide, code of conduct
- [Prana et al., "Categorizing the Content of GitHub README Files"](https://arxiv.org/abs/1802.06997) — what READMEs contain and what they lack
- [He et al., "Six Million (Suspected) Fake Stars in GitHub"](https://arxiv.org/abs/2412.13459) — scale and effect of fake stars
- [Open Source Survey 2017](https://opensourcesurvey.org/2017/) — importance of documentation and licences to users and contributors
- [Open Source Guides: Starting an Open Source Project](https://opensource.guide/starting-a-project/) — contents of `CONTRIBUTING.md`, code of conduct advice
- [Contributor Covenant](https://www.contributor-covenant.org/) — code of conduct text and adoption claim
- [Make a README](https://www.makeareadme.com/) — README length advice
- [Shields.io](https://shields.io/) — badge generation
- [BurntSushi/ripgrep](https://github.com/BurntSushi/ripgrep) · [astral-sh/uv](https://github.com/astral-sh/uv) · [sharkdp/bat](https://github.com/sharkdp/bat) · [jesseduffield/lazygit](https://github.com/jesseduffield/lazygit) · [matiassingers/awesome-readme](https://github.com/matiassingers/awesome-readme) — README examples quoted and dissected
- [electron/electron SECURITY.md](https://github.com/electron/electron/blob/main/SECURITY.md) — security policy example that GitHub Docs points to
- [Semantic Versioning](https://semver.org/) — meaning of `0.x` versions
- [Keep a Changelog 1.1.0](https://keepachangelog.com/en/1.1.0/) — changelog format and motto
- [choosealicense.com](https://choosealicense.com/) · [No License](https://choosealicense.com/no-permission/) · [Licenses](https://choosealicense.com/licenses/) — plain-language licence effects, contributors as copyright holders
- [Open Source Initiative: The Open Source Definition](https://opensource.org/osd) — what "open source" means
- [Open Source Initiative: Top Open Source licenses in 2025](https://opensource.org/blog/top-open-source-licenses-in-2025) — licence pageviews
- [Rust API Guidelines: Necessities](https://rust-lang.github.io/api-guidelines/necessities.html) — dual MIT and Apache-2.0 convention
- [Google Open Source: AGPL Policy](https://opensource.google/documentation/reference/using/agpl-policy) — corporate ban on AGPL code
- [Grafana Labs: Grafana, Loki, and Tempo will be relicensed to AGPLv3](https://grafana.com/blog/grafana-loki-tempo-relicensing-to-agplv3/) — Apache-2.0 to AGPL-3.0 and the reasoning
- [MongoDB: Server Side Public License FAQ](https://www.mongodb.com/legal/licensing/server-side-public-license/faq) — rationale for SSPL
- [Elastic: Elasticsearch is Open Source, Again](https://www.elastic.co/blog/elasticsearch-is-open-source-again) — 2021 switch, the fork, AGPL added in 2024
- [Linux Foundation: Launches OpenTofu](https://www.linuxfoundation.org/press/announcing-opentofu) — Terraform licence change and the fork's backing
- [Linux Foundation: Launches Open Source Valkey Community](https://www.linuxfoundation.org/press/linux-foundation-launches-open-source-valkey-community) — Valkey fork and backers
- [Redis: Redis is now available under the AGPLv3 open source license](https://redis.io/blog/agplv3/) — 2024 switch, its cost, AGPL from Redis 8
- [Business Source License 1.1](https://mariadb.com/bsl11/) — non-production grant, change date, four-year conversion
- [Functional Source License](https://fsl.software/) — two-year conversion to Apache-2.0 or MIT
- [Sentry: Introducing the Functional Source License](https://blog.sentry.io/introducing-the-functional-source-license-freedom-without-free-riding/) — Sentry's licence history and the Codecov naming dispute
- [Fair Source](https://fair.io/) — the umbrella term
- [RedMonk: Software Licensing Changes and Their Impact on Financial Outcomes](https://redmonk.com/rstephens/2024/08/26/software-licensing-changes-and-their-impact-on-financial-outcomes/) — financial results before and after relicensing
