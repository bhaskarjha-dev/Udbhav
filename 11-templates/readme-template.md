# Template: README

> **Phase:** P1–P4 · **Outcomes:** O2, O3, O8, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- The README is the landing page for every visitor from HN, Reddit, X, newsletters, registries and AI assistants. The first screen must answer: what is it, why should I care, how do I try it in one command.
- Order: name + one-liner → demo GIF → install → 30-second quickstart → why / how it compares → docs links → licence, contributing, support, sponsorship.
- Write facts plainly and consistently with your site and registry metadata: AI answer engines and agents read it too.
- The rationale and research are in [GitHub repo and README](../03-assets/03-github-repo-and-readme.md).

## When to use

- Every public repository, before any launch post links to it (P1).
- Update at every release that changes install, commands or positioning (P4).
- For a closed-source product with a public SDK, CLI or examples repo, use the same structure for that repo.

## Rules in 60 seconds

Canonical sources: [GitHub repo and README](../03-assets/03-github-repo-and-readme.md), [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md) and [Package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md). From the author's knowledge, to verify on [GitHub Docs](https://docs.github.com/):

1. GitHub renders `README.md` from the repository root, `.github/` or `docs/`, and shows it on the repo home page.
2. Repository **About** fields (description, website, topics) are separate from the README and feed GitHub search and topic pages. GitHub allows up to 20 topics per repository, to the author's knowledge.
3. A recognised `LICENSE` file shows the licence in the sidebar; `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md` and `.github/FUNDING.yml` (sponsor button) are also recognised.
4. Registries (crates.io, npm, PyPI) often render the README too, and relative image links can break there: use absolute URLs for images.
5. Never buy stars or use star-exchange schemes; GitHub's Acceptable Use Policies prohibit inauthentic activity.

## Fill-in template

````markdown
# <Name>

<One-liner: <Name> is a <category> that <does what> for <whom>, <without the usual cost>.>

<badges: build status · latest version · licence · (optional) downloads — five at most>

![<Name> demo: <what the GIF shows>](<absolute URL to GIF or video thumbnail>)

## Install

```sh
<the single most common install command>
```

<Other methods: one line each, or a collapsed <details> block.>

## Quickstart

```sh
<command that produces a first useful result on the user's own project>
```

<Two or three lines describing what they will see and what to do next.>

## Why <Name>

- <Problem it solves, concretely.>
- <What makes it different from <named alternative>: one honest sentence.>
- <A constraint it respects: offline, no telemetry, single binary, open format.>

## How it works

<One paragraph, optional diagram. Link to the design doc.>

## Comparison

| | <Name> | <Alternative A> | <Alternative B> |
|---|---|---|---|
| <dimension> | ... | ... | ... |

<Be fair. Say where the alternative is better.>

## Documentation

- [Getting started](<link>) · [Configuration](<link>) · [CI integration](<link>) · [FAQ](<link>)

## Status and roadmap

<Version, stability ("beta: CLI flags may change"), what's next, link to roadmap issue.>

## Contributing

<How to build, test, where good first issues are. Link CONTRIBUTING.md.>

## Support and community

<Where to ask: discussions, chat. Where to report security issues: SECURITY.md.>

## Sponsors / commercial

<Sponsor link, or paid plan link, in one line. Optional.>

## Licence

<SPDX name>. See [LICENSE](LICENSE).
````

## Worked example (Flakehound, fictional)

*Flakehound is fictional; any numbers are example values.*

````markdown
# Flakehound

Flakehound finds flaky tests, reproduces them, and explains why they flake, locally and in CI.

[build] [crates.io v0.9.0] [MIT]

![Flakehound demo: running `flakehound hunt` on a Rust project and getting a report that names an order-dependent test](https://flakehound.dev/demo.gif)

## Install

```sh
brew install flakehound
```

<details><summary>Other methods</summary>

`cargo install flakehound` · `npx flakehound` · `uvx flakehound` · `docker run ghcr.io/<owner>/flakehound` · GitHub Action: `uses: <owner>/flakehound-action@v1`
</details>

## Quickstart

```sh
flakehound hunt -- cargo test      # or: -- npm test, -- pytest, -- go test ./...
```

Flakehound reruns only tests whose results vary, under changed order, parallelism, timing and network conditions, then prints each flaky test with its likely cause and a command that reproduces the failure.

## Why Flakehound

- Re-running CI until it goes green hides real bugs and wastes compute.
- Unlike retry plugins, Flakehound tells you *why* a test flakes and gives you a reproduction.
- Single binary, works offline, no telemetry, no account.

## Comparison

| | Flakehound | Test-runner retry plugins | Hosted test analytics |
|---|---|---|---|
| Finds flaky tests | Yes | Hides them | Yes, from CI history |
| Reproduces locally | Yes | No | Usually no |
| Explains cause | Likely cause | No | Partial |
| Needs an account | No | No | Yes |
| Best when | Diagnosing | You just need green builds | You want dashboards across many repos |

## Status

Beta (0.9). Windows support is experimental. Roadmap: issue #1.

## Contributing

`cargo test` runs the suite (which Flakehound hunts nightly). See CONTRIBUTING.md and issues labelled `good first issue`.

## Licence

MIT. See LICENSE.
````

About fields for the same repo: description "Find, reproduce and explain flaky tests locally and in CI"; website `https://flakehound.dev`; topics `flaky-tests`, `testing`, `ci`, `rust`, `cli`, `developer-tools`, `github-actions`.

## Variations

### Library (not a CLI)

Replace Quickstart with the smallest code sample that produces visible output, in the most common language, and put API reference links next.

### AI model or dataset repo

Add near the top: what it is trained or built for, licence and acceptable-use terms, hardware needed, a reproducible evaluation table with the script that produced it, and known limitations and risks. Mirror the facts in the model card on the hosting hub.

### Closed-source SaaS with a public SDK or examples repo

Lead with what the SDK does, then "Get an API key" with the free tier stated plainly, then a three-line example. Link pricing honestly.

### Non-developer product (consumer app, hardware, book)

If the repo exists only for issues or documentation (for example, a hardware product's firmware or a book's code samples), say so in the first line: "This repository holds the firmware and issue tracker for <Name>, a <category> for <whom>. To buy or download it, go to <link>." Follow with how to report a problem and how to contribute. Do not make a non-technical visitor read a build guide first.

## Pre-flight checklist

- [ ] First screen (no scrolling on a laptop) shows one-liner, demo and install.
- [ ] Install and quickstart tested on a clean machine for each listed method.
- [ ] Images use absolute URLs and have alt text; GIF under a few MB `(heuristic)`.
- [ ] About description, website and topics filled in; one-liner matches site and registry metadata word for word.
- [ ] LICENSE, CONTRIBUTING, SECURITY and (if sponsored) FUNDING.yml present.
- [ ] Comparison is fair and dated; no claims you cannot back.
- [ ] No badge wall; no "the best", "blazing fast" without a benchmark link.
- [ ] Issue templates and a few `good first issue` labels ready for launch-day contributors.

## Common mistakes

- Starting with the project's history, a logo and a table of contents before saying what it does.
- Install instructions that assume a toolchain the visitor lacks.
- Screenshots that show configuration instead of the result.
- Twenty badges.
- Different one-liners on GitHub, the site, crates.io and npm, which confuses search and AI answer engines.
- "Coming soon" sections that outnumber working features.

## Related

- [GitHub repo and README](../03-assets/03-github-repo-and-readme.md) (canonical guidance)
- [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md)
- [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [Open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)
- [Show HN post](show-hn-post.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It relies on the web-researched [GitHub repo and README](../03-assets/03-github-repo-and-readme.md), [GitHub discovery and Trending](../04-channels/developer-ecosystem/github-discovery-and-trending.md) and [Package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) files, and names [GitHub Docs](https://docs.github.com/) as the official reference.

**Verify before relying on this:**

- README rendering locations (root, `.github/`, `docs/`) — GitHub Docs, "About READMEs", at [docs.github.com](https://docs.github.com/).
- The limit of 20 topics per repository — GitHub Docs, "Classifying your repository with topics".
- Recognised community health files and `FUNDING.yml` sponsor button — GitHub Docs, community health files and "Displaying a sponsor button".
- Relative image links breaking on registry pages — crates.io, npm and PyPI documentation.
- The prohibition on inauthentic activity such as fake stars — GitHub Acceptable Use Policies at [docs.github.com](https://docs.github.com/).
