# AI and LLM Discovery: The Seventh Allocator

> **Phase:** P1–P4 · **Outcomes:** O10, O2, O7, O9 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- **Two clocks.** AI search (Google AI Overviews and AI Mode, ChatGPT search, Perplexity, Claude with search) retrieves live pages, so a launch can appear in answers within days of being indexed. Model memory and coding-agent defaults come from training data and lag by a model generation: months to more than a year (inference). Work on both.
- **Demonstrated:** ordinary search ranking is the main door into AI citations ([76.1% of AI Overview citations came from pages ranking in the top 10](https://ahrefs.com/blog/search-rankings-ai-citations/), and Google states there are ["no additional requirements"](https://developers.google.com/search/docs/appearance/ai-features)); mentions on other sites track AI visibility far better than backlinks ([0.664 vs 0.218 Spearman correlation](https://ahrefs.com/blog/ai-overview-brand-correlation/)); adding statistics, quotations and cited sources lifted visibility [30–40% in the GEO benchmark, while keyword stuffing gave "little to no improvement"](https://arxiv.org/html/2311.09735v3).
- **Not demonstrated:** `llms.txt` as an AI-search signal ([97% of published files received zero requests in May 2026](https://ahrefs.com/blog/llmstxt-study/); no major engine has confirmed using it to choose sources) and most "GEO tricks" ([a 2025 benchmark found them "largely ineffective"](https://arxiv.org/abs/2506.11097), with gains shrinking as more sites adopt them). Treat vendor "X% lift" claims as marketing until replicated.
- **Coding agents are a separate allocator.** They lean on training-data incumbents, follow the stack already in the repository, often build instead of buy ([Custom/DIY was Claude Code's most common pick in 12 of 20 categories](https://amplifying.ai/research/claude-code-picks)) and differ widely in how often they search the web ([about 30% of sessions for Claude Code, 94% for Codex](https://armature.tech/blog/which-tools-coding-agents-install)). You reach them with fetchable Markdown docs, Context7, package registries and, where it fits, an MCP server.
- **Tier S minimum (about half a day):** allow search and user-fetch bots in `robots.txt`; server-render docs; publish `llms.txt` plus `.md` twins of doc pages; add the repo to Context7; claim your package name on every registry; publish one comparison page with real numbers; earn 5–10 independent pages that describe you with the same sentence.
- **Measure cheaply:** 20 fixed prompts × 4 engines once a month in a spreadsheet, server logs filtered by AI user agent, and the free [AI Performance report in Bing Webmaster Tools](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/). Paid trackers start at roughly €29–$99 a month; skip them until you have revenue.
- **Honest odds:** expect to be named for branded and narrow long-tail prompts within weeks. Do not expect to displace a category default in head prompts in year one (inference): in one study Claude Code picked [GitHub Actions 93.8% and Stripe 91.4% of the time](https://amplifying.ai/research/claude-code-picks) in their categories.

## Scorecard

Editorial judgment, as of Nov 2026.

| Dimension | Assessment |
|---|---|
| Allocators | 7 (AI answer engines and agents), resting on 1 (search ranking), 2 (the humans who write the pages that get cited) and 6 (registries and directories) |
| Class | Earned + Owned (docs, site) + Borrowed (registries, directories). A Paid layer exists: OpenAI documents an [`OAI-AdsBot`](https://developers.openai.com/api/docs/bots) for "web pages submitted as ads on ChatGPT" (see [paid advertising](../amplification/paid-advertising-and-sponsorships.md)) |
| Spike or compounding | Compounding |
| Impact (1–5) | 3 for a new launch today; 4–5 for a developer tool that becomes an agent default |
| Effort (1–5) | 2 for hygiene; 4 for sustained third-party presence |
| Cost | $0 for hygiene; about €29–$495 a month for self-serve monitoring; enterprise tools are custom-priced |
| Time-to-result | Retrieval: days to weeks after indexing. Model memory: the next model generation |
| Best for | Developer tools, libraries, APIs, docs-heavy products, B2B products that buyers compare before choosing |
| Poor fit | Products with little text footprint, impulse or entertainment products, anything that needs a spike in week one |

## How it really works

As of Nov 2026. GEO (generative engine optimisation), AEO (answer engine optimisation) and LLMO are overlapping names for one job: getting named, cited or chosen by a model. Why it is worth a launch day's attention: Armature quotes Vercel as saying in April 2026 that ["over 30% of deployments were initiated by coding agents"](https://armature.tech/blog/which-tools-coding-agents-install) (reported by Armature; primary not checked).

### Three surfaces, three selection mechanisms

| Surface | Examples | How it picks | What you control | Clock |
|---|---|---|---|---|
| AI search (retrieval) | AI Overviews, AI Mode, ChatGPT search, Perplexity, Claude with search, Copilot | Rewrites the prompt into several searches, retrieves from a search index, writes an answer, cites a few pages | Indexability, ranking for the sub-questions, quotable pages, third-party pages about you | Days to weeks |
| Model memory (no search) | Any chat model answering from its weights | How often and how consistently your name appears in training data | Volume and consistency of public text and code that mentions you | Next model generation |
| Coding agents | Claude Code, Codex, Cursor and similar | Priors, plus what is already in the repository, plus (sometimes) web search and installed tools | Fetchable docs, registry presence, Context7, MCP server, fit with common stacks | Mixed |

Retrieval is search underneath. Google documents that AI Overviews and AI Mode ["may use a 'query fan-out' technique — issuing multiple related searches across subtopics and data sources"](https://developers.google.com/search/docs/appearance/ai-features), and that the Gemini app [grounds answers in the Google Search index](https://developers.google.com/search/docs/fundamentals/gen-ai-controls). OpenAI says ChatGPT search [rewrites a prompt into one or more targeted queries and sends them to search providers](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt); that page links the privacy policies of Microsoft and Shopify. Consequence: be indexed and rank in Google **and** Bing for the sub-questions a model would ask, not only for your head keyword (inference). Anthropic crawls with its own `Claude-SearchBot`; whether Claude also relies on a third-party index is (unverified) here.

### What the engines officially say

| Company | Crawler tokens | Official position |
|---|---|---|
| Google | `Googlebot` (Search, AI Overviews, AI Mode); `Google-Extended` (a `robots.txt` token with [no separate user agent](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers)) | ["There are no additional requirements to appear in AI Overviews or AI Mode, nor other special optimizations necessary."](https://developers.google.com/search/docs/appearance/ai-features) A page must be "indexed and eligible to be shown in Google Search with a snippet". Its 2025 guidance asks for ["unique, non-commodity content"](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search). [`Google-Extended`](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) limits training and grounding in Gemini products and "is not used as a ranking signal in Search"; `nosnippet` and `max-snippet` also stop a page being "a direct input for AI Overviews and AI Mode"; Search Console has a "Search generative AI control" that excludes a site from those features |
| OpenAI | `OAI-SearchBot`, `GPTBot`, `ChatGPT-User`, `OAI-AdsBot` | [Bots documentation](https://developers.openai.com/api/docs/bots): sites opted out of `OAI-SearchBot` "will not be shown in ChatGPT search answers, though can still appear as navigational links"; `GPTBot` is for training; `ChatGPT-User` fetches on a user's request and "robots.txt rules may not apply"; changes take about 24 hours to register for search |
| Anthropic | `ClaudeBot`, `Claude-SearchBot`, `Claude-User` | [Crawler article](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler): training, search-index and user-directed fetching are separate bots; all honour `robots.txt` and `Crawl-delay`; since 2026-10-30 Anthropic also recognises a "no AI training" preference signal based on the [IETF AI Preferences working group](https://datatracker.ietf.org/wg/aipref/about/) draft |
| Perplexity | `PerplexityBot`, `Perplexity-User` | [Crawler documentation](https://docs.perplexity.ai/docs/resources/perplexity-crawlers): `PerplexityBot` is "designed to surface and link websites in search results on Perplexity. It is not used to crawl content for AI foundation models"; `Perplexity-User` "generally ignores robots.txt rules" because a user requested the fetch; changes may take up to 24 hours |
| Microsoft | Bing's crawler | Copilot and Bing's AI summaries cite from Bing's index; Bing Webmaster Tools reports [citations, cited pages and "grounding queries"](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) |

All four AI companies separate three functions: training, search indexing and user-requested fetching. Blocking the first does not remove you from the second.

### The evidence, graded

| Finding | Source and method | Grade | Caveat |
|---|---|---|---|
| Adding statistics, quotations and cited sources raised a page's visibility 30–40% on position-adjusted word count (best methods +41%); keyword stuffing gave "little to no improvement"; lower-ranked sources gained most; up to 37% on Perplexity | [Aggarwal et al., "GEO: Generative Engine Optimization", KDD 2024](https://arxiv.org/abs/2311.09735): nine rewriting methods on GEO-bench, 10,000 queries ([full text](https://arxiv.org/html/2311.09735v3)) | Demonstrated in a lab | The main engine was simulated (top five Google results fed to GPT-3.5-turbo); one source optimised at a time; 2023–24 systems |
| Most "conversational SEO" rewrites are "largely ineffective" and often hurt; raising the source's rank in the model's context is "significantly more effective"; gains fall as more competitors adopt a method | [Puerto et al., "C-SEO Bench", 2025](https://arxiv.org/abs/2506.11097) | Demonstrated in a lab; partly contradicts the row above | Benchmark, not live engines |
| AI search shows "a systematic and overwhelming bias towards Earned media (third-party, authoritative sources) over Brand-owned and Social content"; engines differ in domain diversity, freshness and sensitivity to phrasing | [Chen et al., "Generative Engine Optimization: How to Dominate AI Search", 2025](https://arxiv.org/abs/2509.08919) | Demonstrated in controlled comparisons | Preprint; not developer-tool queries |
| 76.1% of AI Overview citations rank in Google's top 10; 14.4% are outside the top 100 | [Ahrefs, 1.9M citations from 1M AI Overviews](https://ahrefs.com/blog/search-rankings-ai-citations/) | Observational, vendor data | Google only |
| Brand mentions across the web correlate 0.664 with AI Overview visibility, backlinks 0.218; 26% of brands had zero mentions | [Ahrefs, 75,000 brands](https://ahrefs.com/blog/ai-overview-brand-correlation/) | Correlation only | Large brands have more of everything |
| Having an `llms.txt` does not predict being cited | [SE Ranking, about 300,000 domains](https://seranking.com/blog/llms-txt/) | Observational, vendor data | See the `llms.txt` section |
| When an AI summary appears, users click a search result in 8% of visits (15% without one) and a link inside the summary in 1% | [Pew Research Center, 900 US adults, March 2025](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) | Independent behavioural data | US, Google only, early 2025 |

The two lab studies disagree about rewriting tricks and agree with the observational data on one point: what gets retrieved and trusted matters more than how a paragraph is polished. Still write with numbers, named sources and direct quotes: it costs nothing and is better writing.

### Which domains AI engines cite

| Engine | Most-cited domains | Source and period |
|---|---|---|
| ChatGPT | Wikipedia 7.8% of all citations, Reddit 1.8%, Forbes 1.1%, G2 1.1% | [Profound, 680M citations, Aug 2024–Jun 2025](https://www.tryprofound.com/blog/ai-platform-citation-patterns) |
| ChatGPT search | Reddit fell from about 60% of responses to about 10%, and Wikipedia from about 55% to under 20%, within weeks in Aug–Sep 2025; both stayed the top two | [Semrush, 230K prompts over 13 weeks](https://www.semrush.com/blog/most-cited-domains-ai/) |
| Google AI Overviews | YouTube 24.5%, Reddit 18.1%, Facebook 12.4%, google.com 8.6%, Instagram 5.4%, Quora 4.4%, Wikipedia 4.4% (share among the 50 most-cited sites, US, November 2026) | [Ahrefs Brand Radar, updated monthly](https://ahrefs.com/blog/most-cited-domains-ai-overviews/) |
| Google AI Overviews | Wikipedia, YouTube and Reddit together were 15% of cited sources | [Pew, searches collected April 2025](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) |
| Google AI Mode | LinkedIn in nearly 15% of responses; "a clear preference for Google's owned domains" | [Semrush](https://www.semrush.com/blog/most-cited-domains-ai/) |
| Perplexity | Reddit 6.6% of all citations, YouTube 2.0%, Gartner 1.0% | [Profound](https://www.tryprofound.com/blog/ai-platform-citation-patterns) |

Three lessons. First, the long tail carries most citations: in Profound's data the largest single domain holds under 8% of all citations, so ordinary sites, including your docs, share the rest (inference). Second, shares are volatile: Reddit's presence in ChatGPT answers fell by five-sixths in weeks, so never build on one source. Third, these samples are all-topic and consumer-heavy, and three of the four publishers sell AI-visibility tools. I found no public citation study limited to developer queries (unverified); run your own prompt panel (see Metrics).

### How coding agents choose tools

- **They build before they buy, and pick decisively when they buy.** [Amplifying (February 2026)](https://amplifying.ai/research/claude-code-picks) ran Claude Code 2,430 times against real repositories with no tool names in the prompts. Custom/DIY was the most common single label (252 picks, appearing in 12 of 20 categories); where a tool was picked, the leader usually dominated (GitHub Actions 93.8%, Stripe 91.4%, shadcn/ui 90.1%). Newer models picked newer tools: Prisma fell from 79% of JavaScript ORM picks on Sonnet 4.5 to 0% on Opus 4.6, replaced by Drizzle.
- **They differ in how much they search.** [Armature (September 2026)](https://armature.tech/blog/which-tools-coding-agents-install) watched 16,893 sessions across Claude Code, Codex and Cursor on 75 repositories. Codex searched the web in 94% of sessions, usually with `site:` operators aimed at trusted domains; Cursor based its decision on the web in two-thirds; Claude Code searched in about 30%, rising to about 80% in a newer category where its priors were weak. The three agents agreed in only 42% of cases. Armature sells growth services to developer tools; read it as vendor research with open traces.
- **Repository context decides.** In the same study one request produced four different email providers on four language stacks (Resend on TypeScript, SendGrid on Python, Postmark on Go, Azure ACS on Java), and famous names were often mentioned but not chosen (PayPal was cited 139 times and never picked).
- **Popularity beats suitability.** Across eight LLMs, [Twist et al.](https://arxiv.org/abs/2503.17181) found Python chosen in 58% of high-performance project-initialisation tasks where it was not the best fit, with Rust "not used once", and NumPy used unnecessarily in up to 45% of cases.

Implications (inference): agents choose a category default, so win a narrow job or a specific stack rather than a broad category; new categories are open because agents search more where their priors are weak; and your real competitor is the agent writing the feature itself, so installing and using your tool must be cheaper than generating the code.

### `llms.txt`: what it is and whether anyone reads it

- **What it is.** A proposal by Jeremy Howard, first published in September 2024 and [revised to v2 in August 2026](https://llmstxt.org/changes.html): a Markdown file at `/llms.txt` or a subpath such as `/docs/llms.txt`, with a required H1, a blockquote summary and H2 sections of links, ideally to clean `.md` versions of pages. v2 adds `rel="alternate" type="text/markdown"` and `rel="describedby"` link relations ([specification](https://llmstxt.org/)). It blocks and controls nothing; it is not `robots.txt`.
- **Adoption.** [10.13% of about 300,000 domains](https://seranking.com/blog/llms-txt/) in SE Ranking's sample; [28% of 137K sites using Ahrefs Web Analytics](https://ahrefs.com/blog/llmstxt-study/), a tech-savvy sample that Ahrefs says overstates the wider web. Docs platforms generate it automatically ([Mintlify](https://www.mintlify.com/docs/ai/llmstxt)), and the AI labs publish one for their own developer docs: I fetched [OpenAI's](https://developers.openai.com/llms.txt), [Anthropic's](https://platform.claude.com/llms.txt) and [Google's Gemini API file](https://aistudio.google.com/llms.txt) on 2026-11-28.
- **Who reads it.** In [Ahrefs' log study of May 2026](https://ahrefs.com/blog/llmstxt-study/), 97% of published files received no request at all. Among the 3% that did, 19.5% of fetches came from named AI tools, led by GPTBot and Claude-Code "ahead of every AI search and assistant bot", and no AI bot requested an `llms.txt` that did not exist. [Search Engine Journal's summary](https://www.searchenginejournal.com/97-of-llms-txt-files-got-no-requests-ahrefs-data-shows/579478/) puts retrieval bots tied to ChatGPT and Perplexity answers at about 1% of requests and coding agents at 10%.
- **What the engines say.** Google: ["You don't need to create new machine readable files, AI text files, or markup to appear in these features."](https://developers.google.com/search/docs/appearance/ai-features) Google's John Mueller argues that an LLM system ["by design, can't trust what is here as a way of differentiating between different websites"](https://www.searchenginejournal.com/googles-mueller-says-llms-txt-cant-help-llms-differentiate-sites/579304/), allows a role once an agent is already on your site, and has called it a ["temporary crutch, perhaps to save some tokens"](https://www.searchenginejournal.com/97-of-llms-txt-files-got-no-requests-ahrefs-data-shows/579478/) for coding tools. Chrome's Lighthouse nevertheless [audits for the file](https://llmstxt.org/). Ahrefs, June 2026: ["no major AI platform has ever committed to reading it"](https://ahrefs.com/blog/llmstxt-study/). I found no statement from OpenAI, Anthropic or Perplexity that their search products use it.
- **Verdict.** Not confirmed as a discovery or ranking input for any major AI search engine as of Nov 2026. Demonstrated as something coding agents fetch once they are working with your docs. Publish it for documentation (30–60 minutes by hand, nothing if your docs platform generates it) and expect no change in AI-search citations.

### Agent-readable docs, Context7, `AGENTS.md` and skills

- **Server-render everything that matters.** A [Vercel and MERJ analysis](https://vercel.com/blog/the-rise-of-the-ai-crawler) found that "none of the major AI crawlers currently render JavaScript" (OpenAI's bots and ClaudeBot among them), while Gemini inherits Googlebot's rendering. The data is from late 2024 (it predates 2025 and I found nothing newer at that scale), so treat server-side rendering as the safe default and test your own pages.
- **Serve Markdown.** Offer a `.md` twin for each docs page and honour `Accept: text/markdown`. Cloudflare [reports](https://blog.cloudflare.com/markdown-for-agents/) that Claude Code and OpenCode already send that header and that its own post shrank from 16,180 tokens as HTML to 3,150 as Markdown. Docs sites now put an agent-facing pointer in the page itself: on 2026-11-28 OpenAI's crawler page opened with "For the complete documentation index, see llms.txt", and Context7's and Mintlify's pages with "Fetch the complete documentation index at: /docs/llms.txt" (observed first-hand).
- **Context7** ([launched by Upstash on 2025-03-31](https://upstash.com/blog/context7-llmtxt-cursor)) indexes a library's docs from its repository and serves version-specific snippets to coding agents through MCP or a CLI-plus-skill mode; its [GitHub MCP Registry listing](https://github.com/mcp/io.github.upstash/context7) showed 65,334 next to the publisher name on 2026-11-28 (that registry sorts by GitHub stars). ["Anyone can add a public library — you don't need to own it"](https://context7.com/docs/adding-libraries): paste the GitHub URL at `context7.com/add-library`, commit a `context7.json` to control which folders are parsed, claim the library to get an admin panel, and add the Context7 GitHub Action to refresh on every push. Limits: English documentation only, and if your docs are thin it generates examples from source code that you did not write.
- **`AGENTS.md`** is ["a README for agents"](https://agents.md/), used by over 60k open-source projects and stewarded by the Agentic AI Foundation under the Linux Foundation. It helps agents work inside your repository (build, test, conventions), which helps contributors. It is not a discovery mechanism.
- **Agent Skills** are folders with a `SKILL.md`; agents [load only each skill's name and description at startup](https://agentskills.io/home) and read the rest when a task matches. If you ship a skill for your tool, the description line is your ranking copy.
- **Write for extraction (heuristic).** One self-contained answer per heading; the install command in a code block on the first screen; exact error strings next to their fixes; version numbers and dates on pages; nothing essential locked in screenshots, tabs or video without a transcript. Page structure is covered in [docs, quickstart and onboarding](../../03-assets/04-docs-quickstart-and-onboarding.md).

### MCP servers and the official MCP Registry

- **When to build one.** Only if an agent would call your product on a user's behalf (query, run, deploy, look up). Fictional example: `flakehound mcp` exposing `detect_flaky_tests`, `reproduce_failure` and `explain_failure` to a coding agent that is debugging CI.
- **The official MCP Registry** at `registry.modelcontextprotocol.io` [launched in preview on 2025-09-08](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/) and is [still labelled "in preview"](https://modelcontextprotocol.io/registry/about) on 2026-11-28 ("Breaking changes or data resets may occur before general availability"). It is backed by Anthropic, GitHub, PulseMCP and Microsoft, hosts metadata only (a `server.json` pointing to your package or remote URL) and accepts open- and closed-source servers that are publicly installable or reachable.
- **How to publish** ([quickstart](https://modelcontextprotocol.io/registry/quickstart)). Publish the package first. Add the ownership marker for your [package type](https://modelcontextprotocol.io/registry/package-types): `mcpName` in `package.json` for npm, an `mcp-name:` line in the README for PyPI and NuGet; Cargo, Docker/OCI and MCPB have their own rules. Install the CLI (`brew install mcp-publisher`), then run `mcp-publisher init`, `login` and `publish`. Names are namespaced: `io.github.<user>/<server>` through GitHub login or OIDC, or `com.example/<server>` through DNS or HTTP verification. [A pull request to the registry repository does not publish anything.](https://github.com/modelcontextprotocol/registry) Remote-only servers can be listed without a package.
- **Where the listing goes.** The registry ["is not intended to be directly consumed by host applications"](https://modelcontextprotocol.io/registry/about); marketplaces pull from it. [GitHub's MCP Registry](https://github.blog/ai-and-ml/github-copilot/meet-the-github-mcp-registry-the-fastest-way-to-discover-mcp-servers/) (launched 2025-09-16) sorts by GitHub stars and community activity and said self-published servers "will automatically appear" there; confirm that yours does (sync not tested here). OpenAI runs a reviewed [plugin directory for ChatGPT and Codex](https://developers.openai.com/plugins/deploy/submission) (a plugin bundles MCP connections, skills or both, and needs a verified developer identity). Anthropic runs a [Connectors Directory](https://support.claude.com/en/articles/11596036-anthropic-connectors-directory-faq) whose submission guide now lives in the Claude developer docs. Third-party directories on 2026-11-28: [Glama](https://glama.ai/mcp/servers) listed 132,127 servers; [PulseMCP](https://www.pulsemcp.com/servers) listed 21,490+ with new submissions paused; [mcp.so](https://mcp.so/) accepted submissions and advertising; [Smithery](https://www.smithery.ai/) had become part of Arcade and shut down its MCP proxy on October 31.
- **Base rate.** With six-figure server counts, a listing is a conversion asset (people who already want you install in one click), not a reach channel (inference). Stars and real usage decide placement.
- **Make the tools choosable.** Models select tools from names and descriptions. Anthropic's guidance: [implement few, purposeful tools; namespace them; return meaningful context; keep responses token-efficient; prompt-engineer the descriptions; evaluate with real agent runs](https://www.anthropic.com/research/writing-tools-for-agents).

### The places models learn from and cite

| Place | Evidence that it matters | Clean way to be present | Details |
|---|---|---|---|
| Your docs and site | The long tail of citations; agents fetch docs directly | Server-rendered pages, Markdown twins, comparison and FAQ pages | [Docs](../../03-assets/04-docs-quickstart-and-onboarding.md), [SEO](../amplification/seo-and-content-marketing.md) |
| GitHub and package registries | Agents follow repository context ([Armature](https://armature.tech/blog/which-tools-coding-agents-install)) | README with a one-sentence definition and install block; packages on every registry your users use | [GitHub](./github-discovery-and-trending.md), [registries](./package-registries-and-marketplaces.md) |
| Reddit | Among the top-cited domains on every engine studied; [OpenAI has access to Reddit's Data API](https://openai.com/index/openai-and-reddit-partnership/) | Answer real questions with disclosure; one launch thread in the right subreddit | [Reddit](../launch-platforms/reddit.md) |
| YouTube | Most-cited domain in AI Overviews ([Ahrefs](https://ahrefs.com/blog/most-cited-domains-ai-overviews/)) | A demo with an accurate title, description and captions | [YouTube](../social/youtube.md) |
| Stack Overflow | [OverflowAPI partnership with OpenAI since May 2024](https://stackoverflow.co/company/press/archive/openai-partnership) | Answer questions where your tool is the honest answer and disclose affiliation | — |
| Wikipedia | Largest single source for ChatGPT in Profound's data | Do not write your own article: ["COI editing is strongly discouraged"](https://en.wikipedia.org/wiki/Wikipedia:Conflict_of_interest) and paid editing must be disclosed. Earn independent coverage first; propose corrections on the talk page | [Press](../amplification/press-and-media-relations.md) |
| Earned media, newsletters, comparison posts, curated lists | Earned-media bias ([Chen et al.](https://arxiv.org/abs/2509.08919)); web-mention correlation ([Ahrefs](https://ahrefs.com/blog/ai-overview-brand-correlation/)) | Launch coverage, newsletter inclusions, list entries, posts by users | [Newsletters](./developer-newsletters.md), [awesome lists](./awesome-lists-and-curated-collections.md) |
| LinkedIn | Cited in nearly 15% of AI Mode responses ([Semrush](https://www.semrush.com/blog/most-cited-domains-ai/)) | Founder posts that state plainly what the product is | [LinkedIn](../social/linkedin.md) |
| Common Crawl | ["One of the most important sources of training data for generative AI"](https://www.mozillafoundation.org/en/research/library/generative-ai-training-data/common-crawl/) | Do not block [`CCBot`](https://commoncrawl.org/ccbot) on public pages | — |

Say the same thing everywhere: one sentence of the form "<Name> is a <category> that <differentiator>", used verbatim in the README, site title, registry descriptions, directory listings and bios, so that models attach the name to one category (heuristic).

### AI-crawler controls in `robots.txt`

| Operator | Token | Purpose | Honours `robots.txt`? | Launch default |
|---|---|---|---|---|
| OpenAI | `OAI-SearchBot` | ChatGPT search index | Yes | Allow |
| OpenAI | `ChatGPT-User` | Fetch on a user's request | "robots.txt rules may not apply" | Allow |
| OpenAI | `GPTBot` | Model training | Yes | Allow public docs; your call for paid content |
| Anthropic | `Claude-SearchBot` | Search index | Yes | Allow |
| Anthropic | `Claude-User` | Fetch on a user's request | Yes | Allow |
| Anthropic | `ClaudeBot` | Model training | Yes, and `Crawl-delay` | Allow public docs |
| Perplexity | `PerplexityBot` | Search index, not training | Yes | Allow |
| Perplexity | `Perplexity-User` | Fetch on a user's request | "generally ignores robots.txt rules" | Allow |
| Google | `Googlebot` | Search, AI Overviews, AI Mode | Yes | Allow |
| Google | `Google-Extended` | Training and grounding in Gemini products | Yes (token only) | Allow unless you have a licensing reason |
| Common Crawl | `CCBot` | Open crawl corpus used for LLM training | Yes | Allow public docs |

Sources for the table are the official pages linked under "What the engines officially say". For an open-source tool, being in training data is distribution, so allow the training bots on public pages (inference); if you sell the content itself, block training and keep search and user-fetch bots allowed. Three traps: (1) a CDN or firewall can block bots regardless of `robots.txt`, and Cloudflare announced on 2025-07-01 that it was ["changing the default to block AI crawlers unless they pay creators"](https://blog.cloudflare.com/content-independence-day-no-ai-crawl-without-compensation/), alongside a [pay-per-crawl](https://blog.cloudflare.com/introducing-pay-per-crawl/) beta; (2) `nosnippet` and a low `max-snippet` remove you from Google's AI answers as a side effect; (3) a machine-readable training-preference signal is arriving: Anthropic honours it since 2026-10-30 and Google [intends to support it "in early 2027"](https://developers.google.com/search/docs/fundamentals/gen-ai-controls), so re-check this section each quarter.

## Before you post

There is no "post" in this channel. Pass this audit by T-14.

- [ ] `robots.txt` allows the search and user-fetch tokens above, and the CDN or firewall is not blocking them.
- [ ] Docs and landing page return their full text without JavaScript: `curl -s https://yoursite/docs/quickstart | grep "a sentence from the page"`.
- [ ] Site verified in Google Search Console and Bing Webmaster Tools; sitemap submitted.
- [ ] The one-sentence definition is identical in the README, site title, registry descriptions and bios.
- [ ] Your package name is claimed on every registry where an agent might guess an install command (see Risks).
- [ ] `llms.txt` and `.md` twins are live for the docs.
- [ ] The repository is added to Context7 and claimed.
- [ ] A "what is it" paragraph, a comparison page and a FAQ exist, each with numbers and dates.
- [ ] The baseline prompt panel and agent pick test are recorded (see Metrics).

## Playbook

1. **T-30: open the doors.** Fix `robots.txt`, firewall rules and rendering. Allow 24 hours for [OpenAI](https://developers.openai.com/api/docs/bots) and [Perplexity](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) to register changes.
2. **T-30: make the docs machine-readable.** Markdown twins, `llms.txt`, self-contained quickstart, dated changelog.
3. **T-21: claim names and listings.** Registries ([package registries](./package-registries-and-marketplaces.md)), Context7, and the official MCP Registry if you ship a server.
4. **T-14: write the citable pages.** A definition paragraph, an honest comparison page, a benchmark with its method, and a FAQ that answers the sub-questions a model would search for. Apply the GEO findings: concrete statistics, quotations from named users, links to sources.
5. **T-7: record the baseline.** Run the prompt panel and the agent pick test.
6. **T0 to T+7: earn third-party text.** The launch itself creates the pages engines trust: the [Show HN](../launch-platforms/hacker-news.md) thread, Reddit threads, newsletter items, list entries and users' posts. Ask supporters to describe what the tool does in their own words; unlinked mentions count.
7. **T+7 to T+30: answer where questions are asked.** Reddit, Stack Overflow and GitHub Discussions, with your affiliation disclosed.
8. **T+30: re-run the panel.** Where an answer is wrong, find the page it cited and fix that page or ask its author to.
9. **Every release:** refresh Context7, update `llms.txt` and versioned docs, and note breaking changes in plain text.
10. **T+90 onward:** publish an integration guide and a starter template per major stack. Public repositories that use you are what the next model generation learns from (inference).

### Prioritised action list by tier

| Priority | Tier S (solo, up to about $500) | Tier M (small team) | Tier L (funded or enterprise) |
|---|---|---|---|
| Must | Bots allowed; server-rendered docs; one definition sentence everywhere; registry names claimed; Context7 entry; `llms.txt` and `.md` docs; one comparison page; 20-prompt baseline | Everything in S; Google and Bing webmaster verification; monthly prompt panel and agent pick tests; one original benchmark or data report others will cite; an integration guide per major stack | Everything in M; a named owner for AI discovery; a quarterly agent-pick benchmark across three agents; presence on the review and analyst sites buyers compare on (G2 and Gartner are among the ten most-cited sources in [Profound's data](https://www.tryprofound.com/blog/ai-platform-citation-patterns)) |
| Should | Five honest answers on Reddit, Stack Overflow or GitHub Discussions; two curated-list entries; a captioned demo video | An MCP server in the official registry if agents can use the product; a docs platform that generates `llms.txt` and negotiates Markdown; starter templates | One paid tracker; an earned-media programme; ChatGPT plugin and Claude connector directory submissions; an official skill |
| Could | `AGENTS.md`; a skill for your CLI | An entry-level tracker (about €29–$99 a month) | Tests of ads inside AI answers; licensing or pay-per-crawl decisions for proprietary content |
| Skip | Paid trackers; any "GEO package" | "Guaranteed citation" services | Mass-produced AI pages, seeded Reddit threads, bought reviews |

## Copy and format examples

All examples use Flakehound, the fictional running example. Full templates: [README](../../11-templates/readme-template.md) and [landing page copy](../../11-templates/landing-page-copy.md).

`robots.txt`:

```text
# Search and user-fetch bots: needed to be cited
User-agent: OAI-SearchBot
User-agent: ChatGPT-User
User-agent: Claude-SearchBot
User-agent: Claude-User
User-agent: PerplexityBot
User-agent: Perplexity-User
Allow: /

# Training bots: allowed on public pages
User-agent: GPTBot
User-agent: ClaudeBot
User-agent: Google-Extended
User-agent: CCBot
Allow: /
Disallow: /app/

User-agent: *
Allow: /

Sitemap: https://flakehound.dev/sitemap.xml
```

`/llms.txt`:

```markdown
# Flakehound

> Flakehound is an open-source CLI (Rust, MIT) that detects, reproduces and explains flaky tests locally and in CI. Install with `brew install flakehound`, `cargo install flakehound`, `npx flakehound` or `uvx flakehound`.

## Docs

- [Quickstart](https://flakehound.dev/docs/quickstart.md): install and first run
- [CLI reference](https://flakehound.dev/docs/cli.md): every command and flag
- [GitHub Action](https://flakehound.dev/docs/github-action.md): CI setup
- [Comparison](https://flakehound.dev/docs/comparison.md): Flakehound versus retry plugins and CI-vendor features

## Optional

- [Changelog](https://flakehound.dev/changelog.md)
```

A definition paragraph written to be quoted (the numbers are invented for the fictional example; yours must be real and reproducible):

```markdown
## What is Flakehound?

Flakehound is an open-source command-line tool that detects, reproduces and explains flaky tests. In our benchmark on 40 open-source repositories (method and data: /benchmark), it reproduced 212 of 260 known flaky failures locally within 50 reruns. "It found the shared-fixture bug we had been retrying around for a year," says Jane Doe, staff engineer at ExampleCo. Unlike retry plugins, which hide a flaky test, Flakehound reports the cause: ordering, timing, shared state or network.
```

`server.json` for the official MCP Registry (illustrative; generate the real file with `mcp-publisher init` and check it with `mcp-publisher validate`, because field names can change while the registry is in preview):

```json
{
  "$schema": "https://static.modelcontextprotocol.io/schemas/2025-12-11/server.schema.json",
  "name": "io.github.example/flakehound",
  "title": "Flakehound",
  "description": "Detect, reproduce and explain flaky tests locally and in CI.",
  "version": "1.0.0",
  "packages": [
    { "registryType": "cargo", "identifier": "flakehound", "version": "1.0.0" }
  ]
}
```

## After you post

- **Watch the logs in week one.** Hits from `ChatGPT-User`, `Claude-User` or `Perplexity-User` mean a person asked an assistant about you; note which pages they fetch and make those pages convert (install command, star and subscribe links near the top).
- **Correct errors at the source.** Models repeat what cited pages say. Fix your own page first, then ask the author of a wrong third-party page for a correction.
- **Capture.** AI visitors often land deep in the docs, so every docs page needs a path to an owned asset: see [converting spikes into compounding assets](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md).
- **Keep facts fresh.** Date your pages, and update pricing, version and install commands everywhere on the same day.

## Metrics and realistic expectations

**The prompt panel (free).** Write 20 prompts once and never change them: 5 branded ("what is Flakehound"), 5 category ("best tool to find flaky tests"), 5 problem ("my test passes locally but fails randomly in CI"), 5 comparison ("alternatives to retry plugins"). Run each in ChatGPT, Gemini or AI Mode, Perplexity and Claude in a fresh or temporary chat, three times, because answers vary: even the [GEO authors sampled five responses per query](https://arxiv.org/html/2311.09735v3), and ChatGPT may [use saved memories when rewriting a search](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt). Record: named or not, position, cited URLs, accuracy.

**The agent pick test (free).** In a clean sample repository, ask each coding agent to recommend and then implement a solution to the problem you solve, without naming you. Record what it installs. This mirrors the [Armature](https://armature.tech/blog/which-tools-coding-agents-install) design.

| Metric | Definition |
|---|---|
| Answer share | Percentage of panel runs that name you, per engine |
| Citation share | Percentage of panel runs that cite a page you own |
| Accuracy | Percentage of mentions that describe you correctly |
| Agent pick rate | Share of clean-repository runs in which the agent installs you |
| AI fetches | Requests from search and user-fetch bots in server logs, by page |
| AI referrals | Sessions referred from `chatgpt.com`, `perplexity.ai`, `gemini.google.com`, `claude.ai` or `copilot.microsoft.com` (heuristic; referrers are often stripped, so this undercounts) |

**Expectations.** Clicks are scarce: [1% of visits to a page with an AI summary clicked a link in it](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/). Even established brands are often absent: [26% of 75,000 brands had no AI Overview mentions](https://ahrefs.com/blog/ai-overview-brand-correlation/). For a new tool, expect branded prompts to work once you are indexed, category prompts to name you only where a cited third-party page lists you, and agent defaults to stay put until models retrain (inference). Judge the channel by branded search, direct traffic and installs with an "AI assistant" option in your "how did you hear about us" question, not by referral clicks. See [metrics and KPIs](../../08-measurement/01-metrics-and-kpis.md) and [analytics and attribution](../../08-measurement/02-analytics-attribution-and-tooling.md).

### Monitoring tools and prices

Prices as displayed on 2026-11-28; they change often, and currency varies by location.

| Tool | What you get | Price |
|---|---|---|
| Prompt panel in a spreadsheet | Answer share, citations, accuracy for your own prompts | $0 |
| Server or CDN logs | Fetches by AI user agent and page | $0 |
| [Bing Webmaster Tools, AI Performance](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) | Citations, cited pages and grounding queries across Copilot and Bing AI summaries | Free (public preview since 2026-02-10) |
| Google Search Console | AI Overview and AI Mode appearances are [included in overall Search traffic](https://developers.google.com/search/docs/appearance/ai-features), not broken out on that page | Free |
| [Otterly.AI](https://otterly.ai/pricing) | Prompt tracking by credits; Lite covers [16 prompts on 4 engines](https://help.otterly.ai/pricing-of-otterlyai) | Lite €29, Standard €189, Premium €489 a month; 15% off annually |
| [Ahrefs](https://ahrefs.com/pricing) | Brand Radar AI research database plus own-prompt tracking | Brand Radar AI from $199 a month; prompt packages $50 a month (for example 80 prompts daily on 1 platform) and $100 (100 prompts daily on 2 platforms) |
| [Semrush AI Visibility Toolkit](https://www.semrush.com/pricing/ai/) | 25 custom prompts tracked daily across ChatGPT, Google AI, Gemini and Perplexity; AI-readiness site audit | $99 a month per domain, as shown with annual billing |
| [Peec AI](https://peec.ai/pricing) | Daily tracking on 3 chosen models | Starter $95 (50 prompts), Pro $245 (150), Advanced $495 (350) a month; Enterprise custom |
| [Profound](https://www.tryprofound.com/pricing) | Enterprise tracking on up to 10 answer engines | Custom only; its $399 Starter and $499 Growth plans were retired in September 2026 |

Every tracker samples prompts that you or the vendor chose, and answers are non-deterministic and personalised. Read the numbers as trends.

## Mistakes that kill it

- **Blocking by accident:** a default firewall rule, a blanket `Disallow`, or `nosnippet` on docs.
- **Client-side-only docs** that return an empty shell to bots that do not run JavaScript.
- **Treating `llms.txt` as an SEO signal** and stopping there.
- **Keyword stuffing and rewriting for the model:** no gain in the GEO paper, negative in C-SEO Bench.
- **Hidden text or instructions aimed at models** (prompt injection in pages or files). It is deceptive, it violates search spam policies, and it destroys trust when found. Do not do it.
- **Astroturfing:** seeded Reddit threads, fake reviews, sock-puppet answers, an undisclosed Wikipedia article about yourself. These break platform rules and, for paid endorsements, disclosure law (not legal advice; see [ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)). The clean alternative is disclosed participation and earned coverage.
- **Inconsistent naming:** three taglines and two category words teach a model nothing.
- **An MCP server with dozens of vague tools,** which agents will not choose correctly.
- **Measuring once,** then quoting a screenshot for a year.
- **Neglecting ordinary search,** the best-evidenced lever in this file: see [SEO and content marketing](../amplification/seo-and-content-marketing.md).

## Advanced / Tier M–L tactics

- **Publish the data others must cite.** An annual benchmark or dataset in your category earns the third-party mentions that correlate with visibility, and gives every answer a statistic to quote.
- **Cover the fan-out.** List the 30–50 sub-questions behind your category prompt and give each a short, dated page or section. Bing's "grounding queries" report shows the real phrases used to retrieve you.
- **Win stacks, not categories.** Ship first-class guides, templates and examples for each framework and language, because repository context changes the agent's pick.
- **Run your own agent benchmark quarterly** across at least three coding agents, and publish the method. Open, replicable results beat a vendor leaderboard.
- **Offer an official skill and a remote MCP server** with OAuth, then submit to the ChatGPT plugin and Claude connector directories. Budget for review time and for breakage while the registry is in preview.
- **Co-market integrations** so that partners' docs describe you: see [partnerships and integrations](../amplification/partnerships-integrations-and-comarketing.md).
- **Decide your training policy deliberately.** Open docs: allow. Paid content: block training, allow search, and track the IETF preference signal.

## Risks and unknowns

- **Volatility.** Citation patterns change without notice; Reddit's share of ChatGPT answers fell from about 60% to about 10% in weeks ([Semrush](https://www.semrush.com/blog/most-cited-domains-ai/)).
- **Vendor-shaped evidence.** Most public data comes from companies selling AI-visibility or growth services. The peer-reviewed and preprint studies are lab benchmarks on older systems. Nobody outside the engines knows the ranking functions.
- **Zero-sum tactics.** [C-SEO Bench](https://arxiv.org/abs/2506.11097) found that gains shrink as adoption rises; an edge from formatting is temporary.
- **Zero-click answers.** Being cited rarely sends a visit, so the channel builds awareness more than traffic.
- **Hallucinated packages.** In 576,000 code samples, [5.2% of packages recommended by commercial models and 21.7% by open-source models did not exist](https://arxiv.org/abs/2406.10279), with 205,474 unique invented names. Attackers can register such names. Claim your name and obvious variants on every registry, and say in your docs which package is official.
- **Wrong answers about you.** Models may misstate pricing, licence or features. You can only fix the sources and wait.
- **Incumbent bias and build-not-buy.** Agents favour what was popular in their training data and often write the feature themselves; a better new tool can stay invisible to defaults for a model generation.
- **Preview infrastructure.** The MCP Registry may reset data; directories merge, pause or close (Smithery and PulseMCP both changed status in 2026).
- **Policy drift.** Crawler tokens, opt-out signals, CDN defaults and ad products all changed during 2025–2026. Re-verify this file's tables before relying on them.
- **Unknowns.** How each engine weighs sources; how much any public page influences the next model's memory; whether `llms.txt` v2 link relations will be adopted by search products; how ads inside answers will interact with organic mentions.

## Related

- [Channel map and prioritisation](../00-channel-map-and-prioritization.md)
- [SEO and content marketing](../amplification/seo-and-content-marketing.md)
- [Package registries and marketplaces](./package-registries-and-marketplaces.md)
- [GitHub discovery and trending](./github-discovery-and-trending.md)
- [Awesome lists and curated collections](./awesome-lists-and-curated-collections.md)
- [Developer newsletters](./developer-newsletters.md)
- [Developer blogging platforms](./developer-blogging-platforms.md)
- [Reddit](../launch-platforms/reddit.md) · [Hacker News](../launch-platforms/hacker-news.md) · [YouTube](../social/youtube.md) · [LinkedIn](../social/linkedin.md)
- [Docs, quickstart and onboarding](../../03-assets/04-docs-quickstart-and-onboarding.md) · [GitHub repo and README](../../03-assets/03-github-repo-and-readme.md) · [Website and landing page](../../03-assets/01-website-and-landing-page.md)
- [Partnerships, integrations and co-marketing](../amplification/partnerships-integrations-and-comarketing.md) · [Paid advertising and sponsorships](../amplification/paid-advertising-and-sponsorships.md)
- [Metrics and KPIs](../../08-measurement/01-metrics-and-kpis.md) · [Analytics, attribution and tooling](../../08-measurement/02-analytics-attribution-and-tooling.md)
- [AI product, model or agent scenario](../../09-scenarios/04-ai-product-model-or-agent.md) · [Solo developer open-source tool scenario](../../09-scenarios/01-solo-developer-open-source-tool.md)
- [Ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources

- [GEO: Generative Engine Optimization (Aggarwal et al., arXiv abstract)](https://arxiv.org/abs/2311.09735) — the GEO paper, "up to 40%" headline claim, KDD 2024
- [GEO: Generative Engine Optimization (full text, v3)](https://arxiv.org/html/2311.09735v3) — nine methods, 10,000-query GEO-bench, 30–40% and +41%/+28% results, keyword stuffing, Perplexity 37%, simulated-engine setup, five samples per query
- [C-SEO Bench: Does Conversational SEO Work? (Puerto et al.)](https://arxiv.org/abs/2506.11097) — most methods ineffective, traditional ranking more effective, gains fall with adoption
- [Generative Engine Optimization: How to Dominate AI Search (Chen et al.)](https://arxiv.org/abs/2509.08919) — earned-media bias, differences between engines
- [A Study of LLMs' Preferences for Libraries and Programming Languages (Twist et al.)](https://arxiv.org/abs/2503.17181) — Python 58%, Rust not used, NumPy overuse
- [We Have a Package for You! (Spracklen et al.)](https://arxiv.org/abs/2406.10279) — package hallucination rates and counts
- [Google Search Central: AI features and your website](https://developers.google.com/search/docs/appearance/ai-features) — no additional requirements, eligibility, query fan-out, no new machine-readable files, Search Console counting
- [Google Search Central: generative AI controls](https://developers.google.com/search/docs/fundamentals/gen-ai-controls) — grounding versus training, Google-Extended, snippet controls, Search generative AI control, training-preference signal in early 2027
- [Google: common crawlers](https://developers.google.com/crawling/docs/crawlers-fetchers/google-common-crawlers) — Google-Extended has no separate user agent
- [Google Search Central blog: succeeding in AI search (May 2025)](https://developers.google.com/search/blog/2025/05/succeeding-in-ai-search) — "unique, non-commodity content", technical access, preview controls
- [OpenAI: overview of crawlers](https://developers.openai.com/api/docs/bots) — OAI-SearchBot, GPTBot, ChatGPT-User, OAI-AdsBot, 24-hour delay
- [OpenAI Help: searching the web with ChatGPT](https://help.openai.com/en/articles/9237897-searching-the-web-with-chatgpt) — query rewriting, search providers, memory in search
- [Anthropic: crawler article](https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler) — ClaudeBot, Claude-User, Claude-SearchBot, robots.txt, Crawl-delay, training-preference signal from 2026-10-30
- [Perplexity: crawlers](https://docs.perplexity.ai/docs/resources/perplexity-crawlers) — PerplexityBot, Perplexity-User, robots.txt behaviour, 24-hour delay
- [IETF AI Preferences working group](https://datatracker.ietf.org/wg/aipref/about/) — charter for the preference-signal standard
- [Bing Webmaster blog: AI Performance public preview](https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/) — free citation reporting, grounding queries
- [Ahrefs: 76% of AI Overview citations pull from the top 10](https://ahrefs.com/blog/search-rankings-ai-citations/) — overlap of rankings and citations
- [Ahrefs: AI Overview brand visibility factors (75K brands)](https://ahrefs.com/blog/ai-overview-brand-correlation/) — mention and backlink correlations, 26% with zero mentions
- [Ahrefs: most-cited domains in AI Overviews](https://ahrefs.com/blog/most-cited-domains-ai-overviews/) — November 2026 mention shares
- [Ahrefs: 97% of llms.txt files never get read](https://ahrefs.com/blog/llmstxt-study/) — adoption, request logs, which bots fetch the file
- [Ahrefs: what is llms.txt](https://ahrefs.com/blog/what-is-llms-txt/) — background on provider support
- [Semrush: most-cited domains in AI](https://www.semrush.com/blog/most-cited-domains-ai/) — 230K prompts, Reddit and Wikipedia volatility, LinkedIn in AI Mode
- [Profound: AI platform citation patterns](https://www.tryprofound.com/blog/ai-platform-citation-patterns) — citation shares by engine across 680M citations
- [Pew Research Center: clicks when an AI summary appears](https://www.pewresearch.org/short-reads/2025/07/22/google-users-are-less-likely-to-click-on-links-when-an-ai-summary-appears-in-the-results/) — click rates and most-cited sources
- [SE Ranking: does llms.txt affect AI visibility](https://seranking.com/blog/llms-txt/) — 10.13% adoption, no correlation with citations
- [Search Engine Journal: Mueller on llms.txt and differentiation](https://www.searchenginejournal.com/googles-mueller-says-llms-txt-cant-help-llms-differentiate-sites/579304/) — Mueller's quotes
- [Search Engine Journal: 97% of llms.txt files got no requests](https://www.searchenginejournal.com/97-of-llms-txt-files-got-no-requests-ahrefs-data-shows/579478/) — bot breakdown, "temporary crutch" quote
- [llms.txt specification, v2](https://llmstxt.org/) — format, purpose, Lighthouse audit, labs publishing files
- [llms.txt changes](https://llmstxt.org/changes.html) — September 2024 origin, v2 in August 2026
- [OpenAI developers llms.txt](https://developers.openai.com/llms.txt) · [Claude platform llms.txt](https://platform.claude.com/llms.txt) · [Gemini API llms.txt](https://aistudio.google.com/llms.txt) — first-hand check that the labs publish the file
- [Mintlify: llms.txt](https://www.mintlify.com/docs/ai/llmstxt) — automatic generation
- [Vercel and MERJ: the rise of the AI crawler](https://vercel.com/blog/the-rise-of-the-ai-crawler) — AI crawlers and JavaScript rendering
- [Cloudflare: Markdown for Agents](https://blog.cloudflare.com/markdown-for-agents/) — Accept header, token reduction
- [Cloudflare: Content Independence Day](https://blog.cloudflare.com/content-independence-day-no-ai-crawl-without-compensation/) — default blocking of AI crawlers
- [Cloudflare: introducing pay per crawl](https://blog.cloudflare.com/introducing-pay-per-crawl/) — paid crawler access beta
- [Amplifying: What Claude Code Actually Chooses](https://amplifying.ai/research/claude-code-picks) — 2,430 runs, build-versus-buy, default picks, recency
- [Armature: which tools coding agents install](https://armature.tech/blog/which-tools-coding-agents-install) — 16,893 sessions, search behaviour, repository context, Vercel quote
- [Upstash: introducing Context7](https://upstash.com/blog/context7-llmtxt-cursor) — what Context7 is, launch date
- [Context7: adding libraries](https://context7.com/docs/adding-libraries) — how to add, configure, claim and refresh a library
- [GitHub MCP Registry: Context7 listing](https://github.com/mcp/io.github.upstash/context7) — listing and count
- [AGENTS.md](https://agents.md/) — format, adoption, stewardship
- [Agent Skills overview](https://agentskills.io/home) — SKILL.md and progressive loading
- [MCP blog: introducing the MCP Registry](https://blog.modelcontextprotocol.io/posts/2025-09-08-mcp-registry-preview/) — preview launch, purpose, moderation
- [MCP Registry: about](https://modelcontextprotocol.io/registry/about) — preview status, backers, metadata-only design, aggregators
- [MCP Registry: quickstart](https://modelcontextprotocol.io/registry/quickstart) — publishing steps and CLI
- [MCP Registry: package types](https://modelcontextprotocol.io/registry/package-types) — supported registries and ownership checks
- [MCP Registry repository](https://github.com/modelcontextprotocol/registry) — publishing is not by pull request; authentication methods
- [GitHub blog: GitHub MCP Registry](https://github.blog/ai-and-ml/github-copilot/meet-the-github-mcp-registry-the-fastest-way-to-discover-mcp-servers/) — sorting and self-publication flow
- [OpenAI: upload and submit your plugin](https://developers.openai.com/plugins/deploy/submission) — plugin directory for ChatGPT and Codex
- [Anthropic Connectors Directory FAQ](https://support.claude.com/en/articles/11596036-anthropic-connectors-directory-faq) — directory exists; guide moved to developer docs
- [Glama MCP servers](https://glama.ai/mcp/servers) · [PulseMCP](https://www.pulsemcp.com/servers) · [mcp.so](https://mcp.so/) · [Smithery](https://www.smithery.ai/) — third-party directory status on 2026-11-28
- [Anthropic: writing effective tools for agents](https://www.anthropic.com/research/writing-tools-for-agents) — tool design principles
- [OpenAI and Reddit partnership](https://openai.com/index/openai-and-reddit-partnership/) — access to Reddit's Data API
- [Stack Overflow and OpenAI partnership](https://stackoverflow.co/company/press/archive/openai-partnership) — OverflowAPI
- [Mozilla Foundation: Training Data for the Price of a Sandwich](https://www.mozillafoundation.org/en/research/library/generative-ai-training-data/common-crawl/) — Common Crawl's role in LLM training
- [Common Crawl: CCBot](https://commoncrawl.org/ccbot) — crawler token and opt-out
- [Wikipedia: Conflict of interest](https://en.wikipedia.org/wiki/Wikipedia:Conflict_of_interest) — COI and paid-editing rules
- [Otterly.AI pricing](https://otterly.ai/pricing) · [Otterly.AI plan details](https://help.otterly.ai/pricing-of-otterlyai) — prices and credits
- [Ahrefs pricing](https://ahrefs.com/pricing) — Brand Radar AI and prompt packages
- [Semrush AI Visibility Toolkit pricing](https://www.semrush.com/pricing/ai/) — price and inclusions
- [Peec AI pricing](https://peec.ai/pricing) — plans and prompt limits
- [Profound pricing](https://www.tryprofound.com/pricing) — enterprise-only pricing, retired plans
