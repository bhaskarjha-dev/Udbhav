# Template: Landing Page Copy

> **Phase:** P1–P2 · **Outcomes:** O1, O2, O4, O10 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

## When to use

- You are writing or rewriting the words on your launch page: the first screen, the proof, the supporting blocks, the call to action and the capture form.
- Your page gets visits but few installs or sign-ups (a Resonance or Conversion bottleneck; see [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md)).

Page structure, performance, link-preview tags and hosting are in [website and landing page](../03-assets/01-website-and-landing-page.md). This file is the copy.

## Rules in 60 seconds

Following [website and landing page](../03-assets/01-website-and-landing-page.md):

- **One job:** move the right visitor from "what is this?" to one action. You have seconds to state the value, and most attention stays on the first screen.
- **Skeleton:** hero (headline, sub-headline, product visual, primary and secondary CTA) → trust block → three to five problem-led supporting blocks → final CTA with capture.
- **Headline says what it is or what it does for whom.** Clever headlines that need the sub-headline to decode them fail the five-second test ([positioning](../01-foundations/05-positioning-narrative-and-messaging.md)).
- **Problems, not features.** Each block names a user problem and shows how it is solved, with a visual.
- **Proof must be real.** One genuine named testimonial beats five vague ones. Never fabricate logos, counts or quotes; in many jurisdictions fake reviews and testimonials are also illegal consumer deception (check the FTC's rules on reviews and testimonials and your local consumer law; not legal advice).
- **Capture the not-ready majority:** an email field with a specific promise ("release notes, about once a month").
- **State the price or licence.** A missing price reads as expensive `(heuristic)`.

## Fill-in template

```markdown
<!-- EYEBROW (optional) -->
[News line: "v1.0 is out" / "Now on Show HN" / "Free during beta"]

<!-- HERO -->
# [Headline: what it does for whom, ≤ ~10 words]
[Sub-headline: how, and the cost it removes. One sentence, ≤ ~25 words.]

[Primary CTA: verb + object, e.g. "Install in 1 minute" / "Start free"]   [Secondary CTA: "See it in 60 seconds" / "Read the docs"]
[Under the CTA, the reassurance line: "Free and open source (MIT)" / "No card required" — only if true]

[Product visual: real screenshot, GIF or 30-60 s video. Not an illustration.]

<!-- TRUST -->
[One of: "Used by teams at [real logos, with permission]" / "[real number] GitHub stars" / one named quote]

<!-- PROBLEM → SOLUTION BLOCKS (3-5) -->
## [Problem as the user says it]
[How Name solves it, 1-2 sentences.] [Visual]

## [Problem 2]
[Solution.] [Visual]

## [Problem 3]
[Solution.] [Visual]

<!-- HOW IT WORKS -->
## How it works
1. [Step]  2. [Step]  3. [Result]

<!-- INTEGRATIONS / COMPATIBILITY -->
Works with [list].

<!-- TESTIMONIAL -->
> "[Real quote, specific about the result.]"
> — [Name], [role], [company] (with permission)

<!-- PRICING OR LICENCE -->
[Free / price / "open source, MIT; hosted plan coming"]

<!-- OBJECTIONS / FAQ (the 3-6 questions beta users actually asked) -->
**[Question]** [Answer]

<!-- FINAL CTA + CAPTURE -->
## [Restate the result]
[Primary CTA]
Not ready? Get [what] [how often]: [email field] [Button: "Send me updates"]
[Privacy line: "No spam. Unsubscribe anytime." + link to privacy notice]

<!-- META -->
Title tag: [Name] – [what it does] (≤ ~60 characters)
Meta description: [one-sentence value + CTA] (≤ ~155 characters)
OG title / description / image: [same message; 1200×630 image]
```

## Worked example (Flakehound, fictional)

*Flakehound and flakehound.dev are fictional. Numbers marked "example value" are invented.*

```markdown
Flakehound 1.0 is out

# Find and fix flaky tests before CI does
Flakehound reruns your suite under shuffled order and timing, then gives you a one-line command that reproduces every flaky failure.

[Install in 1 minute]   [Watch the 40-second demo]
Free and open source (MIT). Jest, Vitest, pytest, Go and cargo test.

[GIF: `flakehound hunt` → 3 flaky tests flagged → `flakehound repro` fails on first try]

2,100 GitHub stars in launch week (example value)

## "It only fails in CI."
Flakehound varies order, clock and scheduling locally, so the failure happens on your laptop where you can debug it.

## "We can't reproduce it."
Every flaky result comes with a seed. `flakehound repro <test> --seed <n>` replays it.

## "We don't know why it's flaky."
Each failure is classified as order dependence, timing, shared state or network, with the line that changed.

## "Retrying is cheaper than fixing."
The GitHub Action comments on the pull request that introduced a flaky test, while the author still remembers the code.

## How it works
1. `brew install flakehound`  2. `flakehound hunt --runs 50`  3. Run the `repro` line for any flagged test.

Works with: Jest · Vitest · pytest · go test · cargo test · GitHub Actions. Also via cargo, npx, uvx and Docker.

> "[Quote from a real beta user, with permission. Leave this block out until you have one.]"

**Licence:** MIT, free forever for local and CI use. A hosted team dashboard (Flakehound Cloud) is being considered: [join the waitlist].

**Does it send my code anywhere?** No. It runs locally; nothing leaves your machine.
**Will it slow CI?** Run `hunt` nightly or on demand; the Action has a run budget you set.
**Java?** Not yet. Vote on the issue.

## Stop retrying. Start reproducing.
[Install in 1 minute]
Not ready? Get release notes about once a month: [email] [Send me updates]
No spam. Unsubscribe anytime. Privacy notice.

Title tag: Flakehound – find and reproduce flaky tests
Meta description: Open-source CLI that finds flaky tests and reproduces each failure with one command. Jest, pytest, Go, cargo. Install in a minute.
```

## Variations

### Non-developer product (fictional example: "ShiftKind", rota software for care homes)

```markdown
# Build next week's care home rota in ten minutes
ShiftKind builds a fair, compliant staff rota from availability and required ratios, and lets staff swap shifts from their phones.

[Start a free month]   [See a sample rota]
No card required. Set up with your current staff list in one sitting. (only if true)

[Screenshot: weekly rota with a ratio warning highlighted]

## "Sunday nights go on the rota."   → Generated from availability in minutes.
## "Swaps happen by text and get lost." → Staff request, manager approves in one tap, rota updates.
## "We find the gap on the day."     → Ratio breaches flagged before publishing.

Pricing: [per home per month, stated plainly]
FAQ: data protection and where data is stored; works with existing payroll? ; training needed?
```

For non-developer buyers, trust content (data protection, support hours, who the company is) matters more than "how it works" `(inference)`.

### Waitlist page (before launch)

Hero states the result and the expected availability window only if you are confident of it; the single CTA is the email field; promise exactly what they will receive. See [audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md).

### Paid SaaS with free trial

Primary CTA "Start free trial", reassurance line with trial length and card requirement, pricing block with two or three plans and the most common plan marked.

### Open-source tool without a separate site

Use the same hero, blocks and CTA as the top of the README; see [README template](readme-template.md).

## Headline formulas (pick one, then test with five strangers)

| Formula | Example (fictional) |
|---|---|
| [Do result] [without pain] | Find flaky tests without waiting for CI |
| [Category] for [audience] | Flaky-test detection for teams that retry too often |
| [Result] in [time] | Reproduce any flaky test in one command |
| Stop [pain]. Start [gain]. | Stop retrying. Start reproducing. (better as a closing line) |

## Pre-flight checklist

- [ ] A stranger from your audience can say what it is and who it's for after five seconds on the first screen ([validation and message testing](../02-pre-launch/05-validation-and-message-testing.md)).
- [ ] Headline and sub-headline match the one-liner used in every channel post.
- [ ] Primary CTA visible without scrolling on a phone; it leads straight to first value.
- [ ] Every number, logo and quote is real and permitted; example values removed before publishing.
- [ ] Price or licence stated.
- [ ] Email capture tested end to end, with a privacy notice link and, for EU/UK visitors, a clear statement of what they consent to ([launch email sequence](launch-email-sequence.md)).
- [ ] Title tag, meta description and Open Graph tags set; preview checked ([website and landing page](../03-assets/01-website-and-landing-page.md)).
- [ ] Copy is text, not text inside images.
- [ ] Every CTA link tagged and tracked ([analytics](../08-measurement/02-analytics-attribution-and-tooling.md)).

## Common mistakes

- Headline about you ("The future of testing") instead of the reader's result.
- Abstract illustration instead of the real product.
- "Trusted by" logos without permission, or of companies where one employee once signed up.
- Two primary buttons of equal weight that lead to different places.
- Feature list ("Rust-powered, multi-runner, AI-assisted") with no problem attached.
- Hiding the price behind "Contact sales" for a self-serve product.
- Capture form promising "updates" with no hint of content or frequency.
- Leaving placeholder testimonials or example numbers on the live page.

## Related

- [Website and landing page](../03-assets/01-website-and-landing-page.md) (canonical structure and technical rules)
- [Positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)
- [README template](readme-template.md) · [Launch blog post](launch-blog-post.md) · [Launch video script](launch-video-script.md)

## Sources and verification

This file was written from the author's knowledge without web verification; structural rules defer to the web-researched [website and landing page](../03-assets/01-website-and-landing-page.md) file.

Repository files relied on: [website and landing page](../03-assets/01-website-and-landing-page.md), [positioning](../01-foundations/05-positioning-narrative-and-messaging.md), [PLAYBOOK.md](../PLAYBOOK.md).

**Verify before relying on this:**

- That fake or misleading testimonials and reviews are prohibited in the US: the FTC's rule on consumer reviews and testimonials and its Endorsement Guides at ftc.gov.
- Title tag (~60 characters) and meta description (~155 characters) display lengths, which are heuristics measured in pixels: Google Search Central documentation on title links and snippets.
- Open Graph image size of 1200×630: the Open Graph protocol site (ogp.me) and the platforms' sharing debuggers, as cited in [website and landing page](../03-assets/01-website-and-landing-page.md).
- Consent wording requirements for email capture of EU/UK visitors: ICO guidance on consent and your EU regulator's guidance.
