# Audience Building and Waitlists

> **Phase:** P0–P1 · **Outcomes:** O1, O2, O3, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Start building the audience before the product is ready. An owned list of people who asked to hear from you is the only launch-day reach you control; every other allocator is borrowed (see [the seven allocators](../STRUCTURE.md)).
- A waitlist is worth having only when the product genuinely cannot be used yet, when capacity is limited, or when access is staged on purpose. If people could use it today, ship and capture them as users instead: rooms such as Show HN and Product Hunt treat waitlists as poor fits ([Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md)).
- Three mechanics do almost all the work: a promise specific enough to want, a confirmation step that sets expectations, and regular proof-of-progress emails so the list is warm on T0. Referral queues ("move up the line") add reach but also add fraud and noise; use them only for consumer or prosumer products where position in line is genuinely valuable.
- Build in public and earn standing in two or three communities from T-90. Contribution first, announcement later: asks from strangers are ignored or removed.
- Expect decay. A list that hears nothing for months converts poorly on launch day `(heuristic)`; one honest, useful email every two to four weeks keeps it alive.
- Measure the list by what it does on T0 (opens, clicks, activations), not by its size.

## Why the audience comes first

The [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md) multiplies Reach by everything else. On launch day the cheapest, most reliable Reach is people who already said yes: they open, they try it in the first hour, and their early activity is the honest momentum that ranking algorithms and gatekeepers notice ([virality mechanics](../01-foundations/06-virality-and-word-of-mouth-mechanics.md)). Builders who wait until the product is finished to start talking start from zero on the day it matters most.

Starting early also improves the product. Every reply to "here is what I'm building" is free validation for [message testing](05-validation-and-message-testing.md), and the people who reply most become beta users ([beta seeding](03-beta-seeding-and-social-proof.md)) and launch supporters ([supporter mobilization](04-supporter-and-relationship-mobilization.md)).

## Decide: waitlist, early access, or just ship

| Situation | Best capture | Why |
|---|---|---|
| Product usable today, self-serve | Ship it; capture installs, stars, accounts and a "release notes" email opt-in | A waitlist adds friction to something people could already try |
| Not usable yet, launch within ~90 days | Simple waitlist with progress emails | Holds intent until there is something to try |
| Usable but capacity-limited (infra cost, onboarding by hand, hardware stock) | Staged early access with an invitation queue | Scarcity is real, so the queue is honest |
| Consumer product with network effects | Referral waitlist | Each sign-up has a reason to invite friends who make the product better |
| Open-source tool (e.g. *Flakehound*, fictional) | Repo "watch/star" plus a release-announcement email list | Developers prefer to follow the repo; the list catches the rest |
| Hardware or crowdfunding | Pre-launch page collecting emails for the campaign | Crowdfunding results depend heavily on day-one backers `(heuristic)`; see [hardware scenario](../09-scenarios/07-hardware-or-physical-product.md) |

Rule: never fake scarcity. "Only 100 spots" when there is no limit is detected, remembered and, under consumer protection law in many places, a misleading practice. See [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Waitlist mechanics that work

### The page

1. **One promise in one line**, written for the beachhead ([positioning](../01-foundations/05-positioning-narrative-and-messaging.md)): "Find out why your tests fail at random, locally, in one command."
2. **Proof the thing exists:** a 20–30 second demo GIF or video, a screenshot, or a technical write-up. Waitlists for vapourware convert badly and attract cynicism.
3. **One field** (email). Ask for more only if you will use it to segment invitations, and make extra fields optional. One qualifying question ("What CI do you use?") is usually worth the small drop in sign-ups because it lets you invite the best-fit people first `(heuristic)`.
4. **Say what happens next:** "We'll email you when your invite is ready, plus a short progress note every few weeks. No spam; unsubscribe any time."
5. **Consent and privacy:** a link to a privacy note, an honest description of what you will send, and double opt-in where your jurisdiction or provider makes it advisable. Not legal advice: check GDPR/UK GDPR, CAN-SPAM and CASL obligations for your audience.
6. Build the page per [website and landing page](../03-assets/01-website-and-landing-page.md).

### The confirmation and welcome

- Confirmation page: thank them, state their position or expected timing if you have one, and give one optional action (follow the build log, reply with their biggest problem, share).
- Welcome email within minutes. End it with a question ("What made you sign up?") — replies are your richest research and train mailbox providers that you are wanted.

### Keeping the list warm (T-90 → T-1)

- Cadence: one email every two to four weeks, more often only in the final fortnight `(heuristic)`.
- Content: what you built, what you learned, a short demo, a question. Never an empty "still working on it".
- Segment the repliers. Anyone who answers twice is a candidate beta user and a likely launch-day supporter.
- Invite in waves: best-fit first, fix what breaks, then widen. Each wave produces testimonials for the next ([beta seeding](03-beta-seeding-and-social-proof.md)).
- Full sequence templates: [launch email sequence](../11-templates/launch-email-sequence.md); list strategy: [email and owned audience](../04-channels/amplification/email-and-owned-audience.md).

### Referral waitlists

How they work: each sign-up gets a unique link and a queue position; referrals move them up or unlock rewards (earlier access, merchandise, a free period).

- **Use when** access is genuinely valuable, the product is consumer or prosumer, and the reward costs little to give (earlier access is ideal).
- **Avoid when** the buyer is a team or enterprise (no one refers colleagues to a queue), or the product is open source (the queue itself contradicts the ethos).
- **Fraud controls:** require email confirmation before a referral counts; block disposable domains; cap rewards per IP or device; review the top of the leaderboard by hand before granting prizes.
- **Disclosure:** if referrers earn rewards and post about you, platform and advertising rules may treat that as an incentivised endorsement. Tell participants to disclose; never reward reviews or votes ([ethics](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- **Measure** the referral coefficient (confirmed referred sign-ups ÷ referrers) and the activation of referred users. Referred sign-ups who never activate are reach, not adoption.

## Cases (from memory; verify figures before quoting)

These are well-known and widely retold. Figures below are as commonly reported; check the founders' own accounts before you repeat them.

| Case | What they did | Commonly reported result | Lesson |
|---|---|---|---|
| **Dropbox** (2008) | Drew Houston posted a short screencast demo aimed at the Digg/tech audience, full of in-jokes for that community, before the product was broadly available | Reported in Houston's own talks as growing the beta waitlist from roughly 5,000 to roughly 75,000 overnight | A demo made for one specific room beats a generic announcement; the video was the smoke test ([validation](05-validation-and-message-testing.md)) |
| **Robinhood** (2013–2014) | A simple pre-launch page for commission-free trading showing each sign-up their queue position, with referrals moving them up | Widely reported as close to a million sign-ups before the app launched | A referral queue works when the value proposition is instantly understood and access is truly scarce |
| **Superhuman** (2015 onward) | Long waitlist with a qualifying survey; users admitted after a one-to-one onboarding session; paid from day one | Reported as a waitlist in the hundreds of thousands; Rahul Vohra's product-market-fit essay describes the "very disappointed" survey method | The queue was a filter for best-fit users, not just hype; onboarding by hand protected retention |
| **Mailbox** (2013) | Visible reservation counter for an email app with server capacity limits | Reported as a very long queue at launch; acquired by Dropbox soon after | Scarcity worked because it was real, but long queues also annoyed people — set timing expectations |

Survivorship warning: for every queue that went viral, many collected a few hundred emails. The cases share an instantly understood promise and a demo; the queue mechanic alone did not create demand `(inference)`. More cases: [startups and SaaS case studies](../10-case-studies/02-startups-and-saas.md).

## Waitlist and list tools

Prices and plan limits change often and are not verified here; check each vendor's pricing page.

| Need | Options (all known to exist as of the author's knowledge) | Notes |
|---|---|---|
| Simple waitlist page + list | Your email provider's landing page or form (Buttondown, Kit (formerly ConvertKit), Mailchimp, Beehiiv, Loops), or a form on your own static site | Cheapest; usually free at small list sizes; keeps data in one place |
| Dedicated waitlist with queue position and referrals | GetWaitlist, LaunchList, Waitlister, Viral Loops, KickoffLabs, Prefinery | Referral queues, leaderboards, fraud checks; typically a free or low tier and paid tiers by sign-up volume |
| Build your own | A form, a database row with `position` and `referrer_id`, and a transactional email service | An afternoon for a developer; full control over fraud rules and data |
| Developer audiences | GitHub stars/watch and Releases, a GitHub Discussions announcement category, a Discord or Slack | Follow the repo conventions in [GitHub repo and README](../03-assets/03-github-repo-and-readme.md) |

Decision rule: Tier S, use your email provider or a free tier; adopt a dedicated referral tool only once a referral queue fits your product (see table above).

## Build in public

- **Where:** wherever your beachhead already reads — X, LinkedIn, Bluesky or Mastodon, a dev blog, an indie community ([X](../04-channels/social/x-twitter.md), [LinkedIn](../04-channels/social/linkedin.md), [maker communities](../04-channels/launch-platforms/maker-and-indie-communities.md), [developer blogging](../04-channels/developer-ecosystem/developer-blogging-platforms.md)).
- **What:** problems and learnings, not just progress. Good posts: a gnarly bug and how you found it, a benchmark, a design decision with trade-offs, a short demo, a number you are not proud of.
- **Cadence:** two to four substantive posts a week is sustainable for most solo builders `(heuristic)`; consistency matters more than volume.
- **Every post has a soft capture:** the waitlist or repo link in profile or at the end, never as the point of the post.
- **Limits:** don't leak what a press exclusive needs to keep ([press](../04-channels/amplification/press-and-media-relations.md)); don't publish security details before fixes.

## Earning standing in communities

Rooms reward members, not visitors. Most communities, and the canonical channel files, treat accounts that only post their own links as spam ([Reddit](../04-channels/launch-platforms/reddit.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md)). From T-90:

1. Pick two or three rooms where the beachhead gathers ([audience and beachhead](../01-foundations/04-audience-icp-and-beachhead.md)).
2. Read the rules and a month of top posts.
3. Contribute weekly: answer questions in your expertise, share others' useful work, write one genuinely helpful post that does not mention your product.
4. Mention your project only where it directly answers someone's question, with disclosure ("I built this, so I'm biased").
5. By T-14 you should be a recognisable name in at least one room. That is the precondition for the launch post, not a bonus.

## Teasers

- Show the problem before the product: "Our CI failed 31 times last month and 28 were flaky. I'm building a tool for this." (fictional *Flakehound* example)
- Countdown posts work only for an audience that already cares; for strangers they are noise `(heuristic)`.
- A teaser must always offer the capture link and a reason to join now (early access, a founding-user perk, a say in the roadmap).
- Product Hunt teaser ("Coming soon") pages were removed; use a scheduled launch page instead ([Product Hunt](../04-channels/launch-platforms/product-hunt.md)).

## Timeline T-90 → T0

| When | Do | Done when |
|---|---|---|
| T-90 | Choose rooms; set up list/waitlist page with privacy note; first build-in-public post | Page live; first 10 sign-ups from people you don't know |
| T-75 → T-45 | Weekly contributions; biweekly list email; collect replies; recruit first beta wave | Repliers tagged; 10+ active beta users |
| T-45 → T-21 | Invite waves; collect testimonials; start [supporter list](04-supporter-and-relationship-mobilization.md); run [message tests](05-validation-and-message-testing.md) | One-liner validated; proof assets in hand |
| T-21 → T-7 | Announce the date to the list; prepare launch email; final teaser | Launch email scheduled; segments ready |
| T-7 → T-1 | "Next week" email; brief supporters; test every link and the sign-up path | Dry run passes |
| T0 | List gets the news first (or in the agreed order — see [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)); open the gates | Waitlist converted to users; capture working |

Fits into the [master timeline](../05-launch-execution/01-master-timeline.md).

## Metrics and honest expectations

| Metric | Healthy signal `(heuristic)` | If weak |
|---|---|---|
| Landing-page visitor → sign-up | Varies widely by traffic source; warm community traffic converts far better than cold ads | Rewrite promise; add demo |
| Welcome-email reply rate | Any replies at all from strangers is a good sign | Ask a sharper question |
| List open rate before launch | Stable or rising across sends | Send less, make each email more useful |
| Waitlist → activated user on T0 | The number that matters; expect many sign-ups never to return | Shorten wait; warm the list; cut friction |

No reliable universal benchmark exists here; compare yourself with your own previous sends, not with published averages.

## Mistakes that kill it

- A waitlist for a product people could already use, posted to rooms that reject waitlists.
- Silence for months, then "We're live!" to a list that forgot you.
- Fake scarcity or fake counters.
- Referral rewards that buy spam, votes or reviews.
- Showing up in a community only on launch day.
- Measuring list size instead of T0 activation.

## Related

- [Launch readiness and time-to-value](01-launch-readiness-and-time-to-value.md)
- [Beta seeding and social proof](03-beta-seeding-and-social-proof.md)
- [Supporter and relationship mobilization](04-supporter-and-relationship-mobilization.md)
- [Validation and message testing](05-validation-and-message-testing.md)
- [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md)
- [Growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md)
- [Master launch checklist](../12-checklists/master-launch-checklist.md)

## Sources and verification

Written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [Hacker News](../04-channels/launch-platforms/hacker-news.md) and [Product Hunt](../04-channels/launch-platforms/product-hunt.md) (waitlists as poor fits; PH teaser pages removed), [PLAYBOOK.md](../PLAYBOOK.md), [startups and SaaS case studies](../10-case-studies/02-startups-and-saas.md).

Canonical references named: Drew Houston's talks on Dropbox's early growth; Rahul Vohra, "How Superhuman Built an Engine to Find Product/Market Fit" (First Round Review); public reporting on Robinhood's and Mailbox's pre-launch queues.

**Verify before relying on this:**

- Dropbox demo video taking the waitlist from about 5,000 to about 75,000 overnight — Drew Houston's own talk or slides (Startup Lessons Learned conference, 2010).
- Robinhood's roughly one million pre-launch sign-ups — Robinhood's own blog or founder interviews.
- Superhuman waitlist size and onboarding process — Rahul Vohra's First Round Review essay and Superhuman's own posts.
- Existence, free tiers and paid pricing of GetWaitlist, LaunchList, Waitlister, Viral Loops, KickoffLabs and Prefinery — each vendor's pricing page.
- Product Hunt removal of Coming Soon pages and 30-day scheduling — Product Hunt Help Center launch guide (see the canonical [Product Hunt](../04-channels/launch-platforms/product-hunt.md) file).
- Email consent requirements (double opt-in, GDPR, CAN-SPAM, CASL) — the relevant regulator's guidance (ICO, FTC, CRTC); not legal advice.
