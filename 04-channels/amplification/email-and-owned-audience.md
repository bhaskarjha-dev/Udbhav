# Email and Owned Audience: The Capture Asset That Compounds

> **Phase:** P0–P4 · **Outcomes:** O2, O3, O4, O8, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **The list is the one audience no allocator can take away.** Every spike channel (Hacker News, Product Hunt, Reddit, press) rents you attention for hours; an email address lets you reach that person again at every future launch at near-zero marginal cost. Make "Capture" in the cascade mean *email first*, followers second (inference).
- **Build it before T0.** A waitlist or "get notified" form from T-90, a one-line capture on every launch-day surface, and a reason to subscribe beyond "news" (changelog, benchmark results, early access). Aim for a list on launch day that can by itself push you into the top of your ignition channel (heuristic: a few hundred engaged subscribers is enough for a Tier S developer tool).
- **Sequence, not blast.** Five touches around launch: T-7 heads-up, T-1 "tomorrow", T0 "it's live", T+3 proof and FAQ, T+10 "what we learned / what's next". Full copy lives in [launch-email-sequence.md](../../11-templates/launch-email-sequence.md).
- **Deliverability is a precondition.** Authenticate your sending domain with SPF, DKIM and DMARC, add one-click unsubscribe, keep spam complaints well under the threshold the big mailbox providers publish (Google and Yahoo have stated 0.3% as the line not to cross; aim below 0.1%), and never import a list you did not collect.
- **Personal one-to-one email beats any broadcast** for the 20–100 people who matter most (allies, early users, maintainers, journalists). Write each one by hand; never automate it into a fake-personal mail merge.
- **Compliance is cheap if you design for it:** consent you can prove, a working unsubscribe, a postal address, an honest subject line. CAN-SPAM, GDPR/ePrivacy and CASL differ mainly on whether you need prior consent. This file is not legal advice.

## Scorecard

Editorial judgment.

| Dimension | Assessment |
|---|---|
| Allocators | 4 (owned audiences) directly; 3 (social graphs) through forwards; 1 (mailbox ranking and spam filters) as the gatekeeper on delivery |
| Class | Owned |
| Spike or compounding | Compounding asset that you fire as a spike on launch day |
| Impact (1–5) | 4–5 once the list exists; 1 on day one if you start at zero |
| Effort (1–5) | 2 to set up; 3 to keep sending something worth opening |
| Cost | $0 for small lists on most tools' free tiers; rises with subscriber count (check each tool's pricing page) |
| Time-to-result | Immediate at send time; the list itself takes months to build |
| Best for | Every archetype; especially repeat launchers, paid products, creators, OSS projects planning a paid tier |
| Poor fit | Nothing is a poor fit; it fails only when you have nothing to say or no capture points |

## How it really works

### Why an owned list is the highest-leverage capture asset

1. **Reach you control.** Feeds decide whether your followers see a post; an inbox mostly delivers what the recipient asked for. Open rates are noisy (see Metrics), but delivered email still reaches a far larger share of your audience than an organic social post reaches of your followers (heuristic).
2. **Repeatable ignition.** In the [Launch Equation](../../01-foundations/02-launch-equation-and-master-framework.md), Reach is the term most launches lack. A list turns Reach from luck into an asset you carry into every [relaunch](../../05-launch-execution/05-relaunching-and-continuous-launching.md).
3. **Highest intent.** Someone who gave you an address before launch has self-selected into your [ICP](../../01-foundations/04-audience-icp-and-beachhead.md); they convert, review and refer at higher rates than cold traffic (heuristic).
4. **Portability.** You can export a list and move tools. You cannot export X followers, GitHub stars or Discord members with contact rights.

Followers, stars, community members and existing users are owned audiences too, but weaker: each sits behind another platform's allocator. Treat email as the spine and the rest as satellites. Community mechanics are covered in [discord-slack-telegram-communities.md](../social/discord-slack-telegram-communities.md) and [02-community-and-contributors.md](../../06-post-launch-growth/02-community-and-contributors.md).

### How the inbox allocator decides

Mailbox providers (Gmail, Outlook, Yahoo, Apple) filter on: **authentication** (does the domain prove it sent this?), **reputation** of the sending domain and IP, **engagement** (opens, replies, "not spam" vs deletes and spam reports), **complaint rate**, **list hygiene** (bounces, spam traps) and **content signals**. Reputation is mostly domain-based now, so a new domain that suddenly sends thousands of messages looks like a spammer (heuristic).

### Gmail and Yahoo bulk-sender requirements (known at time of writing)

Google and Yahoo announced aligned requirements that took effect from February 2024; Microsoft announced similar rules for high-volume senders to Outlook consumer addresses in 2025. My understanding, to be checked on each provider's sender page:

| Requirement | All senders | Bulk senders (Google defines this as roughly 5,000+ messages a day to Gmail addresses) |
|---|---|---|
| SPF or DKIM authentication | Yes | Both SPF **and** DKIM |
| DMARC record | Recommended | Required, at least `p=none`, with the From domain aligned with SPF or DKIM |
| Valid forward and reverse DNS (PTR) for sending IPs | Yes | Yes |
| TLS for transmission | Yes | Yes |
| Spam complaint rate | Keep low | Stay below 0.3% as reported in Postmaster Tools; aim for under 0.1% |
| One-click unsubscribe (RFC 8058 `List-Unsubscribe-Post` header) | Recommended | Required for marketing and subscribed messages, plus a visible unsubscribe link; honour requests within about 2 days |
| Don't impersonate Gmail `From:` headers | Yes | Yes |

Practical reading: if you use a reputable email service provider (ESP) on your own domain and follow its domain-authentication wizard, most of this is handled. What remains your job is the complaint rate, which is a list-quality and expectation problem.

### SPF, DKIM, DMARC in plain terms

- **SPF** — a DNS TXT record on your domain listing which servers may send mail as it (`v=spf1 include:<your-esp> ~all`). Only one SPF record per domain; merge includes rather than adding a second record. SPF has a 10-DNS-lookup limit, so stacking many `include:` entries breaks it.
- **DKIM** — your ESP signs each message; you publish its public key as a DNS record (usually a CNAME or TXT the ESP gives you). This is what lets the message survive forwarding.
- **DMARC** — a TXT record at `_dmarc.yourdomain` that tells receivers what to do when SPF/DKIM fail *and* align with the visible From domain, and where to send reports. Start at `v=DMARC1; p=none; rua=mailto:dmarc@yourdomain`, read reports for a few weeks, then move to `quarantine` and `reject`.
- **Use a subdomain for bulk mail** (for example `news.flakehound.dev`) so a marketing mistake does not damage the reputation of the domain you use for one-to-one mail and transactional messages (heuristic, widely practised).

## Before you send

1. **T-90: pick a tool and a domain.** Authenticate the domain (SPF, DKIM, DMARC) before the first send. Register with Google Postmaster Tools for your domain so you can see complaint rate and reputation once volume is high enough to report.
2. **Choose the tool by job, not by brand.** Tool categories, with examples I am confident exist; free-tier limits and prices change often, so read each pricing page on the day you decide:

| Job | Examples | Notes |
|---|---|---|
| Newsletter / creator list | Buttondown, Kit (formerly ConvertKit), Beehiiv, Substack, Ghost | Substack is easy but you trade control and domain reputation for its network; Ghost can be self-hosted |
| General marketing email | Mailchimp, Brevo (formerly Sendinblue), MailerLite, EmailOctopus | Mature, broad free tiers historically, but check current subscriber and send caps |
| Product/lifecycle email for SaaS | Loops, Customer.io, Intercom | Event-triggered onboarding and announcements tied to product usage |
| Transactional API | Postmark, Resend, Amazon SES, SendGrid, Mailgun | Use for receipts and sign-in links; keep separate from marketing streams |
| Self-hosted | listmonk (with SES or similar for sending) | Cheapest at scale; you own deliverability |

3. **Set capture points (T-90 → T-1).** Landing-page form above the fold ([website file](../../03-assets/01-website-and-landing-page.md)); a line in the README ([repo file](../../03-assets/03-github-repo-and-readme.md)); docs footer; end of every blog post; a post-install message in the CLI that prints the subscribe URL once (never collect addresses silently from a CLI); waitlist with an incentive (early access, founder pricing, beta invite). Waitlist mechanics: [02-audience-building-and-waitlists.md](../../02-pre-launch/02-audience-building-and-waitlists.md).
4. **Use double opt-in for anything cold** (forms promoted on social, launch platforms). It costs some sign-ups and buys proof of consent plus protection from bots and spam traps.
5. **Write the welcome email first.** It is the most-opened message you will send (heuristic). State what they will get, how often, and ask one question they can reply to ("What made you sign up?"). Replies are a strong positive engagement signal and give you positioning research.
6. **Warm up a new domain.** Send to your most engaged people first (friends, beta users), then widen over one to three weeks before launch day (heuristic). Do not make launch day the first large send from a new domain.
7. **Segment from day one** with one or two fields: role or use-case, and "beta user / waitlist / customer". Even two segments let you write sharper launch emails.

## Playbook

1. **T-14: tell the beta group personally.** One-to-one emails (see below) to beta users and allies with the date and one specific ask.
2. **T-7: heads-up to the whole list.** What is launching, when, one sentence of why it matters, and an explicit low-effort ask ("reply if you'd like the link the minute it's live"). Replies warm the sender reputation for T0.
3. **T-1: "tomorrow".** Short. Time zone, where the launch will be, what you would love them to do. Never ask for upvotes on platforms that ban solicited voting; ask people to *try it and leave honest feedback* ([Hacker News](../launch-platforms/hacker-news.md), [Product Hunt](../launch-platforms/product-hunt.md) rules apply).
4. **T0: "it's live", sent within the first hour of the ignition window.** One primary call to action (try it / install command), one secondary (the launch thread). Plain-text or light HTML; one link is better than ten (heuristic). Align with the hour-by-hour plan in the [launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md).
5. **T0: in-product and community announcements.** Changelog entry, in-app banner or "what's new" modal for existing users, a pinned post in your Discord/Slack, a GitHub Release and Discussion. Existing users are your warmest audience; announce to them *before or with* the public, never after they read it on HN.
6. **T+3: proof and FAQ.** Best feedback quotes (with permission), numbers you can honestly share, answers to the top three questions from the launch threads, a fix or two shipped since T0.
7. **T+10: "what we learned and what's next".** Short retrospective, roadmap, one invitation (community, sponsor page, paid beta). This turns launch subscribers into a relationship.
8. **T+30 onward: steady cadence.** A changelog-style email every two to six weeks keeps the list warm for the next launch (heuristic). A list mailed once a year decays and complains more.

### One-to-one personal outreach

For 20–100 high-value people: beta users, maintainers of adjacent projects, [newsletter editors](../developer-ecosystem/developer-newsletters.md), journalists ([press](press-and-media-relations.md)), [creators](influencers-and-creators.md), former colleagues.

- Send from your own address, by hand, one at a time. Mention something specific to them in the first line.
- One ask per email, easy to say yes to, and make "no" easy too.
- Cold one-to-one emails to professional addresses are lawful in many places when relevant and individually written, but rules vary (stricter in the EU and Canada for commercial messages); never add these people to your list without consent.
- Follow up once, after four to seven days (heuristic). Then stop.
- Track in the [channel submission tracker](../../12-checklists/channel-submission-tracker.md). Message templates: [supporter-mobilization-messages.md](../../11-templates/supporter-mobilization-messages.md) and the mobilisation playbook in [04-supporter-and-relationship-mobilization.md](../../02-pre-launch/04-supporter-and-relationship-mobilization.md).

## Copy and format examples

Fictional running example, *Flakehound*. Full sequence in [launch-email-sequence.md](../../11-templates/launch-email-sequence.md).

```text
Subject: Flakehound 1.0 is live: find your flaky tests in one command
From: Sam at Flakehound <sam@news.flakehound.dev>

Hi — you signed up for the Flakehound waitlist, so you get this first.

1.0 is out today. Run it on your test suite:

  brew install flakehound && flakehound run -- cargo test

It reruns suspicious tests, reproduces the flake and tells you why
(timing, ordering, shared state).

If it finds something, I'd love a reply with what it caught.
We're also on Hacker News today: <link>

— Sam

You're getting this because you joined the waitlist at flakehound.dev.
Unsubscribe in one click: <link> · <postal address>
```

Subject-line rules: say what it is, no fake "Re:" or "Fwd:", no all-caps, no misleading urgency (deceptive subjects are illegal under CAN-SPAM, not just bad practice).

## After you send

- Answer every reply on launch day personally; replies are both goodwill and deliverability signal.
- Watch bounce and complaint numbers in your ESP within the first hours. A sudden complaint spike means expectations were wrong: pause further sends and fix the next email's framing.
- Add a capture prompt to every launch-day surface, since traffic peaks once: "Get the changelog" on the site, a line in the Show HN first comment where the venue allows it, a link in the README.
- Suppress unsubscribes and hard bounces permanently across all tools.

## Metrics and realistic expectations

- **Opens are unreliable.** Apple Mail Privacy Protection (since 2021) preloads images and inflates open rates, so treat opens as a rough trend only. Track clicks, replies, installs/sign-ups attributed via UTM tags, and unsubscribes per send. Attribution setup: [02-analytics-attribution-and-tooling.md](../../08-measurement/02-analytics-attribution-and-tooling.md).
- **Benchmarks:** ESPs publish annual benchmark reports by industry (Mailchimp, Campaign Monitor and others have done so). I have not verified current figures; use them only as a sanity band and compare against your own baseline. Rough heuristics for a small, opted-in, engaged list: click rates in low single-digit to low double-digit percent, unsubscribes under 0.5% per send, complaints under 0.1% (heuristic).
- **Waitlist decay:** a waitlist left silent for months converts far worse than one mailed monthly (heuristic). Expect a meaningful share of a cold waitlist never to open the launch email.
- **List growth after launch:** the spike usually produces a one-off jump in subscribers, followed by a much slower baseline driven by SEO, docs and the README ([seo-and-content-marketing.md](seo-and-content-marketing.md)).

## Compliance (not legal advice)

Summary of the main regimes as I understand them; check the primary sources named below and take legal advice for anything material.

| Regime | Consent model | Must include | Unsubscribe |
|---|---|---|---|
| **CAN-SPAM** (US, enforced by the FTC) | Opt-out: commercial email may be sent without prior consent if it complies | Accurate header and From info, non-deceptive subject, identification as an ad where applicable, a valid physical postal address | Clear opt-out mechanism; honour within 10 business days; no fee or extra info beyond the address required |
| **GDPR + ePrivacy** (EU; UK GDPR + PECR in the UK) | Generally prior opt-in consent for marketing email to individuals; "soft opt-in" exception in many member states and the UK for existing customers about similar products, with an opt-out offered at collection and in every message | Identity of sender; lawful basis records; privacy notice at sign-up | Easy and free, every message; consent must be as easy to withdraw as to give |
| **CASL** (Canada) | Express or (limited, time-bound) implied consent required before sending commercial electronic messages | Sender identification, contact information | Working unsubscribe; process within 10 business days |

Design rules that satisfy all three in practice: unticked consent boxes, record time/source/IP of each opt-in, double opt-in for public forms, clear purpose statement on the form, one-click unsubscribe, postal address in the footer (a PO box or registered-agent address is commonly used by solo founders; check rules), and never buy, rent or scrape lists. Wider legal context: [03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Mistakes that kill it

- Starting the list on launch day, so the spike's visitors leave without a capture point.
- Launch day as the first big send from a new, unauthenticated domain: messages land in spam exactly when they matter.
- Importing contacts (LinkedIn connections, conference badge scans, GitHub commit emails) without consent. Scraping commit emails is a spam complaint generator and violates GitHub's terms as I understand them.
- Ten links and a newsletter template where one link and three sentences would do.
- Asking subscribers to upvote, which can get the launch post penalised.
- Fake personalisation ("Hey {first_name}, loved your recent work!") sent to thousands.
- Going silent for six months after launch, then mailing a cold list for the next one.

## Advanced / Tier M–L tactics

- **Lifecycle email tied to activation** (Tier M): trigger onboarding emails on product events (installed, first run, first success, stalled) rather than on time. See [03-activation-retention-and-feedback-loops.md](../../06-post-launch-growth/03-activation-retention-and-feedback-loops.md).
- **Referral loop on the waitlist** (Tier M): move up the queue by inviting others. Works when the reward is real; attracts low-quality sign-ups when it is not.
- **Newsletter swaps and cross-promotion** with adjacent creators (Tier S–M): each mentions the other's list; consent stays with each owner.
- **Dedicated IP** only at high volume (Tier L); a cold dedicated IP is worse than a shared, well-run pool (heuristic).
- **BIMI** (brand logo in the inbox) requires DMARC enforcement and, for Gmail, a verified mark certificate; worth it only for consumer brands at scale.
- **Regional segmentation** for compliance: different consent flows for EU/UK and Canadian sign-ups if you rely on opt-out elsewhere.

## Related

- [04-channels/00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md)
- [02-pre-launch/02-audience-building-and-waitlists.md](../../02-pre-launch/02-audience-building-and-waitlists.md)
- [11-templates/launch-email-sequence.md](../../11-templates/launch-email-sequence.md)
- [06-post-launch-growth/01-converting-spikes-into-compounding-assets.md](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [04-channels/developer-ecosystem/developer-newsletters.md](../developer-ecosystem/developer-newsletters.md)
- [05-launch-execution/02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md)
- [seo-and-content-marketing.md](seo-and-content-marketing.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [02-launch-equation-and-master-framework.md](../../01-foundations/02-launch-equation-and-master-framework.md), [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md), [02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md).

Canonical references named in the text: Google's "Email sender guidelines" (Gmail Help / Google Workspace Admin Help), Yahoo Sender Hub ("Sender Best Practices"), Microsoft's announcement of Outlook high-volume sender requirements, RFC 7208 (SPF), RFC 6376 (DKIM), RFC 7489 (DMARC), RFC 8058 (one-click unsubscribe), the FTC's "CAN-SPAM Act: A Compliance Guide for Business" on [ftc.gov](https://www.ftc.gov/), the UK ICO's PECR guidance on [ico.org.uk](https://ico.org.uk/), the European Commission's GDPR pages, and Canada's CASL guidance from the CRTC.

**Verify before relying on this:**

- Gmail/Yahoo bulk-sender rules: the ~5,000/day threshold, SPF+DKIM+DMARC (`p=none` minimum, alignment), one-click unsubscribe honoured within ~2 days, and the 0.3% complaint ceiling — Google's "Email sender guidelines" and its FAQ; Yahoo Sender Hub.
- Microsoft Outlook high-volume sender requirements: effective date, threshold and enforcement behaviour — Microsoft's Defender for Office 365 / Outlook sender announcement.
- CAN-SPAM: 10-business-day opt-out window, postal-address requirement and current per-email penalty amount — FTC "CAN-SPAM Act: A Compliance Guide for Business".
- GDPR/PECR soft opt-in scope and which EU member states allow it — ICO PECR guidance on electronic mail marketing; national data-protection authority pages.
- CASL implied-consent durations and the 10-business-day unsubscribe rule — CRTC and Government of Canada CASL guidance.
- Free-tier subscriber/send limits and pricing for Buttondown, Kit, Beehiiv, Mailchimp, Brevo, MailerLite, Loops, Resend, Postmark — each vendor's pricing page.
- Current email benchmark ranges (click, unsubscribe, complaint rates) — latest Mailchimp and other ESP benchmark reports.
