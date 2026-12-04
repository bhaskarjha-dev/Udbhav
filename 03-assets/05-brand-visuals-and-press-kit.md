# Brand Visuals and Press Kit

> **Phase:** P0–P3 · **Outcomes:** O1, O6, O7, O9, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Brand at launch is recognition and trust, not art.** A name people can spell and search, a simple mark that works at 16 px, two colours and one typeface, applied identically everywhere, beats an expensive identity used inconsistently (heuristic).
- **Check the name before anything else:** search collisions, domain, package-registry names, social handles and trademarks. Renaming after launch throws away accumulated attention and links.
- **Screenshots and the OG card do more work than the logo.** They are what people see in feeds, link previews, Product Hunt galleries and articles. Make them legible at phone size and show real output.
- **Publish a press kit at a stable URL (`/press` or `/media`) before T-7:** one-paragraph and one-sentence descriptions, fact sheet, logos, screenshots, demo video, founder bios and headshots, contact, and usage guidance. Journalists, newsletter writers, podcast hosts and partners all use it.
- **Tier S does this in a weekend with free tools;** Tier M hires a freelance designer for the mark and templates; Tier L has a brand guideline and a newsroom.

## Name

Checks, in order (all free):

1. **Search collision:** search the name plus your category on the web, GitHub and app stores. If the first page belongs to someone else in tech, pick another name (heuristic).
2. **Domain:** `.com` is not required for developer tools; `.dev`, `.io`, `.ai`, `.app` and `.sh` are common. Buy obvious typos if cheap.
3. **Registries:** the package name on npm, crates.io, PyPI, Homebrew and Docker Hub, and the GitHub organisation ([package registries](../04-channels/developer-ecosystem/package-registries-and-marketplaces.md)).
4. **Handles:** X, Bluesky, LinkedIn page, YouTube, Discord vanity invite, Product Hunt.
5. **Trademark:** search the national register where you will trade (for example USPTO's search in the US, EUIPO in the EU, WIPO's Global Brand Database across many offices). This is not legal advice; consult a trademark attorney before investing heavily in a name ([ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
6. **Say-and-spell test:** say it to three people; can they type it into a search box? Unique, searchable names also help in short-form video and AI answers, where links are scarce ([short-form video](../04-channels/social/short-form-video.md), [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).

*Flakehound (fictional)* passes: distinctive, describes the job (hunting flaky tests), one spelling, `flakehound.dev`, `flakehound` free on registries (fictional).

## Logo, colour and type

| Element | Minimum viable (Tier S) | Better (Tier M–L) |
|---|---|---|
| Mark | Simple glyph or wordmark that reads at 16×16 favicon and 512×512 avatar | Designer-made mark with lockups (horizontal, stacked, icon) |
| Colours | 1 primary, 1 accent, neutrals; check text contrast against WCAG AA | Full palette with dark-mode variants |
| Type | One open-licensed family (e.g. from Google Fonts) for headings and body; one monospace for code | Licensed brand typeface |
| Files | SVG master; PNG at 512, 1024; favicon set; light and dark versions | Plus EPS/PDF for print, animated logo for video |
| Rules | Clear space, minimum size, do-not list | Brand guideline document |

Tools: Figma (free tier), Inkscape (free), Penpot (free, open source), Canva (free tier) for templates. Freelance logo design ranges widely, roughly a few hundred to a few thousand dollars; agency identities cost far more (heuristic). Avoid AI-generated logos you cannot trademark or that resemble existing marks; check the terms of the generator you use.

## Screenshots

1. Use real product output on realistic data; never mock-ups the product cannot reproduce.
2. One message per screenshot, with a short caption overlaid or beneath ("Explains the cause, not just the failure").
3. Crop tight; enlarge UI or terminal font; hide personal data, tokens and notifications.
4. Produce sets at the ratios channels need: 16:9 for press and blog, the Product Hunt gallery size (check its current spec), app-store sizes for mobile (check Apple and Google developer documentation), and square for social.
5. Light and dark versions if your product supports both.
6. Keep source files so you can regenerate after UI changes; stale screenshots erode trust.

## Social banners and OG images

| Asset | Common size (author's understanding) | Notes |
|---|---|---|
| Open Graph / link card | 1200×630 | Large text (product + one-liner), logo, high contrast; set `og:image` and `twitter:card` ([landing page](./01-website-and-landing-page.md)) |
| GitHub social preview | 1280×640 | Set in repository settings ([GitHub repo and README](./03-github-repo-and-readme.md)) |
| X header | 1500×500 | Keep key content centred; avatar overlaps lower left |
| LinkedIn company cover | Check LinkedIn Help (sizes have changed) | — |
| YouTube banner | 2560×1440 with a central safe area | See [YouTube](../04-channels/social/youtube.md) |
| Avatar | Square, ≥ 400×400, legible as a circle | Same mark on every platform |

Test every link card with the platforms' preview tools (for example LinkedIn's Post Inspector) before launch day, since platforms cache cards.

For dynamic OG images per page (blog posts, docs), frameworks offer generators (for example Vercel's `@vercel/og`); a single static card is fine at Tier S.

## Press kit contents

Host it as a web page with a single downloadable ZIP. Everything should be usable without contacting you.

| Item | Spec | Why |
|---|---|---|
| Boilerplate | One sentence, one paragraph (≈ 50 words), long (≈ 150 words) | Writers copy these verbatim |
| Fact sheet | Name, launch date, founder(s), location, licence/pricing, platforms, key numbers you can stand behind, website, contact | Saves the writer a round trip |
| Launch announcement | Link to the launch blog post and, at Tier L, the press release | Primary source to cite |
| Logos | SVG + PNG, light/dark, icon-only, with usage rules | Correct logos in articles and partner pages |
| Screenshots | 4–8 high-resolution, captioned, light/dark | Articles need images |
| Product video | Link to the launch film and walkthrough, plus downloadable MP4 | Embeds and B-roll ([launch video](./02-launch-video-and-demos.md)) |
| Founder bios and headshots | 50- and 150-word bios; 2 high-resolution photos, credited | Profile pieces and podcast pages |
| Quotes | One or two attributable quotes from the founder; customer quotes only with written permission | Never invent or ghost-attribute quotes |
| Milestones / timeline | Dated history | Context for "why now" |
| Press coverage | Links once it exists | Social proof for the next writer |
| Contact | A monitored email (press@), response time | Deadlines are hours, not days |
| Usage terms | "Free to use in editorial coverage" | Removes hesitation |

Tier S: a `/press` page with boilerplate, logos, three screenshots, the demo link, one bio and a contact email is enough. Tier L: a newsroom with releases, embargo process and a media contact list ([press and media relations](../04-channels/amplification/press-and-media-relations.md)).

### Real examples to study

The author knows these companies publish brand or press resources; their exact URLs move, so search for "[company] brand assets" or "[company] press kit" rather than relying on deep links:

- **GitHub** — logos and usage guidelines for the Octocat and wordmark.
- **Stripe** — newsroom with press assets and brand guidance.
- **Slack** — brand guidelines and media kit.
- **Figma** — press page with logos and product imagery.
- **Discord** — branding page with logo files and colour values.
- **Notion** — press and brand resources.

Open-source projects such as **Rust**, **Kubernetes** (via the CNCF artwork repository) and **Python** publish logo files and trademark-use policies; study these for an OSS project's equivalent.

What to copy: a single page, a one-click ZIP, explicit do-and-don't usage, light and dark logo variants, and a named contact.

## Consistency across channels

Run this audit at T-7 and after every rebrand:

- [ ] Same avatar on GitHub, X, Bluesky, LinkedIn, YouTube, Discord, Product Hunt, registries.
- [ ] Same one-liner in the GitHub description, site meta description, social bios and registry descriptions ([message spine](./06-launch-content-inventory.md)).
- [ ] Same name capitalisation everywhere (Flakehound, not FlakeHound).
- [ ] Link in every bio points to the site, with UTM tags if you track ([analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).
- [ ] OG cards render correctly for the homepage, launch post and repo.
- [ ] Favicon and app icons present.
- [ ] Press page linked in the site footer.

## Procedure and timing

| When | Do |
|---|---|
| P0 / T-60+ | Name checks, domain, handles, registry names, trademark search |
| T-30 | Mark, colours, type; favicon; avatar on all handles |
| T-14 | Screenshot set; OG and social preview images; banners |
| T-10 | Press kit page and ZIP; bios and headshots |
| T-7 | Consistency audit; link-card tests |
| T+7 | Add coverage and launch numbers to the press page |
| T+30 | Refresh screenshots for any UI change; plan brand refinements, not a rebrand |

## Mistakes that kill it

- A name that collides with a well-known product or a trademark.
- A detailed logo that becomes a smudge as a favicon.
- Screenshots with tiny text or personal data visible.
- OG card missing, so every share shows a blank or random image.
- Press kit behind a form or a login.
- Invented quotes or customer logos used without permission.

## Related

- [Website and landing page](./01-website-and-landing-page.md) · [Launch video and demos](./02-launch-video-and-demos.md) · [Launch content inventory](./06-launch-content-inventory.md)
- [Press and media relations](../04-channels/amplification/press-and-media-relations.md) · [Press release and journalist pitch template](../11-templates/press-release-and-journalist-pitch.md)
- [Positioning and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

- Repository files relied on: [website and landing page](./01-website-and-landing-page.md), [GitHub repo and README](./03-github-repo-and-readme.md), [short-form video](../04-channels/social/short-form-video.md).
- Canonical references named: Open Graph protocol ([ogp.me](https://ogp.me/)), WCAG contrast guidance ([W3C WAI](https://www.w3.org/WAI/)), trademark registers ([USPTO](https://www.uspto.gov/), [EUIPO](https://euipo.europa.eu/), [WIPO](https://www.wipo.int/)).
- Brand-kit examples are named, not linked, because their deep URLs change.

**Verify before relying on this:**

- OG image 1200×630 recommendation — ogp.me and platform link-preview docs.
- GitHub social preview size 1280×640 — GitHub Docs (customising your repository's social media preview).
- X header 1500×500 and YouTube banner 2560×1440 with safe area — X Help Center and YouTube Help.
- LinkedIn company cover image size — LinkedIn Help.
- That GitHub, Stripe, Slack, Figma, Discord and Notion still publish public brand or press kits — each company's website.
- Logo-design price ranges — freelance marketplace quotes.
