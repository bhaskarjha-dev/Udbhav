# Reddit

> **Phase:** P1–P4 · **Outcomes:** O1, O2, O3, O8, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR
- Reddit is thousands of separately moderated rooms inside a site that reported [130.3 million daily and 515.2 million weekly active uniques for Q3 2026](https://investor.redditinc.com/news-events/news-releases/news-details/2026/Reddit-Reports-Third-Quarter-2026-Results/default.aspx). Each room's own rules, not Reddit's site-wide ones, decide whether a launch post survives.
- Site-wide, self-promotion is not banned. The [Reddit Rules](https://redditinc.com/policies/reddit-rules) ban spam, "content manipulation" (Rule 2) and misleading people (Rule 5). The 9:1 (90/10) ratio is a rule of thumb, not policy, although many subreddits write it into their own rules.
- Most rooms restrict promotion. Of the 50 subreddits checked below, 5 take no project posts, 12 confine them to one thread or one day, 30 allow them under conditions and 3 have no written restriction. In a larger sample [reported by Viko](https://vikoredditexperts.com/insights/reddit-self-promotion-rules-in-2026-what-25-subreddits-actually-allow/), 68% of subreddits with a stated position ban promotion and 29% restrict it.
- Start at T-90. An account that is 90+ days old with 300+ karma, a verified email and real comments inside each target subreddit clears every written karma and account-age gate in the table below except r/netsec's six-month history (inference from those rules); unwritten AutoModerator gates sit on top.
- Write the post yourself, say you built it, lead with the problem and what you learned, put the link last, and tailor one post per subreddit. LLM-written posts are a stated removal or ban reason in at least 10 of the 50 subreddits, including r/programming, r/SaaS and r/opensource.
- The spike is modest and unreliable; the tail is the prize. Reddit is among the most-cited domains in AI answers, and [most cited threads have fewer than 20 upvotes](https://www.semrush.com/blog/reddit-ai-search-visibility-study/), so useful answers in specific threads keep working for months (O10).
- You get banned for promoting where it is banned, hiding your affiliation, alt accounts and vote requests, spraying one link across subreddits, shortened or tracking links, and soliciting by DM.

## Scorecard

*Editorial judgment, as of Nov 2026.*

| Dimension | Assessment |
|---|---|
| Allocators | Human gatekeepers first (volunteer moderators and their AutoModerator filters), then ranking algorithms (votes inside each subreddit), later search engines and AI answer engines that resurface the thread |
| Class | Earned (posts and comments) · Paid (Reddit Ads) · a small Owned piece (your own subreddit) |
| Spike or compounding | Both: a 24–48 hour spike per surviving post, then a long tail through search and AI citations |
| Impact (1–5) | 4 for developer tools, self-hosted software, AI tools, games and niche consumer products; 2 for top-down enterprise sales |
| Effort (1–5) | 4: months of account history, one tailored post per subreddit, hours of replies |
| Cost | $0 organic; ads from a reported $5/day (see Reddit Ads in brief) |
| Time-to-result | Hours after a post that survives; 60–90 days of participation before that |
| Best for | First users, blunt feedback, niche communities, durable search and AI presence |
| Poor fit | Drive-by launches from new accounts, products you cannot discuss candidly, anything that needs a hard sell |

## How it really works

### Who decides what is seen
A post passes four filters in order: AutoModerator and Reddit's own spam filters (seconds), human moderators (minutes to hours), voters in that subreddit (the first hours), and, months later, search engines and AI engines. Reddit does not publish its current ranking formula; assume that votes and comments in the first hour or two decide whether a post reaches the subreddit's front page (heuristic).

### Layer 1: the site-wide Reddit Rules
Reddit's eight platform-wide rules are enforced by admins (employees) and sit beneath each community's own rules. Three matter for launches, quoted from the [Reddit Rules](https://redditinc.com/policies/reddit-rules):

- **Rule 2:** "Abide by community rules. Participate authentically in communities where you have a personal interest, and do not spam or engage in disruptive behaviors (including content manipulation) that interfere with Reddit communities."
- **Rule 5:** "Be authentic. You don't have to use your real name, but do not intentionally mislead others or impersonate an individual or entity in a deceptive manner."
- **Rule 8:** "Don't break the site or do anything that interferes with normal use of Reddit."

The same page lists the enforcement ladder: "Asking you nicely to knock it off", "Asking you less nicely", "Temporary or permanent suspension of accounts", "Removal of privileges from, or adding restrictions to, accounts", "Removal of content" and "Banning of Reddit communities".

### Layer 2: spam guidance and the 9:1 ratio
Reddit's help-centre article on [spam](https://support.reddithelp.com/hc/en-us/articles/360043504051-Spam) is the official elaboration of Rule 2. The help centre refused automated reading during this research, so its wording is not quoted here; as [reported by Newtation](https://www.newtation.ai/blog/reddit-self-promotion-rules/), it says that if your contributions consist primarily of links to a business you run or benefit from, you should tread carefully or consider advertising `(unverified first-hand)`.

The 9:1 or 90/10 ratio is not one of the eight rules. Newtation traces it to Reddiquette, which calls it "a widely used rule of thumb", and to a 2014 admin post saying that exceeding 10% "doesn't automatically make them a spammer". [LaunchClub](https://launchclub.ai/blog/reddit-self-promotion-rules/) summarises the spirit as: it is fine to be a redditor with a website, and not fine to be a website with a Reddit account. Subreddit rules still invoke it: r/webdev cites "the Reddit 9:1 rule" and r/selfhosted "this Reddit self-promotion guideline". The legacy [self-promotion wiki](https://www.reddit.com/r/reddit.com/wiki/selfpromotion/) they appear to mean could not be re-read, because reddit.com also refused the fetch tool `(unverified)`. Treat 9:1 as a smell test that many moderators apply, never as permission.

### Layer 3: subreddit rules, written and unwritten
Moderators write and enforce each community's rules; the Reddit Rules page says a community's culture is shaped "explicitly, by the community rules enforced by moderators". Rules live in four places: the rules page, the sidebar, the wiki and pinned posts. A fifth set is invisible: [FounderDive](https://founderdive.com/glossary/reddit-self-promotion-rules) notes that karma and account-age limits "are usually enforced by AutoModerator and often missing from the written rules, so a reply from a new account can vanish with no message".

Base rates: Viko's comparison of 25 marketer-targeted subreddits found 4 with no written rule against sharing your own work, 9 allowing it under conditions, 6 confining it to a recurring thread or day and 6 banning it. It also cites a LeadsRover classification (rules read May to August 2026) in which, of 6,826 subreddits whose rules take a position, 68% ban promotion and 29% restrict it, and none of the 232 subreddits with more than a million members explicitly allow it ([Viko](https://vikoredditexperts.com/insights/reddit-self-promotion-rules-in-2026-what-25-subreddits-actually-allow/), secondary source).

### Moderators
- Moderators are volunteers. They can remove posts, ban you from their community, require flair, hold links for review and configure AutoModerator. They cannot suspend your account site-wide; admins do that.
- Do not offer anything for approval. Reddit's [Moderator Code of Conduct](https://redditinc.com/policies/moderator-code-of-conduct) (effective June 5, 2025) prohibits moderators "from taking moderation actions (including actions taken using mod tools, bots, and other services) in exchange for any form of compensation, consideration, gift, or favor from or on behalf of third parties". Free licences, swag and "sponsoring the sub" all count.
- You may run your own community: the same code allows "employees of a company starting and/or maintaining a subreddit … so long as no compensation is received".
- Since late 2025 one person may moderate at most five communities with over 100,000 visitors, phased in between Dec. 1, 2025 and March 31, 2026 ([PCMag](https://www.pcmag.com/news/reddit-swaps-subreddit-member-counts-for-active-users)). Expect a different moderator team, with different tastes, in each large subreddit (inference).
- Several subreddits require approval before certain posts: surveys and AMAs in r/SaaS, surveys in r/devops, source-available projects in r/LLMDevs (see the directory). When a rule is ambiguous, ask by modmail before posting, once, briefly.

### Karma, account age and the Contributor Quality Score
- **Karma** comes in two main kinds, post karma and comment karma, and moderators often value comment karma more because it shows participation (reported by [Postiz](https://postiz.com/blog/reddit-karma-requirements)). Some gates count only karma earned inside the subreddit: Spacestation Labs reports that r/Entrepreneur requires [10 comment karma earned inside r/Entrepreneur plus a verified email](https://spacestationlabs.ai/subreddits/entrepreneur) before you can post `(unverified: not in the written rules)`.
- **Written gates** found in the directory below: 14-day account (r/IndieGaming), 30-day account (r/commandline, r/iosapps, r/ArtificialInteligence), 60-day account (r/SaaS), 90-day account (r/macapps), more than 100 karma (r/ClaudeAI), 200+ karma (r/macapps main feed), 300+ karma and 90+ days (r/iosapps promotion), six months of history (r/netsec).
- **Contributor Quality Score (CQS).** Reddit's help centre describes a hidden, account-level score with five tiers from Lowest to Highest that moderators can use in filters ([Reddit Help](https://support.reddithelp.com/hc/en-us/articles/19023371170196-What-is-the-Contributor-Quality-Score); the page refused automated reading, so this follows search results and [SEOTwix's write-up](https://seotwix.com/blog/cqs-reddit/)) `(unverified first-hand)`. Reported inputs include past removals, account security such as a verified email, and network signals. Practical reading: every removed post makes the next one harder.
- **Do not buy, rent or "warm up" accounts through a service.** An account whose history was manufactured to look like a community member misleads moderators, which is what Rules 2 and 5 are about (inference), and one detection costs you the account and often the domain (r/SaaS blacklists URLs).

### How size is measured now
On September 9, 2025 Reddit replaced the public member count with two signals: **Visitors** ("How many different users visited a subreddit in the past seven days, based on a rolling 28-day average") and **Contributions** (non-removed posts and comments in the past seven days), because subscribers "were often a measure of a subreddit's age and not current activity" ([Reddit](https://redditinc.com/news/new-ways-to-see-community-activity-on-reddit)). Third-party tools still report member counts, and they disagree: one 2026 guide lists r/webdev at [1.4 million](https://launchengine.app/launch/best-subreddits-to-launch-a-developer-tool) where Rankhog shows 3.3 million. Use the member counts below only for order of magnitude and read weekly visitors and contributions on the live page before you invest in a room.

### Reddit in search and AI answers
- **Google.** Reddit and Google [expanded their partnership on February 22, 2024](https://redditinc.com/news/reddit-and-google-expand-partnership), giving Google structured access to public posts and comments through Reddit's Data API "to make it easier to discover and access the communities and conversations people are looking for".
- **How much of Reddit is search-shaped.** In Q3 2026, 76.8 million of 130.3 million daily active uniques were logged out ([Reddit investor relations](https://investor.redditinc.com/news-events/news-releases/news-details/2026/Reddit-Reports-Third-Quarter-2026-Results/default.aspx)), that is 59%. Logged-out visitors are mostly people arriving on a thread from a search (inference).
- **The headwind.** On the Q3 2026 call, executives said AI-driven changes to Google Search "reduced Reddit referrals by more than 1 million per week in October" and could cut fourth-quarter daily actives by a low double-digit percentage (reported by [MarketBeat](https://www.marketbeat.com/instant-alerts/transcript-reddit-q3-earnings-call-highlights-2026-10-31/)). Click-through from classic search is falling while AI engines keep reading the threads (inference).
- **AI answers.** [Semrush](https://www.semrush.com/blog/reddit-ai-search-visibility-study/) analysed 248,000 Reddit posts cited by AI tools (data refreshed October 2025): Reddit links appeared in 12.6% of ChatGPT Search answers, 9% of Google AI Mode responses and 3.5% of Perplexity answers; cited posts had median upvotes of 5 to 8 and median comments of 11 to 19; over half were Q&A threads; and the engines paraphrase rather than quote. [Profound](https://www.tryprofound.com/blog/the-data-on-reddit-and-ai-search) (November 2025, written "in collaboration with Reddit", so read it as an interested party) found Reddit the most-cited domain across engines at 3.11% of citations, ahead of YouTube at 2.13%, second to Wikipedia inside ChatGPT, with an average cited post about a year old. It also recorded Reddit's ChatGPT share swinging from about 7% to about 1% and back to about 3% within weeks.
- **What this means.** These are the newest studies that could be verified and they are a year old; shares move fast. The stable finding is the shape: small, specific, answer-style threads get cited long after they were written, and upvotes do not decide it. Your most durable Reddit asset is a set of honest, complete answers (with disclosure) in threads where buyers ask the question your product answers. See [AI and LLM discovery](../developer-ecosystem/ai-and-llm-discovery.md) and [SEO and content marketing](../amplification/seo-and-content-marketing.md).

## Subreddit directory (50 communities, rules as reported October–November 2026)

How to read this table, and its limits:

- **Source.** reddit.com refused automated reading, so no row was confirmed on Reddit itself. Each row comes from that subreddit's Rankhog guide (**RH**, linked in the last column with the date Rankhog says it read the rules). Quoted text is the subreddit's rule as displayed there. **OK** marks details from [Okara's survey](https://okara.ai/blog/subreddits-that-allow-self-promotion), which read the rules between March and September 2026.
- **Bias.** Rankhog sells Reddit marketing services, including account warm-up, which this playbook does not recommend. It is used here only as a rules database. Its one-line summaries contain errors (it lists r/devops showcase posts as "Monday only", which looks like a misreading of the meme-Monday rule), so rule text is quoted wherever possible.
- **Members** are Rankhog's figures, rounded. Reddit itself now shows weekly visitors instead.
- **Rules change monthly.** Okara's August 2026 reading of r/iosapps required 10 subreddit karma; Rankhog's November reading requires 300+ karma and a 90-day account. Re-read the live rules, wiki and pinned posts on the day you post.
- Not confirmed in this pass: r/docker, r/kubernetes, r/raspberry_pi, r/playmygame, r/droidappshowcase and r/EntrepreneurRideAlong `(unverified)`.

### Developer and programming languages

| Subreddit | Members | Your own project | Conditions, gates and traps | Checked (2026) |
|---|---|---|---|---|
| r/programming | 6.9M | No | Rule 5 bans "Product Promotion/'I Made This' Project Demo Posts". "Technical write-ups on what makes a project technically challenging, interesting, or educational are allowed and encouraged, but just a link to a GitHub page or a list of features is not." Rule 1: "No LLM-Written Content". AI topics only if deeply technical | [20 Nov](https://rankhog.com/subreddits/programming) |
| r/webdev | 3.3M | Showoff Saturday only | Showing off or asking for feedback "is limited to Showoff Saturday", with the correct flair. "We do not allow any commercial promotion or solicitation. Violations can result in a ban." Cites the 9:1 rule; LLM-generated posts and comments removed | [29 Oct](https://rankhog.com/subreddits/webdev) |
| r/javascript | 2.5M | Yes, in moderation | Own content "should not constitute a majority of your contributions"; paid-product ads banned | [20 Nov](https://rankhog.com/subreddits/javascript) |
| r/reactjs | 516K | Sunday showcase | RH: be an active member, showcase posts Sunday only. OK: demos need source code | [29 Oct](https://rankhog.com/subreddits/reactjs) |
| r/Python | 1.5M | Monthly showcase post or daily thread | Rule 1 says showcases are "no longer allowed" as posts; older rules still describe text-only showcase posts with flair, a source link and sections such as "What My Project Does" and "Target Audience". The written rules conflict: ask the moderators `(unverified)` | [11 Nov](https://rankhog.com/subreddits/python) |
| r/rust | 432K | Libraries and developer tools for Rust developers | "Applications who just happen to be written in Rust are not on-topic." Progress reports go in the weekly working-on thread. "No slop, whether automatically generated or not." | [22 Nov](https://rankhog.com/subreddits/rust) |
| r/golang | 382K | Open-source Go libraries and apps; tools aimed at Go developers | Not for "closed-source / paid software that is not specifically aimed at Go developers". "No GPT or other AI-generated content is allowed as posts, post targets, or comments." | [30 Oct](https://rankhog.com/subreddits/golang) |
| r/commandline | 137K | Yes | 30-day-old account to post or comment; state any affiliation with paid products; no more than three posts a day; no URL shorteners | [24 Nov](https://rankhog.com/subreddits/commandline) |
| r/linux | 1.9M | Yes, up to 10% | RH: no more than ten percent of your posts may be your own content and you must engage in the comments; original source and title only | [13 Nov](https://rankhog.com/subreddits/linux) |
| r/devops | 520K | Weekly self-promotion thread | "Any personal affiliation with a product or tool must be fully disclosed at the top of a post or comment." "AI content, prompt dumps, and stealth marketing" removed; surveys need moderator approval | [29 Oct](https://rankhog.com/subreddits/devops) |
| r/sysadmin | 1.4M | Vendors: in context only | Disclose affiliation; do not steer readers to your own content. Rule text: "The reddit advertising system exists for this purpose." | [21 Nov](https://rankhog.com/subreddits/sysadmin) |
| r/dataengineering | 487K | Once a month | "We allow self promotion once per month"; state your relationship and use the Brand Affiliate flag; every link is held in a review queue | [19 Nov](https://rankhog.com/subreddits/dataengineering) |
| r/iOSProgramming | 210K | Saturdays | Paywalled products need a description, the challenges faced and a technical overview. OK: one app, once a year | [19 Nov](https://rankhog.com/subreddits/iosprogramming) |
| r/macapps | 263K | One post per developer per 30 days | RH: 90-day-old account to post or comment; main-feed promotion needs 200+ karma; disclose ownership; official download sources only | [20 Nov](https://rankhog.com/subreddits/macapps) |

### Open source, self-hosted and homelab

| Subreddit | Members | Your own project | Conditions, gates and traps | Checked (2026) |
|---|---|---|---|---|
| r/opensource | 397K | Yes, with `Promotional` flair | Repository "MUST have a LICENSE file that MUST be an OSI listed Open Source license". Keep promotion under about 10% of your posts. "All AI-generated content is low-effort and ban worthy." Drive-by posts may be removed | [29 Oct](https://rankhog.com/subreddits/opensource) |
| r/coolgithubprojects | 135K | Yes | No written promotion rule displayed. OK: GitHub-hosted projects only. Reposting one repository reads as spam | [6 Nov](https://rankhog.com/subreddits/coolgithubprojects) |
| r/selfhosted | 872K | New projects: megathread only | "Only in the current 'New Project Megathread', you may post projects that are younger than 3 months (measured by first public presence, e.g. git commit, social media post, etc.)." Older projects: "Promoted apps must be production ready and have docs." No hosting or VPS ads. Wednesdays: flaired dashboards, companion apps and tools | [19 Nov](https://rankhog.com/subreddits/selfhosted) |
| r/homelab | 1.1M | Non-commercial personal projects | "No Commercial Advertising or Monetized Referral Links"; builds need detail and context | [25 Nov](https://rankhog.com/subreddits/homelab) |

### Startups, makers and SaaS

| Subreddit | Members | Your own project | Conditions, gates and traps | Checked (2026) |
|---|---|---|---|---|
| r/SideProject | 883K | Yes | No subreddit-specific rules were displayed when checked; no stated karma or age minimum. OK: title as "[Project name] - [Short description]" | [28 Oct](https://rankhog.com/subreddits/sideproject) |
| r/startups | 2.1M | Monthly Share Your Startup thread only | "No direct sales, advertisements, or promotional posts of any kind." Posts must discuss methods "WITHOUT tying them directly to your own project using its name or URL", minimum 250 characters. Feedback requests go in the Feedback Thread | [29 Oct](https://rankhog.com/subreddits/startups) |
| r/Entrepreneur | 5.3M | No; weekly threads only (OK) | "No dropping URLs", no asking for DMs. OK: Thank You Thursday and Feedback Friday threads; AI-generated posts and comments banned. In-sub karma gate reported, see above `(unverified)` | [29 Oct](https://rankhog.com/subreddits/entrepreneur) |
| r/smallbusiness | 2.6M | No; weekly promotion thread (OK) | "No business promotion posts". Rule text says product mentions are removed from new posts and comments as of June 2026 | [29 Oct](https://rankhog.com/subreddits/smallbusiness) |
| r/indiehackers | 199K | Once per product | "Users can self promote their product 1 time using the Self Promotion flair. The purpose is for feedback and critique not advertisement." | [29 Oct](https://rankhog.com/subreddits/indiehackers) |
| r/buildinpublic | 127K | Yes, as progress updates | "avoid posting solely for self-promotion"; say whether a link is paid, free or affiliate | [29 Oct](https://rankhog.com/subreddits/buildinpublic) |
| r/alphaandbetausers | 54K | Yes | No written promotion rule. OK: a testable product, with stage and platform in the title | [26 Nov](https://rankhog.com/subreddits/alphaandbetausers) |
| r/roastmystartup | 36K | Yes | RH: Product Hunt links, Vercel links and free subdomains are banned, so use your own domain. Reposts from other subreddits and two-sentence posts are removed | [29 Oct](https://rankhog.com/subreddits/roastmystartup) |
| r/SaaS | 833K | 1 mention or 3 links per 60 days | 60-day-old account to post or comment. "Must clearly disclose affiliation at the beginning or end". "Secondary accounts promoting the same product count toward the limit." AI-generated text banned. No shortened, tracking or affiliate links. "Violation leads to a ban and URL blacklisting." | [24 Oct](https://rankhog.com/subreddits/saas) |
| r/microsaas | 223K | Yes, with substance | Include the backstory, stack, revenue or a lesson. "'Build in Public' updates with no actual insights, and repetitive link-dropping" are removed | [29 Oct](https://rankhog.com/subreddits/microsaas) |
| r/nocode | 142K | Launches: monthly thread | RH: disclose your connection, use the Promoted flair and a company flair; disclose affiliate links | [22 Oct](https://rankhog.com/subreddits/nocode) |

### AI and LLM

| Subreddit | Members | Your own project | Conditions, gates and traps | Checked (2026) |
|---|---|---|---|---|
| r/LocalLLaMA | 880K | Yes, up to 10% of your content | "Affiliation must be disclosed: No engagement farming, No 'I found this..', etc." "Completely/primarily LLM generated copy, code is not allowed." A small karma gate is described in a [moderator post](https://www.reddit.com/r/LocalLLaMA/comments/1t1a3j7/new_rules_1_week_checkin/) that could not be read `(unverified)` | [19 Nov](https://rankhog.com/subreddits/localllama) |
| r/MachineLearning | 3.1M | Research and resources, not product pitches | No "promotion of paid products, wherein the intent is clearly to promote a particular product"; links to paid products are tolerated when the post offers "sufficient value". "No Marketing Campaigns (SEO)". arXiv links need body text. Repeat spammers are permanently banned | [20 Nov](https://rankhog.com/subreddits/machinelearning) |
| r/artificial | 1.4M | Yes, up to 10% | "Your first post or comment cannot have promo" | [29 Oct](https://rankhog.com/subreddits/artificial) |
| r/ArtificialInteligence | 2.0M | Yes, with substance | 30-day-old account to post. "Posts must provide standalone educational or technical value that exists independently of any linked project." No lead generation or waitlists; referral and tracking links are removed automatically; flair required | [20 Nov](https://rankhog.com/subreddits/artificialinteligence) |
| r/ChatGPT | 11.8M | Weekly self-promotion megathread | Posts "solely focused on advertising a single other LLM service" go to the pinned megathread | [19 Nov](https://rankhog.com/subreddits/chatgpt) |
| r/OpenAI | 2.9M | Text posts only, up to 10% | "Self-promotional direct link posts to projects are not allowed." Explain the value and uses in the post body; no selling | [11 Nov](https://rankhog.com/subreddits/openai) |
| r/ClaudeAI | 1.2M | Yes, if built with or for Claude | "project must be free to try and say so (paid tiers OK)"; "promotional language minimal"; no referral links; "Posts on the feed now require OP karma>100"; flair required | [29 Oct](https://rankhog.com/subreddits/claudeai) |
| r/ChatGPTCoding | 411K | No | "Do not use a question or discussion post to indirectly promote a project." No referral links; flair required | [20 Nov](https://rankhog.com/subreddits/chatgptcoding) |
| r/LLMDevs | 183K | Free and open projects only | "No commercial self-promotion: Share openly, not for profit." RH: allowed if free and FOSS-licensed, or source-available with moderator approval and a disclaimer | [25 Nov](https://rankhog.com/subreddits/llmdevs) |
| r/AI_Agents | 473K | Yes, up to 10%, without links | RH lists links as banned. "Spammers will be permanently banned." | [29 Oct](https://rankhog.com/subreddits/ai_agents) |
| r/mcp | 129K | Yes, with disclosure | Do not pose as an unaffiliated user. Share a service only "after its fully launched"; landing-page announcements are not allowed. AI-generated promotional content "will result in a ban" | [11 Nov](https://rankhog.com/subreddits/mcp) |
| r/vibecoding | 401K | Yes, as a build write-up | RH: project posts must explain how you built it; tools need prior approval `(unverified)` | [20 Nov](https://rankhog.com/subreddits/vibecoding) |

### Niche and other archetypes

| Subreddit | Members | Your own project | Conditions, gates and traps | Checked (2026) |
|---|---|---|---|---|
| r/InternetIsBeautiful | 16.6M | Yes, under 90/10 | "If almost all your recent activity on Reddit is advertising something you made, you will not be allowed to post here." OK: free, unique, no sign-up, no business tools | [29 Oct](https://rankhog.com/subreddits/internetisbeautiful) |
| r/gamedev | 2.1M | No showcases | "this subreddit isn't the place to showcase your project or artwork". Links only for post-mortems, analytics and other learning; the rule points to r/indiegames and r/playmygame | [24 Nov](https://rankhog.com/subreddits/gamedev) |
| r/IndieGaming | 545K | One submission every two weeks | 14-day-old account to post or comment; no link shorteners or direct downloads | [23 Nov](https://rankhog.com/subreddits/indiegaming) |
| r/iosapps | 133K | Once per 30 days | "your account needs 300+ Reddit karma and must be 90+ days old, and your app must have been on the App Store or TestFlight for 30+ days"; 30-day-old account to post or comment | [22 Nov](https://rankhog.com/subreddits/iosapps) |
| r/androidapps | 585K | No | "Any self-promotion, tester requests, new app ideas or app feedback are not allowed"; the rule points to r/droidappshowcase | [20 Nov](https://rankhog.com/subreddits/androidapps) |
| r/netsec | 579K | Rarely | "Commercial advertisement is discouraged." RH: only for users with six or more months of quality contributions; link to the original source | [20 Nov](https://rankhog.com/subreddits/netsec) |
| r/datascience | 2.8M | Yes, 9:1 | "For every 1 time you post self-promotional content, 9 other posts (submissions or comments) should not contain self-promotional content." No video links or listicles | [20 Nov](https://rankhog.com/subreddits/datascience) |
| r/productivity | 4.3M | No | "Self-promotion is not allowed here in any form, even if asked for recommendations." | [20 Nov](https://rankhog.com/subreddits/productivity) |
| r/selfpublish | 273K | Self-promotion thread only | "Posting a link, the title of your work, or any other identifier to your book is a clear violation of this rule." | [19 Nov](https://rankhog.com/subreddits/selfpublish) |

Patterns worth acting on:

- **New-project quarantine.** r/selfhosted sends anything younger than three months to a megathread; r/mcp refuses services that are not fully launched; r/iosapps wants the app live for 30 days. Launch day is often the wrong day for these rooms; schedule them for T+30 to T+90.
- **"Written in X" is not on-topic.** r/rust and r/golang both exclude products that merely use the language. The fictional running example Flakehound (a Rust CLI for flaky tests) belongs in r/rust only as a write-up about a Rust engineering problem, not as a launch.
- **Disclosure is now a written rule**, not etiquette: r/devops, r/SaaS, r/LocalLLaMA, r/mcp, r/commandline, r/dataengineering and r/nocode all require it.
- **Human-written only.** Ten of the 50 name AI-generated text as a removal or ban reason (r/programming, r/webdev, r/rust, r/golang, r/devops, r/opensource, r/Entrepreneur, r/SaaS, r/LocalLLaMA, r/mcp).
- **Clean links.** Shorteners, trackers, affiliate and referral links are banned in r/SaaS, r/commandline, r/devops, r/ArtificialInteligence, r/ClaudeAI and r/IndieGaming. Post the plain URL.

## Before you post

- [ ] The account is yours, 90+ days old, email verified, 300+ karma, with recent comments inside every subreddit you plan to post in.
- [ ] For each target subreddit you have read the rules page, the wiki and the pinned posts today, and recorded rule type, allowed thread or day, required flair, title format, gates, link policy and AI-text policy in the [channel submission tracker](../../12-checklists/channel-submission-tracker.md).
- [ ] You have read the top posts of the past month and at least three earlier launch posts in that room, including ones that were torn apart.
- [ ] The thing is usable now without a waitlist, with docs ([readiness](../../02-pre-launch/01-launch-readiness-and-time-to-value.md)) and, for open source, a LICENSE file ([repo and README](../../03-assets/03-github-repo-and-readme.md)).
- [ ] One distinct draft per subreddit, written by you, with a disclosure line and one specific question.
- [ ] A plain destination URL on your own domain or GitHub: no shortener, no tracking or affiliate parameters.
- [ ] A demo GIF or screenshot ready to upload natively.
- [ ] Modmail sent wherever the rules are ambiguous or demand approval.
- [ ] Three to four hours blocked after each post for replies.

## Playbook

1. **T-90 or earlier: set up (Tier S).** Use one personal account with your real interests. Verify the email. Join 8–12 candidate subreddits from the directory and your niche.
2. **T-90 → T-30: participate.** Two or three useful comments a week in the target rooms: answer questions in your field, no links. Keep promotion under one in ten contributions.
3. **T-30: map the rooms.** Fill the tracker. Choose two primary rooms where project posts are allowed and the product is squarely on-topic, two or three secondary rooms (thread or day only) and one feedback room.
4. **T-21: ask where unclear.** One short modmail per room (template below). A "no" saves you a ban; a "yes" is on record.
5. **T-14 → T-7: soft launch for feedback.** Post in r/alphaandbetausers, r/roastmystartup or the target room's feedback thread. Fix what they find and keep the critique.
6. **T0: primary post.** Post in the best-fit room on a weekday morning US Eastern time unless a day is mandated (heuristic). Evidence for a best hour is thin: Rankhog's sample of [103 top r/SideProject posts over 90 days](https://rankhog.com/subreddits/sideproject) shows no hour with more than three. After ten minutes, open the post in a logged-out window to confirm it is visible. If it was removed, read the removal note, modmail once and do not repost.
7. **T0 + 4 hours: stay.** Reply to every comment. This is the launch, not the post.
8. **T+1 → T+7: stagger.** One room per day, each with its own angle and text: Showoff Saturday (r/webdev, r/iOSProgramming), Sunday (r/reactjs), the weekly threads (r/devops, r/ChatGPT) and the monthly threads (r/startups, r/Python, r/nocode). Never paste the same post twice.
9. **T+8 → T+30: answer, do not announce.** Each week search your rooms for people asking for what you built ("alternative to", "how do you handle"). Answer fully, mention the product once, disclose. Where allowed, post one write-up of what you learned, with real numbers.
10. **T+31 onward: compound.** Post again only with real news (a major release, a benchmark, a post-mortem) and inside each room's frequency cap: once ever (r/indiehackers), monthly (r/dataengineering), every 30 days (r/macapps, r/iosapps), every 60 days (r/SaaS), every two weeks (r/IndieGaming). Enter the quarantined rooms (r/selfhosted) once the project is old enough.

### Formats that work

| Format | Where it fits | Why it survives |
|---|---|---|
| Maker story as a text post: problem → what you built → what is still rough → one specific question → link last | r/SideProject, r/microsaas, r/buildinpublic, r/indiehackers | Matches rule text that demands backstory, lessons and a feedback purpose |
| Technical write-up or post-mortem in which the product is the supporting example | r/programming, r/devops, r/gamedev, r/MachineLearning | The only form these rooms accept |
| Structured showcase following the room's template | r/Python (required sections), r/opensource (flair, licence), r/ClaudeAI (criteria) | Moderators can approve it in seconds |
| Feedback or "roast" request | r/alphaandbetausers, r/roastmystartup, the r/startups Feedback Thread | It is the room's purpose |
| Entry in the megathread or on the show-off day | r/selfhosted, r/webdev, r/reactjs, r/devops, r/ChatGPT, r/startups | The only permitted place |
| A complete answer in someone else's thread, with disclosure | Most rooms; r/selfhosted allows a mention "in comments if it's relevant and adds value" | It helps the asker, and Q&A threads are what AI engines cite |
| Native GIF or short video with details in a first comment | Visual products and games | Shows the product without a click (heuristic) |

## Copy and format examples

Full templates are in [Reddit post templates](../../11-templates/reddit-posts.md). Flakehound is fictional.

Maker post for a room that allows project posts:

```text
Title: Flakehound - open-source CLI that finds, reproduces and explains flaky tests

I maintain a mid-sized test suite and kept losing afternoons to tests that fail one run in thirty. So I built Flakehound: it reruns a suite under controlled seeds and ordering, isolates the flaky tests and prints the likely cause (test order, time, shared state, network).

- Runs locally or in CI (there is a GitHub Action). MIT licence.
- Install with brew, cargo, npx, uvx or Docker.
- Still rough: Windows support, and only one report format so far.

One question: is the "explain" output understandable without reading the docs?

Repo and docs: flakehound.dev. I'm the author; it's free and open source.
```

Answer in an existing thread asking how people handle flaky tests:

```text
We had this with CI-only failures. What worked: fix the random seed per run and log it, rerun each failing test alone and then in its original order, and record wall-clock and network use. Order dependence explained most of ours.

Disclosure: I wrote an open-source CLI (Flakehound) that automates those steps. The manual approach above works without it; happy to share config if useful.
```

Modmail before posting:

```text
Subject: Would this post fit rule 2?

Hi mods. I'm the author of an MIT-licensed CLI for flaky tests and have been commenting here for a few months. I'd like to post a write-up of how it detects order-dependent tests, with the repo link at the end and no pricing. Is that fine as a normal post, or should it go in the weekly thread? Happy to adjust or skip it.
```

## After you post

1. **Confirm visibility** in a logged-out window. Silent removal is common.
2. **Reply within minutes** for the first three to four hours. Answer criticism with specifics, thank bug reports and say when the fix ships.
3. **Never ask for votes**, on Reddit or anywhere else, and never drop the link in a team chat with "please upvote". That is the "content manipulation" Rule 2 names (inference from the rule text). Supporter energy belongs in channels built for it; see [supporter mobilization](../../02-pre-launch/04-supporter-and-relationship-mobilization.md).
4. **Edit, do not repost.** Add "Edit:" notes answering repeated questions.
5. **Capture.** Keep one clear path from the thread to the repo or site. Offer a newsletter or Discord only when someone asks or the rules allow it ([converting spikes](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)).
6. **Log** in the tracker: URL, time, survived or removed, upvotes, comments, referral sessions and sign-ups or stars at 48 hours.
7. **Keep the critique.** Negative threads rank too. Return when the issue is fixed and say so in the same thread.

## Metrics and realistic expectations

| Metric | How to read it |
|---|---|
| Survival (post still visible after 24 hours) | The first gate. Expect removals: most rooms restrict promotion (see the base rates above) |
| Comments from people who tried it | The best early signal of Product truth; ten real replies beat 200 upvotes |
| Upvote ratio | Below roughly 70% usually means the room read it as an ad (heuristic) |
| Referral sessions, then sign-ups, installs or stars at 48 hours | Measure by referrer or a dedicated landing path, not tracking parameters, which several rooms ban ([analytics](../../08-measurement/02-analytics-attribution-and-tooling.md)) |
| Search and AI resurfacing at T+30 and T+90 | Search your category question in Google and ask two AI engines; note whether the thread is cited |

Honest odds:

- Outcomes are bimodal. Most launch posts get a handful of votes and no traffic; a few reach the top of a room for a day and send hundreds to a few thousand visits (heuristic; it varies by an order of magnitude with the room).
- Engagement is not the same as reach. Spacestation Labs reports that an r/Entrepreneur post that stays up [typically gets around 45 comments](https://spacestationlabs.ai/subreddits/entrepreneur), in a room that bans links.
- Reddit visitors are sceptical and skim. Expect good qualitative feedback and modest conversion (heuristic), which is why time-to-first-value matters more here than on any other channel.
- Published "we got 10,000 users from Reddit" stories are survivorship bias. Plan for three to five rooms plus threads, and judge the channel at T+90 including the search and AI tail.

## Mistakes that kill it

- Posting the launch from a new or empty account.
- Reading only the sidebar and missing the wiki, the pinned megathread or the mandated day.
- One text pasted into ten subreddits within an hour.
- Marketing voice: superlatives, emoji bullets, "excited to announce", a call to action in the title.
- Letting an LLM write the post or the replies.
- Posing as a happy user, or the "I found this tool" framing.
- Arguing with critics or deleting the post when it goes badly. Screenshots outlive deletions.
- Posting a landing page or waitlist where the room requires a usable product.
- Treating a removal as a challenge and reposting.

### What gets you banned

| Behaviour | Who acts | Consequence and source |
|---|---|---|
| Promotion where it is banned, or outside the allowed thread or day | Moderators, AutoModerator | Removal, then a community ban; r/webdev: "Violations can result in a ban" ([RH](https://rankhog.com/subreddits/webdev)) |
| Exceeding a frequency cap | Moderators | r/SaaS: "Violation leads to a ban and URL blacklisting" ([RH](https://rankhog.com/subreddits/saas)); your domain becomes unpostable |
| Hidden affiliation or stealth marketing | Moderators; admins under Rule 5 | Removal or ban in r/LocalLLaMA, r/mcp and r/devops; site-wide, Rule 5 forbids intentionally misleading others ([Reddit Rules](https://redditinc.com/policies/reddit-rules)) |
| Alt accounts, sockpuppets, vote requests, vote trading | Admins | "Content manipulation" under Rule 2; penalties run up to "Temporary or permanent suspension of accounts". r/SaaS also counts alts toward your limit |
| The same link sprayed across many subreddits | Spam filters, admins | FounderDive: "repeated link spam across groups can get the whole account shadowbanned" ([FounderDive](https://founderdive.com/glossary/reddit-self-promotion-rules)) |
| AI-generated posts or comments | Moderators | Removal or ban; r/opensource calls it "ban worthy" ([RH](https://rankhog.com/subreddits/opensource)) |
| Shortened, disguised, tracking or affiliate links | AutoModerator, moderators | r/SaaS: "Disguised or obfuscated links: Lead to a direct ban for rule evasion" |
| Soliciting by DM, or "DM me for the link" | Moderators | Banned in r/Entrepreneur and r/SaaS ([RH](https://rankhog.com/subreddits/entrepreneur)) |
| Paying or gifting moderators | Admins | Breaches the [Moderator Code of Conduct](https://redditinc.com/policies/moderator-code-of-conduct), which Reddit enforces against the moderator and the community; anything approved for you is then at risk (inference) |
| Returning on another account after a ban | Admins | Treated as ban evasion and can cost every account you hold `(unverified first-hand; Reddit's help pages refused automated reading)` |

Undisclosed promotion can also breach advertising-disclosure law in some countries. This is not legal advice; see [ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Advanced / Tier M–L tactics

- **Your own subreddit (Tier M).** Create r/YourProduct once users ask where to report bugs. Use it for changelogs, support and feature votes. It is the only room where promotion is always on-topic, and Reddit allows company staff to run it unpaid. See [community and contributors](../../06-post-launch-growth/02-community-and-contributors.md).
- **Team participation policy (Tier M–L).** Every employee discloses the employer in each relevant comment; one company voice per thread; no internal "go upvote" messages; a named owner for complaints.
- **AMAs.** Organic AMAs need moderator approval in many rooms (r/SaaS requires it). Reddit also sells an AMA ad format.
- **Reddit Pro.** Reddit's free business tool lets you analyse your organic posts and "promote your most successful organic content" ([Reddit for Business](https://www.business.reddit.com/learning-hub/articles/what-are-reddit-ads-formats-smbs)).
- **Monitoring.** Track mentions of your product, competitors and category questions weekly. Reply to complaints in the thread, with disclosure and a fix. For serious threads, see [crisis and failure recovery](../../05-launch-execution/04-crisis-and-failure-recovery.md).
- **Keep evergreen answers current.** Edit your old answers when the product changes, because AI engines may be paraphrasing them. Never seed fake questions for yourself to answer: that is sockpuppeting.

### Reddit Ads in brief

Depth is in [paid advertising and sponsorships](../amplification/paid-advertising-and-sponsorships.md). The essentials as of Nov 2026:

- **Formats.** Reddit lists Free-form, Image, Video, Carousel (up to six images), Conversation and Product ads plus a promoted AMA format ([ad types](https://www.business.reddit.com/advertise/ad-types)). Free-form ads look like ordinary text posts.
- **Placements.** Feed and conversation threads. Conversation placement puts your ad inside comment pages, where people arriving from topic searches land; it works with every ad type and with CPM or CPC bidding, and Reddit says 43% of its users spend time in conversation threads ([Conversation Ads](https://www.business.reddit.com/advertise/ad-types/conversation-ads), Reddit's own figure).
- **Budget.** Stackmatix reports a [$5 per day minimum](https://www.stackmatix.com/blog/reddit-ads-cost-guide-2026) for self-serve campaigns. Reddit's own [budget page](https://business.reddithelp.com/s/article/How-much-do-Reddit-Ads-cost) is rendered by script and could not be read `(unverified against Reddit)`.
- **Costs (agency estimates, not guarantees).** CPMs around $3–$9 and CPCs around $0.50–$2.50, higher for SaaS ([Enrich Labs](https://www.enrichlabs.ai/blog/reddit-ads-complete-guide-2026), citing Stackmatix); a UK agency puts CPMs at roughly £2–£6 and average CPC near £0.59 ([Modo25](https://modo25.com/blog/paid-social/reddit-ads-guide-2026/)).
- **When to use them.** After an organic post has proved the message, promote that post. Use ads to reach rooms that ban promotion; r/sysadmin's own rule sends vendors to "the reddit advertising system". Tier S: skip, or run a $5–$10 per day test of your best organic post. Tier M–L: test two or three subreddit clusters with comments left on, and staff the replies.

## Related

- [Channel map and prioritization](../00-channel-map-and-prioritization.md)
- [Hacker News](hacker-news.md) · [Product Hunt](product-hunt.md) · [Lobsters and tech aggregators](lobsters-and-tech-aggregators.md) · [Maker and indie communities](maker-and-indie-communities.md) · [Launch directories and listing sites](launch-directories-and-listing-sites.md)
- [Discord, Slack and Telegram communities](../social/discord-slack-telegram-communities.md)
- [AI and LLM discovery](../developer-ecosystem/ai-and-llm-discovery.md) · [SEO and content marketing](../amplification/seo-and-content-marketing.md) · [Paid advertising and sponsorships](../amplification/paid-advertising-and-sponsorships.md)
- [Reddit post templates](../../11-templates/reddit-posts.md) · [Channel submission tracker](../../12-checklists/channel-submission-tracker.md)
- [Launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md) · [Crisis and failure recovery](../../05-launch-execution/04-crisis-and-failure-recovery.md)
- [Solo developer open-source tool scenario](../../09-scenarios/01-solo-developer-open-source-tool.md)
- [Ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)

## Sources

Reddit's own pages:

- [Reddit Rules](https://redditinc.com/policies/reddit-rules) — the eight site-wide rules (Rules 2, 5 and 8 quoted) and the enforcement ladder
- [Moderator Code of Conduct](https://redditinc.com/policies/moderator-code-of-conduct) — ban on moderator compensation; company-run subreddits allowed; effective June 5, 2025
- [Reddit Help: Spam](https://support.reddithelp.com/hc/en-us/articles/360043504051-Spam) — official spam guidance; refused automated reading, cited as the page to read, not quoted
- [Reddit Help: What is the Contributor Quality Score](https://support.reddithelp.com/hc/en-us/articles/19023371170196-What-is-the-Contributor-Quality-Score) — official CQS page; refused automated reading
- [Reddit self-promotion wiki](https://www.reddit.com/r/reddit.com/wiki/selfpromotion/) — legacy guideline that subreddit rules still reference; not re-read
- [New ways to see community activity on Reddit](https://redditinc.com/news/new-ways-to-see-community-activity-on-reddit) — Visitors and Contributions replace member counts, September 9, 2025
- [Expanding our Partnership with Google](https://redditinc.com/news/reddit-and-google-expand-partnership) — Data API access for Google, February 22, 2024
- [Reddit Reports Third Quarter 2026 Results](https://investor.redditinc.com/news-events/news-releases/news-details/2026/Reddit-Reports-Third-Quarter-2026-Results/default.aspx) — DAUq 130.3M, WAUq 515.2M, logged-in 53.5M, logged-out 76.8M
- [Reddit for Business: ad types](https://www.business.reddit.com/advertise/ad-types) — list of ad formats
- [Reddit for Business: Conversation Ads](https://www.business.reddit.com/advertise/ad-types/conversation-ads) — conversation placement, bid types, the 43% figure
- [Reddit for Business: What are Reddit Ads formats?](https://www.business.reddit.com/learning-hub/articles/what-are-reddit-ads-formats-smbs) — Reddit Pro and promoting organic posts
- [Reddit Ads Help: How much do Reddit Ads cost](https://business.reddithelp.com/s/article/How-much-do-Reddit-Ads-cost) — official budget page; script-rendered, not read
- [r/LocalLLaMA moderator post: new rules check-in](https://www.reddit.com/r/LocalLLaMA/comments/1t1a3j7/new_rules_1_week_checkin/) — reported karma gate; not read, marked unverified

Studies and press:

- [Semrush: We Analyzed 248K Reddit Posts](https://www.semrush.com/blog/reddit-ai-search-visibility-study/) — Reddit's share of AI answers, engagement of cited posts, Q&A dominance (October 2025 data)
- [Profound: The Data on Reddit and AI Search](https://www.tryprofound.com/blog/the-data-on-reddit-and-ai-search) — citation share by domain and engine, volatility, age of cited posts (November 2025, with Reddit)
- [PCMag: Reddit Swaps Subreddit Member Counts for Active Users](https://www.pcmag.com/news/reddit-swaps-subreddit-member-counts-for-active-users) — metric change and the five-community moderation limit
- [MarketBeat: Reddit Q3 earnings call highlights](https://www.marketbeat.com/instant-alerts/transcript-reddit-q3-earnings-call-highlights-2026-10-31/) — search-referral decline and Q4 warning

Secondary guides (vendors with a commercial interest; used as reported):

- [Viko: Reddit self-promotion rules in 2026, what 25 subreddits actually allow](https://vikoredditexperts.com/insights/reddit-self-promotion-rules-in-2026-what-25-subreddits-actually-allow/) — base rates, including the LeadsRover sample
- [Okara: Subreddits that allow self-promotion](https://okara.ai/blog/subreddits-that-allow-self-promotion) — rules survey, March to September 2026 ("OK" in the directory)
- [Newtation: Reddit self-promotion rules](https://www.newtation.ai/blog/reddit-self-promotion-rules/) — status and origin of the 90/10 rule; paraphrase of Reddit's spam guidance
- [LaunchClub: Reddit self-promotion rules](https://launchclub.ai/blog/reddit-self-promotion-rules/) — Reddiquette's "redditor with a website" principle
- [FounderDive: Reddit self-promotion rules](https://founderdive.com/glossary/reddit-self-promotion-rules) — unwritten AutoModerator limits; shadowban risk
- [Spacestation Labs: r/Entrepreneur](https://spacestationlabs.ai/subreddits/entrepreneur) — reported in-sub karma gate and typical comment count
- [SEOTwix: CQS on Reddit](https://seotwix.com/blog/cqs-reddit/) — description of the Contributor Quality Score
- [Postiz: Reddit karma requirements](https://postiz.com/blog/reddit-karma-requirements) — post karma versus comment karma
- [LaunchEngine: best subreddits to launch a developer tool](https://launchengine.app/launch/best-subreddits-to-launch-a-developer-tool) — conflicting r/webdev member count
- [Stackmatix: Reddit Ads cost guide 2026](https://www.stackmatix.com/blog/reddit-ads-cost-guide-2026) — reported $5 per day minimum
- [Enrich Labs: Reddit Ads complete guide 2026](https://www.enrichlabs.ai/blog/reddit-ads-complete-guide-2026) — CPM and CPC planning ranges
- [Modo25: Reddit Ads guide 2026](https://modo25.com/blog/paid-social/reddit-ads-guide-2026/) — UK CPM and CPC estimates

Rankhog subreddit guides (member count, displayed rule text and check date for each directory row):

- [Rankhog: r/programming](https://rankhog.com/subreddits/programming) — r/programming row
- [Rankhog: r/webdev](https://rankhog.com/subreddits/webdev) — r/webdev row and ban quote
- [Rankhog: r/javascript](https://rankhog.com/subreddits/javascript) — r/javascript row
- [Rankhog: r/reactjs](https://rankhog.com/subreddits/reactjs) — r/reactjs row
- [Rankhog: r/Python](https://rankhog.com/subreddits/python) — r/Python row
- [Rankhog: r/rust](https://rankhog.com/subreddits/rust) — r/rust row
- [Rankhog: r/golang](https://rankhog.com/subreddits/golang) — r/golang row
- [Rankhog: r/commandline](https://rankhog.com/subreddits/commandline) — r/commandline row
- [Rankhog: r/linux](https://rankhog.com/subreddits/linux) — r/linux row
- [Rankhog: r/devops](https://rankhog.com/subreddits/devops) — r/devops row
- [Rankhog: r/sysadmin](https://rankhog.com/subreddits/sysadmin) — r/sysadmin row
- [Rankhog: r/dataengineering](https://rankhog.com/subreddits/dataengineering) — r/dataengineering row
- [Rankhog: r/iOSProgramming](https://rankhog.com/subreddits/iosprogramming) — r/iOSProgramming row
- [Rankhog: r/macapps](https://rankhog.com/subreddits/macapps) — r/macapps row
- [Rankhog: r/opensource](https://rankhog.com/subreddits/opensource) — r/opensource row and "ban worthy" quote
- [Rankhog: r/coolgithubprojects](https://rankhog.com/subreddits/coolgithubprojects) — r/coolgithubprojects row
- [Rankhog: r/selfhosted](https://rankhog.com/subreddits/selfhosted) — r/selfhosted row
- [Rankhog: r/homelab](https://rankhog.com/subreddits/homelab) — r/homelab row
- [Rankhog: r/SideProject](https://rankhog.com/subreddits/sideproject) — r/SideProject row and posting-hour sample
- [Rankhog: r/startups](https://rankhog.com/subreddits/startups) — r/startups row
- [Rankhog: r/Entrepreneur](https://rankhog.com/subreddits/entrepreneur) — r/Entrepreneur row
- [Rankhog: r/smallbusiness](https://rankhog.com/subreddits/smallbusiness) — r/smallbusiness row
- [Rankhog: r/indiehackers](https://rankhog.com/subreddits/indiehackers) — r/indiehackers row
- [Rankhog: r/buildinpublic](https://rankhog.com/subreddits/buildinpublic) — r/buildinpublic row
- [Rankhog: r/alphaandbetausers](https://rankhog.com/subreddits/alphaandbetausers) — r/alphaandbetausers row
- [Rankhog: r/roastmystartup](https://rankhog.com/subreddits/roastmystartup) — r/roastmystartup row
- [Rankhog: r/SaaS](https://rankhog.com/subreddits/saas) — r/SaaS row and penalty quotes
- [Rankhog: r/microsaas](https://rankhog.com/subreddits/microsaas) — r/microsaas row
- [Rankhog: r/nocode](https://rankhog.com/subreddits/nocode) — r/nocode row
- [Rankhog: r/LocalLLaMA](https://rankhog.com/subreddits/localllama) — r/LocalLLaMA row
- [Rankhog: r/MachineLearning](https://rankhog.com/subreddits/machinelearning) — r/MachineLearning row
- [Rankhog: r/artificial](https://rankhog.com/subreddits/artificial) — r/artificial row
- [Rankhog: r/ArtificialInteligence](https://rankhog.com/subreddits/artificialinteligence) — r/ArtificialInteligence row
- [Rankhog: r/ChatGPT](https://rankhog.com/subreddits/chatgpt) — r/ChatGPT row
- [Rankhog: r/OpenAI](https://rankhog.com/subreddits/openai) — r/OpenAI row
- [Rankhog: r/ClaudeAI](https://rankhog.com/subreddits/claudeai) — r/ClaudeAI row
- [Rankhog: r/ChatGPTCoding](https://rankhog.com/subreddits/chatgptcoding) — r/ChatGPTCoding row
- [Rankhog: r/LLMDevs](https://rankhog.com/subreddits/llmdevs) — r/LLMDevs row
- [Rankhog: r/AI_Agents](https://rankhog.com/subreddits/ai_agents) — r/AI_Agents row
- [Rankhog: r/mcp](https://rankhog.com/subreddits/mcp) — r/mcp row
- [Rankhog: r/vibecoding](https://rankhog.com/subreddits/vibecoding) — r/vibecoding row
- [Rankhog: r/InternetIsBeautiful](https://rankhog.com/subreddits/internetisbeautiful) — r/InternetIsBeautiful row
- [Rankhog: r/gamedev](https://rankhog.com/subreddits/gamedev) — r/gamedev row
- [Rankhog: r/IndieGaming](https://rankhog.com/subreddits/indiegaming) — r/IndieGaming row
- [Rankhog: r/iosapps](https://rankhog.com/subreddits/iosapps) — r/iosapps row
- [Rankhog: r/androidapps](https://rankhog.com/subreddits/androidapps) — r/androidapps row
- [Rankhog: r/netsec](https://rankhog.com/subreddits/netsec) — r/netsec row
- [Rankhog: r/datascience](https://rankhog.com/subreddits/datascience) — r/datascience row
- [Rankhog: r/productivity](https://rankhog.com/subreddits/productivity) — r/productivity row
- [Rankhog: r/selfpublish](https://rankhog.com/subreddits/selfpublish) — r/selfpublish row
