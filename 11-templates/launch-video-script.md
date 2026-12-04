# Template: Launch Video Script

> **Phase:** P1–P2 · **Outcomes:** O1, O2, O3 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- You need the demo that sits at the top of the landing page, README, Product Hunt gallery, X thread and LinkedIn post.
- You are making three cuts from one recording: a **10–30 s loop** (GIF or muted autoplay), a **60–90 s launch video**, and a **3–10 min walkthrough** for YouTube.

Production, tools and recording setup are in [launch video and demos](../03-assets/02-launch-video-and-demos.md). Platform specifics are in [YouTube](../04-channels/social/youtube.md), [short-form video](../04-channels/social/short-form-video.md), [X](../04-channels/social/x-twitter.md) and [LinkedIn](../04-channels/social/linkedin.md).

## Rules in 60 seconds

- **Show the product doing the thing in the first five seconds.** No logo intro, no "Hi, I'm…". Viewers decide almost immediately whether to keep watching `(heuristic)`.
- **Problem → demo → result → call to action.** The demo is most of the runtime.
- **Write for mute.** Burned-in captions or on-screen text carry the message; many feeds autoplay muted `(heuristic)`.
- **Real product, real data, real speed.** If you speed up a long step, label it ("sped up 4×"). Never stage results the product cannot produce.
- **One call to action**, on screen at the end and in the post text.
- **Fit the slot:** vertical 9:16 for Shorts, Reels and TikTok; 16:9 for YouTube, landing pages and Product Hunt; square or 4:5 works in most feeds. To the author's knowledge, YouTube Shorts allow up to 3 minutes and YouTube titles up to 100 characters with descriptions up to 5,000 characters; check the current limits in YouTube Help and the canonical [YouTube](../04-channels/social/youtube.md) and [short-form video](../04-channels/social/short-form-video.md) files.
- **Upload natively** to each platform rather than posting a YouTube link where native video is favoured `(heuristic)`.

## Fill-in template (60–90 s launch cut)

```text
TITLE: [Name]: [result] (≤ 100 characters on YouTube; front-load the result)
LENGTH TARGET: 60-90 s    FORMAT: 16:9 master; 9:16 recut

| Time      | Visual                                   | Voice-over / on-screen text                         |
|-----------|------------------------------------------|-----------------------------------------------------|
| 0:00-0:05 | The result on screen (the "after")       | TEXT: [Result in ≤ 8 words]                         |
| 0:05-0:15 | The pain: the familiar bad moment        | VO: "[Situation in one sentence.]"                  |
| 0:15-0:20 | Name + one-liner card (2 s max)          | VO: "[Name] [does what] for [whom]."                |
| 0:20-0:55 | Demo, real time: step 1 → 2 → 3          | VO: short narration of what's happening and why it matters. TEXT: step labels |
| 0:55-1:05 | The result, zoomed; one proof point      | VO: "[What the viewer gets.]" (real numbers only)   |
| 1:05-1:15 | Install/sign-up line + URL on screen     | VO: "[One CTA.]" TEXT: [command or URL]              |
| 1:15-1:20 | End card: logo, URL, (licence/price)     | silent                                              |

CAPTIONS: burned in for social cuts; uploaded .srt for YouTube.
MUSIC: low, licensed, optional. Voice must stay intelligible.
```

### 15-second loop (GIF / muted autoplay)

```text
0-3 s   Command or click that starts it          TEXT: [verb] [object]
3-11 s  The product working (real, trimmed)      TEXT: step label
11-15 s The result, held long enough to read     TEXT: [Result] · [URL]
Loop back cleanly to frame 1.
```

### 3–10 min walkthrough (YouTube)

```text
0:00  Cold open: the result (5-10 s)
0:10  Who this is for, and the problem (30 s)
0:40  Install / sign-up, real time
1:30  First use on a realistic example
3:00  Two deeper features
5:00  Limitations and what's next
5:30  CTA: link in description, docs, community
Chapters in the description with timestamps; first two lines of description = what + link.
```

## Worked example (Flakehound, fictional, 75 s)

*Flakehound is fictional. Counts are example values from a demo repository you would build for the recording.*

| Time | Visual | Voice-over / on-screen text |
|---|---|---|
| 0:00–0:05 | Terminal: `flakehound repro checkout.spec.ts:88 --seed 4127` → red FAIL, first try | TEXT: "A flaky test, reproduced on the first try." |
| 0:05–0:15 | CI page: same job failed, then green on retry; cursor hovers "Re-run" | VO: "It failed in CI, passed on retry, and nobody can make it fail again." |
| 0:15–0:20 | Card: "Flakehound — find, reproduce and explain flaky tests. Open source." | VO: "Flakehound finds flaky tests on your machine and tells you why." |
| 0:20–0:35 | `brew install flakehound`; `flakehound hunt --runs 50` in a demo Jest repo; progress bar (label "sped up 8×") | VO: "Install it and run hunt. It reruns your suite fifty times with shuffled order and varied timing." |
| 0:35–0:50 | Report: 3 of 412 tests flagged (example values), each with cause "shared state", "timing", "order" | VO: "Three tests changed result. Each one gets a likely cause and the line that differs." |
| 0:50–1:00 | Copy the `repro` line, run it, it fails; open the file at line 88 | VO: "Copy the repro line and it fails again, deterministically, so you can debug it." |
| 1:00–1:08 | GitHub Action comment on a pull request: "New flaky test detected" | VO: "In CI, the Action flags new flaky tests on the pull request that introduced them." |
| 1:08–1:15 | `brew install flakehound` · flakehound.dev · "MIT · Jest, Vitest, pytest, Go, cargo" | VO: "It's free and open source. Install it from flakehound.dev." |

**Recut for vertical (35 s):** keep 0:00–0:05, cut the CI page to 3 s, demo to 15 s, repro to 7 s, end card 5 s; enlarge the terminal font so text is legible on a phone.

## Variations

### Non-developer product (fictional example: a meal-planning app)

| Time | Visual | Voice-over / text |
|---|---|---|
| 0:00–0:05 | Phone: a full week of dinners and a shopping list appear | TEXT: "Next week's dinners, planned in 5 minutes." |
| 0:05–0:15 | Fridge, a parent scrolling recipes late at night | VO: "Every Sunday: what are we eating, and what do we need to buy?" |
| 0:15–0:45 | Real app, real taps: pick household, dislikes, budget → plan → swap one meal | VO narrates each tap. |
| 0:45–0:55 | Shopping list sorted by aisle, shared to partner | VO: "One list, sorted by aisle, shared with whoever's shopping." |
| 0:55–1:05 | App-store badges, price or "free for 30 days" (only if true) | VO: "[CTA]" |

Film with real hands on a real phone or a clean screen recording; skip stock footage of smiling families.

### Founder-to-camera intro (Product Hunt, LinkedIn)

30–60 s: face for the first 10 s (who you are, the problem in one line), then screen recording for the demo, then face again for the ask. People respond to the maker when the maker is the story `(heuristic)`.

### AI product or model

Show unedited inputs and outputs, include one failure or limitation, and state the model and settings. Cherry-picked demos are found out fast; see [AI launches](../10-case-studies/03-ai-launches.md).

### Hardware

Show the object being used in real conditions, at real speed, with sound; state what is prototype and what ships.

## Pre-flight checklist

- [ ] Product visible doing the job within 5 s.
- [ ] Every result shown is what the shipping product produces; sped-up segments labelled.
- [ ] All numbers real, or the demo repo labelled as a demo; no invented user counts.
- [ ] Captions burned in for social cuts; `.srt` uploaded on YouTube; spelling checked.
- [ ] Text readable on a phone (large terminal font, high contrast, zoom on the key line).
- [ ] No secrets, tokens, personal data or customer names in any frame.
- [ ] Music licensed for the platform.
- [ ] Cuts exported: 16:9 master, 9:16 vertical, 15 s loop/GIF under the size your README host and Product Hunt accept (check [Product Hunt](../04-channels/launch-platforms/product-hunt.md) and [GitHub repo and README](../03-assets/03-github-repo-and-readme.md)).
- [ ] YouTube title front-loads the result; description's first two lines contain what it is and the link; chapters added.
- [ ] Thumbnail shows the result with three to five words, not the logo.
- [ ] Uploaded natively to each feed and scheduled per the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

## Common mistakes

- A 10-second animated logo before anything happens.
- Explaining the architecture before showing the result.
- Mocked-up UI or an AI-generated "demo" that is not the product.
- Narration that needs sound to make sense on a muted feed.
- Tiny terminal text recorded on a 4K screen.
- Background music louder than the voice.
- Uploading one 16:9 file everywhere, letterboxed in vertical feeds.
- Ending without a URL on screen.

## Related

- [Launch video and demos](../03-assets/02-launch-video-and-demos.md)
- [YouTube](../04-channels/social/youtube.md) · [Short-form video](../04-channels/social/short-form-video.md)
- [Landing page copy](landing-page-copy.md) · [Product Hunt kit](product-hunt-kit.md) · [X launch thread](x-launch-thread.md)

## Sources and verification

This file was written from the author's knowledge without web verification; platform rules defer to the web-researched [YouTube](../04-channels/social/youtube.md) and [short-form video](../04-channels/social/short-form-video.md) files.

Repository files relied on: [YouTube](../04-channels/social/youtube.md), [short-form video](../04-channels/social/short-form-video.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [PLAYBOOK.md](../PLAYBOOK.md).

**Verify before relying on this:**

- YouTube Shorts maximum length of 3 minutes: YouTube Help, "Upload YouTube Shorts".
- YouTube title limit of 100 characters and description limit of 5,000 characters: YouTube Help, video details.
- Product Hunt gallery and video requirements (format, YouTube link vs upload, thumbnail size): Product Hunt's posting help pages, and [Product Hunt](../04-channels/launch-platforms/product-hunt.md).
- GitHub's file size limits for images and videos embedded in a README or issue: GitHub Docs, attaching files.
- Native video length limits on X and LinkedIn: X Help Center media guidance and LinkedIn Help video specifications.
