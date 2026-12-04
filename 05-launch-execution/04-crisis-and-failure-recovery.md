# Crisis and Failure Recovery

> **Phase:** P2–P4 · **Outcomes:** O1, O2, O7, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## TL;DR

- The most common launch "crisis" is silence, not scandal. Diagnose it with the Launch Equation before you do anything else: no traffic is a **Reach** problem, traffic without clicks a **Resonance** problem, clicks without first value a **Conversion** problem, first value without return a **Retention** or **Product truth** problem.
- Real crises (outage, security issue, hostile reception, accusation of copying, licence controversy, misinformation, removal by a platform) share one response pattern: **acknowledge fast, state facts only, own your part, give a next update time, fix, follow up in public.**
- Speed beats polish: a short holding statement within an hour beats a perfect one in a day (heuristic). Never delete criticism, argue with moderators, or mobilise friends to vote or brigade.
- A post removed or flagged on a platform is a rules question first. Read the rules, contact moderators politely through the official channel once, accept the answer. The canonical rules live in the channel files.
- A legitimate relaunch requires a real change (fixed bottleneck, new version, new audience) and respect for each platform's repost rules. See [relaunching](05-relaunching-and-continuous-launching.md).
- Protect the maker: a launch exposes you to thousands of strangers in a day. Set response windows, a stop time and a person to talk to before T0.

## Diagnostic tree

Run this at T+1 or as soon as a launch looks disappointing. Use your own analytics and the channel numbers you saved (see [analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).

```mermaid
flowchart TD
    A["Disappointing result"] --> B{"Did the right people see it? (impressions, visits)"}
    B -- "Few visits" --> R["REACH: wrong channel, post removed or flagged, bad timing, no account history, no owned audience"]
    B -- "Plenty of visits" --> C{"Did they engage? (click-through, time on page, comments)"}
    C -- "Bounced fast, 'what is this?'" --> S["RESONANCE: unclear one-liner or title, no demo, wrong audience"]
    C -- "Engaged" --> D{"Did they reach first value? (installs, sign-up to first result)"}
    D -- "Drop-off at install or sign-up" --> V["CONVERSION: long TTFV, broken install, sign-up wall, crash under load"]
    D -- "Reached first value" --> E{"Did they come back in week 2?"}
    E -- "No" --> T["RETENTION or PRODUCT TRUTH: value too small, wrong use case, onboarding gap"]
    E -- "Yes, but growth stops when you stop posting" --> F["REFERRAL: nothing to share, no loop, no ask"]
```

| Bottleneck | Typical evidence | First three fixes | Detail |
|---|---|---|---|
| Reach | Post never left the new queue; a few dozen visits | Check whether the post was removed or flagged; build account history; try a better-matched channel; use owned audience first | [Channel map](../04-channels/00-channel-map-and-prioritization.md) |
| Resonance | Visits, but bounce within seconds; confused comments | Rewrite one-liner and title; put a 30-second demo first; narrow the audience | [Positioning](../01-foundations/05-positioning-narrative-and-messaging.md) |
| Conversion | Many clicks, few installs or sign-ups | One-command install; demo without account; fix the error everyone hit | [Docs and onboarding](../03-assets/04-docs-quickstart-and-onboarding.md) |
| Retention | Installs spike then flat; few week-2 returns | Find the activation moment; interview churned users | [Activation and retention](../06-post-launch-growth/03-activation-retention-and-feedback-loops.md) |
| Product truth | Users try it and say "nice" but never use it | Re-check the problem with ten target users; consider a narrower use case | [Audience and beachhead](../01-foundations/04-audience-icp-and-beachhead.md) |
| Referral | Usage holds, no organic growth | Shareable output, integrations, asking happy users to share | [Growth loops](../06-post-launch-growth/04-growth-loops-and-product-led-distribution.md) |

Fix the earliest broken term first: more reach into a broken conversion step only burns more of your audience (see [the Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md)).

## The universal response pattern

For every crisis below:

1. **Pause amplification.** Stop scheduled posts and ads so you do not promote into a fire.
2. **Assign roles** (even if solo: you plus one trusted friend): who fixes, who communicates, who decides.
3. **Holding statement within about an hour** (heuristic): what you know, what you are doing, when the next update is.
4. **Facts only.** No speculation about causes, no blame on users, vendors or "trolls".
5. **Own your part** plainly. "We got this wrong" lands better than conditional apologies.
6. **Fix.** Then say exactly what changed.
7. **Follow up in the same places** the problem was discussed, and once more a week later.
8. **Write it down** for the retro (see [retro template](03-launch-week-and-first-30-days.md#retro-template)).

Legal note: incidents involving personal data, security, intellectual property or defamation can carry legal obligations and risks. This file is not legal advice; consult a qualified lawyer where those apply.

## Scenario playbooks

### 1. Silence (the flop)

Signs: few visits, few comments, rank page never moves.

1. Do **not** spam other rooms with the same post the same day.
2. Run the diagnostic tree. Most often it is Reach (wrong room, weak account history, post overlooked) or Resonance (unclear title).
3. Check platform-specific recovery: on Hacker News a small number of reposts of an overlooked story is tolerated and moderators run a second-chance pool; Product Hunt counts a quiet launch as a launch. Follow the [Hacker News](../04-channels/launch-platforms/hacker-news.md) and [Product Hunt](../04-channels/launch-platforms/product-hunt.md) files.
4. Turn to owned and small rooms: ten personal messages to people with the problem beat one more broadcast (heuristic).
5. Keep shipping and documenting; plan a relaunch around a real change.
6. Remember base rates: half of Show HN posts finish with two points or fewer (see the [Hacker News file](../04-channels/launch-platforms/hacker-news.md)). Silence is the default, not a verdict.

### 2. Post removed, flagged or shadow-limited

1. Confirm: view the post logged out or from another device; check for a "[flagged]" or "[dead]" marker where the platform shows one.
2. Re-read the platform's rules and the canonical channel file. Common causes: self-promotion ratio (Reddit), non-qualifying Show HN, vote solicitation, link shorteners, new account.
3. Contact moderators **once**, politely, through the official channel (HN: the contact email in the footer; Reddit: modmail for that subreddit). Ask what rule applied and whether a corrected post is welcome.
4. Accept the answer. Never create new accounts, re-post under another name or complain publicly about moderators; it gets accounts and domains banned.
5. If you broke a rule (e.g. friends upvoted after you asked), say so to the moderators and do not repeat it.

### 3. Outage under launch traffic

1. Put up a static fallback immediately: status note on the site, README or pinned comment ("demo is overloaded; install locally with `brew install flakehound` while we scale").
2. Post a holding update in the launch thread with the next update time.
3. Scale or rate-limit; add a queue or waitlist only for the hosted part, not the core experience.
4. When fixed, post a short "what happened" note: cause, fix, what changes to prevent recurrence.
5. Thank people for patience; offer affected paying users a credit where relevant.

Prevention is in [readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md) and the [launch-day runbook](02-launch-day-runbook.md).

### 4. Security issue or vulnerability

1. Thank the reporter, move details to a private channel (security contact or private advisory), and do **not** discuss exploit details publicly until fixed.
2. Assess severity and affected versions; fix and release.
3. Publish an advisory: affected versions, impact, fixed version, upgrade steps, credit to the reporter (with consent). For open source, GitHub repository security advisories and CVE requests are the standard route.
4. If user data may have been exposed, you may have legal notification duties depending on jurisdiction; get legal advice.
5. Afterwards: add `SECURITY.md`, dependency scanning and a disclosure policy if missing.

### 5. Hostile reception

Harsh criticism of the idea, the tech choice, the pricing or you.

1. Separate **signal** (specific, reproducible, from your audience) from **noise** (taste, off-topic, personal attacks).
2. Reply to signal with thanks and specifics: "fair point; the install needs Rust today, a prebuilt binary ships this week."
3. Concede what is true quickly. Do not defend every point.
4. Ignore or report abuse; never reply in anger. Wait 30 minutes before answering anything that stings (heuristic).
5. Do not ask friends to defend you; on most platforms that is brigading.
6. Collect recurring objections; they are your next FAQ and positioning fix.

### 6. Accusation of copying

1. Read the accusation carefully. Is it about code, design, name or idea?
2. **Code:** check provenance. If you used licensed code, ensure attribution and licence compliance now; if you made a mistake, say so, fix it and credit the original.
3. **Idea or features:** acknowledge prior art generously ("X pioneered this; here is how we differ") and add a comparison or "alternatives" section. Pretending to be first is the usual cause of the backlash.
4. **Name or trademark:** take it seriously; get legal advice; consider renaming early, when it is cheap.
5. Contact the other maker privately and respectfully; many such disputes end in mutual links.

### 7. Licence controversy

Typical triggers: a non-OSI licence described as "open source", a change from permissive to source-available, a contributor licence agreement, unclear AI-model weights terms.

1. Use precise words: call it "source-available" or name the licence if it is not an OSI-approved open-source licence (see the [Open Source Initiative](https://opensource.org/)).
2. Explain the reason (sustainability, cloud resale) and what remains free, in a plain FAQ.
3. Honour existing grants: past releases under the old licence stay under it.
4. Expect forks after a restrictive change; decide in advance how you will respond.
5. Before any change, talk to major contributors and users privately. Licence changes are much better announced than discovered (heuristic). See [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md); not legal advice.

### 8. Misinformation about your product

Someone states wrong facts (wrong pricing, false claim of telemetry, wrong benchmark).

1. Correct once, calmly, with a link to the source of truth (docs, code, pricing page).
2. Update your docs or FAQ so the correct fact is easy to find and cite; AI answer engines and search repeat whatever is clearest (see [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)).
3. If the wrong claim is partly true (e.g. there is telemetry, but opt-in), say exactly what is true.
4. Do not chase every repost. Fix the canonical sources.

## Incident communications

### Holding statement template

```text
We're aware of <problem> affecting <who/what> since <time, timezone>.
We're working on it now. <What users can do meanwhile.>
Next update by <time, timezone> here and on <status page / thread>.
```

### Resolution template

```text
Resolved: <problem> (<start>–<end>, timezone).
What happened: <one or two factual sentences>.
Impact: <who was affected and how>.
What we changed: <fix>, and <prevention>.
Thanks to <reporters, with consent>. Questions: <contact>.
```

### Where to post

- The thread or room where people first noticed (HN comment, Reddit reply, issue).
- Your status page or pinned README note.
- X/LinkedIn/Bluesky if you announced the launch there.
- Email only to affected users, or to everyone for security or data issues.

Keep one owner per incident and one canonical update location; link it from everywhere else.

## Legitimate relaunch after a flop

A relaunch is legitimate when **something meaningful changed** and **the platform's rules allow it**.

1. Finish the diagnosis and fix the weakest term. If it was Resonance, a new title is not enough on platforms that forbid reposts; you need a real change or a different venue.
2. Wait. Use the time to build owned audience and account history, and to collect proof from early users.
3. Choose a new angle: major version, new audience, new form, technical deep dive (see [relaunching](05-relaunching-and-continuous-launching.md#relaunch-angles-that-earn-a-second-hearing)).
4. Say it is a relaunch where relevant: "We posted v0.1 in March; since then we've rebuilt X based on your feedback."
5. Check the waiting periods and repost rules in [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md) and [Reddit](../04-channels/launch-platforms/reddit.md).
6. Never evade rules with new accounts, new product pages for the same thing or paid upvotes.

Many products that are now well known had quiet first launches (heuristic; see [failed and troubled launches](../10-case-studies/05-failed-and-troubled-launches.md) for documented cases).

## Maker wellbeing

A launch concentrates criticism, sleep loss and comparison into a few days. Plan for it like any other risk.

- **Before T0:** decide your stop time on launch day, who covers comments while you sleep (if anyone), and a friend you will debrief with.
- **Response windows:** check in blocks (e.g. every 30–60 minutes) rather than continuously after the first hours (heuristic).
- **Don't read it alone at 2 am.** Hostile comments feel worse when tired.
- **Separate self-worth from rank.** Outcomes are heavy-tailed and partly luck (see [first principles](../01-foundations/01-first-principles-of-launch.md)); the method improves odds, not certainties.
- **Mute and block abusive accounts freely.** You owe no reply to abuse.
- **Rest after T+2.** Second-wave work needs a clear head.
- **Track assets, not just rank.** Subscribers, list entries, user calls and fixed bugs are progress even after a quiet day.
- If stress or low mood persists, talk to someone you trust or a professional.

## Worked example: Flakehound's flop and relaunch (fictional)

1. **T0:** Show HN titled "Show HN: Flakehound" gets 4 points; 60 visits.
2. **Diagnosis:** Reach was low, but the few visitors bounced; comments asked "what does it do?" → Resonance.
3. **Fixes:** new one-liner ("Flakehound finds, reproduces and explains flaky tests locally and in CI"), 20-second GIF at top of README, `npx` install.
4. **Recovery:** small number of repost allowed for an overlooked story; the maker reposts once a week later with the clearer title, after checking the [Hacker News file](../04-channels/launch-platforms/hacker-news.md). It reaches the front page modestly.
5. **Incident on day two:** the hosted demo falls over; static note pinned, local install promoted, fix posted with a short explanation.
6. **Relaunch at 1.0** months later with Windows support and a GitHub Action, framed explicitly as "what changed since our first post".

All events are fictional illustrations.

## Related

- [Launch-day runbook](02-launch-day-runbook.md) · [Launch week and first 30 days](03-launch-week-and-first-30-days.md) · [Relaunching](05-relaunching-and-continuous-launching.md)
- [Why launches fail](../13-risks-ethics-anti-patterns/01-why-launches-fail.md) · [Anti-patterns and myths](../13-risks-ethics-anti-patterns/02-anti-patterns-and-myths.md) · [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Launch readiness scorecard](../12-checklists/launch-readiness-scorecard.md)
- [Community and contributors](../06-post-launch-growth/02-community-and-contributors.md)

## Sources and verification

This file was written from the author's knowledge without web verification.

Repository files relied on: [Hacker News](../04-channels/launch-platforms/hacker-news.md) (base rates, vote rules), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md), [PLAYBOOK](../PLAYBOOK.md). Official pages named: [HN FAQ](https://news.ycombinator.com/newsfaq.html), [HN guidelines](https://news.ycombinator.com/newsguidelines.html), [Open Source Initiative](https://opensource.org/), [GitHub Docs](https://docs.github.com/). Incident-communication practice follows common site-reliability and status-page conventions; not legal advice.

**Verify before relying on this:**

- That HN tolerates a small number of reposts of overlooked stories and how the second-chance pool and moderator contact work — [HN FAQ](https://news.ycombinator.com/newsfaq.html).
- How flagged and dead posts are shown and how to appeal — [HN FAQ](https://news.ycombinator.com/newsfaq.html) and [HN guidelines](https://news.ycombinator.com/newsguidelines.html).
- Product Hunt's treatment of a quiet launch and its relaunch waiting period — Product Hunt's launch guide in its help centre.
- The process for GitHub repository security advisories and requesting a CVE through GitHub — GitHub Docs on repository security advisories at [docs.github.com](https://docs.github.com/).
- Which licences are OSI-approved and may be called "open source" — the licence list at [opensource.org](https://opensource.org/).
- Data-breach notification duties in your jurisdiction — your regulator's official guidance and a qualified lawyer.
