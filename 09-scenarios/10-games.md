# Scenario: Launching a Game

> **Phase:** P0–P4 (T-365 → T+365) · **Outcomes:** O4, O1, O8, O3, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

This is the plan for an indie developer or studio releasing a PC, console or mobile game. Games have their own attention economy: storefront algorithms, festivals, streamers and press embargoes. On PC the central currency is the **Steam wishlist**. Storefront mechanics below are from the author's knowledge of Steamworks documentation and platform practice; check each on the named official page before relying on it.

## TL;DR

- **Announce early, launch late.** Put the Steam "Coming Soon" page up months (often 6–12) before release and treat wishlists as the pre-launch list. Wishlisters are notified when the game releases and when it goes on discount (author knowledge; see Steamworks documentation).
- **Festivals are the biggest free spikes.** Steam Next Fest (held several times a year, with a playable demo) and curated showcases concentrate wishlists. Prepare a polished demo for one Next Fest; you can typically take part in one Next Fest per game (check rules).
- **Streamers and creators are the press of games.** Send keys early through a key-distribution service or directly, choose creators whose audience plays your genre, and make the game fun to watch.
- **Launch-week visibility is earned, not given.** Steam's discovery features respond to sales and engagement in the first days; a strong wishlist base converts into the early sales that unlock them (author knowledge; mechanics are partly undocumented).
- **Early access is a launch, not a soft beta.** It sets your review score and first impression; enter only with a game that is fun now and a public roadmap.
- **Console and mobile differ.** Console needs platform approval, certification and dev kits; mobile is ruled by app-store featuring, user acquisition and soft launches.

## Who this is for and what winning looks like

| Rank | Outcome | Winning at T+90 | Winning at T+365 | Detail |
|---|---|---|---|---|
| 1 | O4 Revenue | Launch sales recoup a meaningful share of development cost | Long-tail sales through discounts and updates | [Monetization models](../07-monetization-and-funding/01-monetization-models.md) |
| 2 | O1 Attention | Wishlist base large enough for launch visibility; coverage by creators in genre | Featured in seasonal sales and bundles | [Channel map](../04-channels/00-channel-map-and-prioritization.md) |
| 3 | O3 Advocacy | "Very Positive" or better user reviews | Players recommending and streaming it unprompted | [Virality mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md) |
| 4 | O8 Community | Active Discord; playtesters who return | Mod or level-sharing community | [Community](../06-post-launch-growth/02-community-and-contributors.md) |
| 5 | O10 Durable discoverability | Steam tags and "More like this" associations correct | Steady organic traffic from storefront recommendations | below |
| 6 | O9 Partnerships | Publisher or port offers | Console ports, subscription-service deal | [Partnerships](../04-channels/amplification/partnerships-integrations-and-comarketing.md) |
| 7 | O5 Investment | Wishlists and demo data used in publisher pitches | Funding for the next game | [Fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md) |

**Floor:** enough wishlists and reviews to justify updates and a port. **Stretch:** a breakout driven by streamers, with word of mouth carrying sales for a year.

## Launch Equation diagnosis

| Term | Game question | Typical failure | Fix |
|---|---|---|---|
| Product truth | Is it fun in the first 10–30 minutes? | Slow opening; bugs | Playtests with strangers; watch, don't ask |
| Reach | Do wishlisters and streamers know it exists? | Store page late; no festival | Coming Soon page early; Next Fest; creator outreach |
| Resonance | Does the capsule art and trailer say the genre and hook at a glance? | Generic art; trailer opens with logos | Capsule tested; trailer shows gameplay in the first seconds |
| Conversion | Do store visitors wishlist or buy? | Weak screenshots, unclear genre, wrong tags | Rewrite short description; GIFs; correct tags |
| Retention | Do players keep playing past the first hour? | Content runs out; difficulty spikes | Pacing fixes from playtest data |
| Referral | Do players share clips and recommend? | Not shareable; no co-op or stories | Moments worth clipping; streamer-friendly mode; review prompts |

The common bottleneck for indies is **Resonance on the store page** (hook and art), then **Reach** (too few wishlists at launch). Market the hook before you build all the content (heuristic).

## Channel stack

| Priority | Channel | Role | Tier | Detail |
|---|---|---|---|---|
| Must | Steam store page (Coming Soon) | Collects wishlists; the main shelf on PC | S / M / L | below |
| Must | Trailer, capsule art, screenshots, GIFs | Carry every channel | S / M / L | [Launch video](../03-assets/02-launch-video-and-demos.md), [Press kit](../03-assets/05-brand-visuals-and-press-kit.md) |
| Must | Playable demo and Steam Next Fest | Biggest free wishlist spike | S / M / L | below |
| Must | Streamers and YouTubers | Primary earned reach | S / M / L | [Influencers and creators](../04-channels/amplification/influencers-and-creators.md), [YouTube](../04-channels/social/youtube.md) |
| Must | Discord community and email list | Owned audience, playtesters | S / M / L | [Communities](../04-channels/social/discord-slack-telegram-communities.md), [Email](../04-channels/amplification/email-and-owned-audience.md) |
| Should | Short-form video (dev clips, gameplay) | Viral discovery for visual games | S / M | [Short-form video](../04-channels/social/short-form-video.md) |
| Should | Reddit (genre and game-dev communities, with care) | Enthusiast reach; strict self-promotion rules | S / M | [Reddit](../04-channels/launch-platforms/reddit.md) |
| Should | Games press under embargo | Reviews, aggregator scores | M / L | [Press](../04-channels/amplification/press-and-media-relations.md) |
| Should | Showcases and events (digital showcases, expos) | Wishlist bursts, publisher meetings | M / L | [Events](../04-channels/amplification/events-conferences-and-talks.md) |
| Could | X and Bluesky dev communities | Developer and press network | S / M | [X](../04-channels/social/x-twitter.md) |
| Could | Paid ads | Usually weak for premium PC indies; central for mobile | M / L | [Paid advertising](../04-channels/amplification/paid-advertising-and-sponsorships.md) |

## How storefront visibility works (Steam, author knowledge)

Confirm each point in the Steamworks documentation (partner.steamgames.com) on store visibility, wishlists, Next Fest and pricing.

- **Steam Direct fee:** a fee per game (US$100 in the author's knowledge), recoupable once the game earns a threshold of revenue (US$1,000 gross in the author's knowledge).
- **Revenue share:** Valve's standard share is 30%, falling to 25% and 20% above high revenue thresholds per game (US$10 million and US$50 million in the author's knowledge).
- **Coming Soon page:** must be public for a minimum period before release (at least two weeks in the author's knowledge) and passes a store review before it goes live; the build is reviewed separately before launch.
- **Wishlists:** wishlisters receive an email when the game launches (including from early access) and when it is discounted. Wishlists are a strong input to pre-release visibility lists such as "Popular Upcoming".
- **Release visibility:** new releases appear in discovery queues and "New & Trending" depending on performance; Steam's recommendation systems weigh sales, engagement and player similarity. Valve publishes talks and documentation on discovery but not exact formulas.
- **Tags:** user-applied and developer-applied tags drive "More like this" and recommendations; set them carefully.
- **Next Fest:** a multi-day festival of playable demos, held several times a year (commonly February, June and October). Registration closes weeks before; there are eligibility rules (unreleased game, demo available, participation limited per game).
- **Events and sales:** Steam runs seasonal sales and themed festivals; discounts have cooldown and pricing rules (for example, minimum gaps between discounts and a period after launch before the first discount — check the current discounting rules).
- **Updates and events:** posting events and updates through the store keeps the game in followers' feeds.

Other PC stores: **Epic Games Store** (88/12 revenue split in the author's knowledge), **GOG** (curated), **itch.io** (open revenue share chosen by the developer, default 10% in the author's knowledge; strong for jams and experimental games). Check each store's developer terms.

## Timeline

| When | What |
|---|---|
| T-365 → T-270 | Find the hook; vertical slice; test capsule art and GIFs on social; start Discord |
| T-270 | Steam Coming Soon page live with trailer; announcement to press list and creators; begin wishlist tracking |
| T-240 → T-120 | Monthly devlogs; short-form clips; enter digital showcases where curated submissions open; playtests (Steam Playtest feature is an option) |
| T-150 → T-90 | Polished demo; apply for Steam Next Fest; creator outreach for the festival |
| Next Fest | Demo live; livestreams on your store page; reply to every comment; collect feedback |
| T-60 | Set release date (avoid weeks with major releases in your genre and big Steam sales); press and creator list finalised; key distribution set up |
| T-30 | Review keys to press under embargo; streamer keys (often embargoed to launch or a preview date); launch trailer finished |
| T-14 | Build submitted for review; store page final; launch discount decided (launch discounts are allowed within limits) |
| T-7 → T-1 | Previews go live if allowed; Discord launch plan; support and patch plan ready |
| T0 | Release; embargo lifts; launch trailer; wishlist email sent automatically |
| T+1 → T+14 | Hotfixes daily; respond to reviews; creator second wave |
| T+30 → T+365 | Content updates as "launches"; seasonal sales; ports; bundles |

## Launch-day sequence

1. **Release at a time that suits your largest audience** and leaves your team awake for the first 12 hours; many indies release on a weekday at a time convenient for both North America and Europe (heuristic).
2. **Review embargo** lifts at the same moment or shortly before; publish the accolades trailer later once quotes exist.
3. **Post** to Discord, email list, social and the store's own announcement feature.
4. **Watch the first reviews and crash reports.** A hotfix on day one is normal; silence is not.
5. **Thank streamers publicly** and share clips (with permission).
6. **Do not** ask for positive reviews in exchange for anything, offer keys for reviews conditionally, or post reviews from your team. Steam's rules forbid manipulating reviews.

## Streamers, key distribution and press

- **Selection:** choose creators who play your genre and whose recent videos are similar games; a creator with 5,000 engaged viewers in your genre can outperform a generalist with ten times more (heuristic).
- **Keys:** generate Steam keys through Steamworks; key-distribution services (for example Keymailer, Lurkit, Woovit) verify creators and track coverage; check their terms and costs. Watch for key scammers posing as creators; verify by contacting through the channel's listed address.
- **Rights:** state clearly that streaming and monetising videos is allowed; include a streamer mode for licensed music.
- **Press embargoes:** send keys with the embargo date, time and time zone in the email subject and body; send a review guide (length, features, known issues). Aggregators such as OpenCritic and Metacritic collect press scores.
- **Paid creator content** must be disclosed under advertising rules.

## Early access, console and mobile

### Early access

- Use it when community feedback will genuinely shape the game and the current version is fun. Steam requires an early access FAQ on the store page describing plans; check current rules.
- Price below planned full price and keep promises in a public roadmap; reviews from early access stay on the page.
- The 1.0 release is a second launch: plan it like one.

### Console

- Requires registration and approval with each platform holder (Nintendo, Sony, Microsoft), dev kits, age ratings (ESRB, PEGI, IARC for digital), and certification against technical requirements. Lead time is months; porting partners are common.
- Storefront visibility on consoles depends heavily on platform featuring and showcases; platform-holder relationships matter.
- Subscription services (for example Xbox Game Pass) can be a funding and reach deal.

### Mobile

- App stores take 30% by default, with a 15% rate for small developers under programmes on both Apple and Google (author knowledge; check terms).
- Discovery depends on store featuring, app store optimisation and paid user acquisition; free-to-play economics require retention and monetisation data.
- **Soft launch** in a few smaller markets to tune retention and costs before a global launch is standard practice for mobile (heuristic).
- Pre-registration (Google Play) and pre-orders (App Store) work as wishlists. See the [consumer mobile app scenario](06-consumer-mobile-app.md).

## Budget by tier

| Item | Tier S | Tier M | Tier L |
|---|---|---|---|
| Store and fees | Steam Direct fee | Plus console dev costs | Multi-platform |
| Trailer | Self-cut gameplay trailer | Professional trailer editor | Agency |
| Capsule art | Commission one artist | Several iterations, A/B tests | Art team |
| Creators | Keys only | Key service plus some sponsored streams | Influencer campaign |
| PR | DIY press list | Freelance PR around launch | Publisher or agency |
| Events | Digital showcases, Next Fest | Booth at regional expos | Major shows |
| Ads | None | Small tests | Paid UA (essential on mobile) |

## Monetization and funding path

- **Premium:** launch price, launch discount, seasonal sales, DLC and soundtrack.
- **Free-to-play:** cosmetics, battle passes; requires live operations.
- **Funding:** publishers (offering advances and marketing for a revenue share), platform deals, grants and funds in some countries, crowdfunding for community-driven projects. Use wishlists, demo playtime and Next Fest results as evidence ([fundraising](../07-monetization-and-funding/03-fundraising-and-investor-attention.md)). Not legal or financial advice: read publishing contracts with a lawyer.

## Metrics and honest expectations

| Metric | What it tells you | Planning note (heuristic) |
|---|---|---|
| Wishlists at launch | Likely launch-week demand | First-week sales are often quoted as a fraction of wishlists (practitioner rules of thumb vary widely); measure your own conversion from Steamworks data |
| Wishlist adds per day | Momentum | Spikes from Next Fest, showcases and creators |
| Demo players and median playtime | Product truth | Long demo sessions predict interest |
| Review score and count | Conversion for the long tail | Steam shows labels by percentage and count |
| Refund rate | Expectation mismatch | Steam allows refunds within a playtime and time window (two hours and 14 days in the author's knowledge) |

Most games on Steam sell modestly; outcomes are heavily skewed (heuristic). Plan finances for a modest result and treat breakouts as upside.

## Pitfalls specific to this scenario

- **Store page late or never tested.** Months of potential wishlists lost.
- **Demo too long, too short or unpolished** for Next Fest; it is the first impression for many players.
- **Releasing in a crowded week** or during a major Steam sale.
- **Wrong tags** that put the game in front of the wrong audience.
- **Early access without content or roadmap**, leaving negative reviews permanently.
- **Key resellers and fake creators** draining keys.
- **Review manipulation**, which breaks storefront rules.

## Worked example (fictional)

**Lanternfall** is a fictional cosy puzzle-exploration game by a three-person studio (Tier M). Numbers are illustrative.

- **T-300:** GIFs of the lantern-light puzzle mechanic tested on short-form video; the best-performing clip becomes the capsule concept. Coming Soon page live; 1,200 wishlists in the first month.
- **T-240 → T-120:** monthly devlogs; selected for a curated cosy-games digital showcase (+4,000 wishlists); Discord reaches 900 members who playtest.
- **T-120:** 25-minute demo; Steam Next Fest in June; livestreams on the store page; 60 creators in the genre receive demo notices; wishlists reach 22,000.
- **T-30:** review keys to 40 outlets with a T0 embargo; 150 streamer keys via a key service.
- **T0:** release on a Thursday, 10:00 US Pacific, with a 10% launch discount. Wishlist emails go out; two mid-sized cosy streamers play it live on day one.
- **T+14:** "Very Positive" reviews; two hotfixes; a free content update planned at T+60 as a second launch, followed by a Switch port pitched with Steam data.

## Related

- [Launch types and timing](../01-foundations/07-launch-types-timing-and-cadence.md) · [Master timeline](../05-launch-execution/01-master-timeline.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) · [Relaunching](../05-launch-execution/05-relaunching-and-continuous-launching.md)
- [Influencer and newsletter outreach template](../11-templates/influencer-and-newsletter-outreach.md) · [Launch video script](../11-templates/launch-video-script.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [PLAYBOOK](../PLAYBOOK.md), [channel map](../04-channels/00-channel-map-and-prioritization.md), [Reddit](../04-channels/launch-platforms/reddit.md), [short-form video](../04-channels/social/short-form-video.md). Canonical references named: Steamworks documentation ([Steamworks](https://partner.steamgames.com)) on Steam Direct, store visibility, wishlists, Next Fest, discounting, early access and refunds; Epic Games Store, GOG and [itch.io](https://itch.io) developer terms; Apple App Store and Google Play small-business programmes; ESRB, PEGI and IARC.

**Verify before relying on this:**

- Steam Direct fee (US$100) and recoupment threshold (US$1,000) — Steamworks documentation on Steam Direct.
- Steam revenue share tiers (30/25/20 at US$10m and US$50m) — Steamworks distribution agreement information.
- Minimum Coming Soon period (two weeks) and wishlist notification behaviour on launch and discount — Steamworks store page and wishlist documentation.
- Steam Next Fest schedule, eligibility and one-participation-per-game rule — Steamworks Next Fest page.
- Discount cooldown and launch-discount rules — Steamworks discounting documentation.
- Steam refund window (two hours of play, 14 days) — Steam refund policy page.
- Epic 88/12 split and itch.io default 10% share — each store's developer terms.
- Apple and Google 15% small-developer rates — Apple App Store Small Business Program and Google Play service fee pages.
