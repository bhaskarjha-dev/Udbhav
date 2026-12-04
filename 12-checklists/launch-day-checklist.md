# Launch-Day Checklist

> **Phase:** P2 (T-1 evening → end of T0) · **Outcomes:** O1, O2, O3, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-11-28)

One page. Each item reads priority · tiers — action → where it is explained. The hour-by-hour version, with the time-zone table, is the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md); the channel files override both. Three rules hold all day: the maker posts and replies in their own words, nobody is asked for votes, and fixes ship but features do not.

## T-1 evening: go/no-go 1 (slip 24 hours if any Must is false)

- [ ] **Must · S/M/L** — Every install or sign-up path works from the public URL on a clean machine or fresh account. → [readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **Must · S/M/L** — Site, docs, demo and capture form are live; link previews render; a test visit through a tagged link shows up. → [analytics](../08-measurement/02-analytics-attribution-and-tooling.md)
- [ ] **Must · S/M/L** — No open SEV1 or SEV2 bug. Everything is frozen except fixes. → [runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Every post is staged in one file, not scheduled (Product Hunt alone goes live by itself), with your first comment and the objection answers. → [inventory](../03-assets/06-launch-content-inventory.md)
- [ ] **Must · S/M/L** — Accounts are logged in with two-factor devices at hand. The ignition account is your own and has history. → [channel map](../04-channels/00-channel-map-and-prioritization.md)
- [ ] **Must · S/M/L** — Three to four uninterrupted hours are blocked from ignition, and you are reachable until evening. Sleep. → [runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Should · S/M/L** — Launch log open (`time UTC · event · number`) with baseline numbers written in. → [metrics](../08-measurement/01-metrics-and-kpis.md)
- [ ] **Should · S/M/L** — A second ignition channel is ready in case the first platform is down. → [runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Should · M/L** — Run-of-show names one owner per thread, one on fixes, one on numbers; the war room is open. → [runbook](../05-launch-execution/02-launch-day-runbook.md)

## 30 minutes before ignition: go/no-go 2

- [ ] **Must · S/M/L** — Repeat the install or sign-up from the public URL. → [readiness](../02-pre-launch/01-launch-readiness-and-time-to-value.md)
- [ ] **Must · S/M/L** — Status pages are green: host, CDN, auth, payments, registries, the launch platform. → [runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Nothing is swallowing your audience's attention today (a keynote or major release in your field, a large outage, a holiday). If something is, slip a day. → [timing](../01-foundations/07-launch-types-timing-and-cadence.md)

## Ignite (runbook default 08:00 PT for a Show HN; a Product Hunt day starts at 12:01 AM PT)

- [ ] **Must · S/M/L** — Post the one ignition piece yourself, by hand, in the channel's native form. → [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Product Hunt](../04-channels/launch-platforms/product-hunt.md) · [Reddit](../04-channels/launch-platforms/reddit.md)
- [ ] **Must · S/M/L** — Add your first comment at once: what it is, why you built it, how it works, what is still rough. → [template](../11-templates/show-hn-post.md)
- [ ] **Must · S/M/L** — Ask nobody for votes. On Hacker News ask nobody for comments and do not pass the thread link around; on Product Hunt you may share the link and ask for feedback. → [rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [ ] **Should · S/M/L** — Log the time and the post's URL. → [runbook](../05-launch-execution/02-launch-day-runbook.md)

## First three hours: reply and fix

- [ ] **Must · S/M/L** — Answer every comment in the ignition thread, aiming for within 15 minutes `(heuristic)`. Concede fair criticism. → [runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Acknowledge any outage in public within 15 minutes, and give a workaround for an install-breaking bug within the hour `(heuristic)`. → [crisis](../05-launch-execution/04-crisis-and-failure-recovery.md)
- [ ] **Must · S/M/L** — Ship fixes and say in the thread what you fixed. → [runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Should · S/M/L** — Log the numbers every hour: rank or points, visitors, stars or sign-ups, installs. → [metrics](../08-measurement/01-metrics-and-kpis.md)

## Your own audience (once the ignition post is up), pointed at your own URL

- [ ] **Must · S/M/L** — Publish the launch post on your own domain. → [template](../11-templates/launch-blog-post.md)
- [ ] **Must · S/M/L** — Send the launch email with one call to action. → [sequence](../11-templates/launch-email-sequence.md)
- [ ] **Must · S/M/L** — Post the X thread with the video uploaded natively, then the LinkedIn post. → [X](../04-channels/social/x-twitter.md) · [LinkedIn](../04-channels/social/linkedin.md)
- [ ] **Should · S/M/L** — Write to allies one by one: it is live, try it, tell me what breaks. → [messages](../11-templates/supporter-mobilization-messages.md)
- [ ] **Should · S/M/L** — Post in the two or three communities where you have standing, spaced out, each in its own words and inside its rules. → [Reddit](../04-channels/launch-platforms/reddit.md) · [chat communities](../04-channels/social/discord-slack-telegram-communities.md)

## Amplify (only once there is proof to cite)

- [ ] **Should · S/M/L** — Pass milestones to followers and to the editors and creators you pitched. → [newsletters](../04-channels/developer-ecosystem/developer-newsletters.md)
- [ ] **Should · M/L** — Release embargoed press and partner posts at the agreed time. → [press](../04-channels/amplification/press-and-media-relations.md)
- [ ] **Could · M/L** — Start paid promotion last, and only if the funnel is converting. → [paid](../04-channels/amplification/paid-advertising-and-sponsorships.md)

## Capture (all day)

- [ ] **Must · S/M/L** — Every outbound post carries exactly one next step into something you own: star or watch, subscribe, install, join. → [capture](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [ ] **Must · S/M/L** — Put every lead (company, editor, investor, contributor) in one list and answer within 24 hours. → [capture](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [ ] **Should · S/M/L** — Turn each repeated question into a docs or FAQ line the same day. → [docs](../03-assets/04-docs-quickstart-and-onboarding.md)

## Close the day

- [ ] **Must · S/M/L** — Sweep every thread, inbox and issue tracker one last time. → [runbook](../05-launch-execution/02-launch-day-runbook.md)
- [ ] **Must · S/M/L** — Write five lines in the log: what worked, what broke, what changes tomorrow. Save screenshots and export the day's platform statistics. → [analytics](../08-measurement/02-analytics-attribution-and-tooling.md)
- [ ] **Should · S/M/L** — Post a short thank-you with honest numbers on your own channels. → [launch week](../05-launch-execution/03-launch-week-and-first-30-days.md)
- [ ] **Must · S/M/L** — Queue tomorrow's second-wave posts. Then stop and sleep. → [launch week](../05-launch-execution/03-launch-week-and-first-30-days.md)

## If it is quiet, removed or down

- **Quiet:** do not delete and repost. Keep replying, carry on with your own audience, and diagnose tomorrow by funnel step (views, clicks, installs). → [crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)
- **Flagged or removed:** do not argue in public. Re-read the rules and write to the moderators once, politely. → [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Reddit](../04-channels/launch-platforms/reddit.md)
- **Down:** post the status first, then fix. Switch to the backup ignition channel only if the platform itself is down. → [runbook](../05-launch-execution/02-launch-day-runbook.md)

## Related

- [Master launch checklist](master-launch-checklist.md) · [Launch readiness scorecard](launch-readiness-scorecard.md) · [Channel submission tracker](channel-submission-tracker.md) · [Playbook](../PLAYBOOK.md)

## Sources and verification

This file was written from the author's knowledge and from files already in this repository, without web verification (2026-11-28).

- **Repository files it relies on:** the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) (go/no-go lines, staging by hand, order of the day, reply and outage targets, the 08:00 PT default), the [playbook](../PLAYBOOK.md) (section 8), [Hacker News](../04-channels/launch-platforms/hacker-news.md) and [Product Hunt](../04-channels/launch-platforms/product-hunt.md) (what you may and may not ask).
- **Canonical references named in the text:** the [Show HN guidelines](https://news.ycombinator.com/showhn.html) and the [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html), as cited in the playbook; Product Hunt's launch guide in its help centre.
- **Verify before relying on them:** the posting times (08:00 PT, 12:01 AM PT), the rules on votes, comments and link sharing, and the acceptance of only self-written text on Hacker News are repeated from the channel files and change without notice; read the platform's own page that week. The 15-minute, one-hour and 24-hour targets are heuristics.
