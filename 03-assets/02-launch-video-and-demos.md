# Launch Video and Demos

> **Phase:** P1–P4 · **Outcomes:** O1, O2, O3, O6 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **The demo is proof, not decoration.** Its job is Resonance and Conversion in the Launch Equation: show a specific person getting a specific result in seconds. If the product cannot be shown working, fix Product truth first ([first principles](../01-foundations/01-first-principles-of-launch.md)).
- **Make five formats from one recording session:** a 30–90 second launch film, a 2–5 minute walkthrough, a 5–20 second loop (GIF, MP4 or terminal cast) for the README and social posts, an interactive or live demo where the product allows, and vertical cuts for short-form feeds.
- **Result first, explanation second.** Open on the outcome (the red test turning into an explained flake), then the one command or click that produced it, then why it matters. Never open on a logo, a founder introduction or a problem montage longer than five seconds (heuristic).
- **Design for silent, small-screen viewing.** Burned-in or uploaded captions, large text, cursor highlighting, zoom on the part that matters, 1080p or better source.
- **Tier S needs only free tools** (OBS Studio, asciinema, a free editor) and one weekend. Spend money on a script and a clean environment before spending it on production. Agencies help Tier L brand films, not developer demos.
- **Platform limits change.** Treat every length, size and aspect-ratio figure below as the author's understanding, and check the platform's help page before export.

## Formats and when to use each

| Format | Length | Primary home | Job | Tier |
|---|---|---|---|---|
| Launch film | 30–90 s | Landing page hero, X, LinkedIn, Product Hunt gallery, launch email | Make a stranger care and click | S (screen-only) / M–L (produced) |
| Walkthrough | 2–5 min | YouTube, docs, landing page below the fold, sales follow-up | Convince an interested evaluator it works for their case | S / M |
| Loop (GIF/MP4/terminal cast) | 5–20 s | README top, Show HN comment, social posts, docs | Show the core action with zero clicks | S |
| Interactive demo | 1–3 min self-paced | Landing page, outbound email, Product Hunt | Let SaaS evaluators click through without signing up | M / L |
| Live demo | 5–30 min | Launch livestream, conference talk, webinar, podcast | Build trust through unedited proof and Q&A | S–L |
| Vertical cuts | 15–45 s | TikTok, Reels, Shorts, LinkedIn mobile | Reach strangers in interest feeds | S / M |
| Deep-dive / tutorial | 10–30 min | YouTube, docs | Compounding search traffic and activation | S / M |

Rule of thumb (heuristic): developer tools win with the loop and the walkthrough; consumer and AI products with visible output win with the launch film and vertical cuts; B2B SaaS wins with the walkthrough and an interactive demo.

## Script structure: the 30–90 second launch film

Write the script before you record anything. Aim for about 130–150 spoken words per minute (heuristic), so a 60-second film carries roughly 140 words, and every shot must be visible on a phone.

| Beat | Time (60 s cut) | Content | Flakehound example (fictional) |
|---|---|---|---|
| 1. Hook: the result | 0–5 s | The payoff on screen, plus one line of on-screen text | A CI run flips red; a terminal shows `flaky: test_checkout (timing race, 3/50 runs)` |
| 2. The pain, named | 5–12 s | One sentence the viewer recognises | "Re-running CI until it goes green is not a fix." |
| 3. The one action | 12–30 s | The single command or click, in real time | `npx flakehound run --repeat 50` |
| 4. The proof | 30–45 s | Output that explains itself; one second of a hard case | Reproduction seed, diff of timings, suggested fix |
| 5. Where it fits | 45–52 s | Integrations or install options as a fast montage | brew, cargo, GitHub Action logos as text |
| 6. CTA | 52–60 s | One action and one URL, held on screen for 3 seconds | "Free and MIT. flakehound.dev" |

Rules:
1. One idea. If you need "and also", cut it to the walkthrough.
2. The first frame must work as a thumbnail and as an autoplay preview with sound off.
3. Use the same one-liner as the landing page and launch posts ([positioning and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)).
4. Put the product name and URL on screen, not just in voiceover.
5. Produce a 30-second and a 60–90-second cut from the same edit; the shorter one is for feeds and ads.

A fill-in version lives in [the launch video script template](../11-templates/launch-video-script.md).

## Script structure: the 2–5 minute walkthrough

| Section | Time | Content |
|---|---|---|
| Cold open | 0:00–0:15 | The finished result, then "here is how to get this in under two minutes" |
| Who it is for | 0:15–0:30 | The specific user and situation ([ICP](../01-foundations/04-audience-icp-and-beachhead.md)) |
| Install / sign-up | 0:30–1:00 | Real time, from a clean machine or a new account. Do not cut away from friction; fix it in the product instead |
| Core workflow | 1:00–2:30 | The happy path on a realistic example, narrated as decisions ("I'm going to repeat 50 times because…") |
| One advanced move | 2:30–3:30 | The feature that answers the sceptic's first question (CI integration, team sharing, export) |
| Limits and roadmap | 3:30–4:00 | What it does not do yet. Honesty here pre-empts the top comment |
| CTA | 4:00–4:30 | Install command, docs link, community link; end screen |

Add chapters (timestamps in the YouTube description) and a pinned comment with links. See [YouTube](../04-channels/social/youtube.md) for titles, thumbnails and the channel mechanics.

## Loops and terminal casts

- Keep the loop to one action, 5–20 seconds, with a pause on the final frame so readers can read the result.
- Prefer MP4/WebM for social posts and sites; animated GIF only where video is not supported. GitHub READMEs render GIFs and also play uploaded videos; check GitHub Docs for current size limits before relying on a large file. See [GitHub repo and README](./03-github-repo-and-readme.md).
- Set the terminal to a large font (18–22 pt), a neutral theme, a short prompt (`$ `), and a width of about 80–100 columns so text stays legible when scaled down (heuristic).
- Script the typing. Tools that replay a script give perfectly repeatable casts and are easy to re-record when the CLI output changes.

## Tools

Prices are the author's knowledge at the time of writing and change often; confirm on each vendor's pricing page.

### Terminal recorders

| Tool | What it does | Cost (author's understanding) |
|---|---|---|
| [asciinema](https://asciinema.org/) | Records terminal sessions as text-based casts; embeddable player; `agg` converts casts to GIF | Free, open source |
| [VHS](https://github.com/charmbracelet/vhs) (Charm) | Renders GIF/MP4/WebM from a scripted `.tape` file; ideal for repeatable README demos | Free, open source |
| terminalizer | Records terminal to GIF with configurable themes | Free, open source |
| svg-term-cli | Converts asciinema casts to animated SVG | Free, open source |

### Screen recorders and editors

| Tool | Best for | Cost (author's understanding) |
|---|---|---|
| [OBS Studio](https://obsproject.com/) | Recording and livestreaming on any OS | Free, open source |
| QuickTime (macOS), Xbox Game Bar / Snipping Tool (Windows) | Quick captures | Bundled with the OS |
| [Screen Studio](https://screen.studio/) (macOS) | Automatic zoom, smooth cursor, polished product demos | Paid; one-off or subscription, check site |
| [Loom](https://www.loom.com/) | Fast narrated walkthroughs and async sales demos | Free tier with limits; paid plans |
| [Descript](https://www.descript.com/) | Editing video by editing the transcript; filler-word removal; captions | Free tier; paid plans |
| [CapCut](https://www.capcut.com/) | Vertical edits, auto-captions, templates | Free tier; paid plan |
| DaVinci Resolve | Full editing and colour, free version is very capable | Free; paid Studio version |
| Final Cut Pro, Adobe Premiere Pro | Professional editing | Paid |
| Camtasia | Recording plus editing for tutorials | Paid |

### Interactive-demo tools

| Tool | Model | Cost (author's understanding) |
|---|---|---|
| [Arcade](https://www.arcade.software/) | Click-through demos from a screen capture | Free tier; paid plans |
| [Storylane](https://www.storylane.io/) | HTML-capture interactive demos for SaaS | Paid plans, some free tier |
| [Navattic](https://www.navattic.com/) | HTML-capture product tours | Paid, sales-led at higher tiers |
| [Supademo](https://supademo.com/) | Click-through demos, AI voiceover | Free tier; paid plans |
| [Walnut](https://www.walnut.io/), Reprise | Sales-team demo environments | Sales-led pricing (Tier L) |

For developer tools the best "interactive demo" is often a real one: a browser playground, a hosted sandbox or a one-click template ([docs and onboarding](./04-docs-quickstart-and-onboarding.md)).

## Budgets from DIY to agency

These ranges are heuristics from the author's understanding of the market, not sourced quotes; get two or three quotes before committing.

| Level | What you get | Typical cost (heuristic) | Tier |
|---|---|---|---|
| DIY | Screen recording, free editor, your voice, auto-captions | $0–200 (a microphone is the best first purchase) | S |
| DIY plus tools | Screen Studio or Descript subscription, stock music licence | $100–500 | S |
| Freelance editor | You record; an editor cuts the film and vertical versions | roughly $300–3,000 | S–M |
| Motion-graphics freelancer / small studio | Animated explainer or polished product film | roughly $2,000–20,000 | M |
| Agency or production company | Concept, script, shoot, actors, motion, music | roughly $20,000–150,000+ | L |

Spend in this order (heuristic): script and storyboard → clean demo environment and realistic data → audio quality → captions → editing → motion graphics → live action.

## Production checklist

1. Prepare a clean environment: new OS user or browser profile, no notifications, no personal bookmarks, realistic but fake data, no secrets on screen.
2. Record at 1080p or 4K at 30 or 60 fps; record the screen at a scaled resolution so UI text is large.
3. Record voiceover separately in a quiet room with a USB or XLR microphone; read from the script.
4. Edit: cut every pause, zoom on the active region, highlight clicks, keep text on screen for at least reading time.
5. Captions: upload an SRT file to platforms that support it and burn captions into feed cuts (most feed viewing starts muted; heuristic).
6. Export masters: 16:9 horizontal, 9:16 vertical (reframe, do not just letterbox), and 1:1 or 4:5 for feeds that favour it.
7. Make a custom thumbnail and a strong first frame.
8. Name files predictably (`flakehound-film-60s-16x9-v3.mp4`) and keep the project files: you will re-cut for every release.

## Platform cuts and limits

Every figure below is the author's understanding at the time of writing; platforms change limits often. Check the linked help centre before exporting.

| Platform | Aspect ratios | Length (author's understanding) | Notes |
|---|---|---|---|
| YouTube (long-form) | 16:9 | Up to 15 min by default; longer after account verification | Custom thumbnails need a verified account; chapters from timestamps. [YouTube Help](https://support.google.com/youtube/) |
| YouTube Shorts | 9:16 (or square) | Up to 3 minutes (extended from 60 s in 2024) | See [short-form video](../04-channels/social/short-form-video.md) |
| X | 16:9, 1:1, 9:16 supported | About 2 min 20 s for standard accounts; much longer for Premium subscribers | Native upload autoplays; check the X Help Center |
| LinkedIn | 16:9, 1:1, 4:5, 9:16 | Up to about 15 min for organic uploads from desktop | Captions file supported; see [LinkedIn](../04-channels/social/linkedin.md) |
| TikTok | 9:16 | Uploads up to around 10 min; in-app longer limits have appeared | Check TikTok Help Center |
| Instagram Reels | 9:16 | Up to several minutes in recent versions; check current limit | Keep key content in the centre safe zone |
| Product Hunt | Gallery accepts a YouTube link plus images | Keep it under about 2 min (heuristic) | See [Product Hunt](../04-channels/launch-platforms/product-hunt.md) |
| GitHub README | GIF, or uploaded MP4/MOV | Short loops | File-size caps apply; check GitHub Docs |
| Hacker News | No embeds | — | Link to a page with the demo; video-only landing pages do poorly (heuristic). See [Hacker News](../04-channels/launch-platforms/hacker-news.md) |

## Titles, thumbnails and captions

- **Title:** outcome plus object, not the brand alone. "Find flaky tests in 30 seconds, locally" beats "Introducing Flakehound".
- **Thumbnail:** one face or one striking result, three words or fewer, high contrast, readable at phone size.
- **Description:** the one-liner, the install command, links, chapters.
- **Captions:** proof-read auto-captions; product names are where they fail.
- **Accessibility:** describe essential visuals in voiceover or text, avoid flashing transitions, provide a transcript on the landing page (also helps search and AI engines; see [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).

## Live demos

1. Rehearse three times on the actual machine and network you will use.
2. Keep a pre-recorded fallback of every step and say openly if you switch to it.
3. Use realistic data the audience recognises; a demo on a famous open-source repository (with permission norms respected) is more convincing than a toy example (heuristic).
4. Plan the Q&A: the top five objections and their answers come from the [content inventory canned replies](./06-launch-content-inventory.md).
5. Record it: a live session becomes walkthrough footage and clips.

## Examples worth studying

The author recalls these as widely discussed launch videos; search for them by name on YouTube rather than relying on deep links here, and confirm they are still public.

- **Dropbox's original explainer and demo videos** (around 2008–2009): the canonical example of a simple screen demo validating demand before the product was broadly available; covered in the startup case studies ([startups and SaaS](../10-case-studies/02-startups-and-saas.md)).
- **Apple's original iPhone keynote (2007):** the reference structure for a live demo built around three crisp claims.
- **OpenAI and Google AI model launch demos** (for example GPT-4o's live voice demo in 2024): short, unedited capability demos that travelled as clips; see [AI launches](../10-case-studies/03-ai-launches.md).
- **Terminal casts in popular CLI READMEs** (for example Charm's tools, which use VHS): the model for the developer-tool loop.

Do not copy their production values; copy their structure: result first, one idea, real product on screen.

## Mistakes that kill it

- Logo animation or intro music before the product appears.
- Showing a mock-up, rendered UI or cherry-picked output the product cannot reproduce; this is also an ethics and trust problem ([ethics and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- Text too small to read on a phone.
- One horizontal export letterboxed into vertical feeds.
- Out-of-date footage after a UI change; keep the script and re-record.
- Hosting the only copy behind a third-party player that breaks on launch day.

## Related

- [Launch content inventory](./06-launch-content-inventory.md) · [Brand visuals and press kit](./05-brand-visuals-and-press-kit.md) · [Website and landing page](./01-website-and-landing-page.md)
- [YouTube](../04-channels/social/youtube.md) · [Short-form video](../04-channels/social/short-form-video.md) · [X](../04-channels/social/x-twitter.md)
- [Launch video script template](../11-templates/launch-video-script.md) · [Master timeline](../05-launch-execution/01-master-timeline.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [short-form video](../04-channels/social/short-form-video.md), [YouTube](../04-channels/social/youtube.md), [GitHub repo and README](./03-github-repo-and-readme.md), [case studies](../10-case-studies/01-open-source-and-developer-tools.md).
- Official pages named in the text: [YouTube Help](https://support.google.com/youtube/), [asciinema](https://asciinema.org/), [VHS](https://github.com/charmbracelet/vhs), [OBS Studio](https://obsproject.com/), vendor home pages for each paid tool listed.
- Budget ranges are heuristics, not quotes.

**Verify before relying on this:**

- YouTube Shorts maximum length (3 minutes) and long-form 15-minute default for unverified accounts — YouTube Help.
- X video length limit for standard and Premium accounts — X Help Center (media upload page).
- LinkedIn organic video length and aspect ratios — LinkedIn Help.
- TikTok and Instagram Reels upload length limits — TikTok Help Center and Instagram Help Center.
- GitHub README video and GIF file-size limits — GitHub Docs (attaching files).
- Current free-tier and paid prices of Screen Studio, Descript, Loom, CapCut, Arcade, Storylane, Navattic, Supademo — each vendor's pricing page.
- Agency and freelance budget ranges — two or three quotes from freelancers or studios.
