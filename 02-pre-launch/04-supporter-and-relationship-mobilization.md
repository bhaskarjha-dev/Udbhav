# Supporter and Relationship Mobilization

> **Phase:** P1–P2 · **Outcomes:** O1, O2, O3, O6, O9 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- Your launch crew is everyone who already wants you to succeed: beta users, waitlist repliers, friends, colleagues, investors, employees, community peers, partners. Map them weeks before T0 in a lightweight CRM and know what each person can honestly do.
- The universal rule: **ask people to look, try, give feedback, comment honestly and share — never to vote.** Hacker News bans any request for upvotes or comments and detects voting rings; Product Hunt bans asking for upvotes but allows sharing and asking for feedback; Reddit bans vote manipulation sitewide and each subreddit adds its own self-promotion rules. The canonical rules are in the channel files: [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Reddit](../04-channels/launch-platforms/reddit.md).
- On Hacker News there is no compliant way to mobilise votes or comments at all. Do not even share the HN link with the crew; share your own blog post or repo instead.
- Brief supporters with a one-page document: what launches when, the links, what to do and what not to do. Unclear briefs produce rule-breaking enthusiasm.
- Warm up gatekeepers (newsletter writers, journalists, creators, partners) four to eight weeks ahead with useful contact, not a cold pitch on launch day.
- Give before you ask: supporters who have been helped, credited and kept informed help more and stay for the next launch.

## Who is in the crew

| Group | Typical size (Tier S) `(heuristic)` | Best honest ask | Never ask |
|---|---|---|---|
| Beta users and design partners | 10–100 | Try the launch build, post a genuine review or testimonial, share where they naturally would | Vote; post a review they didn't write |
| Waitlist repliers | Tens to hundreds | Be first to try it; reply with problems | Vote |
| Friends and family | 10–50 | Share with anyone who has the problem | Vote, comment, or review a product they haven't used |
| Colleagues and employees (Tier M–L) | 5–500 | Share on their own profiles with disclosure; answer questions in their expertise | Mass-upvote; post as if unaffiliated |
| Investors and advisors | 1–20 | Introductions; a share to their audience; a note to portfolio companies who fit | Vote rings via portfolio Slack |
| Community peers (other makers, maintainers) | 10–100 | Feedback, cross-promotion where genuinely relevant | Vote swaps ("I'll upvote yours") |
| Partners and integrations | 1–10 | Co-announcement, newsletter mention, listing in their marketplace | Undisclosed endorsements |
| Gatekeepers (editors, creators, journalists) | 5–50 | Consider covering it; early access under embargo | Guaranteed coverage for payment without disclosure |

Paid or gifted endorsements must be disclosed under advertising law in most markets (for example the US FTC Endorsement Guides). Not legal advice; see [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## What each platform lets you ask

Summary only. The channel files are the canonical, web-researched source; read them before launch and follow them where they differ from this table.

| Platform | Allowed | Forbidden | Compliant ask to supporters |
|---|---|---|---|
| **Hacker News** | Posting your own Show HN; answering comments yourself | Asking anyone (friends, users, Discord, newsletter, colleagues) to upvote **or comment**; sharing the HN link with a request to engage; vote rings | Don't send the HN link at all. "We launched today — the repo and write-up are here: [your URL]. Feedback by email or GitHub issue is very welcome." |
| **Product Hunt** | Sharing the launch link; asking for feedback, comments and help spreading the word | Asking for upvotes directly or via incentives, contests, mass DMs or coordinated pushes; paid hunters | "We're live on Product Hunt today. If you've used Flakehound, we'd love your honest feedback or questions in the comments: [link]." |
| **Reddit** | Posting in subreddits whose rules allow self-promotion; disclosing you are the maker; taking part in discussion | Vote manipulation (sitewide); asking others to upvote; multiple accounts; breaking a subreddit's self-promotion rule | Don't share the Reddit post link with a call to action. Share your product or blog URL. If a supporter is a genuine member of that subreddit, they find it themselves. |
| **X, LinkedIn, Bluesky** | Asking people to share, repost or quote; tagging partners with consent | Fake accounts, engagement pods that break platform rules, undisclosed paid posts | "If this is useful to your team, a repost helps a lot." |
| **GitHub** | Asking users who find it useful to star or watch | Buying stars, star-for-star swaps, bots | "If Flakehound saved you time, a star helps others find it." |

See also [X](../04-channels/social/x-twitter.md), [LinkedIn](../04-channels/social/linkedin.md), [GitHub discovery](../04-channels/developer-ecosystem/github-discovery-and-trending.md).

Why the strictness pays: the platforms use detection software (HN's voting-ring detector is documented in the canonical file), and a burst of votes from new or linked accounts gets a post downweighted or killed — the opposite of what the supporter intended. Supporters who arrive through a link with a "please upvote" request are the most likely to trigger it `(inference)`.

### Wording to copy

Compliant:

- "We launched Flakehound today. Here's the 60-second demo: [site]. Would love to know if it works on your CI."
- "We're on Product Hunt today and would value honest feedback in the comments."
- "If you know someone fighting flaky tests, forwarding this would mean a lot."

Non-compliant (do not send):

- "Please upvote us on HN/PH/Reddit!"
- "Can you leave a comment on our Show HN so it gets traction?"
- "Upvote at exactly 12:01 and we'll send you a T-shirt."
- "Drop a 5-star review even if you haven't tried it yet."

Full message templates: [supporter mobilization messages](../11-templates/supporter-mobilization-messages.md).

## The allies list (lightweight CRM)

A spreadsheet is enough. Columns:

| Column | Example |
|---|---|
| Name / handle | (real person you know) |
| Group | Beta user / peer / investor / gatekeeper |
| Relationship strength (1–3) | 3 = would reply within a day |
| Where their audience is | X, newsletter of ~N readers, company Slack |
| Has used the product? | Yes, since beta wave 1 |
| Honest ask | Testimonial; share on LinkedIn |
| Given to them | Early access; credited a bug fix |
| Contacted / response / done | Dates |
| Disclosure needed? | Yes, investor |

Rules: every row has an honest ask that matches the platform table; every row has something you gave; nobody is asked for more than one or two things.

For Tier M–L teams, use the existing CRM (HubSpot, Attio, Notion, Airtable) with a "launch" view; the same columns apply.

## The supporter brief

Send one page around T-7, plus a short reminder on T0. Contents:

1. **What and why** in two sentences (the one-liner from [positioning](../01-foundations/05-positioning-narrative-and-messaging.md)).
2. **When:** date and time in their time zone; which channel goes first.
3. **Links:** site, repo, demo video, the post you want shared (your own blog or social post, **not** the HN or Reddit thread).
4. **What would help most:** try it, reply with feedback, share with one person who has the problem, repost.
5. **What not to do,** stated plainly: "Please don't upvote on request or ask others to — HN, Product Hunt and Reddit penalise it and it can sink the launch."
6. **Disclosure:** "If you're an investor, employee or got early access for free, please say so when you post."
7. **Ready-made copy** they can adapt (never require identical text; identical posts look coordinated and are less persuasive).
8. **Contact** for questions on the day.

## Warming up gatekeepers

| Gatekeeper | Start | Warm-up that works | Launch ask | Detail |
|---|---|---|---|---|
| Developer newsletter editors | T-60 → T-30 | Read and reply to issues; submit others' good links | Short pitch with proof after the ignition (e.g. "front page of HN") | [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md) |
| Journalists | T-60 → T-21 | Follow their beat; be a useful source; offer data | Embargoed briefing or exclusive | [Press](../04-channels/amplification/press-and-media-relations.md) |
| Creators and YouTubers | T-45 → T-14 | Engage genuinely; offer early access with no strings | Optional coverage; disclose any payment | [Influencers](../04-channels/amplification/influencers-and-creators.md), [YouTube](../04-channels/social/youtube.md) |
| Podcast hosts | T-60 | Listen; suggest a topic that is about the problem, not the product | Interview in P3 | [Podcasts](../04-channels/amplification/podcasts-and-interviews.md) |
| Partners and integrations | T-90 → T-30 | Build the integration; share usage data | Co-announcement, marketplace listing, newsletter slot | [Partnerships](../04-channels/amplification/partnerships-integrations-and-comarketing.md) |
| Awesome-list maintainers | After launch | Follow contribution guidelines | One PR per list, honestly described | [Awesome lists](../04-channels/developer-ecosystem/awesome-lists-and-curated-collections.md) |

Order matters: gatekeepers want proof, so most pitches land better after the Ignite stage produces something to cite (the cascade in [PLAYBOOK.md](../PLAYBOOK.md)).

## Procedure: T-45 → T+7

1. **T-45:** Build the allies list from beta users, waitlist repliers, contacts, peers. Aim for at least 50 names for Tier S `(heuristic)`.
2. **T-30:** Personal note to strength-3 contacts: "Launching on [date]; would you be up for trying it beforehand?" Give early access.
3. **T-21:** Collect testimonials from those who used it ([beta seeding](03-beta-seeding-and-social-proof.md)). Confirm partner co-announcements.
4. **T-14:** Gatekeeper warm-ups complete; embargoes agreed in writing.
5. **T-7:** Send the supporter brief.
6. **T0:** Short, personal "we're live" messages in waves matching the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md). No HN or Reddit links with calls to action.
7. **T0 → T+2:** Thank everyone who helped, individually.
8. **T+7:** Send results and a credit ("thanks to the 40 people who tried it first") — the base for the next launch.

## Worked example: *Flakehound* (fictional)

The solo developer has 32 beta users, 410 waitlist sign-ups, 6 maintainer peers and one CI vendor contact. Plan: Show HN at T0 morning US Eastern; X thread and blog post an hour later; Product Hunt is skipped this cycle.

- Beta users get the brief: "Try v1.0 today and tell me if anything breaks; a repost of the launch thread helps." The HN link is not included.
- The CI vendor agrees to mention the GitHub Action in its changelog on T+3.
- Two newsletter editors who had been sent useful links over the past month receive a pitch on T+1 citing first-day results.
- Result is measured in installs and repo stars from genuine users, not in how many crew members acted.

## Mistakes that kill it

- A group message: "Everyone upvote our Show HN!" — the classic way to get a post killed.
- Identical copy posted by twenty employees.
- Asking friends who don't have the problem to review or comment.
- Pitching journalists on launch day with no prior contact or proof.
- Not thanking or updating supporters, then needing them again in six months.

## Related

- [Audience building and waitlists](02-audience-building-and-waitlists.md)
- [Beta seeding and social proof](03-beta-seeding-and-social-proof.md)
- [Supporter mobilization messages](../11-templates/supporter-mobilization-messages.md)
- [Channel map](../04-channels/00-channel-map-and-prioritization.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Launch-day checklist](../12-checklists/launch-day-checklist.md)

## Sources and verification

Written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on (canonical for platform rules): [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Reddit](../04-channels/launch-platforms/reddit.md), [PLAYBOOK.md](../PLAYBOOK.md).

Canonical references named: Hacker News Guidelines, Show HN guidelines and FAQ; Product Hunt community guidelines and launch guide; Reddit Content Policy and Reddiquette; US FTC Endorsement Guides.

**Verify before relying on this:**

- HN bans asking anyone to upvote or comment, and detects voting rings — [Hacker News Guidelines](https://news.ycombinator.com/newsguidelines.html), [Show HN guidelines](https://news.ycombinator.com/showhn.html) and the HN FAQ.
- Product Hunt allows sharing and asking for feedback but bans asking for upvotes, incentives and paid hunters — Product Hunt community guidelines and Help Center launch guide.
- Reddit's sitewide ban on vote manipulation and the current self-promotion guidance — Reddit Content Policy and Reddit Help Center; each subreddit's sidebar rules.
- GitHub's prohibition of fake stars and inauthentic activity — GitHub Acceptable Use Policies.
- Disclosure duties for paid, gifted or employee endorsements — FTC Endorsement Guides (US) and the local advertising regulator; not legal advice.
