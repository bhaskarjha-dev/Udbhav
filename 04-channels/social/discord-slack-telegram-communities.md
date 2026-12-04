# Discord, Slack and Telegram Communities

> **Phase:** P0–P4 (seed in P1, compounding in P3–P4) · **Outcomes:** O2, O3, O8, O9 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- **Two different jobs.** *Launching into* existing communities is a Seed and Amplify move: a few warm rooms whose members already have the problem. *Building your own* community is a Capture and Compound move: it turns borrowed attention into an owned audience you can reach at the next launch.
- **In other people's rooms, be a member before you are a launcher.** Join 30–90 days before T0, help people, read the rules, and post only in the showcase or self-promotion channel, once, with a demo and a question. Cross-posting the same announcement into a dozen servers in an hour is the fastest way to get banned (heuristic).
- **Do not open your own server on launch day by default.** An empty Discord is anti-proof. Start with a GitHub Discussions board or a single chat channel, and open a full community when 3–5 people a week ask questions that others could answer (heuristic).
- **Pick the platform by where your users already sit:** Discord for developers, gamers, AI hobbyists and open source; Slack for B2B and practitioners who live in Slack at work (mind the free-plan history limit); Telegram for crypto, broadcast-style updates and regions where it is the default messenger; WhatsApp, LINE, KakaoTalk or WeChat groups for regional audiences (see [global-and-regional-channels.md](../international/global-and-regional-channels.md)).
- **Chat is dark social.** Its reach is invisible to analytics and it cannot be indexed by search or AI engines. Mirror every good answer into docs, Discussions or a forum so the community also feeds [Durable discoverability (O10)](../developer-ecosystem/ai-and-llm-discovery.md).
- **Honest odds:** most product communities stay small. A server with 300 members and 20 weekly active posters is a healthy result for a Tier S developer tool (heuristic); member counts are vanity, weekly active posters and answered questions are the metric.

## Scorecard

*Editorial judgment, not measurement.*

| Dimension | Launching into existing communities | Building your own |
|---|---|---|
| Allocators | Human gatekeepers (moderators) · social graph and dark social | Owned audience · social graph and dark social |
| Class | Earned / Borrowed | Owned |
| Spike or compounding | Small spike (hours) | Compounding (months to years) |
| Impact (1–5) | 3 when the room is exactly your niche; 1 otherwise | 4 for open source, dev tools, games, AI tools, prosumer apps; 2 for one-off consumer apps |
| Effort (1–5) | 2 (but needs weeks of prior presence) | 4–5: moderation and answering never stop |
| Cost | $0 | $0 on free tiers; paid Slack or moderation staff at Tier M–L |
| Time-to-result | Minutes to a day | 3–12 months |
| Best for | Niche tools with a clear audience (a framework, an engine, a game mod scene) | Products with repeat usage, contributors or a learning curve |
| Poor fit | Generic SaaS dropped into unrelated servers | Products with nothing to discuss after setup; teams unable to staff it daily |

## How it really works

### The allocator is a moderator, plus the social graph

Chat communities have no ranking algorithm worth gaming. What gets seen is decided by (1) the moderators who enforce channel rules and (2) members who quote, react to and forward your message into their own team chats. Durable reach comes from people saying "try X" in reply to someone else's question, which is word of mouth ([06-virality-and-word-of-mouth-mechanics.md](../../01-foundations/06-virality-and-word-of-mouth-mechanics.md)).

### Typical unwritten and written rules in existing communities

Rules vary per server; read the `#rules` or pinned message of each. Common patterns (heuristic):

1. **Showcase-only promotion.** Most dev and maker servers have a `#showcase`, `#show-and-tell`, `#projects`, `#self-promo` or `#share-your-work` channel; announcements elsewhere are deleted.
2. **Account age or role gates.** Many servers require a verification step, a minimum account age or a "member" role earned by participating before you can post links.
3. **Frequency limits.** Commonly once per project, or once per week or month. Re-posting the same project on each minor release annoys moderators.
4. **No DMs to members.** Unsolicited DMs are a frequent ban reason on Discord and Slack; Discord's own policies treat unsolicited mass messaging as spam.
5. **Contribute-to-promote ratios.** Some communities expect you to have helped others first; a rough 10:1 help-to-promotion ratio is a common informal norm (heuristic).
6. **Disclosure.** Say it is yours ("I built this"). Undisclosed self-promotion and sock-puppet "has anyone tried X?" posts are astroturfing; see [03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

### Finding the right existing communities

| Method | How |
|---|---|
| Official ecosystem servers | Most languages, frameworks, engines and AI tools link an official Discord, Slack or forum from their site or README footer. If your tool extends X, X's community is room one. |
| Server directories | Discord's in-app Server Discovery (for eligible community servers) and third-party listing sites such as Disboard and top.gg; Slack has no global directory, so search "<topic> slack community" lists and ask peers. |
| Follow the people | The maintainers and creators your users follow usually run or moderate a community; check their bios and READMEs. |
| Ask your beta users | "Which Discords/Slacks/Telegram groups do you actually read?" is the highest-signal question in user interviews ([04-audience-icp-and-beachhead.md](../../01-foundations/04-audience-icp-and-beachhead.md)). |
| Regional messaging | In many countries the real communities are Telegram channels and groups (much of Eastern Europe, Iran, parts of Asia), WhatsApp groups (India, Brazil, Indonesia, Africa), LINE (Japan, Taiwan, Thailand), KakaoTalk open chats (Korea), WeChat groups (China). Entry is by invitation from a member; find a local champion first ([global-and-regional-channels.md](../international/global-and-regional-channels.md)). |

Build a list of 10–20 candidate rooms, score each on audience fit (1–5) and rules friendliness (1–5), and keep only the 3–8 that score high on both. Track them in [channel-submission-tracker.md](../../12-checklists/channel-submission-tracker.md).

### Platform choice for your own community

Facts below are the author's knowledge at the time of writing; check each vendor's pricing and limits page before deciding.

| Platform | Strengths | Limits and costs to check | Best for |
|---|---|---|---|
| **Discord** | Free with unlimited message history; roles, threads, forum channels, stage and voice channels, scheduled events, AutoMod, onboarding questions, bots and webhooks; developers already have accounts | Server Boosts and Nitro are optional perks, not required; Community features (Discovery, welcome screen, onboarding) need the server converted to a Community server; content not indexed by search engines | Open source, dev tools, AI tools, games, creators |
| **Slack** | Professionals already have it open all day; Slack Connect; strong integrations | Free plan limits visible message history (to my knowledge, 90 days since 2022) and integrations; paid plans are per active user per month, which gets expensive for large open communities; invite friction (email invites or invite links that expire) | B2B SaaS, data and infra practitioners, paid or curated communities |
| **Telegram** | Very large member limits for groups and unlimited subscribers for channels; channels are ideal for one-way broadcast; bots are easy; dominant in some regions | Weak threading (topics help); spam bots are common, so a captcha or join-approval bot is needed; less trusted in some enterprise settings | Crypto, broadcast updates, Eastern Europe, Middle East, parts of Asia |
| **WhatsApp Communities / groups** | Default messenger for billions; very high open rates | Group size caps; phone numbers exposed to members; poor for long-term searchable knowledge | Regional consumer audiences, local businesses |
| **GitHub Discussions** | Indexed by search engines, lives beside the code, Q&A with marked answers | Asynchronous only | Open source: start here before chat ([03-github-repo-and-readme.md](../../03-assets/03-github-repo-and-readme.md)) |
| **Forum (Discourse, etc.)** | Searchable, threaded, durable; good for AI and search discovery | Hosting cost or managed fee; slower feel | Mature products with long-form support needs |

**Decision rule (inference):** if your users are developers and the project is open source, use GitHub Discussions first and add Discord when real-time demand appears. If buyers are teams at work, use a Slack community only if you can live with the history limit or pay; otherwise Discord or a forum. If your users are in a Telegram- or WhatsApp-first region, meet them there and keep a searchable mirror (docs, forum) for O10.

### When to start your own

Signals that it is time (heuristic):

- 3–5 or more questions a week arrive by issue, email or DM that another user could answer.
- At least 5–10 users have volunteered help, feedback or contributions.
- You can commit to a daily 15–30 minute presence for six months.

Start earlier only if the community *is* the product (a game, a creator course, a cohort) or your launch needs a waitlist room for beta testers ([02-audience-building-and-waitlists.md](../../02-pre-launch/02-audience-building-and-waitlists.md)). A private beta channel of 20–100 invited testers works well in P1 because it is small enough to feel alive.

## Before you post

1. **T-90 to T-30:** join 5–10 candidate rooms with your real name and a profile that links your project. Answer questions. Read pinned rules and recent showcase posts to learn what gets reactions.
2. **T-30:** ask a moderator, briefly and publicly in the right channel or via the stated contact route, whether a launch post in the showcase channel is welcome, and on which day. Moderators who agree often react or pin.
3. **T-14:** prepare a 60–120 word post, one image or 20–60 s video (Discord and Slack render both inline), and one link with UTM parameters per community ([02-analytics-attribution-and-tooling.md](../../08-measurement/02-analytics-attribution-and-tooling.md)).
4. **If you open your own server:** create it at least two weeks before T0, seed it with beta users so the first visitors see conversation, and configure it as below.

## Playbook

### A. Launching into existing communities (T0 to T+3)

1. After your ignition post goes live on Hacker News, Product Hunt or X ([05-launch-execution/02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md)), post to the top 3 communities only, spaced at least 30–60 minutes apart, each message rewritten for that room.
2. Lead with the problem the room has, not your product. Include the demo, one install command, and a specific question ("would you use this in CI or only locally?").
3. Stay in the thread for two hours; reply to every message. Do not link the HN or PH thread asking for upvotes; that violates both platforms' rules ([hacker-news.md](../launch-platforms/hacker-news.md), [product-hunt.md](../launch-platforms/product-hunt.md)).
4. T+1 to T+3: post to the next 2–5 rooms. Share a follow-up in the original rooms only if you shipped something they asked for.
5. Ask satisfied users if they would mention it next time someone asks a relevant question. That is legitimate word of mouth; scripted reviews are not.

### B. Building your own (configuration checklist)

1. **Channels: start with five or fewer.** `#announcements` (read-only), `#start-here` or rules, `#help` (Discord forum channel or Slack channel with threads), `#show-and-tell`, `#general`. Add channels only when one becomes too noisy.
2. **Onboarding:** welcome screen or pinned message with: what this is, three links (quickstart, docs, issue tracker), the code of conduct, how to ask a good question. On Discord, use onboarding questions to assign roles (e.g., "language: Rust / Python / JS").
3. **Moderation:** enable Discord AutoMod or equivalent keyword and link filters, require verified email, add a captcha or join-approval bot on Telegram, publish a code of conduct (Contributor Covenant is a common base), and name at least two moderators across time zones. Write down the escalation path: warn → timeout → ban.
4. **Answer cadence:** aim to answer every help question within 24 hours in the first 90 days (heuristic). Unanswered questions kill new communities faster than anything else.
5. **Recognition:** roles for contributors and helpers, a monthly shout-out in `#announcements`, early-access to betas.
6. **Events:** a monthly office hours or demo call (Discord stage or voice, Slack huddle, or a video call), a release-day live Q&A, and community showcases. Record and post to YouTube to give the event a compounding afterlife ([youtube.md](youtube.md)).
7. **Mirror to searchable surfaces:** when an answer is good, turn it into a docs page, an FAQ entry or a GitHub Discussion, then link it in the chat. Chat is not indexed; your docs are.
8. **Bridge the funnel:** link the community from the README, site footer, CLI `--help` output and post-install message, and link docs and email signup from the community ([email-and-owned-audience.md](../amplification/email-and-owned-audience.md)).

### C. Telegram and regional broadcast

Use a Telegram **channel** for one-way release notes and a linked **group** for discussion. Post every release with a short changelog and a single link. For WhatsApp or LINE audiences, recruit a local moderator who speaks the language and posts in it; machine-translated announcements read as spam (heuristic).

## Copy and format examples

Showcase post, Flakehound (fictional example):

```text
I built Flakehound, an open-source CLI that reruns your test suite and tells you which tests are flaky and why (timing, order dependence, shared state).

20-second demo below. Install: `cargo install flakehound` or `npx flakehound`.

Question for this channel: in your CI, do you quarantine flaky tests or just retry? I'm deciding which to support first.
https://flakehound.dev/?utm_source=discord&utm_medium=community&utm_campaign=launch
```

Welcome message for your own server:

```text
Welcome! Flakehound finds and explains flaky tests.
1. Start: quickstart link
2. Stuck? Post in #help with your OS, CI and the command you ran.
3. Built something with it? #show-and-tell.
Be kind; code of conduct in #start-here.
```

## After you post

- Reply within minutes during the first two hours; afterwards check twice a day for three days.
- Thank moderators who allowed or pinned the post.
- Capture: invite people who engage to the email list, GitHub star or your own community; one invitation, not repeated.
- Log each post's clicks (UTM), signups and qualitative feedback in the tracker.

## Metrics and realistic expectations

| Metric | What healthy looks like (heuristic) |
|---|---|
| Showcase post in a niche server | A handful to a few dozen reactions, 5–50 clicks, 1–10 real conversations; occasionally more if a moderator pins it |
| Own community: join-to-first-message rate | 10–30% |
| Weekly active posters / members | 5–15% for a healthy product community |
| Median time to first answer in #help | Under 24 hours |
| Share of questions answered by non-staff | Rising toward 30–50% after 6–12 months |

Track member count only as context. Retention of new members after 30 days and the number of answered questions matter more ([01-metrics-and-kpis.md](../../08-measurement/01-metrics-and-kpis.md)).

## Mistakes that kill it

- Spamming the same text into many servers on launch day; DMing members of other servers.
- Opening a 20-channel server with no members, then going silent.
- Making chat the only support channel, so knowledge vanishes and search and AI engines never see it.
- No moderation until the first spam raid or harassment incident.
- Using Slack's free plan for a large community without telling members old messages will disappear.
- Asking a community to upvote you on Hacker News, Product Hunt or Reddit (vote manipulation).
- Buying members or using bots to inflate counts.

## Advanced / Tier M–L tactics

- **Community team (Tier M–L):** a part-time community manager plus volunteer moderators with clear roles; run a quarterly community survey.
- **Ambassador or champion programme:** recognise top helpers with titles, swag, early access, conference tickets; disclose any compensation when they promote you ([06-post-launch-growth/02-community-and-contributors.md](../../06-post-launch-growth/02-community-and-contributors.md)).
- **Shared channels with partners:** Slack Connect or cross-server announcement-channel following on Discord to co-launch integrations ([partnerships-integrations-and-comarketing.md](../amplification/partnerships-integrations-and-comarketing.md)).
- **Bots that create loops:** a release bot that posts changelogs, a GitHub webhook that celebrates contributors, a `/docs` command that links docs pages.
- **Paid communities:** for creators and B2B, a paid tier can be a product in itself ([01-monetization-models.md](../../07-monetization-and-funding/01-monetization-models.md)).
- **Sponsoring other communities:** many large dev communities sell newsletter or event sponsorships; treat as paid placement ([paid-advertising-and-sponsorships.md](../amplification/paid-advertising-and-sponsorships.md)).

## Related

- [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md)
- [maker-and-indie-communities.md](../launch-platforms/maker-and-indie-communities.md)
- [reddit.md](../launch-platforms/reddit.md)
- [bluesky-mastodon-threads.md](bluesky-mastodon-threads.md)
- [global-and-regional-channels.md](../international/global-and-regional-channels.md)
- [02-community-and-contributors.md](../../06-post-launch-growth/02-community-and-contributors.md)
- [01-solo-developer-open-source-tool.md](../../09-scenarios/01-solo-developer-open-source-tool.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [06-virality-and-word-of-mouth-mechanics.md](../../01-foundations/06-virality-and-word-of-mouth-mechanics.md), [04-audience-icp-and-beachhead.md](../../01-foundations/04-audience-icp-and-beachhead.md), [global-and-regional-channels.md](../international/global-and-regional-channels.md), [hacker-news.md](../launch-platforms/hacker-news.md), [product-hunt.md](../launch-platforms/product-hunt.md), [03-github-repo-and-readme.md](../../03-assets/03-github-repo-and-readme.md).

Canonical references named in the text: [Discord](https://discord.com), [Slack](https://slack.com), [Telegram](https://telegram.org), [Contributor Covenant](https://www.contributor-covenant.org), [Discourse](https://www.discourse.org).

**Verify before relying on this:**

- Slack free plan message-history limit (believed to be 90 days) and paid per-user pricing — Slack pricing page at slack.com.
- Discord Community server requirements, onboarding and Server Discovery eligibility rules — Discord Help Center / Safety Center.
- Discord policy on unsolicited DMs and spam — Discord Community Guidelines.
- Telegram group member cap and channel subscriber limits, and topics feature — Telegram FAQ at telegram.org.
- WhatsApp Communities and group size caps — WhatsApp Help Center.
- Healthy-community ratios in the metrics table (heuristic, not measured) — compare with community benchmarks from community-platform vendors.
