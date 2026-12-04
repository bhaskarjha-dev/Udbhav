# Scenario: AI Product, Model or Agent

> **Phase:** P0–P4 · **Outcomes:** O1, O2, O9, O7, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- AI launches are judged in minutes by people who try them. **A live demo or playground that works without sign-up** is the single highest-leverage asset; a video alone invites "cherry-picked" accusations `(heuristic)`.
- Pick your shape: **AI app** (Product Hunt, X, short-form video, AI newsletters), **open model** (Hugging Face Hub, model card, paper or technical report, benchmarks, local-inference ecosystem), **API or agent/tool** (docs, quickstart, SDKs, MCP server, integrations, coding-agent discoverability).
- Benchmarks persuade only when they are **reproducible, contamination-aware and compared fairly**. Publish your evaluation code and settings; use human-preference arenas and independent evaluators as supporting evidence, not as the whole story.
- **Going viral costs money.** Inference is a marginal cost per use. Set rate limits, spending caps, queueing and a degraded mode before T0, and decide in advance what you do at 10× and 100× expected load.
- **Safety and trust are part of the launch message**, not a footnote: state what the system is for, its known limits, data handling, evaluation results for misuse, and a reporting channel. Overclaiming ("AGI", "replaces engineers") is the fastest way to lose the expert audience.
- Agent ecosystems are a compounding channel: an **MCP server**, clean API docs in Markdown, and listings where agents and developers look make your tool selectable by other people's agents ([AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).
- Honest odds: the AI news cycle is saturated; most launches get a day of attention. Durable adoption comes from a real capability edge, low TTFV, and integrations.

## Who this is for and what winning looks like

Anyone releasing an AI-native thing: a consumer or prosumer AI app, a vertical AI SaaS, an open-weights model or dataset, a hosted model API, an agent, or a tool built for agents. Tiers range from a solo developer with a fine-tune (Tier S) to a lab with a research team (Tier L).

| Rank | Outcome | Why |
|---|---|---|
| 1 | O2 Adoption | Usage is the only proof that survives the hype cycle |
| 2 | O1 Attention | AI audiences are huge but distracted; attention must be converted the same day |
| 3 | O9 Ecosystem position | Being the model, tool or server others build on compounds |
| 4 | O7 Reputation | For labs and researchers, credibility decides whether the next release is taken seriously |
| 5 | O10 Discoverability | AI answer engines and coding agents increasingly choose tools |
| 6 | O4 Revenue | Essential for apps and APIs; must cover inference cost |
| 7 | O5 Investment | Relevant for startups; see [VC-backed startup](03-vc-backed-startup.md) |
| 8 | O8 Community | Fine-tuners, prompt sharers, plugin authors |
| 9 | O6 Media | Tech press covers AI heavily but favours big names and controversy |
| 10 | O3 Advocacy | Arrives naturally when outputs are shareable |

Weight the ranking by shape: an open model ranks O9 and O7 higher; an AI app ranks O4 higher.

## Launch Equation diagnosis

| Term | Usual AI state | Fix |
|---|---|---|
| Product truth | **Common bottleneck:** impressive demo, unreliable in real use; or a thin wrapper over a frontier model with no defensible edge | Evaluate on real user tasks, not curated ones; find the workflow where you are clearly better |
| Reach | Easy to get a burst, hard to stand out among daily releases | A demo clip that shows something surprising in under 20 seconds |
| Resonance | "AI-powered" copy that says nothing | Lead with the job done and one hard number from a fair comparison |
| Conversion | Waitlists, sign-up walls, GPU queues | Public playground; free credits; one-line API call; downloadable weights |
| Retention | High novelty churn | Fit into an existing workflow (IDE, browser, Slack, API) |
| Referral | Shareable outputs exist but are not linked back | Share buttons on outputs, watermark or "made with" link where users accept it |

## Channel stack

| Priority | Channel | Best for shape | Notes |
|---|---|---|---|
| Must | Live demo or playground ([launch video and demos](../03-assets/02-launch-video-and-demos.md)) | All | Hugging Face Spaces, your own site, or a hosted notebook; no login for the first try where cost allows |
| Must | [X/Twitter](../04-channels/social/x-twitter.md) | All | The AI research and builder conversation still concentrates there `(heuristic)`; native video; thread with results and limits |
| Must | [Hugging Face Hub and model hubs](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) | Open models, datasets | Model card with intended use, limits, evaluation, licence; weights in standard formats; ready-made quantised versions widen reach to local users |
| Must | [Docs and quickstart](../03-assets/04-docs-quickstart-and-onboarding.md) | API, agent tools | Copy-paste request in curl, Python and TypeScript; pricing and rate limits on one page |
| Must | [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) | API, tools | Markdown docs, registries, MCP server where it fits |
| Should | Paper or technical report (arXiv) | Models, research | See [research breakthrough or paper](05-research-breakthrough-or-paper.md); paper aggregators and researcher accounts amplify |
| Should | [GitHub](../04-channels/developer-ecosystem/github-discovery-and-trending.md) with [a strong README](../03-assets/03-github-repo-and-readme.md) | Open source, agents, SDKs | Inference code, eval code, examples |
| Should | [Hacker News](../04-channels/launch-platforms/hacker-news.md) | Technical and open releases | Expect scepticism about benchmarks and openness; answer with specifics |
| Should | [Reddit](../04-channels/launch-platforms/reddit.md) | Open models | Local-inference and ML subreddits value weights, licences and real hardware numbers; follow each subreddit's rules |
| Should | [Product Hunt](../04-channels/launch-platforms/product-hunt.md) | AI apps | AI tools are a large share of PH launches, so differentiation matters |
| Should | [Newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) | All | AI newsletters and curators cover launches with clear proof; pitch after the ignition with results |
| Could | [YouTube](../04-channels/social/youtube.md) and [short-form video](../04-channels/social/short-form-video.md) | Apps | AI explainer creators; demos that look magical in 30 seconds |
| Could | [Discord communities](../04-channels/social/discord-slack-telegram-communities.md) | Apps, models | Your own server for power users and prompt sharing |
| Could | [Press](../04-channels/amplification/press-and-media-relations.md) | Tier L, or a genuinely novel capability | Embargoed briefings with a working demo |

### Benchmarks and leaderboards: what counts

Credible evidence, roughly in order of persuasiveness `(heuristic)`:

1. **Your own evaluation on realistic tasks**, with code, prompts, sampling settings and the baseline versions published so anyone can rerun it.
2. **Established public benchmarks reported with care**: name the exact version and split, the number of shots, whether you used tools, and check for contamination. Suites in wide use for different jobs include SWE-bench (Verified) for coding agents, MMLU-Pro and GPQA for knowledge and reasoning, and others; widely cited older benchmarks such as the original MMLU and HumanEval are near saturation and persuade less.
3. **Human-preference arenas** such as LMArena (formerly LMSYS Chatbot Arena), which rank models from blind pairwise votes. Useful, but style and length affect votes, and there have been public disputes about pre-release testing on such arenas.
4. **Independent evaluators and aggregators** (for example Artificial Analysis for quality, speed and price comparisons, and Epoch AI's benchmarking). Getting listed by a third party is stronger than your own chart.

Hugging Face's Open LLM Leaderboard was a common target for open models but was retired in 2025 to my knowledge; check before citing it. Verify which leaderboards are current and maintained before you aim for one.

Rules: compare against the current best versions of competitors, not last year's; show where you lose; never train on test sets; label any number you cannot reproduce.

## Timeline

| When | Do |
|---|---|
| T-90 to T-60 | Decide shape and primary outcome. Run evaluations on real tasks. Draft the model card or system card: intended use, limits, evaluation, safety testing, data handling. Model the cost per user action. |
| T-60 to T-30 | Private alpha with 20–50 practitioners, including sceptics. Red-team for misuse and embarrassing failures (prompt injection, jailbreaks, harmful outputs, data leakage). Build the playground with rate limits and a spend cap. |
| T-30 to T-14 | Write the technical post or report; prepare the demo video showing unedited runs; prepare the eval repo. Pre-brief a few trusted researchers, creators or newsletter writers with access (no paid praise; disclose any compensation). |
| T-14 to T-1 | Load test inference at 10× expected peak. Prepare the queue page and the degraded mode. Upload weights privately to the hub and test downloads and quantised variants. Set up the MCP server and test it in at least two clients. Readiness: [scorecard](../12-checklists/launch-readiness-scorecard.md). |
| T0 | Sequence below. |
| T+1 to T+7 | Publish answers to the top criticisms; fix failure cases users post; post a "what people built" roundup. Watch spend hourly. |
| T+8 to T+30 | Newsletter and podcast round; integration partners; a follow-up post with reproducible community evaluations. |
| T+31 to T+90 | Ship improvements as a cadence of smaller launches (new size, new modality, new integration); get listed in third-party evaluations; publish a usage retrospective. |

## Launch-day sequence

1. **Before announcing**, make everything public at once: weights or API live, demo up, docs live, paper or report posted, eval repo public. A launch where the link 404s or the waitlist is the product loses the first hour.
2. **Announcement post** on your main channel (X thread or blog) with: one-sentence claim, 20-second demo clip, the key fair comparison, links to try it, explicit limits, licence or pricing.
3. **Hub and repo** posts: model card complete; README with a three-line quickstart.
4. **Community posts** in the rooms suited to your shape (HN, relevant subreddits, PH for apps), each written for that room ([launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)).
5. **Monitor three dashboards**: errors and latency, cost per hour against your cap, and the conversation (replies, quote posts, threads). Assign one person to each if you can.
6. **Respond to criticism with data**: rerun a disputed example publicly; acknowledge failures quickly.
7. **If capacity breaks**: switch to queue or reduced limits, post a status note with an honest estimate, and keep a free path (smaller model, cached examples) working.

## Budget by tier

| Item | Tier S | Tier M | Tier L |
|---|---|---|---|
| Demo hosting | Free community hosting (e.g. Hugging Face Spaces free hardware) or a hard-capped paid endpoint | Dedicated GPU endpoints with autoscaling caps | Reserved capacity |
| Inference reserve for virality | Set a hard monthly cap you can afford to lose entirely | Several weeks of 10× usage budgeted | Capacity plan with providers |
| Evaluation | Your time, open benchmarks | Contractors for human evaluation | Internal eval team, external red-teamers |
| Content | Screen-recorded demo | Edited video | Full launch video, press kit |
| Credits | Apply to cloud and AI provider startup programmes ([accelerators and credits](../07-monetization-and-funding/04-accelerators-programs-and-credits.md)) | Same | Negotiated |

### The cost and capacity risk of going viral

Every request costs you inference; a viral day can produce a bill larger than a month's revenue, or an outage that becomes the story. Before T0:

- **Estimate cost per action** (tokens or GPU-seconds × price) and multiply by plausible peaks.
- **Hard spending limits** on every provider account, plus alerts at 50% and 80%.
- **Per-user and per-IP rate limits**, sign-in after a free taste, and abuse detection (scripted scraping of free endpoints is common).
- **Degraded modes**: a smaller model, shorter outputs, cached examples, a waitlist that captures email.
- **Price above cost** for paid plans; unlimited plans on usage-priced inference are a known trap `(heuristic)`.
- **Pre-agree with providers** on quota increases if you depend on a third-party model API, since rate limits there cap your growth.

## Monetization and funding path

See [monetization models](../07-monetization-and-funding/01-monetization-models.md).

- **AI apps:** subscriptions with usage limits, or credits. Free tier sized to show value but capped on cost.
- **APIs:** usage-based pricing per token, request or minute, with free credits for first use; publish prices and rate limits clearly.
- **Open models:** reputation, ecosystem position and hosted inference or fine-tuning services; enterprise support; dual licensing. Choose the licence deliberately (permissive open source, open weights with use restrictions, or research-only) and say plainly which it is; "open" claims are scrutinised.
- **Agents and agent tools:** per-seat for products; per-call for tools invoked by agents; marketplace listings where they exist.
- **Funding:** AI startups attract investor attention, but a launch with usage numbers matters more than a demo ([fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)). Not legal or financial advice, including on licences and model-provider terms.

### Safety and trust communication

Publish with the launch, scaled to the system's risk:

- **Model card or system card**: intended uses, out-of-scope uses, training data summary, evaluation results, known failure modes, safety testing performed.
- **Data handling**: whether user inputs are stored, for how long, and whether they train models. Ambiguity here blocks business adoption.
- **Agent permissions**: what actions the agent can take, what needs confirmation, how to undo; prompt-injection risk stated honestly.
- **Reporting channel** for misuse and vulnerabilities.
- **Regulation**: rules such as the EU AI Act impose obligations on some AI systems and general-purpose models; check whether yours is in scope with a qualified adviser (not legal advice).

## Agent ecosystems and MCP

The Model Context Protocol (MCP), introduced by Anthropic in late 2024 and since supported by many AI clients and IDEs, lets a tool expose functions, resources and prompts that any compatible agent can call. For an API or developer tool, an MCP server is a distribution channel: users add it once and their agent can use you.

1. Build a small, well-described MCP server: few tools, clear names and descriptions (the agent chooses tools from these descriptions), safe defaults, scoped auth.
2. Publish it on your package registry (npm or PyPI) and in the official MCP registry and community server lists; check which listings are current ([awesome lists and curated collections](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md), [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).
3. Provide one-click or one-line install instructions for the main clients and test each one.
4. Ship fetchable Markdown docs and keep them in documentation indexes coding agents use (the AI discovery file covers Context7 and `llms.txt`, and notes `llms.txt` is not a demonstrated ranking signal).
5. Treat other protocols and app stores inside AI assistants (for example assistant app or plugin directories) the same way, after checking their current submission rules.

## Metrics and honest expectations

| Metric | What to watch |
|---|---|
| Activation | Share of visitors who complete a first successful run |
| Repeat use | Week-2 and week-4 return rate, the novelty-churn test |
| Cost | Inference cost per active user and per paying user; gross margin |
| Open models | Downloads, derivative fine-tunes and quantisations, likes on the hub, GitHub stars on inference code |
| API | Keys created, keys making calls after 7 days, calls per key |
| Agent tools | MCP installs, tool calls, appearance in agent recommendations ([AI discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) measurement method) |
| Reputation | Independent replications, inclusion in third-party evaluations |

Expectations `(heuristic)`: a large spike on day one, then a steep drop as curiosity fades; the retained base is what matters. Open models from unknown creators gain traction mostly when they lead a size or task class, and derivative work by others is the strongest signal. Compare with [AI launch case studies](../10-case-studies/03-ai-launches.md), which describe sourced examples.

## Pitfalls specific to this scenario

- **Cherry-picked or edited demos.** Discovery of staging destroys trust; label any edited footage and show unedited runs.
- **Benchmark gaming and stale comparisons.** Experts check versions and settings within hours.
- **Waitlist-only launch** when competitors are usable today.
- **Unbounded free inference** and no spend cap.
- **Ambiguous "open source"** for weights with restrictive licences.
- **Ignoring safety until someone posts a jailbreak** on launch day.
- **Thin wrapper risk**: a frontier lab ships your feature natively. Defend with workflow fit, data, distribution and integrations.
- **Undisclosed paid creator posts**, common in AI promotion and against platform rules and advertising law ([ethics and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- **Depending on one provider's model** without a fallback; price or policy changes can break your product.

## Worked example

**Fictional.** *Tidelens* is a fictional two-person team releasing a 3-billion-parameter open-weights model fine-tuned to read and summarise insurance and logistics documents, plus a hosted API and an MCP server.

- **T-75.** They build an evaluation set of 600 real, permission-cleared documents with human reference answers, and compare against two current open models of similar size and one frontier API, with all prompts and settings in a public repo.
- **T-40.** Alpha with 30 operations analysts; red-team finds the model invents policy numbers on blurry scans. They add a "low confidence" flag and state the limit in the model card.
- **T-10.** Cost model: $0.0009 per page on their endpoint (fictional). Hard cap of $3,000 for launch month; free demo limited to 20 pages per IP per day; quantised GGUF versions prepared for local users.
- **T0.** Weights (Apache-2.0) on the Hugging Face Hub, a Space demo, technical report on arXiv, eval repo on GitHub, API docs with curl/Python examples, MCP server on npm and in the MCP registry. Thread on X with a 15-second clip and a table that shows where they lose to the frontier API. Show HN plus a post in a local-inference subreddit.
- **Results (fictional).** 14,000 Space runs and 9,000 downloads in week one; spend hit 70% of cap on day two, so the free limit dropped to 10 pages and a message explained why. HN commenters questioned the eval; the team reran two disputed cases publicly, which became the most-shared post.
- **T+90.** Four community fine-tunes, an independent evaluator includes the model in its document-understanding comparison, 120 API keys making weekly calls, and two logistics firms on paid support. The next launch is a 7B version with tables.

## Related

- [Solo developer open-source tool](01-solo-developer-open-source-tool.md) · [Indie SaaS](02-indie-saas-or-bootstrapped-product.md) · [VC-backed startup](03-vc-backed-startup.md) · [Research breakthrough or paper](05-research-breakthrough-or-paper.md)
- [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) · [Package registries and marketplaces](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md) · [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) · [Hacker News](../04-channels/launch-platforms/hacker-news.md)
- [AI launch case studies](../10-case-studies/03-ai-launches.md) · [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md) · [Launch-day checklist](../12-checklists/launch-day-checklist.md)

## Sources and verification

Written from the author's knowledge without web verification on 2026-12-03. It relies on these repository files: [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) (AI search, coding agents, Context7, `llms.txt`), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [AI launch case studies](../10-case-studies/03-ai-launches.md) and the [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md). Official sites named: [Hugging Face](https://huggingface.co/), [arXiv](https://arxiv.org/), [Model Context Protocol](https://modelcontextprotocol.io/), [LMArena](https://lmarena.ai/), [Artificial Analysis](https://artificialanalysis.ai/), [Epoch AI](https://epoch.ai/), [SWE-bench](https://www.swebench.com/). Figures in the worked example are fictional.

**Verify before relying on this:**

- That the Hugging Face Open LLM Leaderboard was retired (2025) and which leaderboards are currently maintained: [huggingface.co](https://huggingface.co/).
- LMArena's current name, methodology (style control) and pre-release testing policy: [lmarena.ai](https://lmarena.ai/).
- Current status of SWE-bench Verified and which benchmarks are considered saturated: [swebench.com](https://www.swebench.com/) and [Epoch AI](https://epoch.ai/).
- MCP's origin (Anthropic, late 2024), current spec and the official MCP registry's submission process: [modelcontextprotocol.io](https://modelcontextprotocol.io/).
- Free hardware limits on Hugging Face Spaces: Hugging Face Spaces documentation on [huggingface.co](https://huggingface.co/).
- Scope and obligations of the EU AI Act for general-purpose models and AI systems: the European Commission's official AI Act pages.
- Artificial Analysis's inclusion criteria for third-party evaluation: [artificialanalysis.ai](https://artificialanalysis.ai/).
