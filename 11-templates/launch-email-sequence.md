# Template: Launch Email Sequence

> **Phase:** P1–P3 · **Outcomes:** O2, O4, O8 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- You have collected an email list before launch (waitlist, beta sign-ups, newsletter, existing users) and want to turn it into the first wave of launch-day activity.
- You want to keep launch-day visitors who signed up from going cold during P3.

The list is the one audience you own. Strategy, list building and deliverability are covered in [email and owned audience](../04-channels/amplification/email-and-owned-audience.md) and [audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md).

## Rules in 60 seconds

This is a summary of legal basics, **not legal advice**. Check with counsel for your jurisdictions.

**United States: CAN-SPAM Act** (to the author's knowledge; the FTC's compliance guide for business is the reference):

- No false or misleading header information: the From name, address and routing must identify you.
- No deceptive subject lines.
- Identify a commercial message as an advertisement (clearly, though not in a prescribed form). Transactional and relationship messages are treated differently.
- Include a valid physical postal address for the sender (a street address, a registered PO box or a private mailbox).
- Give a clear way to opt out, honour opt-outs within 10 business days, keep the mechanism working for at least 30 days after sending, and do not charge for, sell or transfer the opted-out address.
- You remain responsible if you hire someone else to send for you.

**EU and UK: GDPR plus ePrivacy (EU national laws) / PECR (UK)** (to the author's knowledge):

- Marketing email to individuals generally needs **prior opt-in consent**: freely given, specific, informed, unambiguous; no pre-ticked boxes. Keep a record of when and how each person consented.
- The **"soft opt-in"** exception lets you email existing customers (people who bought or negotiated to buy) about similar products if they were given a chance to opt out at collection and in every message. Waitlist sign-ups are not customers: get explicit consent.
- Every message must identify the sender and include an easy, free way to unsubscribe.
- The privacy notice at sign-up says who you are, what you will send, and how to withdraw.

**Mailbox providers:** Google and Yahoo announced bulk-sender requirements effective in 2024 (to the author's knowledge): authenticate with SPF and DKIM, publish a DMARC record, support **one-click unsubscribe** (the `List-Unsubscribe` and `List-Unsubscribe-Post` headers, RFC 8058) for marketing mail at scale, honour unsubscribes within two days, and keep reported spam rates low (Google cites staying under 0.3%). Most email service providers handle the headers; you must set up the DNS records for your domain.

**Practical rules:** send only to people who asked; use double opt-in if any of your list came from public forms; send from a person's name at your domain; plain text or light HTML; one call to action per email.

## The sequence at a glance

| # | When | Purpose | Goes to |
|---|---|---|---|
| 1 | T-7 to T-3 | Heads-up: date, what's coming, one small ask | Waitlist, beta, newsletter |
| 2 | T0, within the first hour of your ignition window | It's live: one action | Same |
| 3 | T+2 to T+3 | Proof and help: what people found, how to get value | Same, minus unsubscribes |
| 4 | T+7 to T+10 | Recap, thanks, what's next, second ask | Same |
| W1 | Immediately on sign-up | Welcome for new launch-day sign-ups | New subscribers |
| W2 | Sign-up + 2–3 days | First-value nudge | New subscribers who haven't activated, if you can tell |

Four emails in two weeks is the ceiling for a list that signed up for "updates" `(heuristic)`. Exclude anyone who has already acted from the next ask where your tool allows segmentation.

## Fill-in templates

### Email 1: heads-up (T-7 to T-3)

```text
From: [First name] at [Name] <[first]@[domain]>
Subject: [Name] launches on [weekday, date]
Preview text: [One line: what you'll be able to do.]

Hi [first name or "there"],

You signed up for updates on [Name] [when/where, e.g. "from the beta page in March"]. It goes public on [date].

What's in it: [one sentence on the product, one on the biggest change since they signed up].

One small ask: [reply with the one thing you'd want it to do / try the release candidate here / tell me your stack]. I read every reply.

[First name]
[Role], [Name]

—
[Company or your legal name], [postal address]
You're getting this because you signed up at [place]. Unsubscribe: [link]
```

### Email 2: launch day (T0)

```text
Subject: [Name] is live: [the result in five words]
Preview text: [Install line or "Try it in 3 minutes".]

Hi [first name],

[Name] is out today. [One-sentence summary.]

Try it:
    [install command or button]

[One sentence: what to look for in the first five minutes.]

If you'd like to help it reach more [audience], the most useful thing is [one action, e.g. "try it and tell a colleague who owns CI"]. [Optional: "We're also on Show HN today: [link]" — a link to read and join the discussion, never a request to upvote.]

Thanks for being early.
[First name]

—
[Footer: sender identity, postal address, why they get this, unsubscribe]
```

### Email 3: proof and help (T+2 to T+3)

```text
Subject: What [N / "the first"] users found with [Name]
Preview text: [One concrete finding.]

Hi [first name],

[2-3 real findings from users, with permission, or from your own usage. No invented numbers.]

The three questions we got most:
1. [Q] — [one-line answer + link]
2. [Q] — [answer]
3. [Q] — [answer]

Fixed since launch: [1-3 fixes]. Update with [command].

[One CTA.]
[First name]

—
[Footer]
```

### Email 4: recap and next (T+7 to T+10)

```text
Subject: [Name], one week in
Preview text: [What's next.]

Hi [first name],

Short version of the week: [2-4 honest lines: what happened, what broke, what you fixed].

What's next: [1-3 items, no dates you can't keep].

[Second ask, different from the first: star / sponsor / waitlist for paid plan / reply with use case.]

Thank you. [Name] exists because people like you tried it early.
[First name]

—
[Footer]
```

### W1: welcome for new sign-ups

```text
Subject: Welcome to [Name]: start here
Hi [first name], thanks for signing up at [place].
The fastest way to see what [Name] does: [one step + link to quickstart].
You'll get [what, how often]. Unsubscribe any time: [link].
[First name]
[Footer]
```

## Worked example (Flakehound, fictional)

*Flakehound is fictional. Counts marked "example value" are invented.*

**Email 1, sent T-4 (Thursday) to the beta list and the flakehound.dev/updates list:**

```text
From: Sam at Flakehound <sam@flakehound.dev>
Subject: Flakehound 1.0 ships Tuesday 9 March
Preview text: Reproduce any flaky test with one command.

Hi there,

You signed up for Flakehound updates on flakehound.dev. Version 1.0 goes public on Tuesday.

What's new since the beta: Go and cargo test support, and a GitHub Action that comments on pull requests when it finds a flaky test.

One small ask: reply with the test runner you use most. If it's not supported yet, I'll know what to build next.

Sam
Maintainer, Flakehound

—
Flakehound, [postal address]
You're getting this because you signed up at flakehound.dev. Unsubscribe: [link]
```

(The weekday and date are example values; the person "Sam" is a fictional maintainer.)

**Email 2, sent T0 at the start of the ignition window:**

```text
Subject: Flakehound 1.0 is live: find flaky tests locally
Preview text: brew install flakehound

Hi there,

Flakehound 1.0 is out. It reruns your test suite under shuffled order and timing, lists the flaky tests, and gives you a command that reproduces each failure.

    brew install flakehound && flakehound hunt --runs 50

Look for the "repro" line under each flagged test; run it and the failure should come back on the first try.

The most useful thing you can do today: run it on a real suite and open an issue with what it found or where it broke. We're also on Show HN if you'd like to join the discussion: [link].

Thanks for being early.
Sam

—
[Footer]
```

**Email 3, T+3:** "What the first 300 users found" (300 is an example value; use your real count or "the first users"), three FAQs (Windows support, monorepos, CI minutes), two fixes shipped.

**Email 4, T+9:** one-week recap, what's next (Java runner, Flakehound Cloud waitlist), second ask: "If your team would pay for a shared flaky-test dashboard, join the waitlist; it decides whether I build it."

## Variations

### Non-developer product (fictional example: a meal-planning app for families)

Email 2 leads with the outcome in the reader's week ("Plan next week's dinners in five minutes"), uses an app-store button instead of a command, and includes one screenshot. Email 3 becomes "Three plans other families made" (real, with permission). If anything is paid, state price and trial terms plainly in every email that mentions it.

### Paid product or pre-order

Email 2 carries the price and any launch offer with a real end date; Email 4 is the honest last reminder before that date ends. Do not invent scarcity or fake countdowns.

### Existing users of another product you make

In the EU and UK this may fall under the soft opt-in if the new product is similar; otherwise ask first. Segment them and say why they are getting it.

## Pre-flight checklist

- [ ] Every address on the list opted in to receive this kind of email; consent records kept for EU/UK contacts.
- [ ] Sending domain has SPF, DKIM and DMARC set and passing (check with your provider's domain test).
- [ ] From name is a real person at your domain; reply-to monitored.
- [ ] Footer has legal sender identity, postal address, reason for receiving, working unsubscribe; one-click unsubscribe header enabled by your provider.
- [ ] Subject lines are accurate; no "Re:" or "Fwd:" tricks.
- [ ] Test sent to Gmail, Outlook and Apple Mail accounts; links and install command work; renders on mobile.
- [ ] No request to upvote on HN, Product Hunt or Reddit (vote solicitation breaks their rules; see [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Product Hunt](../04-channels/launch-platforms/product-hunt.md), [Reddit](../04-channels/launch-platforms/reddit.md)).
- [ ] Launch email scheduled to land inside your ignition window ([launch-day runbook](../05-launch-execution/02-launch-day-runbook.md)).
- [ ] Links tagged (e.g. UTM `utm_source=email&utm_campaign=launch`).
- [ ] Someone ready to answer replies on launch day.

## Common mistakes

- Emailing a scraped or purchased list. It breaks GDPR/PECR consent rules, hurts deliverability for your domain, and reaches nobody who cares.
- Sending the first email in months on launch day, so recipients have forgotten signing up and report it as spam. Send Email 1.
- Asking for upvotes. Ask people to try it and join the discussion.
- A designed HTML newsletter with five buttons. A short personal note converts better for launch announcements `(heuristic)`.
- Hiding the unsubscribe link or making it require a login.
- Sending from `noreply@`.
- Reusing the same ask in every email.

## Related

- [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md)
- [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Supporter mobilization messages](supporter-mobilization-messages.md) · [Launch blog post](launch-blog-post.md)

## Sources and verification

This file was written from the author's knowledge without web verification. It is not legal advice.

Repository files relied on: [PLAYBOOK.md](../PLAYBOOK.md), [Hacker News](../04-channels/launch-platforms/hacker-news.md), [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md). Canonical references named: the CAN-SPAM Act and FTC guidance; GDPR; the EU ePrivacy Directive; UK PECR and ICO guidance; RFC 8058; Google and Yahoo sender guidelines.

**Verify before relying on this:**

- CAN-SPAM requirements (postal address, opt-out honoured within 10 business days, mechanism working 30 days, ad identification): FTC "CAN-SPAM Act: A Compliance Guide for Business" at ftc.gov.
- Consent and soft opt-in rules for email marketing in the UK: ICO guidance on electronic mail marketing under PECR at ico.org.uk.
- EU consent standard and the ePrivacy rules on unsolicited email: GDPR Article 4(11) and Article 7, ePrivacy Directive Article 13, and national regulator guidance.
- Google bulk-sender requirements (SPF, DKIM, DMARC, one-click unsubscribe, spam rate under 0.3%, the volume threshold): Google's "Email sender guidelines" in Gmail Help.
- Yahoo sender requirements: Yahoo Sender Hub.
- One-click unsubscribe header mechanics: RFC 8058 at rfc-editor.org.
