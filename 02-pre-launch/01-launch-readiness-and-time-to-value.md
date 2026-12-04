# Launch Readiness and Time-to-Value

> **Phase:** P1 (T-90 to T-1) · **Outcomes:** O2, O1, O3 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Readiness is a measurable bar, not a feeling: five outsiders reach first value unaided, median time-to-first-value (TTFV) under your target (5 minutes for a developer tool, 60 seconds for a consumer web app), at least three of them come back within a week, and the site, repository and demo survive ten times your expected peak. Score it with the [readiness scorecard](../12-checklists/launch-readiness-scorecard.md).
- Run the TTFV audit below on a clean machine or fresh browser profile, with a stopwatch and a screen recording. Fix the slowest step first; repeat until two consecutive runs hit the target.
- The "wow in 30 seconds" test: someone who has never seen the product watches your top-of-page demo once and can say what it does and why they would want it. If not, fix Resonance before Reach.
- Make the first experience wall-free: one-line install, a playground or a demo that needs no account, sample data preloaded. Ask for the email after the value, not before.
- Spikes break hosted things, not static things. Serve the site from static hosting or behind a CDN, make the repository self-explanatory, and put rate limits, a queue and a fallback recording in front of any hosted demo.
- Before traffic: analytics with tagged links, a feedback channel, sponsor or pricing link live, licence, privacy note, terms if you collect data, name and handle clearance, security contact.
- If you are below the bar at T-14, move the date. A late launch costs little; a broken first impression costs the room `(heuristic)`.

## The readiness bar

Treat each row as a pass/fail gate. The thresholds are editorial judgment `(heuristic)`, set to be achievable by a solo builder and to catch the failures that most often waste a launch.

| # | Gate | Pass condition | How to measure | Equation term |
|---|---|---|---|---|
| 1 | Outsider success | 5 of 5 people from the target audience, not friends who already know it, reach first value without your help | Moderated or recorded sessions; you stay silent | Product truth, Conversion |
| 2 | TTFV | Median under target: developer CLI ≤ 5 min; library ≤ 10 min to a working snippet; consumer web app ≤ 60 s; B2B SaaS ≤ 15 min to a first useful result with sample data | TTFV audit (below) | Conversion |
| 3 | Return | ≥ 3 of the beta users used it again within 7 days, unprompted | Telemetry (opt-in) or asking | Retention |
| 4 | 30-second wow | 4 of 5 strangers explain it back after one viewing of the demo | Five-second and thirty-second tests, see [message testing](05-validation-and-message-testing.md) | Resonance |
| 5 | Spike survival | Site and demo handle 10× expected peak; repo readable with no external dependency | Load test, CDN check, demo kill-switch rehearsed | Conversion |
| 6 | Capture live | Email signup, star/follow prompt, sponsor or pricing link, community invite all work | Click every one from a phone | Capture |
| 7 | Measurement live | Tagged links per channel, analytics recording, "how did you hear" field | Test visits appear in the dashboard | All (diagnosis) |
| 8 | Trust basics | Licence, privacy note, terms if needed, security contact, name/handle clear | Checklist below | Product truth |
| 9 | Feedback path | Users can report a problem in one click and you will see it within an hour on launch day | Send a test report | Retention |
| 10 | Founder capacity | Launch day and T+1 to T+3 cleared in your calendar | Calendar | Operations |

Gates 1, 2 and 5 are hard: fail any one and you delay. The rest can be patched in the final week. This agrees with the gates in the [scorecard](../12-checklists/launch-readiness-scorecard.md), where product truth or TTFV scoring 0 or 1 is a no-go.

## Time-to-first-value audit

**First value** is the first moment a new user gets the outcome they came for, not the first screen. For Flakehound (fictional) it is "the CLI names a test as flaky and shows the reproduction seed", not "the binary installed". For a note-taking app it is "my first note synced to my phone", not "account created". Write your first-value moment down in one sentence before you start.

### Procedure

1. **Set up a clean environment.** A fresh virtual machine, container or cloud dev box for developer tools; a new browser profile with no cookies, on a mid-range phone over throttled network, for consumer products. Your own laptop hides installed dependencies and cached logins.
2. **Start at the public entry point** the audience will actually click: the Show HN link, the Product Hunt page, the README, the app-store listing. Not your local build.
3. **Start a stopwatch and a screen recording.** Speak your thoughts aloud, or better, watch someone else do it.
4. **Log every step** in a table: step, time taken, decision required, error hit, reading required.
5. **Stop the clock at first value.** If 3× the target passes, stop anyway and record "fail at step N".
6. **Classify each step**: *remove* (not needed for first value: signup, email verification, configuration, tour), *defer* (needed later: billing, team invite, integrations), *automate* (detection, defaults, sample data), *shorten* (copy, fewer fields), *keep*.
7. **Fix in order of seconds saved per hour of work.** The top three fixes usually account for most of the time `(heuristic)`.
8. **Repeat with a new person each time** until two consecutive runs hit the target. Keep the recordings; the best one becomes raw material for your demo video.

### Worked example: Flakehound (fictional)

| Step | Before | After |
|---|---|---|
| Find install command | Scroll to "Installation" section, choose among 6 methods (40 s) | One command at the top of the README and site, per-OS tabs below (5 s) |
| Install | `cargo install` compiles for 3–4 min | Prebuilt binary via `brew`, `npx flakehound` or `uvx flakehound` (20 s) |
| Configure | Write `flakehound.toml` by hand (2 min) | Auto-detect test runner; config optional (0 s) |
| First run | Must run the whole suite 20 times (8 min) | `flakehound demo` runs a bundled sample suite with a known flaky test (30 s); `flakehound run --last-ci` reads existing CI logs (60 s) |
| Understand output | Raw JSON | Coloured summary naming the flaky test, failure rate and seed, plus a link to explanation (10 s) |
| **TTFV** | **~14 min** | **~1–2 min** |

The single biggest lever was offering first value without the user's own data: a bundled demo and a read-only mode over logs they already have. That pattern transfers to almost every product.

### TTFV patterns by product type

| Product | Wall to remove | Pattern |
|---|---|---|
| CLI / library | Compile time, config, dependencies | Prebuilt binaries, zero-config defaults, `npx`/`uvx`/Docker one-liners, a `demo` subcommand; see [docs and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md) |
| API / SDK | API key, billing | Sandbox key on the docs page, copy-paste curl that works, free tier without card |
| SaaS | Signup, empty state | "Try with sample data" button; social login; magic link; template gallery |
| Consumer app | Download, permissions, account | Web preview; ask for permissions only when needed; guest mode |
| AI model / agent | GPU, waitlist, key | Hosted playground with rate limits; example prompts; hosted notebook |
| Hardware | Physical shipping | Video of unboxing to first result; interactive simulator; reviewer units |
| Book / course | Purchase | Free first chapter or lesson that delivers one complete win |
| Research | Reproduction cost | Demo page, notebook, pretrained weights, a one-figure summary |

## The "wow in 30 seconds" test

1. Make the demo: a GIF or silent video of at most 30 seconds showing input → result, with the result on screen by second 10 `(heuristic)`.
2. Show it once to five people from the target audience who have never seen the product. No explanation.
3. Ask: "What does this do? Who is it for? Would you try it? What would stop you?"
4. Pass if four of five answer the first two correctly and at least three say they would try it. Otherwise change the demo or the one-liner, not the audience. See [positioning](../01-foundations/05-positioning-narrative-and-messaging.md) and [launch video and demos](../03-assets/02-launch-video-and-demos.md).

## Surviving a traffic spike

A front-page or viral day can bring tens of thousands of visitors in a few hours to a small project `(heuristic; see the platform files for what researched sources report, e.g.` [Hacker News](../04-channels/launch-platforms/hacker-news.md)`)`. Plan for 10× your best guess and assume the peak arrives in the first two hours.

### Static site (landing page, docs)

- Host on a static host or behind a CDN (for example GitHub Pages, Cloudflare Pages, Netlify, Vercel). Static files served from a CDN effectively do not fall over at launch-scale traffic; check each host's fair-use and bandwidth terms on its pricing page, since free tiers have limits.
- If the site runs on a CMS or a single server (WordPress, a small VPS), put a CDN in front with full-page caching, or export it to static for launch week.
- Compress images, avoid large autoplaying video files served from your own origin (embed from a video platform or serve through the CDN), and keep the page weight small.
- Third-party scripts (chat widgets, heavy analytics) are a common slow point; remove anything not needed for capture.
- Test: run a load test tool (for example `k6`, `hey` or `ab`) against a staging copy, and check page speed on a throttled phone.
- Have a fallback: if the site dies, the README or a hosted docs page must carry the same one-liner, demo and install command, and you post that link in comments.

### Repository

- GitHub itself absorbs the traffic; your risk is the experience, not uptime. The README must work as a landing page: one-liner, demo GIF, one-line install, badges, link to docs. See [GitHub repo and README](../03-assets/03-github-repo-and-readme.md).
- Large GIFs and images in the README should be committed or hosted on a reliable CDN, not on your own server.
- Release binaries attached to a tagged release; install scripts must not depend on your own server being up. If `curl | sh` points to your domain, make sure that domain is static and CDN-backed.
- Pre-write issue templates, a `CONTRIBUTING.md`, labels such as `good first issue`, and a pinned "Launch feedback" discussion so the flood of issues lands somewhere structured.
- Check package registries: the published version matches the README, and `brew`/`npm`/`PyPI`/`crates.io` installs work from a clean machine. See [package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md).
- Watch API rate limits if your install or first run calls the GitHub API anonymously; anonymous limits are low (check the current figure in GitHub's REST API rate-limit documentation).

### Hosted demo (playground, model, SaaS)

This is what breaks. Every request costs compute, and a free playground can also run up a bill.

1. **Cap spend first.** Set billing alerts and hard budget limits with your cloud or model provider. Decide the maximum you will spend on launch day and enforce it in code.
2. **Rate-limit per IP and per session**, and globally. Return a friendly "busy, here is the recording and the local install" page instead of an error.
3. **Queue expensive work** and show position in the queue; people tolerate waiting when they see progress `(heuristic)`.
4. **Cache** common inputs: preload the example prompts or sample datasets and serve their results from cache.
5. **Autoscale with a ceiling**, or pre-provision for the peak and scale down after T+3.
6. **Separate the demo from production** so the demo crashing does not take paying users down.
7. **Kill-switch**: an environment flag that swaps the live demo for a recorded walkthrough in under a minute. Rehearse it.
8. **Abuse**: assume someone will try prompt injection, crypto mining or spam via any free compute. Limit input size, run time and outbound network.
9. **Status**: a status page or a pinned post where you report problems; honest updates in the launch thread recover goodwill. See [crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md).

## Instrumentation and feedback (set up by T-14)

- **Tagged links** per channel (UTM parameters or short links), recorded in the [submission tracker](../12-checklists/channel-submission-tracker.md).
- **Privacy-respecting web analytics** on site and docs. For a CLI, telemetry must be opt-in or clearly disclosed with an off switch; developer audiences punish silent telemetry `(heuristic)`.
- **Archive platform data**: GitHub shows repository traffic for only a short recent window (check the current window in GitHub's traffic documentation), so export it daily during launch week.
- **"How did you hear about us?"** free-text field at signup or in the first-run message.
- **Feedback channel**: issue tracker, Discussions, a Discord or a simple email address, linked from the product itself.
- Detail: [analytics and attribution](../08-measurement/02-analytics-attribution-and-tooling.md) and [metrics](../08-measurement/01-metrics-and-kpis.md).

## Money and capture links live before traffic

- Open source: sponsor button (`.github/FUNDING.yml`), link to GitHub Sponsors or Open Collective; see [sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md).
- Commercial: pricing page or "team plan waitlist" (for Flakehound, a Flakehound Cloud interest form), checkout tested with a real card.
- Email list signup visible on site, docs and in the README; see [audience building](02-audience-building-and-waitlists.md).

## Trust, legal and security basics

Not legal advice; take professional advice for anything material.

- [ ] **Licence** file present and stated in the README (e.g. MIT for Flakehound); third-party licences compatible.
- [ ] **Name clearance**: search the trademark databases of your main markets (e.g. USPTO, EUIPO), the package registries, app stores and a web search for confusing names in the same category.
- [ ] **Handles and domains** registered: domain, GitHub organisation, registry names on every registry you will publish to, social handles.
- [ ] **Privacy note** describing what you collect (analytics, telemetry, emails) and why; required in many jurisdictions if you collect personal data (e.g. GDPR in the EU/UK).
- [ ] **Terms of service** for any hosted service.
- [ ] **Security**: `SECURITY.md` with a contact; secrets scanned out of the repository history; dependencies scanned; signed releases or checksums; 2FA on GitHub, registry and domain accounts.
- [ ] **Accessibility basics** on the site: alt text, contrast, keyboard navigation.

Detail: [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## T-90 to T-1 readiness timeline

| Window | Do |
|---|---|
| T-90 to T-60 | Write the first-value sentence; first TTFV audit; reserve name, domain, handles; licence; start beta recruitment ([beta seeding](03-beta-seeding-and-social-proof.md)) |
| T-60 to T-30 | Fix top three frictions; build demo mode and sample data; prebuilt binaries / no-signup path; analytics and feedback channels |
| T-30 | Baseline [scorecard](../12-checklists/launch-readiness-scorecard.md); 30-second wow test; start the demo video |
| T-30 to T-15 | Repeat TTFV audits until two consecutive passes; load test; spend caps; privacy, terms, `SECURITY.md` |
| T-14 to T-8 | Go/no-go score; capture and money links live; rehearse demo kill-switch |
| T-7 to T-1 | Clean-machine install from every registry; freeze features; fix only bugs; clear the calendar; final gate check with the [launch-day checklist](../12-checklists/launch-day-checklist.md) |

The full cross-workstream schedule is in the [master timeline](../05-launch-execution/01-master-timeline.md).

## Non-developer products

- **Consumer app**: TTFV is measured from store listing to first "aha" (first photo edited, first match). Test on a low-end Android phone. Store review can take days: submit the release build well before T-7 and use a phased or manual release so it goes live on your date; check current review guidance on Apple's App Store Review Guidelines and Google Play Console help pages.
- **SaaS**: provide sample data and a template; measure activation as a concrete event, not login.
- **Hardware**: readiness is fulfilment and support: units in stock or a delivery date you can keep, a returns policy, a support inbox staffed for launch week, and reviewer units out by T-30.
- **Book or course**: readiness means a free sample that delivers one complete win, a working checkout, and delivery tested end to end.

## Mistakes that kill it

- Testing the install on your own machine.
- A signup wall in front of the first experience on a channel that rewards try-it-now.
- A hosted demo with no spend cap or rate limit.
- Launching while a known crash or broken install remains "to fix after".
- Telemetry turned on silently.
- No way to capture the visitor who likes it but is not ready today.

## Related

- [Launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md)
- [Beta seeding and social proof](03-beta-seeding-and-social-proof.md)
- [Validation and message testing](05-validation-and-message-testing.md)
- [Docs, quickstart and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md)
- [Website and landing page](../03-assets/01-website-and-landing-page.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)
- [Solo developer open-source tool scenario](../09-scenarios/01-solo-developer-open-source-tool.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [PLAYBOOK.md](../PLAYBOOK.md) (step 1), [launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md) (Show HN rules and traffic), [GitHub repo and README](../03-assets/03-github-repo-and-readme.md), [package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md).
- Canonical references named: [Show HN guidelines](https://news.ycombinator.com/showhn.html); GitHub documentation on repository traffic and REST API rate limits; Apple App Store Review Guidelines; Google Play Console help; USPTO and EUIPO trademark search.
- All thresholds in the readiness bar and TTFV targets are editorial heuristics.

**Verify before relying on this:**

- How many days of repository traffic GitHub retains, and whether it can be exported — GitHub Docs, "Viewing traffic to a repository".
- The current anonymous and authenticated GitHub REST API rate limits — GitHub Docs, "Rate limits for the REST API".
- Bandwidth and fair-use limits on free tiers of GitHub Pages, Cloudflare Pages, Netlify and Vercel — each provider's pricing or limits page.
- Show HN's rule that sign-up pages are off topic — [Show HN guidelines](https://news.ycombinator.com/showhn.html).
- Typical App Store and Google Play review times and phased-release options — Apple App Store Review Guidelines and App Store Connect help; Google Play Console help.
- Whether a privacy notice is legally required for your analytics or telemetry — the data-protection regulator of each market (e.g. the UK ICO, EU national authorities); take legal advice.
