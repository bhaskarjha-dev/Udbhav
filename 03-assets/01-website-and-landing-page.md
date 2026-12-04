# Website and Landing Page

> **Phase:** P1–P2 · **Outcomes:** O1, O2, O4, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- The page has one job: move the right visitor from "what is this?" to one action (install, sign up, subscribe) with nothing in between. You have about ten seconds to state the value ([NN/g](https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/)), and most attention never leaves the first screen.
- Use the structure that a study of 100+ developer-tool pages found nearly universal: centred hero (headline, product visual, two CTAs) → trust block → problem-led supporting blocks → final CTA ([Evil Martians](https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025)).
- Ship link-preview metadata before anyone shares the URL: the four required Open Graph tags, a 1200×630 image, and `twitter:card` set to `summary_large_image`. Pre-cache it with Meta's Sharing Debugger and LinkedIn's Post Inspector.
- A front-page spike is thousands of visitors an hour, not millions. A static page on a CDN absorbs it for free. What breaks is a database on the request path, heavy media, or a free-tier quota (Netlify's free plan is 300 credits, about 15 GB of bandwidth).
- Performance budget: LCP within 2.5 s at the 75th percentile on mobile ([web.dev](https://web.dev/articles/vitals)), on a page far lighter than the 2.6 MB median mobile home page ([HTTP Archive](https://almanac.httparchive.org/en/2025/page-weight)).
- Capture on the page, because launch visitors do not come back. In one 2026 front-page post-mortem, 99% of visitors read one page and left, and 70% of visits carried no referrer ([Mike Bowler](https://blog.mikebowler.ca/2026/07/05/hug-of-death/)).
- Cost as of Nov 2026: $0 for a static site on a free host, $19 a year for Carrd with a custom domain, $10–30 a month for Framer, about $25 a month for an AI app builder.

## What the page has to do

A launch page serves three terms of the Launch Equation and nothing else:

1. **Resonance.** The first screen says what it is, for whom, and why to believe it.
2. **Conversion.** One primary action, reachable without scrolling, that leads to first value.
3. **Capture.** A way for the not-ready majority to leave something behind: an email, a star, a follow.

It also has machine readers. Link unfurlers decide what your URL looks like in every chat and feed (dark social), and search and AI engines read the HTML to decide whether to cite you; see [SEO and content marketing](../04-channels/amplification/seo-and-content-marketing.md) and [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md).

**Do you need a site at all?** For a Tier S open-source tool the repository can be the landing page on day one ([GitHub repo and README](03-github-repo-and-readme.md)). A separate site earns its keep when you need a memorable URL for audiences who do not live on GitHub, control over link previews, email capture, analytics you own, or pages that rank (docs, comparisons). The minimum is one static page with the same first screen as the README (inference).

## Anatomy of a launch page

Evil Martians analysed "100+ dev tool landing pages, from Linear to Vercel to Supabase" and found one dominant skeleton for early-stage products: hero section, trust block, supporting blocks, final CTA ([Evil Martians](https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025)). The table extends it with the blocks a launch needs.

| Block | What goes in it | Rule and evidence |
|---|---|---|
| Eyebrow or banner (optional) | One line of news: "v1.0 is out", "Launching on Show HN today" | Eyebrows are "small text above the title, usually used for highlighting a new release, funding round, or launch event" (Evil Martians) |
| Hero | Headline, one-sentence sub-headline, real product visual, primary and secondary CTA | "In the vast majority of examples we studied, the hero section is centered: a big, bold headline in the middle of the screen, with a supporting graphical element placed right below" (Evil Martians) |
| Trust block | Logos, or numbers, or one quote | "The majority of developer tool startups include a clients section, and most of them place it right after the hero." For tools aimed at individuals "it's more common to see big numbers instead: GitHub stars, usage stats" (Evil Martians) |
| Supporting blocks | Three to five problem → solution blocks, each with a visual; "how it works"; an integrations strip; a demo video | "Highlight real user problems and the way the product solves them instead of talking about features." A plain feature list is "the most straightforward—and weakest—approach" (Evil Martians) |
| Testimonials | Hand-picked quotes with real names | Nearly all pages in the study use curated testimonials, and one is enough: "It's okay if you have only one review" (Evil Martians) |
| Pricing or licence | SaaS: the price, or "free during beta". OSS: the licence in one line and the hosted option if any | A missing price reads as "expensive" (heuristic) |
| Objections | The five questions beta users actually asked | Reuse the canned replies from the [launch content inventory](06-launch-content-inventory.md) |
| Final CTA | The primary CTA again, plus email capture for people not ready today | Last block in the Evil Martians skeleton |
| Footer | Docs, GitHub, changelog, contact, privacy, press kit | Journalists look here first ([brand, visuals and press kit](05-brand-visuals-and-press-kit.md)) |

Two cross-cutting findings from the same study: "Most pages avoid flashy interactions", and "Almost all pages use a centered layout with a max-width container. It's simple, readable, and quick to build." Plain is normal. Spend the time on the words and the product visual.

## Above the fold

The evidence for obsessing over the first screen:

- "To gain several minutes of user attention, you must clearly communicate your value proposition within 10 seconds"; users often leave within 10–20 seconds ([NN/g](https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/), from an analysis of more than two billion page visits).
- In NN/g's eye-tracking, "users spent about 57% of their page-viewing time above the fold. 74% of the viewing time was spent in the first two screenfuls" ([NN/g](https://www.nngroup.com/articles/scrolling-and-attention/); the study is from 2018 and nothing newer of that quality was found).

Rules:

1. **Headline says what it is or what it does, in the reader's words.** Test it on five strangers for five seconds each ([validation and message testing](../02-pre-launch/05-validation-and-message-testing.md)). Positioning comes first; see [positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md).
2. **Sub-headline adds for whom, how, and one number.** Evil Martians reports raising its own site's conversion "from 0.1% to 2.0% by replacing vague language with specific metrics and polishing our CTAs" ([Evil Martians](https://evilmartians.com/chronicles/how-to-kill-conversions-on-your-developer-tool-landing-page)). That is one consultancy's site, not a benchmark.
3. **Show the real product.** A static or animated product shot, a code snippet, or, for narrow tools, a working element embedded in the hero (all patterns from the study). No stock illustration.
4. **Primary CTA is a specific verb.** "Try to avoid generic 'Get started' language and use something more specific for your product: 'Start building', 'Download now'" (Evil Martians). For a CLI, the install command with a copy button is the CTA.
5. **Secondary CTA is visibly quieter.** "View docs", "GitHub" or "Join waitlist", styled "lighter, outlined, or styled differently to avoid competing" (Evil Martians).
6. **Nothing else.** No carousel, no autoplay with sound, no cookie wall over the headline, five navigation links at most (heuristic).
7. **Check a phone.** Headline and CTA must both be visible on a small screen without scrolling (heuristic).

```text
Flakehound hero (fictional)

[eyebrow]    v1.0 is out, now with a GitHub Action
[headline]   Find flaky tests. Reproduce them. Know why.
[sub]        An open-source CLI that reruns your suite, isolates the tests that flip
             and explains the cause. One binary, any test runner.
[primary]    brew install flakehound                     (copy button)
[secondary]  Star on GitHub  ·  Read the docs
[visual]     15-second terminal recording: one real flaky test caught and explained
[trust]      MIT licence · install via brew, cargo, npx, uvx · one beta-user quote, used with permission
```

The fill-in copy template is in [landing-page-copy.md](../11-templates/landing-page-copy.md); recording formats are in [launch video and demos](02-launch-video-and-demos.md).

## Proof

Rank your proof and lead with the strongest you honestly have:

1. **The product working**: a demo, a recording, a playground.
2. **Numbers anyone can check**: reproducible benchmarks, stars, downloads, installs.
3. **Named users**: logos or quotes, with permission. "Remember, open source users are users, too" (Evil Martians).
4. **Third-party validation** collected during the launch ("front page of Hacker News", a newsletter feature). Add it the same day; this is the Amplify step of the cascade.
5. **Risk reducers** for B2B: security page, data handling, status page.

Never invent testimonials, imply customers you do not have, or show a company's logo because one employee tried the tool. Fabricated endorsements are deceptive and can be unlawful; see [ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md). If you have no proof yet, a working demo and a specific claim beat an empty logo strip (heuristic); collect quotes during beta ([beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)).

## CTA and capture

- **One primary action per page.** "Leveraging two CTAs in the hero allows you to both convert paid customers and provide immediate value to developers, either through open source or direct access to documentation" (Evil Martians). Two, not five.
- **Do not send people in a circle.** A common trap for commercial open source: the repo links to the website, and the website's main CTA "go[es] right back to GitHub, instead of converting open source users to paying customers" ([Evil Martians](https://evilmartians.com/chronicles/how-to-kill-conversions-on-your-developer-tool-landing-page)).
- **Capture email with one field.** Say what subscribers get and how often, confirm by email, and put the form in the final CTA block, not over the hero (heuristic). List building is covered in [audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md) and [email and owned audience](../04-channels/amplification/email-and-owned-audience.md). Consent and privacy law vary by country; this is not legal advice.
- **Give value before asking for an account** wherever the product allows it. Launch-platform audiences punish signup walls (heuristic; see [Hacker News](../04-channels/launch-platforms/hacker-news.md)).

## OSS page versus SaaS page

| Element | Open-source tool | SaaS product |
|---|---|---|
| Primary CTA | Install command with copy button, or "Download" | "Start building" or "Start free": straight into the product |
| Secondary CTA | GitHub with star count; docs | Docs, a two-minute demo, "Talk to us" at Tier L |
| Trust block | Stars, downloads, who uses it, benchmarks | Customer logos, a quote, usage numbers, security facts |
| Price | "Free and open source" with the licence; a link to sponsor; the hosted plan if one exists | Pricing in the navigation; say "free" in the CTA if it is |
| Capture | Star, release notifications, newsletter | Account email; newsletter for the not-ready |
| Typical failure | Site CTA loops back to the repo | Signup wall before any value |

For an open-source project with a paid hosted version (Flakehound Cloud, fictional), run two paths on one page: install for individuals, "Start free" for teams, and state plainly what the paid tier adds ([monetization models](../07-monetization-and-funding/01-monetization-models.md)).

## Real pages to study

First screens as observed on 2026-11-28. They change often; study the pattern, not the wording.

| Page | First screen | Steal this |
|---|---|---|
| [Bun](https://bun.sh/) | "Bun is a fast JavaScript runtime & toolkit. All in one.", with an install action for the current version | Category plus one provable adjective; install is the CTA |
| [Ollama](https://ollama.com/) | "Ollama is the most popular way to build with open models.", a "Get started" button, then "9M+ installs a month" and "1B+ model downloads" | Usage numbers as the trust block |
| [Linear](https://linear.app/) | "The product development system for teams and agents", "Purpose-built for planning and building products.", product interface directly below | Category claim backed immediately by the real UI |
| [Supabase](https://supabase.com/) | "The Postgres Development Platform", "Start your project", GitHub star count in the navigation | Open-source proof inside a commercial page |
| [PostHog](https://posthog.com/) | "Your product's context layer", "Get started – free" | "free" inside the button answers a question before it is asked |
| [Plausible](https://plausible.io/) | "Easy to use and privacy-friendly Google Analytics alternative" | Name the incumbent when you are the alternative |

Caveat: these are established brands. Several now use abstract category lines that only work once people already know the product (inference). A first launch needs the concrete version.

## Link previews: Open Graph and X cards

Every share of your URL in a feed, a DM or a team chat is rendered from tags in your HTML. Missing tags mean a bare link.

| Surface | Reads | Image requirements | Source |
|---|---|---|---|
| Open Graph baseline | Four required properties: `og:title`, `og:type`, `og:image`, `og:url`. Add `og:description` ("a one to two sentence description") and `og:site_name` | None in the protocol | [ogp.me](https://ogp.me/) |
| Facebook and other Meta apps | Open Graph | At least 1200×630 "for the best display on high resolution devices"; at least 600×315 to get the large layout; minimum 200×200; file "must not exceed 8 MB"; keep "as close to 1.91:1 aspect ratio as possible". The crawler accepts only gzip and deflate encodings | [Meta for Developers](https://developers.facebook.com/documentation/sharing/webmasters/images) |
| LinkedIn | `og:title`, `og:image`, `og:description` | "Minimum image dimensions: 1200 (w) x 627 (h) pixels", which is a 1.91:1 ratio | [LinkedIn Help](https://www.linkedin.com/help/linkedin/answer/a521928) |
| X | `twitter:card`, `twitter:title`, `twitter:description`, `twitter:image`; falls back to the Open Graph equivalents | Large-image card: 2:1 ratio, minimum 300×157, maximum 4096×4096, under 5 MB; JPG, PNG, WEBP or GIF (first frame only); no SVG | Reported by [Conductor](https://www.conductor.com/academy/twitter-cards/) and [Prerender](https://prerender.io/blog/how-to-use-twitter-cards-for-content-amplification) (unverified against X: the Cards pages on developer.x.com redirected to the [docs.x.com overview](https://docs.x.com/overview) on 2026-11-28 and its index listed no Cards pages) |
| Slack | "When a link is spotted, Slack crawls it and provides a preview" | Not specified on that page | [Slack Developer Docs](https://docs.slack.dev/messaging/unfurling-links-in-messages/) |
| A GitHub repo URL | The repository's own social preview | 1280×640 | [GitHub repo and README](03-github-repo-and-readme.md) |

One image covers all of them: **1200×630, PNG or JPG, well under 1 MB, with the name and promise in the central area** so the 2:1 crop on X loses nothing (heuristic). Design guidance is in [brand, visuals and press kit](05-brand-visuals-and-press-kit.md).

```html
<!-- Flakehound (fictional) -->
<title>Flakehound: find, reproduce and explain flaky tests</title>
<meta name="description" content="Open-source CLI that detects flaky tests, reproduces them locally and explains the cause. One binary, any test runner.">
<link rel="canonical" href="https://flakehound.dev/">

<meta property="og:type" content="website">
<meta property="og:url" content="https://flakehound.dev/">
<meta property="og:title" content="Flakehound: find, reproduce and explain flaky tests">
<meta property="og:description" content="Open-source CLI that detects flaky tests, reproduces them locally and explains the cause.">
<meta property="og:site_name" content="Flakehound">
<meta property="og:image" content="https://flakehound.dev/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Terminal showing Flakehound flagging a flaky test and its cause">

<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="https://flakehound.dev/og.png">
<meta name="twitter:image:alt" content="Terminal showing Flakehound flagging a flaky test and its cause">
```

Procedure, at T-7 and again at T-1:

1. Put the tags in the server-rendered HTML. Assume unfurlers do not run JavaScript (heuristic).
2. Use an absolute HTTPS image URL that is not blocked by `robots.txt` or a login. If you generate images dynamically, allow that route for crawlers ([Vercel: OG image generation](https://vercel.com/docs/og-image-generation)).
3. Declare `og:image:width` and `og:image:height`. Meta's crawler "has to see an image at least once before it can be rendered", so "the first person who shares a piece of content won't see a rendered image" unless you pre-cache the URL or declare the dimensions ([Meta for Developers](https://developers.facebook.com/documentation/sharing/webmasters/images)).
4. Pre-cache and inspect: run the URL through Meta's [Sharing Debugger](https://developers.facebook.com/tools/debug/) and LinkedIn's [Post Inspector](https://www.linkedin.com/post-inspector/); paste it into a draft post on X and into a private Slack or Discord channel.
5. If you change the image later, change its file name and re-scrape; previews are cached (heuristic; Meta documents the Sharing Debugger as the way to "update the image for a piece of content").
6. Give docs and blog pages their own titles and images; a share of your quickstart should not look like a share of your home page.

## Performance budget

- **Targets.** LCP "within 2.5 seconds of when the page first starts loading", INP "of 200 milliseconds or less", CLS of 0.1 or less, measured at "the 75th percentile of page loads, segmented across mobile and desktop devices" ([web.dev](https://web.dev/articles/vitals)).
- **Why it matters.** In a Google-commissioned Deloitte study of mobile retail, travel and luxury sites, "a 0.1 second improvement in 4 speed metrics can improve progression rates across the full purchase funnel" ([web.dev](https://web.dev/case-studies/milliseconds-make-millions)). That is consumer commerce, not developer tools, but the direction is not in dispute.
- **Where pages go wrong.** The median home page weighed 2,862 KB on desktop and 2,559 KB on mobile in July 2025 ([HTTP Archive Web Almanac](https://almanac.httparchive.org/en/2025/page-weight)). A launch page has no reason to be near that.
- **Budget (heuristic).** Under 500 KB transferred on first load; hero media as a compressed poster image with the video loaded on click; at most two font files; width and height set on every image; no third-party script except analytics.
- **Measure** with [PageSpeed Insights](https://pagespeed.web.dev/) on the deployed URL from a phone profile, not on localhost.

## Surviving the spike

### How big is it really?

| Post-mortem | What happened | Lesson |
|---|---|---|
| [Mike Bowler, Jul 2026](https://blog.mikebowler.ca/2026/07/05/hug-of-death/) | Hacker News front page. "In the space of a single hour the traffic went from seven visitors to a hundred, and then to 2,000", then 1,700–2,400 visitors an hour for six hours, then "halving roughly every five or six hours". About 22,000 visits, twenty thousand of them first-time. Static pages on S3 behind CloudFront held; the one strain was a single unoptimised image of about a megabyte | Static plus CDN is enough. Optimise media |
| [Vincent Schmalbach](https://www.vincentschmalbach.com/analyzing-a-year-of-hacker-news-traffic/) | Several front-page posts in a year: the best "garnered nearly 10,000 visitors", two others "around 2,000 visitors" each | Front-page runs differ by 5× |
| [Abdellatif Abdelfattah](https://blog.abdellatif.io/hackernews-front-page-26-hours-traffic) | A blog post stayed on the front page for 26 hours; the linked product site "received 1,298 visitors" | Click-through from a post to the product is a small slice |
| [Ibrahim Diallo](https://idiallo.com/blog/surviving-the-hug-of-death) | Number one on Hacker News on a "$6/month server, armed with just 1GB of RAM, Apache 2, and a basic MySQL database"; it held because most pages were served from a memcached cache | Caching matters more than hardware |

Four self-selected reports are not a base rate, but they agree: plan for a few thousand visitors an hour arriving like "a light switch", for about a day. At 2,400 an hour that is less than one new visitor per second. The traffic volume is trivial; the failures come from architecture and quotas.

### Free-tier limits that matter (verified Nov 2026)

| Host | What the plan gives | Watch out for |
|---|---|---|
| Cloudflare Pages / Workers static assets | "All plans come with unlimited sites, seats, requests, and bandwidth" ([Cloudflare Pages](https://www.cloudflare.com/products/pages/)); on Workers, "requests to static assets are free and unlimited" ([Cloudflare Docs](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/)); up to 20,000 files per site on the Free plan ([Pages limits](https://developers.cloudflare.com/pages/platform/limits/)) | Anything that runs a function is metered separately |
| GitHub Pages | Soft bandwidth limit of 100 GB a month; published site no larger than 1 GB; soft limit of 10 builds an hour ([GitHub Docs](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)) | "Not intended for or allowed to be used as a free web-hosting service to run your online business, e-commerce site, or any other website that is primarily directed at either facilitating commercial transactions or providing commercial software as a service (SaaS)". Fine for an OSS project page and docs |
| Vercel Hobby | First 100 GB of Fast Data Transfer and first 1,000,000 function invocations ([Vercel Docs](https://vercel.com/docs/plans/hobby)) | "If you exceed your usage limits on the Hobby plan, you will have to wait until 30 days have passed before you can use the feature again". Widely reported to be for non-commercial use only (unverified in this pass) |
| Netlify Free | A 300-credit limit; bandwidth costs 20 credits per GB, a production deploy 15 credits, web requests 2 credits per 10,000 ([Netlify pricing](https://www.netlify.com/pricing/)) | 300 credits is 15 GB if you spend them on nothing else. Personal is $9 a month for 1,000 credits, Pro $20 a month for 3,000 |

Do the arithmetic for your own page: 22,000 visits at the 2.6 MB median is about 57 GB; at 500 KB it is 11 GB. A lean page fits every free tier above; a median-weight page on Netlify Free does not.

### Checklist

1. **Make the landing page and docs static** and serve them from a CDN. Keep the app on a different hostname so one can fail without the other.
2. **Take every database and server render off the request path** of the page you submit. If the page must be dynamic, cache the rendered HTML.
3. **Send forms somewhere else.** Email capture goes to your email provider or a form service, not to your own API.
4. **Compress media.** Poster image first, video on click, hosted on a video platform or CDN rather than your origin.
5. **Remove third-party widgets** for launch week: chat bubbles, heatmaps, A/B scripts.
6. **Protect the product behind the page.** Rate limits, a queue, and a switch that turns "Sign up" into "Join the waitlist" when the backend struggles. A waitlist is recoverable; a 500 error on the front page is not ([crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md)).
7. **Load-test the dynamic parts** at a few requests per second sustained for several minutes; that already exceeds the spikes above (inference).
8. **Check your quota and upgrade for the launch month** if the arithmetic is close.
9. **Monitor from outside**: an uptime check that pages your phone, and the host's status page bookmarked.
10. **Keep a fallback**: the repo or a plain static copy on a second host that you can point people to in the thread.

## Analytics and attribution

Install analytics before T-7 so you have a baseline. Expect most launch traffic to be unattributable: in Bowler's post-mortem, "70% of the visits carried no usable referral source at all, stripped away by mobile apps and privacy settings". Tag every link you control with UTM parameters and ask "where did you hear about us?" at signup (heuristic). A cookieless tool avoids a consent banner over your hero: Plausible, for example, says "No cookie banner required" ([Plausible](https://plausible.io/vs-google-analytics)); whether you need consent depends on your tool and jurisdiction (not legal advice). Tool choice and event design are in [analytics, attribution and tooling](../08-measurement/02-analytics-attribution-and-tooling.md).

## Tools and prices

Prices read from each vendor's page on 2026-11-28; they change often.

| Route | Tool | Price | Notes |
|---|---|---|---|
| One-page builder | [Carrd](https://carrd.co/pro) | Pro Lite $9 a year (3 sites); Pro Standard $19 a year (10 sites, custom domains, no branding); Pro Plus $49 a year (25 sites) | Cheapest route to a custom domain. Tier S |
| Design-led builder | [Framer](https://www.framer.com/pricing) | Free on a Framer domain; Basic $10 a month; Pro $30 a month (as shown with yearly billing selected) | Custom domain from Basic |
| Design-led builder | [Webflow](https://webflow.com/pricing) | Starter is free (webflow.io domain, 2 static pages); Basic and Premium are paid | Paid prices could not be read in this pass (unverified); the plan line-up changed in May 2026 |
| AI app builders | [Lovable](https://lovable.dev/pricing), [Bolt](https://bolt.new/pricing), [v0](https://v0.app/pricing) | Lovable Pro $25 a month; Bolt Pro $25 a month (the free tier puts Bolt branding on the site); v0 has a free tier and team plans up to $100 per user a month | Fast first draft from a prompt. Check the output's weight and metadata before launch |
| Code and template | [LaunchKit](https://evilmartians.com/products/launchkit) | Free | "A free HTML landing page template specifically designed for developer tools and open source products", built from the 100-page study |
| Static hosting | Cloudflare Pages, GitHub Pages, Netlify, Vercel | $0 to start | Limits in the table above |
| Forms | [Tally](https://tally.so/pricing) | Free: "unlimited forms and submissions" within fair use | Waitlist or feedback form without a backend |
| Newsletter | [Buttondown](https://buttondown.com/pricing) | "Absolutely nothing for your first 100 subscribers" | Alternatives in [email and owned audience](../04-channels/amplification/email-and-owned-audience.md) |
| Analytics | [Plausible](https://plausible.io/) | Paid | "A fraction of the size of Google Analytics" by its own description |

Choosing (editorial judgment): Tier S with code skills, a static template on a free CDN host; Tier S without, Carrd; Tier M, Framer or a coded site with a designer; Tier L, whatever your design team already uses. The tool matters far less than the first screen.

## Pre-launch page checklist

- [ ] **Must · S** Five strangers can say what the product does after five seconds on the first screen.
- [ ] **Must · S** One primary CTA above the fold, working on a phone; the install command or signup has been tested from a clean machine.
- [ ] **Must · S** Real product visual in the hero.
- [ ] **Must · S** Open Graph and X tags present; preview checked in Meta's Sharing Debugger, LinkedIn's Post Inspector, a draft X post and one chat app.
- [ ] **Must · S** Page is static or cached; nothing on the request path can fail under load; quota arithmetic done.
- [ ] **Must · S** LCP under 2.5 s on a phone profile in PageSpeed Insights.
- [ ] **Must · S** Analytics installed and UTM convention written down.
- [ ] **Should · S** Trust block with at least one honest proof point.
- [ ] **Should · S** Email capture in the final CTA, with confirmation email working.
- [ ] **Should · S** Pricing or licence stated; privacy page linked.
- [ ] **Should · M** Waitlist switch and status page ready.
- [ ] **Could · M** Per-page social images for docs and blog.
- [ ] **Could · M** Separate landing pages per audience or channel, each with its own headline.

The cross-asset list is in the [master launch checklist](../12-checklists/master-launch-checklist.md).

## Metrics and honest expectations

- **Track**: visitors → primary-CTA clicks (or install-command copies) → first value; email capture rate; LCP at p75; uptime during the spike. Definitions are in [metrics and KPIs](../08-measurement/01-metrics-and-kpis.md).
- **Most launch visitors leave.** In Bowler's data "99% of them read the one thing they came for and left, most inside a minute". Judge the page on what the remaining few do.
- **Benchmarks are weak.** The figures usually quoted come from Unbounce's Conversion Benchmark Report, reported by secondary sources as a 6.6% median across industries and 3.8% for SaaS (unverified: the [report pages](https://unbounce.com/conversion-benchmark-report/saas-conversion-rate/) refused automated access on 2026-11-28). They describe campaign landing pages built on one vendor's tool, not launch traffic from curious developers (inference). Your own before-and-after is the only number worth optimising.
- **A page cannot fix the product or the positioning.** It can only stop wasting the attention the channels deliver.

## Mistakes that kill it

1. **A headline that could describe any product**: "the future of", "reimagined", "AI-powered platform".
2. **No product on the first screen**, or an illustration instead of the product.
3. **Competing CTAs**, or a CTA that sends OSS visitors back to the repo they came from.
4. **A signup wall before any value**, on a channel that hates signup walls.
5. **A broken or missing link preview** discovered after the launch post is live.
6. **A client-rendered page that is blank without JavaScript**, so unfurlers and crawlers see nothing (heuristic).
7. **A dynamic page with a database behind it** as the URL you submit.
8. **Heavy hero media**: an autoplaying multi-megabyte video above the fold.
9. **Invented proof**: fake testimonials, borrowed logos, inflated numbers.
10. **No capture**, so the spike leaves nothing behind ([converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).
11. **Changing the URL or the headline mid-launch**, which breaks cached previews and confuses returning visitors.

## Related

- [Launch video and demos](02-launch-video-and-demos.md) · [GitHub repo and README](03-github-repo-and-readme.md) · [Docs, quickstart and onboarding](04-docs-quickstart-and-onboarding.md) · [Brand, visuals and press kit](05-brand-visuals-and-press-kit.md) · [Launch content inventory](06-launch-content-inventory.md)
- [Landing page copy template](../11-templates/landing-page-copy.md) · [Master launch checklist](../12-checklists/master-launch-checklist.md)
- [Positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md) · [Validation and message testing](../02-pre-launch/05-validation-and-message-testing.md) · [Audience building and waitlists](../02-pre-launch/02-audience-building-and-waitlists.md) · [Beta seeding and social proof](../02-pre-launch/03-beta-seeding-and-social-proof.md)
- [Hacker News](../04-channels/launch-platforms/hacker-news.md) · [Product Hunt](../04-channels/launch-platforms/product-hunt.md) · [SEO and content marketing](../04-channels/amplification/seo-and-content-marketing.md) · [Email and owned audience](../04-channels/amplification/email-and-owned-audience.md) · [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md)
- [Launch-day runbook](../05-launch-execution/02-launch-day-runbook.md) · [Crisis and failure recovery](../05-launch-execution/04-crisis-and-failure-recovery.md) · [Converting spikes into compounding assets](../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [Analytics, attribution and tooling](../08-measurement/02-analytics-attribution-and-tooling.md) · [Metrics and KPIs](../08-measurement/01-metrics-and-kpis.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources

- [Evil Martians: We studied 100 dev tool landing pages](https://evilmartians.com/chronicles/we-studied-100-devtool-landing-pages-here-is-what-actually-works-in-2025) — page skeleton, hero, CTA, trust block, supporting blocks, testimonials
- [Evil Martians: How to kill conversions on your developer tool's landing page](https://evilmartians.com/chronicles/how-to-kill-conversions-on-your-developer-tool-landing-page) — specific language versus vague, the CTA loop back to GitHub
- [Evil Martians: LaunchKit](https://evilmartians.com/products/launchkit) — free landing page template
- [NN/g: How Long Do Users Stay on Web Pages?](https://www.nngroup.com/articles/how-long-do-users-stay-on-web-pages/) — ten seconds to communicate the value proposition
- [NN/g: Scrolling and Attention](https://www.nngroup.com/articles/scrolling-and-attention/) — share of viewing time above the fold
- [The Open Graph protocol](https://ogp.me/) — required and optional properties
- [Meta for Developers: Images in Link Shares](https://developers.facebook.com/documentation/sharing/webmasters/images) — image sizes, limits, aspect ratio, pre-caching
- [Meta Sharing Debugger](https://developers.facebook.com/tools/debug/) — pre-cache and inspect previews
- [LinkedIn Help: Make your website shareable on LinkedIn](https://www.linkedin.com/help/linkedin/answer/a521928) — required tags and minimum image size
- [LinkedIn Post Inspector](https://www.linkedin.com/post-inspector/) — inspect and refresh previews
- [Conductor: Twitter Cards](https://www.conductor.com/academy/twitter-cards/) — X card image limits and Open Graph fallback (secondary)
- [Prerender: How to use Twitter Cards](https://prerender.io/blog/how-to-use-twitter-cards-for-content-amplification) — 2:1 ratio and markup for the large-image card (secondary)
- [X Developer Platform overview](https://docs.x.com/overview) — where the former Cards documentation URLs now redirect
- [Slack Developer Docs: Unfurling links in messages](https://docs.slack.dev/messaging/unfurling-links-in-messages/) — how Slack builds previews
- [Vercel Docs: OG image generation](https://vercel.com/docs/og-image-generation) — dynamic images and the robots.txt note
- [web.dev: Web Vitals](https://web.dev/articles/vitals) — LCP, INP and CLS thresholds
- [web.dev: Milliseconds make millions](https://web.dev/case-studies/milliseconds-make-millions) — effect of a 0.1 s speed improvement
- [HTTP Archive Web Almanac 2025: Page Weight](https://almanac.httparchive.org/en/2025/page-weight) — median home page weight
- [PageSpeed Insights](https://pagespeed.web.dev/) — measurement tool
- [Mike Bowler: Hug of Death](https://blog.mikebowler.ca/2026/07/05/hug-of-death/) — hourly traffic, decay, bounce, missing referrers, static hosting
- [Vincent Schmalbach: Analyzing a year of Hacker News traffic](https://www.vincentschmalbach.com/analyzing-a-year-of-hacker-news-traffic/) — visitors per front-page post
- [Abdellatif Abdelfattah: Hacker News front page, what 26 hours of traffic got us](https://blog.abdellatif.io/hackernews-front-page-26-hours-traffic) — click-through to the product site
- [Ibrahim Diallo: Surviving the Hug of Death](https://idiallo.com/blog/surviving-the-hug-of-death) — small cached server at number one
- [GitHub Docs: GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits) — bandwidth, size, build and usage limits
- [Cloudflare Pages](https://www.cloudflare.com/products/pages/) · [Pages limits](https://developers.cloudflare.com/pages/platform/limits/) · [Workers static assets billing](https://developers.cloudflare.com/workers/static-assets/billing-and-limitations/) — unlimited static requests and bandwidth, file limit
- [Vercel Docs: Hobby plan](https://vercel.com/docs/plans/hobby) — included usage and what happens when it is exceeded
- [Netlify pricing](https://www.netlify.com/pricing/) — credit limits, credit costs and plan prices
- [Carrd Pro](https://carrd.co/pro) · [Framer pricing](https://www.framer.com/pricing) · [Webflow pricing](https://webflow.com/pricing) · [Lovable pricing](https://lovable.dev/pricing) · [Bolt pricing](https://bolt.new/pricing) · [v0 pricing](https://v0.app/pricing) — builder plans and prices
- [Tally pricing](https://tally.so/pricing) · [Buttondown pricing](https://buttondown.com/pricing) — free tiers for forms and newsletters
- [Plausible](https://plausible.io/) · [Plausible vs GA4](https://plausible.io/vs-google-analytics) — headline example, script size and cookie claims
- [Bun](https://bun.sh/) · [Ollama](https://ollama.com/) · [Linear](https://linear.app/) · [Supabase](https://supabase.com/) · [PostHog](https://posthog.com/) — first screens observed on 2026-11-28
- [Unbounce Conversion Benchmark Report: SaaS](https://unbounce.com/conversion-benchmark-report/saas-conversion-rate/) — commonly cited conversion medians; could not be verified first-hand
