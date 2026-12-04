# Launch Content Inventory

> **Phase:** P1–P3 · **Outcomes:** O1, O2, O3, O6, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Build every launch asset from one core piece.** Write the launch blog post (or record the walkthrough) first; every post, thread, email, clip and pitch is a cut of it. One message, many shapes.
- **Use the master asset table below as the production plan:** each asset has a spec, the channels it serves, an owner and a T-minus due date. Everything Must-tier is finished by T-3; launch day is for replying, not writing.
- **Freeze the message before the assets.** The one-liner, three proof points and the CTA come from [positioning and messaging](../01-foundations/05-positioning-narrative-and-messaging.md). Change them after T-14 only for a factual error.
- **Write the canned replies before launch.** The same ten objections arrive on every channel within the first hours. Prepared, honest answers let you reply fast and consistently, and adapt each one to the person instead of pasting it.
- **Atomise after launch too.** Every good question, benchmark and user story from launch week becomes a new piece for P3–P4 ([converting spikes](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).
- **Tier S needs about 15 assets, not 50.** The table marks the Must set.

## The message spine (write this first, T-21)

One page that every asset copies from. Store it next to the assets.

| Field | Flakehound example (fictional) |
|---|---|
| One-liner (≤ 12 words) | Find, reproduce and explain flaky tests, locally and in CI. |
| For whom | Engineers who re-run CI to make it green. |
| Problem in one sentence | Flaky tests waste CI minutes and teach teams to ignore red builds. |
| Three proof points | Reproduces a flake with a seed; explains the likely cause (timing, order, shared state); runs as a GitHub Action in one line. |
| Differentiator | Local-first, open source (MIT), no account. |
| CTA (one) | `npx flakehound run` · flakehound.dev |
| Banned words | revolutionary, AI-powered (unless it is), seamless, game-changing |
| Honest limits | No Windows CI support yet; JavaScript and Rust test runners only at launch. |

## Master asset table

Owner column: in a solo launch every owner is "you"; in a team assign one name per row. Due dates follow the [master timeline](../05-launch-execution/01-master-timeline.md). Priority: **M** Must, **S** Should, **C** Could.

| # | Asset | Spec | Channels it serves | Owner | Due | Pri |
|---|---|---|---|---|---|---|
| 1 | Message spine | 1 page, fields above | All | Founder / PMM | T-21 | M |
| 2 | Launch blog post (core piece) | 800–1,500 words: problem, story, demo, how it works, limits, CTA | Blog, HN, Reddit, newsletters, press, LinkedIn | Founder | T-10 | M |
| 3 | Landing page live | Hero one-liner, demo, install/sign-up, proof, OG card | Every link points here | Founder / web | T-7 | M |
| 4 | README launch-ready | Loop at top, quickstart, badges, social preview | GitHub, HN, Reddit, registries | Maintainer | T-7 | M (OSS) |
| 5 | Docs quickstart | First value in ≤ 5 min | Landing, README, replies | Maintainer | T-7 | M |
| 6 | Demo loop | 5–20 s MP4 + GIF, legible on phone | README, X, Bluesky, Show HN comment, Discord | Founder | T-7 | M |
| 7 | Launch film | 30–60 s, 16:9 + 9:16, captions | Landing, X, LinkedIn, PH, email | Founder / editor | T-5 | S |
| 8 | Walkthrough | 2–5 min, chapters | YouTube, docs, PH, sales | Founder | T-5 | S |
| 9 | Screenshots set | 4–6 PNG, 1270×760 for PH gallery (check current PH spec), 16:9 for press | PH, press kit, app stores, blog | Designer | T-5 | M |
| 10 | OG / social card | 1200×630 PNG, text readable at thumbnail size | Every shared link | Designer | T-7 | M |
| 11 | Logo pack | SVG + PNG, light/dark, square icon | Press kit, PH, registries, partners | Designer | T-10 | M |
| 12 | Show HN post | Title + first comment, 150–300 words | Hacker News | Founder | T-3 | M (dev) |
| 13 | Product Hunt kit | Tagline, description, maker comment, gallery, topics | Product Hunt | Founder | T-3 | S |
| 14 | Reddit posts | 1 per subreddit, native tone, rules checked | Reddit | Founder | T-3 | S |
| 15 | X / Bluesky thread | 5–8 posts, hook + demo + link last | X, Bluesky, Threads, Mastodon | Founder | T-3 | M |
| 16 | LinkedIn post | 150–300 words, story-led, link in post or comment per current practice | LinkedIn | Founder | T-3 | S |
| 17 | Launch email | 150–250 words, one CTA | Waitlist, users, newsletter | Founder | T-3 | M if list exists |
| 18 | Supporter messages | Personal notes, no vote asks | DMs, allies, beta users | Founder | T-2 | M |
| 19 | Press kit / media page | See [press kit](./05-brand-visuals-and-press-kit.md) | Journalists, partners, podcasts | PR / founder | T-7 | S (M at Tier L) |
| 20 | Press pitch / release | Embargoed pitch, 150 words; release for Tier L | Press | PR | T-14 | C / M at L |
| 21 | Newsletter pitch | 3 sentences + link | Developer newsletters | Founder | T-7 to T+3 | S |
| 22 | Vertical clips | 3–5 × 15–45 s | TikTok, Reels, Shorts | Founder / editor | T-3 | C (M consumer) |
| 23 | FAQ + canned replies | 10–15 objections, answers below | All comment threads, docs FAQ | Founder | T-3 | M |
| 24 | Changelog / release notes | Version, highlights | GitHub Releases, docs, registries | Maintainer | T-1 | M (OSS) |
| 25 | Registry listings | Description, keywords, README sync | npm, crates.io, PyPI, Homebrew, Marketplace | Maintainer | T-2 | M (dev) |
| 26 | Comparison page | Honest vs alternatives | Landing, SEO, replies | Founder | T+7 | S |
| 27 | Technical deep-dive post | How it works, benchmarks with method | HN (later), dev blogs, newsletters | Founder | T+7 to T+14 | S |
| 28 | Launch recap / numbers post | What happened, thanks, what is next | Blog, X, LinkedIn, email | Founder | T+7 | S |
| 29 | Podcast / talk one-pager | Bio, topics, demo link | Podcasts, events | Founder | T+14 | C |
| 30 | Case study / user story | One real user, permission granted | Landing, sales, LinkedIn | Founder | T+30 | S |

Channel-specific rules for each post live in the channel files ([Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Reddit](../04-channels/launch-platforms/reddit.md), [X](../04-channels/social/x-twitter.md), [LinkedIn](../04-channels/social/linkedin.md)); fill-in versions live in [11-templates](../11-templates/README.md).

### The Tier S minimum set

Rows 1, 2, 3, 4 or 5, 6, 10, 11, 12 or 13, 15, 17 (if any list), 18, 23, 24, 25. Roughly 15 assets, two weekends of work (heuristic).

## Format-by-channel table

| Channel | Text | Image | Loop | Film | Walkthrough | Vertical | Link behaviour |
|---|---|---|---|---|---|---|---|
| Hacker News | Title + first comment | — | Linked | Linked | Linked | — | Link to site or repo |
| Product Hunt | Tagline, description, comment | Gallery | Gallery | Gallery (YouTube) | Gallery | — | Link to site |
| Reddit | Native post | Yes | Yes | Native upload | Linked | — | Rules vary by subreddit |
| X | Thread | Yes | Native | Native | Link | Native | Links may reduce reach (heuristic) |
| LinkedIn | Story post | Yes / document | Native | Native | Link | Native | Same caution |
| YouTube | Description | Thumbnail | — | Short or upload | Main | Shorts | Description links |
| TikTok / Reels | Caption | Cover | — | Vertical cut | — | Main | Profile link only |
| Newsletters | 3 sentences | Sometimes | — | — | — | — | One link |
| Press | Pitch + release | Press kit | — | Press kit | Press kit | — | Media page |
| Email list | Launch email | Header optional | GIF | Thumbnail link | Link | — | One CTA |

## Atomising one core piece into many

Start from the launch blog post (row 2) and the walkthrough (row 8), recorded in the same week.

```mermaid
flowchart LR
  A["Core: launch post + walkthrough"] --> B["Show HN first comment"]
  A --> C["X / Bluesky thread"]
  A --> D["LinkedIn story post"]
  A --> E["Launch email"]
  A --> F["Product Hunt description + maker comment"]
  A --> G["Demo loop + film + vertical clips"]
  A --> H["Press pitch + newsletter blurbs"]
  A --> I["Docs FAQ + canned replies"]
  G --> J["Shorts, Reels, TikTok"]
  I --> K["Comparison page, deep-dive post"]
```

Procedure:

1. **Section the post.** Tag each paragraph: hook, problem, story, demo, mechanism, proof, limits, CTA.
2. **Map sections to assets.** Thread = hook + demo + 3 proof points + CTA. Show HN comment = story + mechanism + limits + ask for feedback. LinkedIn = story + lesson + CTA. Email = problem + demo GIF + CTA. Pitch = problem + proof + why now.
3. **Rewrite natively, do not paste.** Each channel has its own tone: HN wants plain technical candour, LinkedIn wants a personal story, X wants a demo in the first post. Reuse facts, not sentences.
4. **Clip the walkthrough.** Each chapter becomes a 15–45 s vertical clip; the best 5–20 s becomes the loop; the cold open becomes the film's hook.
5. **Turn quotes into images.** Real user quotes (with permission) become social cards and landing-page proof.
6. **Keep one source of truth.** Numbers, install commands and the one-liner live in the spine; update all copies when they change.
7. **Schedule P3–P4 pieces.** Mine launch comments for the next posts: the top question becomes a docs page and a post; a benchmark request becomes the deep-dive; a surprising use case becomes a user story.

One core piece typically yields 15–25 assets for a solo launch (heuristic).

## Canned replies for predictable objections

Write these by T-3. Personalise every reply: thank the person, answer the exact point, admit limits, never argue. Avoid identical pasted text across threads; it reads as spam and some communities treat it so.

| Objection | Reply skeleton (Flakehound, fictional) |
|---|---|
| "Why not just use X?" | "X is great for [what it does well]. Flakehound differs in [one concrete thing]. If you already use X for [case], you may not need this." |
| "This is just a wrapper around Y." | "Partly true: it uses Y for [part]. What it adds is [specific]. Here's the code: [link]." |
| "Pricing / will this stay free?" | "The CLI is MIT and stays free. A paid team dashboard may come later; it will not take features away from the CLI." ([monetisation](../07-monetization-and-funding/01-monetization-models.md)) |
| "Privacy / does it phone home?" | "No telemetry by default [or: exactly what is collected, and the opt-out]. Source: [link]." |
| "It didn't work for me." | "Sorry about that. Could you share OS, version and the command? I've opened [issue link] to track it." Then fix fast and reply again. |
| "Doesn't support my language/platform." | "Not yet. [Roadmap/issue link]; a thumbs-up there helps me prioritise. Contributions welcome." |
| "Benchmarks look cherry-picked." | "Fair challenge. Method and raw data: [link]. Happy to run it on a repo you suggest." |
| "Is this AI-generated / does it use AI?" | State plainly what does and does not use a model, and where data goes. |
| "Licence concerns." | Name the licence and what it allows; link the LICENSE file. Not legal advice. |
| "Who are you / is this maintained?" | Who builds it, how long, commitment, how to sponsor ([sponsorship](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md)). |
| "Bad name / name clash." | Thank them; if there is a real trademark clash, take it seriously and offline ([brand](./05-brand-visuals-and-press-kit.md)). |
| Hostile or off-topic comment | Reply once, calmly, or not at all; flag rule-breaking to moderators. |

For crises (security bug, outage, accusations) switch to [crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md).

## Production timeline

| When | Work |
|---|---|
| T-30 to T-21 | Message spine; test the one-liner ([validation](../02-pre-launch/05-validation-and-message-testing.md)) |
| T-21 to T-10 | Core post draft; record walkthrough; logo and colour |
| T-10 to T-7 | Landing page, README, docs, OG card, loop, press kit live |
| T-7 to T-3 | Film and clips; channel posts; email; canned replies; pitches sent under embargo |
| T-2 to T-1 | Proof-read everything on a phone; test every link; schedule email; freeze |
| T0 | Publish in the order of the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md); reply |
| T+1 to T+14 | Recap, comparison page, deep-dive, clips from comments |
| T+15 to T+30 | User story, talk/podcast assets, next launch backlog |

## Storage and naming

- One folder: `launch-YYYY-MM/` with `spine.md`, `copy/`, `video/`, `images/`, `press/`.
- File names: `product-asset-variant-ratio-vN` (for example `flakehound-og-1200x630-v2.png`).
- A tracker row per asset (status, link, owner, live URL) in the [channel submission tracker](../12-checklists/channel-submission-tracker.md).

## Mistakes that kill it

- Writing channel posts on launch morning.
- Five different one-liners across five channels.
- Assets referencing features that slipped.
- Copy-pasted replies across dozens of threads.
- No owner per asset in a team launch, so the press kit never ships.

## Related

- [Launch video and demos](./02-launch-video-and-demos.md) · [Brand visuals and press kit](./05-brand-visuals-and-press-kit.md) · [Website and landing page](./01-website-and-landing-page.md)
- [Master launch checklist](../12-checklists/master-launch-checklist.md) · [Launch-day checklist](../12-checklists/launch-day-checklist.md)
- [Channel map](../04-channels/00-channel-map-and-prioritization.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [master timeline](../05-launch-execution/01-master-timeline.md), [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md), [positioning](../01-foundations/05-positioning-narrative-and-messaging.md), channel files linked above.
- Image dimensions and word counts are conventions and heuristics, not platform rules, unless stated.

**Verify before relying on this:**

- Open Graph image size of 1200×630 as the recommended size — Open Graph protocol site and each platform's link-preview documentation (X Developer docs, LinkedIn Post Inspector).
- Product Hunt gallery image dimensions (1270×760) and accepted video sources — Product Hunt help centre / posting guidelines.
- Claim that external links reduce reach on X and LinkedIn — treat as heuristic; check platform transparency or creator help pages.
- Subreddit self-promotion rules — each subreddit's sidebar rules and Reddit's content policy.
- Hacker News Show HN rules for first comments and asking for votes — Hacker News Show HN guidelines page.
