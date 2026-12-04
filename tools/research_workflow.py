# Resume the paused web research for the Udbhav (The Ultimate Launch) knowledge base.
#
# This is a script for the agent harness's `run_workflow` tool, not for plain Python. It starts one research
# agent per work package (see 14-future-research/01-research-work-packages.md). Each agent researches its
# files on the web, rewrites them with sources and marks them "Last researched".
#
#   run_workflow(ScriptPath="<repository>/tools/research_workflow.py",
#                Args={"only": ["K2b", "F2a"], "max_parallel": 6})
#
# Args (all optional):
#   only          workflow tasks to run (the "Workflow task" of each package); default: every task with work left
#   max_parallel  agents running at once (default 6)
#   root          repository root (default: the first workspace)
#   log_dir       where progress.log is written (default: a folder in the system temp directory)
#
# A file is skipped once its header says "Last researched", so the script can be run again after an
# interruption. After a batch, run from the repository root:
#   python3 tools/check_kb.py && python3 tools/build_sources.py && python3 tools/build_research_status.py
import asyncio
import json
import os
import tempfile
import time

try:
    from advanced import with_timeout
except Exception:
    async def with_timeout(awaitable, seconds):
        return await awaitable

try:
    ARGS = dict(args)
except Exception:
    ARGS = {}

try:
    _WORKSPACES = tuple(WORKSPACES)
except NameError:
    _WORKSPACES = ()

ROOT = ARGS.get("root") or (_WORKSPACES[0] if _WORKSPACES else os.getcwd())
LOG_DIR = ARGS.get("log_dir") or os.path.join(tempfile.gettempdir(), "udbhav-research")
TODAY = time.strftime("%Y-%m-%d")
MAX_PARALLEL = int(ARGS.get("max_parallel") or 6)
ONLY = set(ARGS.get("only") or [])

with open(os.path.join(ROOT, "STRUCTURE.md"), encoding="utf-8") as _f:
    _lines = _f.read().split("\n")
_sec7 = next(i for i, l in enumerate(_lines, 1) if l.startswith("## 7."))
_sec8 = next((i for i, l in enumerate(_lines, 1) if l.startswith("## 8.")), len(_lines) + 2)
CORE_END = _sec7 + 3
_heads = [(i, l.split()[2]) for i, l in enumerate(_lines, 1) if l.startswith("### Slice ")]
SCOPE = {}
for _n, (_start, _key) in enumerate(_heads):
    _end = _heads[_n + 1][0] - 1 if _n + 1 < len(_heads) else len(_lines)
    SCOPE[_key] = (_start, min(_end, _sec8 - 2))

SCHEMA = {
    "type": "object",
    "properties": {
        "files": {"type": "array", "items": {"type": "string"}},
        "checker": {"type": "string"},
        "unverified": {"type": "string"},
        "notes": {"type": "string"},
    },
    "required": ["files", "checker", "unverified", "notes"],
}

# ---- Work packages: one task per researcher. Tasks whose files already say "Last researched" are skipped. -------

TASKS = []


def task(tid, scope, role, files, notes, dep=False, stage=1, timeout=5400):
    TASKS.append({"id": tid, "scope": scope, "role": role, "files": files, "notes": " ".join(notes.split()),
                  "dep": dep, "stage": stage, "timeout": timeout})


LP = "04-channels/launch-platforms/"
SO = "04-channels/social/"
DE = "04-channels/developer-ecosystem/"
AM = "04-channels/amplification/"
CANON = "Canonical: every other file defers to yours on these topics, so accuracy beats volume. "
SCEN = ("Follow the scenario skeleton at 2,500-4,000 words per file, each with a short worked example invented for that "
        "domain and labelled fictional; verify domain mechanics from primary sources. ")
CASES = ("Write 8-12 cases per file following the case-study skeleton, each mapped to the Launch Equation and the seven "
         "allocators and each stating the creator's starting advantages (existing audience, funding, employer or parent "
         "company, timing). Prefer the creators' own write-ups and post-mortems, original launch threads, reputable "
         "reporting and primary data; include 2024-2026 launches; source every number and date where it is stated; be "
         "honest about luck and survivorship; end each case with what a reader can copy or avoid. Candidates to verify "
         "and choose from (replace freely with better-documented ones): ")
TEMPL = ("Follow the template skeleton in STRUCTURE.md section 4.2. Before writing each template, verify the platform's "
         "current rules and limits from official sources and cite the rule source in 'Rules in 60 seconds'. Write copy a "
         "sceptical expert would respect: plain, specific, concrete numbers, no hype words, no emoji walls. Every worked "
         "example must be consistent with the running example and must never present fictional numbers or testimonials "
         "as real: mark invented figures as example values. Include at least one variation for a non-developer product. ")

# ---- Stage 1, in priority order -------------------------------------------------------------------------------

task("C1", "C", "Hacker News and Product Hunt researcher", [LP + "hacker-news.md", LP + "product-hunt.md"], CANON + """
Hacker News: use the official Guidelines, Show HN guidelines and FAQ (fetch them) plus moderator comments; cover ranking,
flags, the voting-ring detector, the second-chance pool, repost rules, title craft, the first comment, timing evidence
(cite data studies and say when they conflict) and realistic traffic. Product Hunt: use its official launch guide and
help centre for featuring, ranking, the launch-day cycle and the rule on asking for upvotes as of Nov 2026; give honest
traffic and conversion expectations and say when it is not worth it. Warn against vote rings and give the compliant
alternative.""")

task("D1", "D", "X and LinkedIn researcher", [SO + "x-twitter.md", SO + "linkedin.md"], CANON + """
Ranking behaviour changes often: verify the current state as of Nov 2026 from primary evidence (X's published ranking
code and official statements, including how posts with external links are treated now; LinkedIn's own guidance plus
independent algorithm studies) and say plainly where evidence is weak or disputed. Give current format limits,
launch-post anatomy with short examples for the running example, links to real launch posts that performed well,
engagement-pod and automation risks, ads in brief, and the capture step that routes attention to an owned asset.""")

task("E1a", "E1", "GitHub discovery researcher",
     [DE + "github-discovery-and-trending.md", DE + "awesome-lists-and-curated-collections.md"], CANON + """
GitHub: separate what GitHub officially documents about Trending, Explore, topics and search from community analysis;
cover the star snowball, fake-star research (the CMU-led StarScout study, arXiv 2412.13459) and GitHub's Acceptable Use
Policies, releases as recurring notifications, GitHub's own programmes and editorial surfaces as they exist in Nov 2026,
and how stars do and do not convert to users. Awesome lists: contribution criteria quoted from the lists themselves,
pull-request etiquette, timing, and other curated collections and alternatives sites.""")

task("E1b", "E1", "Registries and blogging researcher",
     [DE + "package-registries-and-marketplaces.md", DE + "developer-blogging-platforms.md"], CANON + """
Registries: a matrix from product type to every publish target with URL, one-line how-to-publish, review time or cost,
and any discovery or featuring surface. Verify and cover language registries (npm, JSR, PyPI, crates.io, Go modules and
pkg.go.dev, Maven Central, NuGet, RubyGems, Packagist, Hex, pub.dev); OS package managers (Homebrew core versus tap with
the homebrew-core acceptance criteria, apt, rpm/COPR, AUR, Nix, Scoop, winget, Chocolatey, Snap, Flathub); containers and
infrastructure (Docker Hub, GHCR, Artifact Hub, Terraform Registry); GitHub Marketplace; editor marketplaces (VS Code,
Open VSX, JetBrains); browser stores; app stores (App Store, Google Play, F-Droid, Microsoft Store); SaaS ecosystems
(Slack, Notion, Shopify, Zapier, Atlassian, Figma, Raycast, Obsidian); cloud marketplaces (AWS, Azure, Google Cloud); AI
ecosystems (Hugging Face, Ollama, MCP registries, GPT Store and other agent or plugin directories, n8n, Make). Add
install one-liners, binary releases, supply-chain trust signals (signing, provenance, trusted publishing, SBOM) and
name-squatting checks. Blogging: own-domain canonical first, then cross-posting rules per platform (dev.to, Hashnode,
Medium, Hacker Noon, DZone, freeCodeCamp, Substack) verified from each platform's documentation.""")

task("E2a", "E2", "AI discovery and newsletters researcher",
     [DE + "ai-and-llm-discovery.md", DE + "developer-newsletters.md"], CANON + """
AI discovery is the seventh allocator and the least understood channel: treat evidence carefully and separate what is
demonstrated from vendor claims. Cover how AI assistants, AI search and coding agents choose sources and tools; the GEO
research (Aggarwal et al.) and independent studies of which domains AI engines cite; what Google, OpenAI, Anthropic and
Perplexity officially say about their crawlers and AI search; `llms.txt` (what it is, adoption, whether any major engine
is confirmed to use it); agent-readable docs and tools such as Context7; MCP servers and the official MCP registry;
presence in the places models learn from and cite; AI-crawler controls in robots.txt; monitoring tools with pricing;
risks; and a prioritised action list by tier. Newsletters: a table of at least 40 active newsletters across ecosystems
(JavaScript, Python, Rust, Go, DevOps and cloud, data and AI, general tech, indie and startup, design, security, open
source) with URL, approximate audience (sourced, otherwise `(unverified)`), verified submission method and whether
sponsorship is offered; how editors choose; pitch approach; timing relative to launch.""")

task("C2", "C", "Reddit and maker communities researcher", [LP + "reddit.md", LP + "maker-and-indie-communities.md"], CANON + """
Reddit: site-wide rules and self-promotion norms from Reddit's own pages; karma and account-age filters; moderators; a
table of at least 25 relevant subreddits (developer, open source, self-hosted, startup, SaaS, AI, niche) with approximate
size and self-promotion rule, marking anything unconfirmed `(unverified)`; formats that work; Reddit's weight in search
and AI answers; Reddit ads in brief; what gets you banned. Maker communities: Indie Hackers, WIP, Peerlist,
build-in-public circles, hackathon platforms, recurring 'what are you working on' threads and founder communities, each
verified as active in Nov 2026.""")

task("I1a", "I1", "Flagship scenario writer", ["09-scenarios/01-solo-developer-open-source-tool.md"], """
This is the flagship of the entire knowledge base: the person who asked for it used exactly this example (an individual
who built an open-source tool and fears it will stay invisible among millions of others). Make it the most complete,
concrete and executable document in the repository, 5,000-8,000 words, following the scenario skeleton. Build it around
the running example (Flakehound, fictional) on a Tier S budget of at most about $500 and include: what winning looks
like across O1-O10; the Launch Equation diagnosis; a prioritised channel stack (must / should / could) with the reason
for each and the order they fire in; a six-week timeline from T-42 to T0 with weekly deliverables; the exact launch-day
sequence with times; the funnel from impression to visit, star, install, activated user, contributor and sponsor, with
sourced or clearly heuristic conversion ranges; short copy snippets for each main channel; where to publish (registries
and marketplaces); the capture plan; sponsorship, grants and commercial paths with realistic income expectations; a
90-day and 12-month follow-up plan with relaunches; honest expected ranges and the base rate of launches that get little
traction; decision points and what to do if it flops; and how the plan scales with a team or funding. Link into every
detailed file in the tree instead of repeating it.""", dep=True, timeout=7200)

task("A1", "A", "Launch framework researcher",
     ["01-foundations/02-launch-equation-and-master-framework.md", "01-foundations/01-first-principles-of-launch.md",
      "01-foundations/03-objectives-and-outcome-map.md"], """
The theoretical spine every other file leans on. Keep the Launch Equation, seven allocators, phases, cascade, outcome
families and tiers exactly as defined in STRUCTURE.md section 2 and deepen them. Ground the theory in research and
canonical practitioner sources, verifying each attribution (for example Salganik, Dodds and Watts 2006; Watts and Dodds
2007; Rogers; Moore; Bass; Granovetter; Paul Graham's 'Do Things That Don't Scale'; Y Combinator on launching
repeatedly; Lenny Rachitsky on how companies found their first users; Reforge on growth loops; Weinberg and Mares'
Bullseye framework; evidence on effective frequency). In file 02 include a mermaid flowchart of the cascade,
diagnostics for each term of the equation and a decision tree for choosing launch shape.""")

task("A2", "A", "Positioning and virality researcher",
     ["01-foundations/05-positioning-narrative-and-messaging.md", "01-foundations/06-virality-and-word-of-mouth-mechanics.md",
      "01-foundations/04-audience-icp-and-beachhead.md", "01-foundations/07-launch-types-timing-and-cadence.md"], """
Ground each file in the canonical sources, verifying attributions (April Dunford on positioning, Andy Raskin on
strategic narrative, Jonah Berger's STEPPS, Kevin Kelly's 1,000 True Fans, jobs-to-be-done, Geoffrey Moore's beachhead,
Watts and Dodds on influentials), and give worked examples for the running example plus one non-developer product. In
07, source every claim about best days or times and say when the evidence is weak.""")

task("H1", "H", "Monetization and sponsorship researcher",
     ["07-monetization-and-funding/01-monetization-models.md", "07-monetization-and-funding/02-open-source-sponsorship-and-grants.md"], """
This slice answers how the creator actually benefits. Programme terms change constantly: verify status and terms as of
Nov 2026 and say what changed. 01: every monetisation model with how it works, who it suits, sourced examples and
failure modes; a decision table by product type; launch pricing; payment and merchant-of-record infrastructure with
current fees; when to switch monetisation on; licence changes and community backlash with sourced cases. 02: sponsorship
platforms (GitHub Sponsors, Open Collective and Open Source Collective, Polar, thanks.dev, Tidelift, Liberapay, Ko-fi,
Buy Me a Coffee, Patreon and others) with current fees and availability; how to win corporate sponsors; sponsorware;
grant programmes and funds worldwide (for example NLnet and NGI Zero, Sovereign Tech Agency, Prototype Fund, FLOSS/fund,
GitHub's funds, Mozilla, OpenSSF Alpha-Omega, Open Source Pledge, Google Summer of Code and Season of Docs, Sloan, CZI,
national and EU programmes) with amounts, eligibility and cadence; bounties; fiscal hosts; and sourced data on what
maintainers actually earn, stated honestly.""")

task("G1a", "G1", "Launch-day runbook writer",
     ["05-launch-execution/02-launch-day-runbook.md", "05-launch-execution/01-master-timeline.md"], """
This is where the plan becomes a schedule. Runbook: an hour-by-hour sequence for the ignition day with every time in PT
and UTC plus a conversion table for ET, CET and IST; explicit channel ordering with the reasoning (what goes first, what
waits for proof, what must never be cross-linked or solicited); roles and response-time targets; a monitoring list;
real-time amplification of early wins; handling criticism, outages and bugs live; separate solo (Tier S) and team (Tier
M/L) versions; and a multi-day variant that staggers spike channels instead of stacking them, with the trade-off
explained. Timeline: an integrated T-90 to T+90 table across workstreams (product, proof, assets, audience, channels,
press, operations, measurement, monetisation); 12-week, 6-week and 2-week variants; the critical path; and a 7-day
minimum viable launch.""", dep=True)

task("B2a", "B2", "Repository, website and docs researcher",
     ["03-assets/03-github-repo-and-readme.md", "03-assets/01-website-and-landing-page.md",
      "03-assets/04-docs-quickstart-and-onboarding.md"], """
These are what a visitor actually sees: give concrete, verified specs and links to real examples of excellent READMEs,
landing pages and docs. In 03 cover GitHub's community-health files, social preview and `FUNDING.yml` from GitHub Docs,
and explain licence choice (permissive, copyleft, source-available) and its consequences for adoption and monetisation
with sourced examples. In 01 give Open Graph and X card specs, named site builders with current pricing, and how the
page survives a traffic spike. In 04 cover docs frameworks, Diataxis, and AI-readable docs (`llms.txt`, markdown
endpoints), linking to `04-channels/developer-ecosystem/ai-and-llm-discovery.md` for depth.""")

task("K1a", "K1", "Core templates writer",
     ["11-templates/show-hn-post.md", "11-templates/x-launch-thread.md", "11-templates/readme-template.md",
      "11-templates/product-hunt-kit.md", "11-templates/reddit-posts.md"], TEMPL + """
Verify in particular the Show HN title format and guidelines, Product Hunt's field limits (name, tagline, description,
gallery, first comment) and its rule on asking for upvotes, X character and media limits, and Reddit self-promotion
norms.""", dep=True)

task("K2a", "K2", "Checklists writer",
     ["12-checklists/master-launch-checklist.md", "12-checklists/launch-day-checklist.md",
      "12-checklists/launch-readiness-scorecard.md"], """
master-launch-checklist: exhaustive and phase-ordered (P0-P4), every item tagged Must / Should / Could and by tier (S /
M / L), each linking to the file in the tree that explains it; open with a 20-item 'if you do nothing else' list.
launch-day-checklist: one page. launch-readiness-scorecard: a rubric scoring product truth, time-to-first-value,
positioning, assets, audience, proof, channel readiness, operations, measurement and monetisation from 0 to 5 with a
description for each score, weights, and go / delay / no-go thresholds labelled editorial judgment. Checklists need few
external sources: verify only the platform rules you restate, and spend your effort on completeness against the file
tree.""", dep=True)

task("B1a", "B1", "Launch readiness researcher",
     ["02-pre-launch/01-launch-readiness-and-time-to-value.md", "02-pre-launch/03-beta-seeding-and-social-proof.md"], """
Cover the 90 days before launch, concretely for the running example and for non-developer products. In 01 give a
measurable readiness bar, a time-to-first-value audit procedure, and how to survive a traffic spike on a static site, a
repository and a hosted demo. In 03 give scripts for recruiting the first 10-100 users by hand and for requesting
testimonials, with sourced examples of how known products found their first users.""")

task("F2a", "F2", "Email and SEO researcher", [AM + "email-and-owned-audience.md", AM + "seo-and-content-marketing.md"], CANON + """
Email: why an owned list is the highest-leverage capture asset, list building, a launch sequence, deliverability (verify
the Gmail and Yahoo bulk-sender requirements, SPF, DKIM, DMARC), current email-tool free tiers and pricing, one-to-one
personal outreach, in-product and community announcements, sourced benchmarks, and compliance from primary sources
(CAN-SPAM, GDPR/ePrivacy, CASL; not legal advice). SEO: keyword strategy for a new product, comparison and 'alternative
to' pages, programmatic SEO, docs SEO, links earned from the launch, free tools as marketing, current sourced evidence
on how AI Overviews affect click-through, and realistic timelines; link to the AI-discovery file instead of duplicating
it.""")

task("F1a", "F1", "Press and creators researcher", [AM + "press-and-media-relations.md", AM + "influencers-and-creators.md"], CANON + """
Press: what is newsworthy, building a media list, pitch anatomy, embargo versus exclusive, when a press release or wire
is worth paying for (current sourced pricing), outlet tiers, the current state of journalist-request services (verify
what happened to HARO and Connectively and which alternatives are live in Nov 2026), DIY versus agency costs, awards and
lists, Wikipedia's notability, conflict-of-interest and paid-editing policies, analyst relations, and newsletters and
independent writers as the new press. Creators: tiers, finding creators by niche, organic seeding, sourced sponsorship
price ranges, briefs and contracts, disclosure law from primary sources (FTC Endorsement Guides, UK ASA/CMA, EU rules),
affiliate and ambassador programmes, measurement and red flags; name specific creators only if you verified they are
active.""")

task("G2a", "G2", "Post-launch growth researcher",
     ["06-post-launch-growth/01-converting-spikes-into-compounding-assets.md",
      "06-post-launch-growth/04-growth-loops-and-product-led-distribution.md",
      "06-post-launch-growth/03-activation-retention-and-feedback-loops.md"], """
06/01: capture mechanisms per channel, nurture, retargeting, turning launch artifacts into evergreen assets, sourced
evidence on how fast each spike channel decays, and avoiding the post-launch trough. 06/04: growth-loop theory (cite
Reforge and others), embedded virality with sourced examples (badges, shareable outputs, 'made with' marks), templates,
plugins and integrations as distribution, referral programmes with sourced results, and open-source-led, product-led and
community-led growth. 06/03: activation and aha moments, onboarding, cohort retention with sourced benchmarks, feedback
collection including the Sean Ellis product-market-fit survey and its 40% threshold (cite the origin), fast iteration,
public roadmap and changelog.""")

task("G2b", "G2", "Measurement and community researcher",
     ["08-measurement/01-metrics-and-kpis.md", "08-measurement/02-analytics-attribution-and-tooling.md",
      "06-post-launch-growth/02-community-and-contributors.md"], """
08/01: a north-star metric; a funnel metric tree by phase (P1-P4) and outcome family (O1-O10); per-channel metrics;
open-source specifics (stars versus clones versus downloads versus active users, and why each misleads); SaaS specifics;
vanity versus actionable; a one-page launch scorecard with target ranges labelled heuristics unless sourced. 08/02: a
UTM naming convention with examples per channel; analytics tools including privacy-friendly ones with current pricing;
GitHub traffic data and its retention window (verify in GitHub Docs) and how to archive it; download-statistics sources
for npm, PyPI, crates.io, Homebrew and Docker Hub with their caveats; star-history tools; mention monitoring; 'how did
you hear about us' and other dark-social attribution; a dashboard layout and a launch-log template. 06/02: first 100
members, contributor ladder, governance, recognition, events, ambassador programmes, developer relations, and maintainer
burnout (sourced data) with how to prevent it.""")

task("H2", "H", "Funding and reputation researcher",
     ["07-monetization-and-funding/03-fundraising-and-investor-attention.md",
      "07-monetization-and-funding/04-accelerators-programs-and-credits.md",
      "07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md"], """
Verify status and terms as of Nov 2026 and say what changed. 03: the signals investors watch and how they find projects
(including sourced indices such as the ROSS Index), inbound versus outbound, investors focused on open source and
developer tools, angels, how a launch feeds a raise, announcing funding as a second launch, equity and rewards
crowdfunding, non-dilutive options, and the honest case for staying bootstrapped; flag general-solicitation and
securities points as not legal advice. 04: accelerators (current terms and cadence for Y Combinator and others), startup
programmes and cloud or AI credits (AWS, Google, Microsoft, NVIDIA and others, current amounts), fellowships,
competitions and regional public programmes. 05: indirect returns such as personal brand, job and consulting offers,
speaking, recognition programmes (GitHub Stars, Google Developer Experts, Microsoft MVP), citations, acquisition
interest and immigration-relevant recognition (not legal advice), with deliberate capture tactics.""")

task("B1b", "B1", "Audience and validation researcher",
     ["02-pre-launch/02-audience-building-and-waitlists.md", "02-pre-launch/04-supporter-and-relationship-mobilization.md",
      "02-pre-launch/05-validation-and-message-testing.md"], """
In 02 cover waitlist mechanics with sourced cases (for example Robinhood, Superhuman, Dropbox) and current waitlist
tools with pricing. In 04 be precise about what each platform lets you ask supporters to do: verify the Hacker News,
Product Hunt and Reddit rules from their official pages and show compliant wording. In 05 cover smoke tests, fake-door
ethics, five-second tests, pricing tests (for example Van Westendorp), pre-sales, and a pre-mortem procedure with
go/no-go criteria.""", dep=True)

task("B2b", "B2", "Video and content assets researcher",
     ["03-assets/02-launch-video-and-demos.md", "03-assets/06-launch-content-inventory.md",
      "03-assets/05-brand-visuals-and-press-kit.md"], """
In 02 give script structures for a 30-90 second launch film and a 2-5 minute walkthrough, named tools with current
pricing (terminal recorders, screen recorders, interactive-demo tools), DIY-to-agency budget ranges with sources,
verified per-platform video length and aspect-ratio limits, and links to real launch videos. In 06 produce the master
asset table (asset, spec, channels it serves, owner, due at T-minus), the plan for atomising one core piece into many,
and canned replies for predictable objections. In 05 list press-kit contents with real examples.""")

task("C3", "C", "Directories and aggregators researcher",
     [LP + "launch-directories-and-listing-sites.md", LP + "lobsters-and-tech-aggregators.md"], CANON + """
Directories: an assessed table of at least 40 venues (launch platforms, software review sites, open-source directories,
AI-tool directories, deal sites) with URL, free or paid, audience and a worth-it rating labelled editorial judgment;
flag pay-to-play and low-value listings honestly; a batching strategy; scams to avoid. Aggregators: how each admits
content (Lobsters' invitation and self-promotion rules from its own pages, Slashdot, Tildes, daily.dev, DZone, Hacker
Noon, Techmeme, Lemmy, Stack Overflow, Quora and similar), verified as of Nov 2026.""")

task("D2", "D", "Video platforms researcher", [SO + "youtube.md", SO + "short-form-video.md"], CANON + """
Use YouTube's official creator documentation on search, recommendations and Shorts, and TikTok's and Instagram's
official guidance; give current format limits; launch, demo and tutorial video strategy; titles, thumbnails and
retention; premieres and live streams; working with creators (link to the influencers file); relevance by product type;
and honest expectations for a channel with no subscribers.""")

task("D3", "D", "Communities and open social researcher",
     [SO + "discord-slack-telegram-communities.md", SO + "bluesky-mastodon-threads.md"], CANON + """
Communities: both launching into existing communities (how to find them, typical showcase-channel rules, regional
messaging groups) and building your own (platform choice with current limits and pricing, when to start, onboarding,
moderation, events). Bluesky, Mastodon and Threads: who is where with current user numbers from primary sources,
discovery mechanics (starter packs, custom feeds, hashtags, boosts), etiquette and cross-posting tools.""")

task("E2b", "E2", "International channels researcher", ["04-channels/international/global-and-regional-channels.md"], CANON + """
Per region (China, Japan, Korea, India, Russia/CIS, German-, French-, Spanish- and Portuguese-speaking markets,
Southeast Asia, Middle East, Africa) give a table of venues with URL, language, the Western venue each is roughly
equivalent to and its submission norms, each verified as active; then localisation priorities, access constraints and a
time-zone relay plan.""")

task("F1b", "F1", "Podcasts and events researcher", [AM + "podcasts-and-interviews.md", AM + "events-conferences-and-talks.md"], CANON + """
Podcasts: guesting strategy, finding shows by niche, pitch approach, preparation, repurposing, plus live audio, AMAs,
webinars and streams. Events: launching at trade shows, startup stages and developer or research conferences (verify the
current formats, dates and costs of any you name), CFP strategy, meetups, hackathons, demo days, hosting your own launch
event, and honest cost versus return.""")

task("F2b", "F2", "Paid and partnerships researcher",
     [AM + "paid-advertising-and-sponsorships.md", AM + "partnerships-integrations-and-comarketing.md"], CANON + """
Paid: when paid helps and when it wastes money at launch; every surface (search, X, LinkedIn, Meta, Reddit, YouTube,
TikTok, newsletter sponsorships, podcast ads, developer ad networks such as EthicalAds and Carbon, daily.dev, sponsored
creator content, app-store ads, out-of-home stunts) with sourced cost benchmarks; budgets by tier; creative testing;
retargeting launch traffic; measurement; startup ad-credit programmes verified as current. Partnerships: building on
bigger platforms, integration launches, launch partners, showcase and 'built with' pages, affiliate and reseller
programmes with current tooling, bundles, foundations and standards bodies (CNCF, Apache, Linux Foundation entry
criteria from their own documentation), customer co-marketing, and platform risk with sourced examples.""")

task("G1b", "G1", "Relaunch and recovery writer",
     ["05-launch-execution/05-relaunching-and-continuous-launching.md", "05-launch-execution/03-launch-week-and-first-30-days.md",
      "05-launch-execution/04-crisis-and-failure-recovery.md"], """
05: treat every major release as a launch; launch weeks (source real examples such as Supabase's); the launch tiering
used by product-marketing teams; platform rules on reposting and relaunching (verify Hacker News and Product Hunt); a
year-one launch calendar. 03: second-wave channels, follow-up content, visible shipping momentum, turning users into
proof, and a retro template. 04: flop and crisis scenarios (silence, removal or flagging, outage, security issue,
hostile reception, accusation of copying, licence controversy, misinformation), each with a response playbook; a
diagnostic tree using the Launch Equation; legitimate relaunch; incident communications; maker wellbeing.""", dep=True)

task("I1b", "I1", "Indie SaaS and AI scenario writer",
     ["09-scenarios/02-indie-saas-or-bootstrapped-product.md", "09-scenarios/04-ai-product-model-or-agent.md"], SCEN + """
02 indie SaaS: bootstrapped economics, launch pricing and lifetime deals, Product Hunt and indie communities, build in
public, SEO and directories, and sourced public-revenue cases. 04 AI product, model or agent: demos and playgrounds,
model hubs, benchmarks and leaderboards (verify which are current and credible), papers, AI communities and newsletters,
API launches, the cost and capacity risk of going viral, safety and trust communication, and agent ecosystems such as
MCP.""", dep=True)

task("I1c", "I1", "Startup and enterprise scenario writer",
     ["09-scenarios/03-vc-backed-startup.md", "09-scenarios/08-enterprise-b2b-or-large-company.md"], SCEN + """
(For file 08, also read the 'Slice I2' scope bullet in STRUCTURE.md.) 03 VC-backed startup: funding announcements as
launches, press exclusives and embargoes, design partners, launch weeks, enterprise pipeline, and hiring as an
objective. 08 enterprise B2B or large company: launch tiering, internal enablement, analyst relations, lighthouse
customers and references, keynote launches, private preview to general availability, partner and marketplace co-sell,
and long sales cycles.""", dep=True)

task("I2a", "I2", "Research and consumer-app scenario writer",
     ["09-scenarios/05-research-breakthrough-or-paper.md", "09-scenarios/06-consumer-mobile-app.md"], SCEN + """
05 research breakthrough or paper: preprint servers and their policies, journal and conference embargo rules, project
pages, code and data release, paper threads, institutional press offices and services such as EurekAlert, science
journalism, talks, protecting intellectual property before public disclosure (patent novelty and grace-period basics;
not legal advice), technology-transfer and spin-out paths, and communicating without overclaiming. 06 consumer mobile
app: store optimisation, the official mechanisms for requesting featuring on the App Store and Google Play, creators and
short-form video, waitlists, referral loops, paid acquisition and store ads, and ratings and review rules.""", dep=True)

task("I2b", "I2", "Hardware, creator and games scenario writer",
     ["09-scenarios/07-hardware-or-physical-product.md", "09-scenarios/09-creator-content-book-or-course.md",
      "09-scenarios/10-games.md"], SCEN + """
07 hardware: crowdfunding platforms with current fees and rules, pre-launch lists and reservation campaigns, review
units, trade shows, retail and marketplace launches, certification basics, fulfilment risk, and sourced failure cases.
09 creator content, book or course: pre-orders and bestseller-list mechanics (verify), launch teams, open-and-close cart
launches, podcast tours, affiliates, and platform choices with current fees. 10 games: wishlists, demos and festivals
such as Steam Next Fest, storefront visibility mechanics from Steamworks documentation, streamers and key distribution,
early access, console and mobile differences, and press and review embargoes.""", dep=True)

task("J1a", "J", "Developer-tool case-study researcher", ["10-case-studies/01-open-source-and-developer-tools.md"], CASES + """
Supabase launch weeks, Cal.com, Plausible, PostHog, Bun, Astral (Ruff and uv), Zed, Ghostty, Excalidraw, Tailwind CSS,
shadcn/ui, Tauri, Ollama, LangChain, AutoGPT, OpenClaw (2026), Hoppscotch, Appwrite, n8n, Coolify, Dub, Deno, and at
least three solo-maintainer projects that began with no audience.""")

task("J1b", "J", "Startup case-study researcher", ["10-case-studies/02-startups-and-saas.md"], CASES + """
Dropbox (demo video and waitlist), Superhuman, Notion, Linear, Figma, Slack, Robinhood (waitlist), Loom, Stripe, Airbnb
(launched repeatedly), Arc, Raycast, Cursor, Lovable, Bolt.new, Gamma, Perplexity, and at least three bootstrapped indie
products with public revenue numbers.""")

task("J2a", "J", "AI launch case-study researcher", ["10-case-studies/03-ai-launches.md"], CASES + """
ChatGPT (November 2022), DeepSeek R1 (January 2025), Stable Diffusion, Midjourney, GPT-4o image generation (March 2025),
Sora, NotebookLM Audio Overviews, Claude Code, Manus, Devin, Llama and other open-weight releases, Suno, ElevenLabs,
Google's 'Nano Banana' image model (2025), OpenClaw (2026) and other well-documented 2026 launches; include at least two
from small teams or individuals.""")

task("J2b", "J", "Failure and consumer case-study researcher",
     ["10-case-studies/05-failed-and-troubled-launches.md", "10-case-studies/04-consumer-hardware-and-crowdfunding.md"], CASES + """
For 05 (failed and troubled launches; write factually and fairly, and for each diagnose which term of the Launch
Equation was at zero and what a sound plan would have done differently): Humane AI Pin, Rabbit R1, Google Glass, Quibi,
Juicero, Google+, Amazon Fire Phone, Coolest Cooler, Clubhouse's decay, Cyberpunk 2077, No Man's Sky (and its recovery),
the Google Bard demo error, Windows Recall, the Sonos app relaunch (2024), Friend pendant, Fyre Festival. For 04
(consumer, hardware and crowdfunding): Pebble, Oculus Rift, Tesla Model 3 reservations, the 2007 iPhone keynote,
Nothing, Framework Laptop, Playdate, Flipper Zero, reMarkable, Threads, BeReal, Pokemon Go, Wordle, Dollar Shave Club's
launch video, Liquid Death.""")

task("K1b", "K1", "Content templates writer",
     ["11-templates/launch-blog-post.md", "11-templates/linkedin-launch-post.md", "11-templates/launch-email-sequence.md",
      "11-templates/landing-page-copy.md", "11-templates/launch-video-script.md"], TEMPL + """
Verify in particular LinkedIn's post limits and the email-law basics (sender identity and unsubscribe requirements under
CAN-SPAM and GDPR).""", dep=True)

task("K1c", "K1", "Outreach templates writer",
     ["11-templates/press-release-and-journalist-pitch.md", "11-templates/influencer-and-newsletter-outreach.md",
      "11-templates/supporter-mobilization-messages.md", "11-templates/sponsor-and-investor-pitch.md",
      "11-templates/README.md"], TEMPL + """
The press file needs a press release, a short journalist pitch, an embargo pitch and a follow-up. The outreach file
needs creator, newsletter-editor and podcast-host variants plus a paid-sponsorship brief with a disclosure clause
(verify the FTC Endorsement Guides). Supporter messages must be compliant: ask people to look and give honest feedback,
never to upvote, and never link directly to a ranked post where the platform forbids it (verify the Hacker News and
Product Hunt rules). The sponsor and investor file needs a corporate sponsor pitch, sponsor tiers, a grant-application
outline, a one-paragraph investor blurb and a monthly investor-update format. README indexes all fifteen files planned
for `11-templates/` in the file tree and maps each to the phase and channel file it serves.""", dep=True)

task("K2b", "K2", "Risks and ethics researcher",
     ["13-risks-ethics-anti-patterns/01-why-launches-fail.md", "13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md",
      "13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md"], """
01: a failure taxonomy mapped to the Launch Equation, sourced base rates and causes (startup post-mortem analyses and
product-launch failure research; the widely repeated claim that 80-95% of new products fail is disputed, so trace what
the evidence actually supports), and diagnostics. 03: every rule from primary sources: manipulation and self-promotion
rules on Hacker News, Product Hunt, Reddit, GitHub (including fake stars), X, LinkedIn and the app stores; the FTC
Endorsement Guides and the FTC's 2024 rule on fake reviews and testimonials; UK and EU equivalents; CAN-SPAM,
GDPR/ePrivacy and CASL for email; trademark and naming basics; open-source licence compliance; substantiating claims and
benchmarks; comparative advertising; general-solicitation basics when announcing a fundraise; disclosure of AI-generated
content; all flagged as not legal advice. 02: at least 25 myths and anti-patterns, each with why it is tempting, the
evidence against it, and the alternative.""", dep=True)

# ---- Stage 2: files that synthesise finished files ------------------------------------------------------------

task("K2c", "K2", "Channel tracker builder",
     ["12-checklists/channel-submission-tracker.csv", "12-checklists/channel-submission-tracker.md"], """
Build the venue tracker from the finished channel files. Harvest venues with `grep -h '^|' <file>` on the tables in
`04-channels/` (directories, aggregators, maker communities, Reddit, newsletters, registries, international, social,
amplification) instead of reading whole files, and include only venues that appear there with a URL or that you verified
yourself. The `.csv` needs a header row, standard quoting and at least 120 venues, with the columns
`venue,category,url,best_for,cost,submission_method,key_rule,when,priority,tier,status,date_submitted,result_notes`
(leave the last three blank). The `.md` explains how to use the tracker and summarises it by category with links to the
channel files. Confirm with Python's `csv` module that every row has the same number of columns. Little new web research
is needed.""", stage=2)

task("J1c", "J", "Case-study synthesis writer", ["10-case-studies/06-patterns-across-cases.md", "10-case-studies/README.md"], """
Read the five case files in `10-case-studies/` in full first: they are your evidence, so add no new cases and do little
new web research. 06 is the cross-case synthesis: recurring patterns ranked by how often they appear, naming the cases
that show each; which patterns depend on prior advantages; what the failed launches share; what changed between the
2010s and 2024-2026; and a luck-versus-skill and survivorship caveat. Cite the same sources the case files cite. README
indexes every case in the folder with one line each, linking to its file, and explains the method and its limits. If a
case file is missing, work from those that exist and say so in `notes`.""", stage=2)

# ---- Runner ---------------------------------------------------------------------------------------------------

DEP = (
    "Channel files under `04-channels/` are the canonical source for platform rules, timing and mechanics. Verify any "
    "platform fact you state yourself and link the canonical file. Before you write each file, read the header and "
    "TL;DR of the canonical files relevant to it and align with them; put any conflict you could not resolve in "
    "`unverified`."
)
EXTRA = (
    "These notes may also mention sibling files that another agent owns: apply only what concerns the files listed "
    "above. Length: about 2,000-4,000 words per file, with a ceiling of about 4,500 unless a required table needs more "
    "or the notes ask for more; depth means specifics, not volume. Time limit: this task is stopped about 90 minutes "
    "after it starts, so never begin a file you cannot finish, and if time runs short call `finish` with the files you "
    "completed and name the rest in `notes`."
)


def needs_research(path):
    """True until the file (for a data file: the page that documents it) says 'Last researched' in its header."""
    full = os.path.join(ROOT, path)
    if not path.endswith(".md"):
        full = os.path.splitext(full)[0] + ".md"
    if not os.path.exists(full):
        return True
    with open(full, encoding="utf-8") as f:
        return "Last researched" not in f.read(3000)


def todo(t):
    return [p for p in t["files"] if needs_research(p)]


def brief(t):
    a, b = SCOPE[t["scope"]]
    n = len(t["files"])
    base = t["id"].split(".")[0]
    files = "\n".join(
        f"- `{p}` " + ("(a knowledge-based draft exists)" if os.path.exists(os.path.join(ROOT, p)) else "(not written yet)")
        for p in t["files"])
    what = t["notes"] + ("\n" + DEP if t["dep"] else "") + "\n" + EXTRA
    return f"""{t['role']}: research and write {n} file{'s' if n != 1 else ''} for "Udbhav — The Ultimate Launch" knowledge base, an exhaustive, executable playbook on how to release any product, tool or breakthrough for maximum attention, adoption and long-term benefit. Today is {TODAY}.

Workspace root: {ROOT} (a plain directory, possibly shared with other agents working on other files; no version control).

RESEARCH HAS RESUMED FOR YOUR FILES. The note at the top of `STRUCTURE.md` says web research is paused; it does not apply to this task. Section 8 of that file describes the knowledge-based drafts you are replacing. You follow sections 4 and 5: the authoring conventions and the evidence rules.

FIRST, in one turn, read `STRUCTURE.md` lines 1-{CORE_END} (mission, shared vocabulary, file tree, authoring conventions, evidence rules, tools: all binding) and lines {a}-{b} (the scope notes for your slice); the entry for workflow task `{base}` in `14-future-research/01-research-work-packages.md`; and each of your files that already exists. An existing file is a draft written without web research, and its last section lists the claims its author wanted checked.

YOU OWN EXACTLY THESE FILES, in this order (paths relative to the workspace root; touch nothing else):
{files}

WHAT THESE FILES NEED
{what}

HOW TO WORK: one file at a time, and batch every independent call into one turn.
1. Search: 4-7 targeted `search_web` queries in parallel (primary and recent sources first; at most 8 searches per file). Begin with the claims the draft lists for checking.
2. Resolve and verify, in one `run_command` from the workspace root: `python3 tools/resolve_urls.py` prints the direct URL behind every source of your new searches (with no arguments it reads your own transcript; if it cannot find it, add `--conversation <your conversation ID>` or `--match "<words from one of your queries>"`, or pass the redirect links as arguments). In the same command, chain `python3 tools/fetch_text.py '<url>' --grep '<keyword|other keyword>'` calls with `;` to read the primary page for each rule, price, number or quote that matters.
3. Rewrite the file with a single `write_file` call (absolute path, with Overwrite set to true). Keep the draft's structure and everything you confirmed; correct or remove what is wrong or out of date; cite the source where each fact is stated. In the header, replace the "Evidence basis" entry with `**Last researched:** {TODAY}`. End the file with `## Related` and `## Sources`, not with "Sources and verification". A file whose header already says "Last researched" is finished: leave it alone.
When every file is written, run `python3 tools/check_kb.py --stats <your files>` from the workspace root, fix every ERROR, and call `finish`.

RULES
- Search summaries are machine-written and sometimes wrong, and any URL printed inside a summary's prose is a guess. Cite only direct URLs that you resolved or fetched, or canonical official pages you are certain of. Never cite a `vertexaisearch` redirect link. Never invent numbers, quotes, people, dates, prices or URLs; label what is unsourced as STRUCTURE.md section 5 requires.
- If `fetch_text.py` reports that a site refused the request or showed a challenge, do not work around it: use another source or mark the claim `(unverified)`.
- Link to other files by their paths in the file tree. Do not edit `STRUCTURE.md`, `tools/`, `14-future-research/` or any file you do not own.
- No subagents, no messages to other agents, no scratch files in the workspace, no git.
- Quality bar: a practitioner can act from your file alone; every claim that matters is sourced where it is stated; honest about odds and uncertainty; specifics, not padding.

FINISH with `files` (paths you rewrote or left in place), `checker` (the checker's final summary line), `unverified` (facts you could not confirm; "none" if none) and `notes` (anything the lead must know, at most 600 characters)."""


def _chunks(t):
    files = todo(t)
    size = 3 if t["id"].startswith(("K1", "K2a")) else 2
    if len(files) <= size:
        return [dict(t, files=files)] if files else []
    return [dict(t, id=f"{t['id']}.{n + 1}", files=files[i:i + size])
            for n, i in enumerate(range(0, len(files), size))]


TASKS = [c for t in TASKS if not ONLY or t["id"] in ONLY for c in _chunks(t)]
sem = asyncio.Semaphore(MAX_PARALLEL)
state = {"quota": False}
results = {}
T0 = time.time()


def record(tid, entry):
    results[tid] = entry
    try:
        os.makedirs(LOG_DIR, exist_ok=True)
        with open(os.path.join(LOG_DIR, "progress.log"), "a", encoding="utf-8") as f:
            f.write(json.dumps({"date": TODAY, "at_min": round((time.time() - T0) / 60, 1), "id": tid, **entry},
                               ensure_ascii=False) + "\n")
    except OSError:
        pass


async def run_task(t):
    tid = t["id"]
    if not todo(t):
        record(tid, {"status": "already-done"})
        return
    async with sem:
        if state["quota"]:
            record(tid, {"status": "not-started-quota"})
            return
        started = time.time()
        log(f"start {tid}: {t['role']}")
        try:
            out = await with_timeout(agent(prompt=brief(t), schema=SCHEMA, role=f"{tid} {t['role']}"), t["timeout"])
            entry = {"status": "ok", "result": out}
        except asyncio.CancelledError:
            raise
        except Exception as e:
            msg = f"{type(e).__name__}: {e}"
            if "RESOURCE_EXHAUSTED" in msg or "quota" in msg.lower():
                state["quota"] = True
            entry = {"status": "error", "error": msg[:400]}
        entry["minutes"] = round((time.time() - started) / 60, 1)
        entry["left"] = todo(t)
        record(tid, entry)
        log(f"done {tid}: {entry['status']} in {entry['minutes']} min, {len(entry['left'])} file(s) still to research")


# ---- Execute --------------------------------------------------------------------------------------------------

stage1 = [t for t in TASKS if t["stage"] == 1]
stage2 = [t for t in TASKS if t["stage"] == 2]

if not TASKS:
    log("Nothing to research: every selected file already says 'Last researched'.")

if stage1:
    phase("Research and write")
    log(f"{len(stage1)} tasks, at most {MAX_PARALLEL} at a time")
    await parallel(stage1, run_task)
    retry = [t for t in stage1 if todo(t)]
    if retry and not state["quota"]:
        phase("Retry incomplete tasks")
        log("retrying: " + ", ".join(t["id"] for t in retry))
        await parallel(retry, run_task)

if stage2 and not state["quota"]:
    phase("Synthesis")
    await parallel(stage2, run_task)

print(f"elapsed_min={round((time.time() - T0) / 60, 1)} quota_hit={state['quota']} log={os.path.join(LOG_DIR, 'progress.log')}")
for t in TASKS:
    e = results.get(t["id"], {"status": "not-run"})
    r = e.get("result") if isinstance(e.get("result"), dict) else {}
    print(json.dumps({
        "id": t["id"],
        "status": e.get("status"),
        "min": e.get("minutes"),
        "left": todo(t),
        "error": e.get("error"),
        "checker": str(r.get("checker", ""))[:160],
        "unverified": str(r.get("unverified", ""))[:500],
        "notes": str(r.get("notes", ""))[:500],
    }, ensure_ascii=False))
print("Next: python3 tools/check_kb.py && python3 tools/build_sources.py && python3 tools/build_research_status.py")
