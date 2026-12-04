# Docs, Quickstart and Onboarding

> **Phase:** P1–P4 · **Outcomes:** O2, O3, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- Docs are the Conversion and Retention terms of the Launch Equation in written form. Launch day needs four things: a quickstart that reaches first value in about five minutes, three to five how-to guides, generated reference, and one page on how it works and how it compares.
- Organise by reader need with Diátaxis: tutorials (learning), how-to guides (a task), reference (lookup), explanation (understanding). Mixing them on one page is the most common docs failure.
- Give people something runnable. In Postman's study developers made their first successful API call 1.7 to 56 times faster with a ready-made collection than with documentation alone.
- Pick a framework in an hour and move on: Starlight, Docusaurus or VitePress for static sites; mdBook or Sphinx for Rust and Python; Mintlify, GitBook or ReadMe if you would rather pay ($0 to $450 a month as of Nov 2026). Material for MkDocs is in maintenance mode until May 2027; its successor is Zensical.
- Make docs readable by agents the cheap way: Markdown at the same URL (`.md` suffix or `Accept: text/markdown`) and a generated `/llms.txt`. Coding agents use these today; there is no evidence yet that `llms.txt` raises citations in AI search.
- Write the migration guide and the comparison page before launch. "How do I switch from X?" is the first question from every user of an incumbent.
- Test docs like code: run the quickstart on a clean machine in CI and time three strangers doing it.

## Why docs are a launch asset

- **Developers learn from docs first.** "Technical documentation is the most used resource for learning, with nearly 68% of respondents using it in the past year" ([Stack Overflow Developer Survey 2025](https://survey.stackoverflow.co/2025/developers), 49,000+ responses).
- **Docs influence buying.** In GitBook's State of Docs 2026 survey of more than 1,100 documentation practitioners, "88% of respondents said a product's documentation is important when they're making a purchase", and 57% of teams do not track leads from their documentation ([GitBook](https://www.gitbook.com/blog/state-of-docs-2026)). It is a vendor survey of a self-selected audience; treat it as directional.
- **Bad docs are the norm.** 93% of respondents to GitHub's Open Source Survey had observed incomplete or outdated documentation, and 60% of contributors rarely or never contribute to it ([Open Source Survey 2017](https://opensourcesurvey.org/2017/); old, but still the largest primary dataset).
- **A runnable artefact beats prose.** Postman asked API publishers to measure time to first call: with one API it took 17 minutes unaided and 10 minutes with a prepared collection, and across publishers "developers make a successful call 1.7 to 56 times faster when using a forked collection" ([Postman](https://blog.postman.com/improve-your-time-to-first-api-call-by-20x/)). The study promotes Postman's own format; the general lesson is to hand people something that already runs.
- **Docs are a front door.** On developer-tool landing pages the usual secondary hero button is "View docs" ([Evil Martians](https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025)); many evaluators go there before the marketing copy.

The metric that ties this together is time to first hello world: "the amount of time it takes to get to that 'aha!' moment" ([Moesif](https://www.moesif.com/blog/technical/api-product-management/What-is-TTFHW/)). The KB calls it time-to-first-value (TTFV); see [launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md).

## The launch-day docs set

| Diátaxis type | Ship at T0 (Tier S) | Add by T+30 | Tier M–L |
|---|---|---|---|
| Tutorial | The quickstart: one path, about five minutes, ends in a real result | One longer tutorial that builds something real (model: Astro's ["Build a blog tutorial"](https://docs.astro.build/en/tutorial/0-introduction/)) | In-browser interactive tutorial, video walkthrough |
| How-to guides | Three to five recipes for what beta users asked: CI setup, configuration, the top integration | One guide per recurring support question | Guides per integration and persona |
| Reference | Generated from the source of truth: CLI help, config schema, API | Versioned reference | API explorer with try-it |
| Explanation | "How it works", plus a comparison page | Design decisions, FAQ | Security and compliance pages |
| Outside the four | Install page, troubleshooting, changelog, migration guide if you replace something | Search tuned from real queries | Translations ([global and regional channels](../04-channels/international/global-and-regional-channels.md)) |

Everything else can wait. A complete small set beats a broad set with holes (heuristic).

## Diátaxis in practice

"Diátaxis identifies four distinct needs, and four corresponding forms of documentation - tutorials, how-to guides, technical reference and explanation" ([Diátaxis](https://diataxis.fr/)). Each "has a different purpose, and needs to be written in a different way" ([Diátaxis: Start here](https://diataxis.fr/start-here/)).

| Type | The reader is | Write it as | Test (heuristic) |
|---|---|---|---|
| Tutorial | Learning; has never used it | A lesson: one path, no choices, every step works, a visible result | A newcomer finishes without asking anything |
| How-to guide | Competent; has a task | A recipe: numbered steps to one goal | The title starts with "How to" and the page does only that |
| Reference | Working; needs a fact | Dry, complete, consistent, generated where possible | Every flag and option is present and matches the code |
| Explanation | Thinking; wants to understand | Discussion: why, trade-offs, alternatives | It can be read away from the keyboard |

- **The tutorial is not a how-to.** A tutorial's purpose "is not to help the user get something done, but to help them learn" ([Diátaxis: Tutorials](https://diataxis.fr/tutorials/)); like a driving lesson, it exists "to develop skills and confidence in the student, not to get from A to B" ([Diátaxis: Start here](https://diataxis.fr/start-here/)). So no options, no digressions, no "you could also".
- **Who uses it.** The framework says its principles "have been adopted successfully in hundreds of documentation projects" ([Diátaxis](https://diataxis.fr/)). Canonical adopted it as the foundation of its documentation ([Canonical](https://canonical.com/blog/diataxis-a-new-foundation-for-canonical-documentation)). Django's docs show the same split: tutorials that "take you by the hand", topic guides, reference guides, and how-to guides that "are recipes" ([Django documentation](https://docs.djangoproject.com/en/stable/)).
- **Common mistakes (heuristic).** Explaining architecture inside the quickstart; a how-to that starts by teaching basics; hand-written reference that drifts from the code; an "explanation" that is really marketing.
- **Do not over-apply it at launch.** Four folders with one good page each is correct. Empty categories are worse than a flat list (heuristic).

## The quickstart

Rules:

1. **One page, one path, one outcome.** State the time and the result in the title.
2. **No prerequisites you can remove.** List the rest with versions. Avoid an account before first value where the product allows it.
3. **Copy-paste commands with the expected output after each step.**
4. **Verify the install explicitly.** uv's first step after installing is to run `uv` and check: "You should see a help menu listing the available commands" ([uv docs](https://docs.astral.sh/uv/getting-started/first-steps/)).
5. **Put the three most likely failures and their fixes on the page.**
6. **End in the user's own project**, not a toy, then link exactly three next steps: a how-to, the reference, the explanation.
7. **Per-platform tabs** (macOS, Linux, Windows) that remember the choice.
8. **Test it.** Run it in CI on a clean container for every release, and before launch watch three people who have never seen the product do it with a stopwatch. Fix whatever made them stop (heuristic).

```markdown
# Quickstart: find your first flaky test (5 minutes)   [Flakehound, fictional]

You need a project with a test command. Nothing else.

1. Install

       brew install flakehound

   Check: `flakehound --version` prints a version number.

2. Run your suite under Flakehound

       flakehound run -- npm test

   Expected: a summary such as `142 tests, 10 runs each, 2 flaky`.

3. Ask why

       flakehound explain "checkout applies coupon"

   Expected: the likely cause (ordering, time, network, shared state) and a command that reproduces it.

If it failed: "command not found" → open a new shell. "0 tests detected" → pass --runner. Anything else → Troubleshooting.

Next: Add it to CI (how-to) · All commands (reference) · How detection works (explanation)
```

The same five-minute path belongs in the README ([GitHub repo and README](03-github-repo-and-readme.md)) and behind the landing page's primary CTA ([website and landing page](01-website-and-landing-page.md)).

## First-run experience

The first minute inside the product is documentation too.

- **CLI.** Follow the Command Line Interface Guidelines: "Discoverable CLIs have comprehensive help texts, provide lots of examples, suggest what command to run next, suggest what to do when there is an error" ([clig.dev](https://clig.dev/)). Running the bare command should print short help with two or three examples; every success message should name the next command; every error should say what to try.
- **Setup commands (heuristic).** An `init` that detects the environment and writes a working config, and a `doctor` that checks prerequisites, remove most first-day support questions. If you collect telemetry, say so on first run and make opting out one flag.
- **Library or SDK.** Offer a scaffold (`create-…` command or template repository) so the first file the user edits already runs.
- **SaaS.** Land new accounts in a sample project with data, not an empty state; show a short checklist to first value; ask for teammates and payment after that moment, not before. Activation design and onboarding email are covered in [activation, retention and feedback loops](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md) and the [launch email sequence](../11-templates/launch-email-sequence.md).

## Playgrounds, examples and templates

| Asset | What it is | How to add it |
|---|---|---|
| One-click sandbox | Your example running in the visitor's browser | An "Open in StackBlitz" button pointing at a folder in your repo ([StackBlitz docs](https://developer.stackblitz.com/guides/integration/open-from-github)); an "Open in GitHub Codespaces" badge in the README ([GitHub Docs](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/facilitating-quick-creation-and-resumption-of-codespaces)) |
| Interactive tutorial | Lesson and live editor side by side | [TutorialKit](https://tutorialkit.dev/) from StackBlitz, built to "create interactive coding tutorials" |
| Examples folder | Small, complete, runnable projects, one per use case | An `examples/` directory tested in CI; link each from the matching how-to |
| Template gallery | Starters people can deploy or fork | Models: [Vercel Templates](https://vercel.com/templates), [Astro Themes](https://astro.build/themes/). Community-submitted templates are also a contribution path ([community and contributors](../06-post-launch-growth/02-community-and-contributors.md)) |
| Live playground | Paste input, see output, share a link | Worth building when the product is a pure function of its input: a formatter, a query language, a parser (heuristic) |

Tier S priority: an examples folder and one sandbox button. A playground is a Tier M investment unless the tool compiles to the browser easily.

## Migration and comparison pages

People arrive using something else. Two pages convert them.

**Migration guide.** Real examples to copy:

- Biome ships commands that do the migration: "Biome can automatically migrate your existing ESLint, Prettier, and Stylelint configuration files to the equivalent biome.json file" ([Biome](https://biomejs.dev/installation/migrate-from-other-tools/)).
- uv has a step-by-step guide from pip to a uv project ([uv docs](https://docs.astral.sh/uv/guides/migration/pip-to-project/)).
- OpenTofu promises compatibility and reversibility: "most Terraform code will work without modification" and "the migration process is designed to be safe and reversible" ([OpenTofu](https://opentofu.org/docs/intro/migration/)).

The pattern: automate what you can, map old concepts to new ones in a table, say what does not carry over, and make it reversible.

**Comparison page.** Real examples:

- pnpm publishes benchmarks against npm with the method stated and the data "rebuilt on every deploy" ([pnpm](https://pnpm.io/benchmarks)).
- Plausible keeps a "vs Google Analytics" page next to a "Migrate from GA4" page ([Plausible](https://plausible.io/vs-google-analytics)).

Rules (heuristic): compare on criteria the reader cares about, link to the method so numbers can be reproduced, date the page, say where the other tool is better, and never misdescribe a competitor: people who use it will read your page on launch day. These pages also rank for "X vs Y" and "X alternative" searches ([SEO and content marketing](../04-channels/amplification/seo-and-content-marketing.md)).

## Docs frameworks and hosting

Facts are from each project's own site, read on 2026-11-28. "Good fit" is editorial judgment.

| Tool | Kind | What it says about itself | Good fit |
|---|---|---|---|
| [Starlight](https://starlight.astro.build/) | Open source, Astro | "Site navigation, search, internationalization, SEO, easy-to-read typography, code highlighting, dark mode and more" | Default for a new static docs site |
| [Docusaurus](https://docusaurus.io/) | Open source, React | MDX; "Document versioning helps you keep documentation in sync with project releases"; localisation built in | Libraries that must document several versions |
| [VitePress](https://vitepress.dev/) | Open source, Vue | "Markdown to beautiful docs in minutes" | Small, fast, Markdown-only docs |
| Material for MkDocs → [Zensical](https://zensical.org/) | Open source, Python | "Material for MkDocs is in maintenance mode. Feature development has ended", with critical fixes "through May 5, 2027"; Zensical, by the same team, is MIT-licensed and "can natively read mkdocs.yml" ([announcement](https://squidfunk.github.io/mkdocs-material/blog/2025/11/05/zensical/)) | Existing MkDocs sites: plan the move. New sites: evaluate Zensical, not Material |
| [mdBook](https://rust-lang.github.io/mdBook/) | Open source, Rust | "A command line tool to create books with Markdown", with "automated testing of Rust code samples" | Rust projects such as Flakehound (fictional) |
| [Sphinx](https://www.sphinx-doc.org/en/master/) | Open source, Python | API documentation generated from code | Python libraries |
| [Fumadocs](https://www.fumadocs.dev/) | Open source, React | Runs on Next.js, React Router and TanStack Start | Docs inside an existing React app |
| [Read the Docs](https://about.readthedocs.com/pricing/) | Hosting | Community is "free for open-source software" and ad-supported; Business starts at $50 a month. Builds Sphinx, MkDocs, Docusaurus, mdBook, VitePress, Zensical and Starlight ([supported tools](https://docs.readthedocs.com/platform/stable/intro/doctools.html)) | Free versioned hosting for OSS |
| [Mintlify](https://www.mintlify.com/pricing) | Hosted platform | Free $0 (5 editors, custom domain); Starter $150 a month billed annually ($180 monthly); Pro $450 a month billed annually ($540 monthly) | Funded teams that want polish and agent features without building them |
| [GitBook](https://www.gitbook.com/pricing) | Hosted platform | Free for individuals; Essential $65 per site a month plus $12 per user (annual billing; $79 and $15 monthly); Ultimate $249 per site a month | Teams with non-developer editors |
| [ReadMe](https://readme.com/pricing) | Hosted platform | Starter $0; Pro $250 a month billed annually | API reference with a try-it console |
| Search | Add-on | [Algolia DocSearch](https://docsearch.algolia.com/) is "free for open-source and technical docs"; [Pagefind](https://pagefind.app/) is "a fully static search library" needing no infrastructure | DocSearch if you qualify; Pagefind for any static site |

Choosing (editorial judgment): Tier S, a static generator on the free host you already use ([hosting limits](01-website-and-landing-page.md)); Tier M–L, hosted if writers outnumber engineers. Keep docs in the main repo so a code change and its docs change ship in one pull request. Whatever you pick, check three things before launch: search works, pages render without JavaScript, and URLs will not change.

## AI-readable docs

Agents now read documentation on a user's behalf: "a coding agent fetches a library's documentation to get an API call right" ([llmstxt.org](https://llmstxt.org/)). This section is the asset checklist; strategy and measurement are in [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md).

### What exists (as of Nov 2026)

| Mechanism | What it is | Seen in the wild (checked 2026-11-28) |
|---|---|---|
| `/llms.txt` | A Markdown index for agents: an H1 with the project name (the only required part), a blockquote summary, optional notes, then H2 sections of links, with an "Optional" section agents may skip. It can sit at the root or under a path such as `/docs/llms.txt` ([llmstxt.org](https://llmstxt.org/)) | [Stripe](https://docs.stripe.com/llms.txt), [Cloudflare](https://developers.cloudflare.com/llms.txt) (one file per product), [Vercel](https://vercel.com/llms.txt), [GitHub Docs](https://docs.github.com/llms.txt), [X](https://docs.x.com/llms.txt). Mintlify generates `llms.txt` and `llms-full.txt` for every site it hosts ([Mintlify](https://www.mintlify.com/docs/ai/llmstxt)) |
| Markdown at the page URL | The same page as clean Markdown: append `.md`, or send `Accept: text/markdown`. Advertise it with `rel="alternate" type="text/markdown"` ([llmstxt.org](https://llmstxt.org/)) | Vercel: "Add `.md` to the URL" ([llms.txt](https://vercel.com/llms.txt)) or send the header ([Vercel Docs](https://vercel.com/docs/agent-resources/markdown-access)); Mintlify-hosted docs ([Mintlify](https://www.mintlify.com/docs/ai/markdown-export)); X: "Append `.md` to any docs.x.com URL" |
| Conversion at the CDN | The edge turns HTML into Markdown when the request asks for it | Cloudflare's Markdown for Agents, announced 12 Feb 2026 ([Cloudflare blog](https://blog.cloudflare.com/markdown-for-agents/), [docs](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/)) |
| Agent detection | Recognised agents get Markdown without asking | Vercel returns Markdown "when Vercel detects an AI agent without a format preference"; Mintlify does the same for "a known AI agent" |
| `AGENTS.md` | Instructions for coding agents working in your repository: "a README for agents" | "Used by over 60k open-source projects" ([agents.md](https://agents.md/)) |

### What the evidence says

- **For.** Cloudflare measured one of its own posts at 16,180 tokens as HTML and 3,150 as Markdown, "a 80% reduction", and reports that coding agents "like Claude Code and OpenCode" already send the Markdown `Accept` header ([Cloudflare blog](https://blog.cloudflare.com/markdown-for-agents/)). During this research a plain scripted fetch, with no browser, was answered in Markdown by resend.com, netlify.com/pricing, readme.com/pricing and fumadocs.dev (observed 2026-11-28). The `llms.txt` proposal, now at version 2, states that "thousands of sites publish an llms.txt file" and that Chrome's Lighthouse audits for one ([llmstxt.org](https://llmstxt.org/); the author's own claims).
- **Against, for AI search.** Google's John Mueller wrote on 17 June 2025, "FWIW no AI system currently uses llms.txt" (reported by [Search Engine Roundtable](https://www.seroundtable.com/google-ai-llms-txt-39607.html)) and later called converting pages to Markdown for bots "a stupid idea" (reported by [Search Engine Journal](https://www.searchenginejournal.com/googles-mueller-calls-markdown-for-bots-idea-a-stupid-idea/566598/)). SE Ranking found the file on 10.13% of about 300,000 domains and "no correlation between AI citations and LLMs.txt" ([SE Ranking](https://seranking.com/blog/llms-txt/)). Server-log studies summarised by Optimizely found crawlers almost never fetch it: 408 requests in more than 500 million AI bot visits (Limy), 84 in more than 62,100 (Otterly), and zero requests for 97% of files across 137,210 domains (Ahrefs) ([Optimizely](https://www.optimizely.com/field-notes/articles/does-llms-txt-work)).
- **Reconciling the two (inference).** The negative studies measure search and answer-engine crawlers. The positive signals come from coding agents and from developers who paste docs into an assistant. For a developer tool the second group is the adoption path: when someone tells an agent to "add Flakehound to CI", whether the agent can fetch clean, current docs decides whether it works first time. Do it for that reason and expect no ranking benefit.

### What to do

1. **Let the tooling generate it.** Choose a docs framework or host that emits per-page Markdown and `llms.txt` at build time, or enable conversion at your CDN. A hand-maintained `llms.txt` goes stale (heuristic).
2. **Put agent-critical instructions first.** Stripe's file opens by telling agents to check the registry for the latest package version "rather than relying on memorized version numbers" ([Stripe](https://docs.stripe.com/llms.txt)). Do the same for anything models commonly get wrong about your tool.
3. **Keep the Markdown and the HTML the same content.** Serving bots something different from what people see is the practice Mueller objected to, and a trust risk (inference).
4. **Make every code sample complete and runnable.** Agents copy literally (inference).
5. **Keep public docs public.** Mintlify notes that on fully authenticated sites AI tools that cannot log in cannot read `llms.txt` ([Mintlify](https://www.mintlify.com/docs/ai/llmstxt)).
6. **Add `AGENTS.md` to the repo** with build, test and convention notes.
7. **Watch your logs** for requests to `llms.txt` and `.md` paths so you know whether any of this is used.

```markdown
# Flakehound   [fictional example of /llms.txt]

> Flakehound is an open-source CLI (Rust, MIT) that detects flaky tests, reproduces them locally and explains the cause. Works with any test runner, locally and in CI.

Install with `brew install flakehound` or `cargo install flakehound`. Run `flakehound --help` for current flags; do not rely on remembered ones.

## Docs

- [Quickstart](https://flakehound.dev/docs/quickstart.md): first flaky test found in five minutes
- [CI setup](https://flakehound.dev/docs/how-to/ci.md): GitHub Actions and other CI systems
- [CLI reference](https://flakehound.dev/docs/reference/cli.md): every command and flag

## Optional

- [How detection works](https://flakehound.dev/docs/explanation/detection.md)
```

## Docs as marketing

- **Every how-to is a landing page** for the task in its title. Write titles as people search: "How to find flaky tests in GitHub Actions", not "CI integration" (heuristic; see [SEO and content marketing](../04-channels/amplification/seo-and-content-marketing.md)).
- **Put a next step on docs pages.** Most teams do not track leads from docs (State of Docs, above). Add analytics, and one relevant call to action on high-intent pages, such as the hosted option on the self-hosting guide (inference).
- **Link docs from every launch post.** Technical audiences check the docs to judge whether a project is serious (heuristic).
- **The changelog is content.** Each entry is a reason to post again ([relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md)).

## Keeping docs true

- **Execute the examples.** mdBook offers "automated testing of Rust code samples" ([mdBook](https://rust-lang.github.io/mdBook/)); use doctests or run the quickstart script in CI in other ecosystems (heuristic).
- **Generate reference** from the CLI definition, schema or API description, never by hand.
- **Version docs with releases** once you have users on more than one version.
- **Run a link checker** in CI and set redirects whenever a URL changes.
- **Add "Edit this page" and a docs label** in the issue tracker. Outside docs fixes are the easiest first contribution to accept ([community and contributors](../06-post-launch-growth/02-community-and-contributors.md)).
- **Close the loop weekly.** Every support question that the docs should have answered becomes a docs change (heuristic).

## Launch checklist

- [ ] **Must · S** Quickstart reaches a real result in about five minutes on a clean machine; verified by three people who had never seen the product.
- [ ] **Must · S** Install page covers every method the README and landing page mention.
- [ ] **Must · S** Three to five how-to guides for the tasks beta users asked about.
- [ ] **Must · S** Reference generated from the source of truth.
- [ ] **Must · S** Troubleshooting page with the errors seen in beta.
- [ ] **Must · S** Docs are public, render without JavaScript, have working search, and each page has its own title and link preview.
- [ ] **Should · S** "How it works" page and a dated comparison page.
- [ ] **Should · S** Migration guide if you replace an incumbent.
- [ ] **Should · S** Runnable `examples/` folder and one sandbox button.
- [ ] **Should · S** Per-page Markdown and a generated `llms.txt`; `AGENTS.md` in the repo.
- [ ] **Should · S** Quickstart executed in CI; link checker on.
- [ ] **Could · M** Interactive tutorial or playground.
- [ ] **Could · M** Docs analytics with a tracked call to action.
- [ ] **Could · L** Translations for target markets.

Score overall readiness with the [launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md).

## Metrics and honest expectations

- **Time to first value**, measured by stopwatch tests before launch and by product events after it (install → first successful run).
- **Quickstart completion**: visits to the quickstart → copy clicks on the first command → the success event.
- **Search queries with no result**, and the pages people leave from.
- **Support questions per hundred new users**, tagged by the page that should have answered them.
- **Requests for `.md` pages and `llms.txt`** by user agent.
- **Honest expectation.** Docs do not create a launch spike. They decide how much of the spike converts and stays, and they compound through search and assistants over months (inference). Most visitors will read the quickstart and nothing else (heuristic). The survey numbers above come from vendors and self-selected samples. Definitions and targets are in [metrics and KPIs](../08-measurement/01-metrics-and-kpis.md).

## Mistakes that kill it

1. **A quickstart that needs an account, an API key and a credit card** before anything runs.
2. **Choices before the first success**: five install methods and three configuration styles on the first page.
3. **Snippets nobody ran.** One broken command on launch day becomes the top comment.
4. **Reference only.** An API dump with no tutorial and no how-to.
5. **Docs behind a login, in a PDF, or rendered only by JavaScript**, invisible to search, to agents and to hurried people.
6. **No search.**
7. **A comparison page that attacks or misstates** the alternative.
8. **Screenshots of an old interface.**
9. **A stale, hand-written `llms.txt`**, or Markdown for bots that differs from the page for people.
10. **Changing docs URLs after launch without redirects**, breaking every link the launch earned.

## Related

- [Website and landing page](01-website-and-landing-page.md) · [Launch video and demos](02-launch-video-and-demos.md) · [GitHub repo and README](03-github-repo-and-readme.md) · [Launch content inventory](06-launch-content-inventory.md)
- [Launch readiness and time-to-value](../02-pre-launch/01-launch-readiness-and-time-to-value.md) · [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) · [SEO and content marketing](../04-channels/amplification/seo-and-content-marketing.md) · [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) · [Global and regional channels](../04-channels/international/global-and-regional-channels.md)
- [Activation, retention and feedback loops](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md) · [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md) · [Relaunching and continuous launching](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [README template](../11-templates/readme-template.md) · [Launch email sequence](../11-templates/launch-email-sequence.md) · [Launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md)
- [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md) · [Scenario: solo developer open-source tool](../09-scenarios/01-solo-developer-open-source-tool.md) · [Scenario: AI product, model or agent](../09-scenarios/04-ai-product-model-or-agent.md)

## Sources

- [Stack Overflow Developer Survey 2025: Developers](https://survey.stackoverflow.co/2025/developers) — documentation as the most used learning resource
- [GitBook: State of Docs 2026](https://www.gitbook.com/blog/state-of-docs-2026) — docs in purchase decisions, lead tracking, sample size
- [Open Source Survey 2017](https://opensourcesurvey.org/2017/) — prevalence of incomplete documentation
- [Postman: Improve your time to first API call by 20x](https://blog.postman.com/improve-your-time-to-first-api-call-by-20x/) — time to first call with and without a runnable collection
- [Moesif: What is TTFHW?](https://www.moesif.com/blog/technical/api-product-management/What-is-TTFHW/) — definition of time to first hello world
- [Evil Martians: We studied 100 dev tool landing pages](https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025) — docs as the secondary hero CTA
- [Diátaxis](https://diataxis.fr/) · [Start here](https://diataxis.fr/start-here/) · [Tutorials](https://diataxis.fr/tutorials/) — the four documentation types and what a tutorial is
- [Canonical: Diátaxis, a new foundation for Canonical documentation](https://canonical.com/blog/diataxis-a-new-foundation-for-canonical-documentation) — adoption example
- [Django documentation](https://docs.djangoproject.com/en/stable/) — docs organised as tutorials, topic guides, reference and how-to guides
- [Astro Docs: Build a blog tutorial](https://docs.astro.build/en/tutorial/0-introduction/) — example of a long-form tutorial
- [uv docs: First steps](https://docs.astral.sh/uv/getting-started/first-steps/) · [From pip to a uv project](https://docs.astral.sh/uv/guides/migration/pip-to-project/) — install verification step, migration guide
- [Command Line Interface Guidelines](https://clig.dev/) — discoverability and first-run behaviour for CLIs
- [StackBlitz: Open from GitHub](https://developer.stackblitz.com/guides/integration/open-from-github) — "Open in StackBlitz" button
- [GitHub Docs: Facilitating quick creation and resumption of codespaces](https://docs.github.com/en/codespaces/setting-up-your-project-for-codespaces/setting-up-your-repository/facilitating-quick-creation-and-resumption-of-codespaces) — "Open in GitHub Codespaces" badge
- [TutorialKit](https://tutorialkit.dev/) — interactive tutorials
- [Vercel Templates](https://vercel.com/templates) · [Astro Themes](https://astro.build/themes/) — template gallery examples
- [Biome: Migrate from other tools](https://biomejs.dev/installation/migrate-from-other-tools/) · [OpenTofu: Migrating from Terraform](https://opentofu.org/docs/intro/migration/) — migration guide examples
- [pnpm: Benchmarks](https://pnpm.io/benchmarks) · [Plausible vs GA4](https://plausible.io/vs-google-analytics) — comparison page examples
- [Starlight](https://starlight.astro.build/) · [Docusaurus](https://docusaurus.io/) · [VitePress](https://vitepress.dev/) · [mdBook](https://rust-lang.github.io/mdBook/) · [Sphinx](https://www.sphinx-doc.org/en/master/) · [Fumadocs](https://www.fumadocs.dev/) — framework descriptions
- [Material for MkDocs: Zensical announcement](https://squidfunk.github.io/mkdocs-material/blog/2025/11/05/zensical/) · [Zensical](https://zensical.org/) — maintenance mode, support window, successor
- [Read the Docs: pricing](https://about.readthedocs.com/pricing/) · [Popular documentation tools](https://docs.readthedocs.com/platform/stable/intro/doctools.html) — hosting plans and supported generators
- [Mintlify pricing](https://www.mintlify.com/pricing) · [GitBook pricing](https://www.gitbook.com/pricing) · [ReadMe pricing](https://readme.com/pricing) — hosted platform prices
- [Algolia DocSearch](https://docsearch.algolia.com/) · [Pagefind](https://pagefind.app/) — docs search options
- [llmstxt.org](https://llmstxt.org/) — the `llms.txt` format, Markdown page versions, link relations, adoption claims
- [Cloudflare blog: Introducing Markdown for Agents](https://blog.cloudflare.com/markdown-for-agents/) · [Cloudflare Docs: Markdown for Agents](https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/) — content negotiation, token comparison, agents sending the header
- [Mintlify: llms.txt](https://www.mintlify.com/docs/ai/llmstxt) · [Mintlify: Markdown export](https://www.mintlify.com/docs/ai/markdown-export) — generated files, Accept header, agent detection, authentication caveat
- [Vercel Docs: Markdown access](https://vercel.com/docs/agent-resources/markdown-access) · [Vercel llms.txt](https://vercel.com/llms.txt) — `.md` suffix, content negotiation, agent detection
- [Stripe llms.txt](https://docs.stripe.com/llms.txt) · [Cloudflare llms.txt](https://developers.cloudflare.com/llms.txt) · [GitHub Docs llms.txt](https://docs.github.com/llms.txt) · [X llms.txt](https://docs.x.com/llms.txt) — live examples
- [AGENTS.md](https://agents.md/) — format and adoption claim
- [Search Engine Roundtable: Google says no AI system currently uses LLMs.txt](https://www.seroundtable.com/google-ai-llms-txt-39607.html) — John Mueller's statement
- [Search Engine Journal: Mueller calls Markdown-for-bots idea "a stupid idea"](https://www.searchenginejournal.com/googles-mueller-calls-markdown-for-bots-idea-a-stupid-idea/566598/) — objection to bot-specific Markdown
- [SE Ranking: Does LLMs.txt impact your AI visibility and citations?](https://seranking.com/blog/llms-txt/) — adoption rate and lack of correlation with citations
- [Optimizely: Does llms.txt work?](https://www.optimizely.com/field-notes/articles/does-llms-txt-work) — summary of server-log studies
