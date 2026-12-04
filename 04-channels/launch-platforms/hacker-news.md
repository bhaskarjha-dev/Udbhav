# Hacker News (Show HN)

> **Phase:** P1–P3 · **Outcomes:** O1, O2, O7, O8 (sometimes O5, O6) · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- Hacker News (HN) is a free, earned spike channel governed by a ranking algorithm, anti-abuse software and human moderators. For developer tools, open source and technical products it is the highest-leverage single post available; for most other products it is a poor fit.
- Launch with a **Show HN**: something you made that readers can try now, ideally with no signup. Landing pages, waitlists, blog posts, newsletters, lists and fundraisers do not qualify, and since 2026 neither do "quickly-generated one-offs" or any generated or AI-edited text ([Show HN guidelines](https://news.ycombinator.com/showhn.html), [Guidelines](https://news.ycombinator.com/newsguidelines.html)).
- **Never ask anyone to upvote or comment**: not friends, users, colleagues, a Discord or a newsletter. Three official pages ban it, a voting-ring detector downweights posts automatically, and moderators kill posts and ban accounts. HN has no compliant way to mobilise votes; the alternative is a better post, real account history and, if you are overlooked, a repost or the second-chance pool.
- Since March 2026 many accounts "without much HN history" are blocked from posting Show HNs ([/showlim](https://news.ycombinator.com/showlim)). Become a genuine participant weeks before launch.
- Base rates are harsh: of 49,635 Show HN posts in the year to 25 Nov 2026, half finished with 2 points or fewer, 2.9% reached 50 points and 1.6% reached 100 ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)).
- Timing helps at the margin and the studies conflict. The two 2026 datasets point to around noon US Eastern, a second window in the early US evening and a slight Sunday edge. Being free to answer comments for the next six hours matters more.
- A front-page run sends roughly 1,000 to 30,000 visitors in 24–48 hours (the range of published cases), most of whom leave within seconds. Capture them with a repo, an install command or a one-click demo, not a form.

## Scorecard

Editorial judgment, not measurement.

| Dimension | Assessment |
|---|---|
| Allocators | Ranking algorithm and anti-abuse software; human gatekeepers (moderators and flagging users) |
| Class | Earned |
| Spike or compounding | Spike: hours to two days, plus a tail from aggregators, newsletters and search |
| Impact (1–5) | 5 for developer tools, open source, infrastructure and technical write-ups; 2 for non-technical products |
| Effort (1–5) | 3: minutes to post, a full day to attend, weeks of prior participation |
| Cost | $0 |
| Time to result | Usually decided in the first hour; traffic arrives within 24–48 hours |
| Best for | Solo OSS developers, dev-tool and infrastructure startups, AI tools people can run, hardware with a real demo, research with code |
| Poor fit | Waitlists, landing pages, courses, newsletters, non-technical consumer apps, anything gated behind a sales call |

## How it really works

As of Nov 2026. HN publishes its rules but not its software, so every mechanism below is an official page, a dated moderator statement, a dated third-party analysis, or labelled inference.

### Where a post travels

- Every submission appears on `/newest`. A Show HN also appears on `/shownew`, and "once it clears a small points threshold, it will appear on the show page in the top bar" ([Show HN guidelines](https://news.ycombinator.com/showhn.html)).
- Enough early votes relative to age lift it to the front page. In a two-week 2020 crawl of 13,159 posts, a post needed on average 5.22 votes within 27.1 minutes to get there, never fewer than three, and 8.15% of all posts held a front-page slot for an hour or more ([Dan Ankle](https://www.ankle.io/posts/hacker-news-analysis/)). The sample is small and old; use it for order of magnitude only.
- **Launch HN** is a separate, curated format for Y Combinator startups only, one per company, which the software places on the front page ([Launch HN instructions](https://news.ycombinator.com/yli.html)). Its writing advice is the best official guide for everyone else, and the page says so: "If you're not a YC startup, the above doesn't apply, but you should still follow the advice below."

### What qualifies as a Show HN

Wording from the [Show HN guidelines](https://news.ycombinator.com/showhn.html), read 2026-11-28.

| Topic | Official wording |
|---|---|
| Purpose | "Show HN is for something you've made that other people can play with." |
| On topic | "things people can run on their computers or hold in their hands. For hardware, you can post a video or detailed article. For books, a sample chapter is ok." |
| Off topic | "blog posts, sign-up pages, newsletters, lists, and other reading material", and "Don't post landing pages or fundraisers." |
| Substance | "The project should be non-trivial. Don't post quickly-generated one-offs; anybody can do that now." |
| Ownership | "something you've worked on personally and which you're around to discuss" |
| Polish | "A Show HN needn't be complicated or look slick. The community is comfortable with work that's at an early stage." |
| Friction | "make it easy for users to try your thing out, ideally without barriers such as signups or emails" |
| Updates | "New features and upgrades ('Foo 1.3.1 is out') generally aren't substantive enough to be Show HNs. A major overhaul is probably ok." |
| Votes | "Please don't ask friends to upvote or comment. That's not ok on HN." |

Reading material (a paper, a post-mortem, a benchmark write-up) goes in as a normal submission under its original title; the [Guidelines](https://news.ycombinator.com/newsguidelines.html) say "please use the original title, unless it is misleading or linkbait; don't editorialize."

### What changed in 2026

1. **Show HN is closed to low-history accounts.** After a flood of AI-built projects, moderator dang wrote in March 2026: "We're going to at least restrict Show HNs for a while" ([comment](https://news.ycombinator.com/item?id=47300772)). Blocked accounts see [/showlim](https://news.ycombinator.com/showlim): "We're temporarily restricting Show HNs because of a massive influx, mostly by users who aren't yet familiar with the site or its culture... Take some time to get to know the community, become a good contributor, and then it will be fine to post an occasional Show HN." It is "what many accounts without much HN history now see" ([dang, Apr 2026](https://news.ycombinator.com/item?id=47866332)). The threshold is unpublished on purpose: "It's vague, I know, but that's because we want people to be genuine community members, which is not a checklist process" ([dang, Mar 2026](https://news.ycombinator.com/item?id=47389960)). It was still in force in October 2026: "we got flooded, and still are, with Show HNs from new accounts" ([dang](https://news.ycombinator.com/item?id=49938039)), and the page was live on 2026-11-28.
2. **Generated text is banned.** The [Guidelines](https://news.ycombinator.com/newsguidelines.html) now say "Please don't put generated text in HN posts. Write your text yourself... please don't automate posting" and, for comments, "Don't post generated text or AI-edited text. HN is for conversation between humans" (the March 2026 change drew [4,229 points](https://news.ycombinator.com/item?id=47340079)). dang's Show HN tips, edited 2026-03-28: "Write your text by hand. Don't use an LLM to generate any of it (not even a tiny bit, including to edit or spruce it up)" ([tips](https://news.ycombinator.com/item?id=22336638)). Moderators also run an experimental filter for LLM-generated posts that can kill a submission and, by their own account, "doesn't work particularly reliably" on some kinds of post ([tomhow, Apr 2026](https://news.ycombinator.com/item?id=47907069)). Using AI to build the product is not banned; AI-written posts and comments are.
3. **Volume.** Show HN posts peaked at 6,229 in February 2026, fell to 2,643 in May after the restriction and were back at 4,254 in October; the share reaching 50 points moved from 2.2% in February to 3.7–3.8% in April–May ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news)). The mood is captured by "Is Show HN dead? No, but it's drowning" ([Arthur Cnops](https://www.arthurcnops.blog/death-of-show-hn/), Feb 2026, 522 points on HN).

### Ranking

- Official description: "The basic algorithm divides points by a power of the time since a story was submitted... Other factors affecting rank include user flags, anti-abuse software, software which demotes overheated discussions, account or site weighting, and moderator action", and "You can't derive rank from votes and time alone" ([FAQ](https://news.ycombinator.com/newsfaq.html)).
- Historical formula, from the old open-source Arc code as analysed by [Ken Shirriff in 2013](http://www.righto.com/2013/11/how-hacker-news-ranking-really-works.html): rank ≈ (points − 1)^0.8 ÷ (age in hours + 2)^1.8 × penalty factors. He found about 20% of front-page stories carried a penalty, including a "controversy" penalty for stories with more comments than upvotes once they had at least 40 comments. Treat the constants as history. The shape still fits the FAQ: early velocity counts, age always wins.
- Karma does not help: "Do posts by users with more karma rank higher? No." ([FAQ](https://news.ycombinator.com/newsfaq.html)).
- Text-only posts start behind. The historical code multiplied no-URL posts by 0.4, dang said in 2018 that "submissions posted without a link in the URL field get penalized" ([comment](https://news.ycombinator.com/item?id=17639005)), and in 2026 data text-only Show HNs reached 50 points 1.3% of the time against 3.4% for GitHub links and 2.7% for other sites ([The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news); a correlation).
- The "overheated discussions" software is the flamewar detector. In 2025 a 242-point thread "fell in rank because it set off a software penalty called the flamewar detector. We haven't taken any moderator action" ([dang](https://news.ycombinator.com/item?id=43173875)).

### Flags, kills and vouching

Stories have no downvote; flags do that job. `[flagged]` means "Users flagged the post as breaking the guidelines or otherwise not belonging on HN", `[dead]` means "killed by software, user flags, or moderators", and users above a small karma threshold can vouch for a dead post ([FAQ](https://news.ycombinator.com/newsfaq.html)). A post that reads as marketing can therefore be flagged off the front page while it is still gaining upvotes (inference).

### The voting-ring detector

- It exists, it is automatic and it ignores content. In March 2026 dang explained that a story about a YC company "set off HN's voting ring detector. (Whether there was a voting ring or not, I don't know - that software isn't perfect. It has held up well over the years though.)" and added: "We've spent hundreds of hours working on this over the years" ([comment](https://news.ycombinator.com/item?id=47458276)). It is "a software penalty that has nothing to do with the content of a story", and "we don't publish how HN's voting ring detector works. If we did, it would quickly stop working" ([comment](https://news.ycombinator.com/item?id=47458525)).
- The written rule: "Don't solicit upvotes, comments, or submissions" ([Guidelines](https://news.ycombinator.com/newsguidelines.html)). "Can I ask people to upvote my submission? No... We penalize or ban submissions, accounts, and sites that break this rule." Asking for comments is banned "for the same reason", and "Some votes are dropped by anti-abuse software" ([FAQ](https://news.ycombinator.com/newsfaq.html)).
- Enforcement is real. After a maker told a Discord server to upvote, moderator tomhow wrote: "We've killed all the green accounts that voted and commented on this... We've also killed the post" ([Nov 2025](https://news.ycombinator.com/item?id=45842997)). On another Show HN: "Please don't register new accounts just to upvote and post empty/positive comments... we have to ban the accounts" ([Nov 2025](https://news.ycombinator.com/item?id=46090767)). Green usernames mark new accounts, so readers spot this before moderators do.
- The innocent version also breaks the rules. dang describes "the submitter-passed-a-link-to-friends kind of upvoting and booster comments", where "people usually don't know they are breaking HN's rules" ([Apr 2026](https://news.ycombinator.com/item?id=47681687)). The Launch HN page calls booster comments "the worst mistake you can make on HN" ([instructions](https://news.ycombinator.com/yli.html)).
- False positives happen (see the first quote), so even a casual "we're on HN" in the team chat can sink a post that would have succeeded alone. What trips the detector is unpublished; theories about direct links, IP addresses or account age are (unverified). Do not design around them.

### Moderators, the second-chance pool and repost invites

- Moderators (dang and tomhow in 2026) fix titles, move text, merge duplicates and add or remove "Show HN". The contact is hn@ycombinator.com; the Guidelines ask you to email rather than post about moderation.
- **Second-chance pool.** "Moderators and a small number of reviewers go through old submissions looking for articles that are in the spirit of the site... These get put into a hopper from which software randomly picks one every so often and lobs it randomly onto the lower part of the front page. If it interests the community, it gets upvoted and discussed; if not, it falls off" ([dang, 2021](https://news.ycombinator.com/item?id=26998308); the lists are public at [/pool](https://news.ycombinator.com/pool) and [/invited](https://news.ycombinator.com/invited)). You may nominate your own post by email: "It's fine if it's your own article, but we like it better when it's just something you ran across."
- Moderators say they do this for good Show HNs: "if we think the community may find it interesting, we'll put it in the second chance pool... which guarantees it a bit of front page time" ([tomhow, Nov 2025](https://news.ycombinator.com/item?id=45842997)).
- **Repost invites.** Moderators email submitters of overlooked posts and invite a repost that goes into the pool, which is why dang's tips say to put an email address in your profile. In one case the invite was conditional on removing a barrier: "if you'd be willing to open it up for people to try out" ([dang, 2023](https://news.ycombinator.com/item?id=37795065)).
- Capacity caveat: the tips now open with "we can't respond to emails about this any more because there are far too many of them" ([edit of 2026-03-28](https://news.ycombinator.com/item?id=22336638)). Send one short email if you have a case; do not expect a reply.

### Reposts and repeat Show HNs

- "If a story has not had significant attention in the last year or so, a small number of reposts is ok. Otherwise we bury reposts as duplicates. Please don't delete and repost the same story" ([FAQ](https://news.ycombinator.com/newsfaq.html)).
- "When a link has had significant discussion in the last year, the software will normally redirect the submitter to the previous thread" ([dang, 2024](https://news.ycombinator.com/item?id=39004421)).
- New versions: "You can post a new release as a Show HN only if the new version is significantly different... If you do repost, add a comment linking to the previous Show HN and explaining what is different from last time. This should probably only happen once or twice a year—more starts to be excessive" ([dang's tips](https://news.ycombinator.com/item?id=22336638)).

## Before you post

- [ ] **Account.** One personal account with real history, an email address in the profile and a username that is not your company or project: "It creates a feeling of using HN for promotion and of not really participating as a person" ([dang's tips](https://news.ycombinator.com/item?id=22336638)).
- [ ] **Something to try.** A stranger gets value in about a minute with no signup, confirmation email or call. OSS: one install command and a working example. SaaS: a live demo, sandbox or guest mode. Hardware: a plain video; "what works best is raw and direct, with zero production values" ([dang, Oct 2026](https://news.ycombinator.com/item?id=49938039)). Book: a sample chapter. See [launch readiness](../../02-pre-launch/01-launch-readiness-and-time-to-value.md).
- [ ] **Link target.** The repo or the working product, not a marketing homepage. See [GitHub repo and README](../../03-assets/03-github-repo-and-readme.md).
- [ ] **Honest commercial terms.** "Make your pricing transparent. If it isn't, HN readers will complain", and no bait-and-switch such as a surprise onboarding call ([Launch HN instructions](https://news.ycombinator.com/yli.html)).
- [ ] **Text written by you.** Backstory, one clear sentence on what it does, what is different, technical detail, known gaps, how you make or plan to make money, an open invitation for feedback.
- [ ] **Title.** At most 80 characters (the cap stated for Launch HN), plain and factual. The Guidelines ban "uppercase or exclamation points, or saying how great an article is".
- [ ] **Mobile.** About half of HN visitors arrive on phones (51.8% in [Vincent Schmalbach's](https://www.vincentschmalbach.com/analyzing-a-year-of-hacker-news-traffic/) year of data; roughly 50:50 in [Marco Maier's](https://marcotm.com/articles/stats-of-being-on-the-hacker-news-front-page/)).
- [ ] **Load and cost.** Cache or statically serve the landing page, rate-limit the demo, cap spend on metered APIs, and have someone watching errors. Expect tens of visitors a minute, not thousands (see metrics below).
- [ ] **Silence.** Tell team, investors, users and community in writing: do not upvote, do not comment, do not share the link with a request.
- [ ] **A free day.** Six or more uninterrupted hours after posting.

### Choose when to post: what the data says

| Study | Data | Outcome measured | Best slot found |
|---|---|---|---|
| [The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) (live page, data to 25 Nov 2026) | 49,635 Show HN posts over 365 days | Share reaching 50+ points | 12 PM US Eastern: 4.1% against 2.9% overall; 1 PM 3.5%; 7–8 PM 3.6–3.7%; worst 3 AM, 1.7%. Sunday 3.3%, Saturday 3.2%, Wednesday 2.6% |
| [Syften](https://syften.com/blog/best-time-to-post-on-hacker-news/) (23 Oct 2026) | 216,816 submissions, 26,422 of them Show HN, 4 Mar–8 Oct 2026 | Average replies | All posts: 15:00–16:00 UTC (11.79 against 6.88 in the weakest hour, 07:00–08:00 UTC); Sunday. Show HN: 00:00–01:00 UTC (4.27) and 16:00–17:00 UTC (3.82); Thursday 3.41 and Sunday 3.40 against Tuesday 2.66 |
| [Dan Ankle](https://www.ankle.io/posts/hacker-news-analysis/) (Sep 2020) | 13,159 posts over two weeks | An hour or more on the front page | 06:00–12:00 UTC (US night) and weekends; for a US audience, 16:00 UTC or midnight UTC |
| [HN user analysis](https://news.ycombinator.com/item?id=44569046) (Jul 2025) | About 23,000 posts from June 2025 | Average votes and comments | Sunday, midnight to 1 AM Pacific |
| [Kraishan, arXiv 2511.04453](https://arxiv.org/abs/2511.04453) (Nov 2025) | 138 AI-tool repository launches, 2024–2025 | GitHub stars gained | Timing is a "key factor"; the Show HN tag "shows no statistical advantage after controlling for other factors" |

How to read it:

- **Agreement.** Both 2026 datasets favour US midday (12–1 PM Eastern, about 16:00–17:00 UTC in summer) and the early US evening (7–9 PM Eastern, about 00:00 UTC). All four timing studies give Sunday a small edge; Saturday is mixed. Tuesday is the most crowded day (9,069 Show HNs in the Growth List year) and the weakest for replies in Syften's data.
- **Conflict.** The 2020 and 2025 analyses recommend posting during the US night for lower competition. Both 2026 datasets rank those hours worst. The older studies cover two weeks and one month and predate the 2026 flood and restriction, so weight the 2026 data.
- **Size.** The best hour beats the average by about one percentage point. These are correlations: a slot may simply attract better posts. Syften's own advice is to "choose a day when you can be present for the discussion."
- **Default (inference).** Post between 11:30 and 13:00 US Eastern on a day you can stay until evening. Choose Sunday for a side project if you can attend; choose Tuesday to Thursday if weekday working readers matter more than slightly better odds.

## Playbook

1. **T-60 or earlier: earn the right to post.** Use the account for its purpose: read, comment where you know something, submit other people's good links. The [Guidelines](https://news.ycombinator.com/newsguidelines.html) allow posting "your own stuff part of the time, but the primary use of the site should be for curiosity." If submitting ever shows you `/showlim`, the only fix is more genuine history. Do not borrow an account or ask someone to submit for you; soliciting submissions is banned too.
2. **T-14: make it tryable.** Remove the signup wall at least for launch day; the Launch HN page says "Remove signup barriers, at least for launch day—you'll get more and better feedback."
3. **T-7: write the title and text by hand.** Use the skeleton below and the full [Show HN post template](../../11-templates/show-hn-post.md). Read it aloud; cut anything that sounds like your homepage.
4. **T-2: prepare for load and questions.** Run the checklist above. Draft honest answers to the obvious questions (why not the incumbent, licence, pricing, privacy, what breaks).
5. **T0: submit.** Title starts with "Show HN:". URL field: the repo or product. Text field: your write-up.
6. **T0 + 5 minutes: check the thread.** "Your text should show up at the top of the Show HN submission, but if for some reason it doesn't, add it as a first comment to the thread" ([dang's tips](https://news.ycombinator.com/item?id=22336638)). Open the link logged out. Do not circulate the thread URL while the post is being ranked (inference from the detector's false positives).
7. **T0 to T0 + 6 hours: stay in the thread.** Answer every substantive comment yourself, in your own words (see "After you post").
8. **If it stalls: leave it.** Do not delete, do not resubmit that day and do not plead in the thread. The [Guidelines](https://news.ycombinator.com/newsguidelines.html): "Please don't delete and repost."
9. **T+1 to T+3: follow through.** Ship fixes commenters asked for and reply saying so; threads accept comments for two weeks ([FAQ](https://news.ycombinator.com/newsfaq.html)). Only now cite the result elsewhere (the Amplify step in the [launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md)).
10. **T+7 onward: a second attempt, if deserved.** If the post got no significant attention, a small number of reposts is allowed. Change what was weak first (title, link target, text, slot). Alternatively email hn@ycombinator.com once, with the item link and one line on why it suits HN.
11. **Later: return only with something new.** A significantly different version, at most once or twice a year, with a comment linking the earlier thread. In between, substantive engineering write-ups go in as normal submissions. See [relaunching](../../05-launch-execution/05-relaunching-and-continuous-launching.md).

## Copy and format examples

Flakehound is this knowledge base's **fictional** running example. Use the structure, never the wording: HN requires text you wrote yourself.

| Title | Verdict |
|---|---|
| `Show HN: Flakehound – find, reproduce and explain flaky tests (Rust CLI)` | Good: name, plain function, one technical fact, 72 characters |
| `Show HN: Flakehound – The #1 AI-Powered Test Reliability Platform!` | Bad: superlative, hype, exclamation mark |
| `Show HN: Flakehound 1.3.1 is out` | Not a Show HN: an incremental upgrade |
| `Show HN: Join the Flakehound Cloud waitlist` | Not a Show HN: a sign-up page with nothing to try |

Text skeleton, following the template on the [Launch HN page](https://news.ycombinator.com/yli.html):

```text
Hi HN, I'm <name>. Flakehound is <one plain sentence that does not repeat the title>.

<The problem: where you met it, why it is hard, why it matters.>

<Backstory: how you came to build this.>

<How it works, with technical detail and trade-offs. What is different from <named alternatives>.>

<What is rough or missing. Licence. How you make or plan to make money.>

<The one-line way to try it. Links to earlier HN threads, if any.>

<A real question you want answered.>
```

Rules from the same page: "Don't repeat your title in your text", "Don't make lists of features. Work those details into your text", "Don't use single-sentence paragraphs. They read like sales letters", "Don't use superlatives (fastest, biggest, first, best). Modest language is stronger."

## After you post

- **Reply while comments arrive.** "Take breaks, but don't leave the thread for long without answering. The hivemind gets cranky without attention, and your post will fall down the page faster" ([Launch HN instructions](https://news.ycombinator.com/yli.html)).
- **Agree first, then answer.** "Respond to objections by first finding something to agree with", "act like the critics are doing you a favor", and "You never have to convince a critic—your goal is to win over the large silent audience."
- **Give detail.** "Be generous with details about your technology, problem, and market." Do not greet commenters by username, and avoid insider chat with friends or other founders.
- **Expect early negativity.** "Needlessly negative comments tend to show up first in a thread, while positive responses emerge over time" ([dang, Jun 2026](https://news.ycombinator.com/item?id=48739295)).
- **Fewer, fuller replies.** Skip one-line thank-yous. The historical controversy penalty keyed on comments outnumbering votes, and "software which demotes overheated discussions" is still in the FAQ (inference).
- **Never discuss votes or flags in the thread.** If the post is flagged or dead and you believe it is a mistake, email the moderators.
- **Capture.** Above the fold of the page you linked: what it is, the install line or demo, then one optional owned channel (release watch, newsletter or community). See [converting spikes into compounding assets](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md).

## Metrics and realistic expectations

| Metric | Typical | Strong | Source |
|---|---|---|---|
| Points | Median Show HN: 2 | 50+ (2.9%), 100+ (1.6%), 154+ (top 1%) | [The Growth List](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) |
| Replies | 62.3% of Show HNs get none; average 3.00 | 10 or more | [Syften](https://syften.com/blog/best-time-to-post-on-hacker-news/) |
| GitHub stars | No data for posts that sink | Average +121 in 24 hours, +189 in 48 hours, +289 in a week across 138 AI-tool repositories with HN exposure | [Kraishan](https://arxiv.org/abs/2511.04453) |

Published traffic reports, all from posts that worked (survivorship bias):

| Case | Position | Result |
|---|---|---|
| [Marco Maier](https://marcotm.com/articles/stats-of-being-on-the-hacker-news-front-page/), Show HN, Mar 2023, no other traffic source | 68 points; about an hour on the front page, around #17 | 35–40 unique visitors a minute on the front page, about 10 a minute on page two; his rule of thumb is 50 a minute |
| [Vincent Schmalbach](https://www.vincentschmalbach.com/analyzing-a-year-of-hacker-news-traffic/), three blog posts, 2024 | Front page | 9.7k, 2.0k and 1.9k visitors; about 94% bounce; 15–22 seconds average visit |
| [Abdellatif](https://blog.abdellatif.io/hackernews-front-page-26-hours-traffic), blog post, Oct 2025 | 26 hours on the front page, as high as #2 | 838 GitHub stars, 187 self-serve customers, 8 demo requests; 1,298 visitors reached the product site |
| [HN commenter](https://news.ycombinator.com/item?id=41808941), Oct 2024 | Front page, not #1 | "30k unique visitors" |

What to expect:

- **The most likely outcome is nothing**: a handful of points and visits. Plan the launch so HN is one Ignite channel, not the only one ([channel map](../00-channel-map-and-prioritization.md)).
- **If it lands**: about 1,000–3,000 visitors for a short front-page stay, 10,000–30,000 for a long one (inference from the cases above). Marco Maier's visitor count nearly doubled in the following days through feeds and aggregators.
- **Server load is modest.** Fifty visitors a minute is trivial for a cached page. A 512 MB VPS survived 50–100 requests a second in a [2014 thread](https://news.ycombinator.com/item?id=8107658). Dynamic demos and metered APIs are what break or cost money.
- **Analytics undercount** this audience because of script blockers; check server logs ([analytics and attribution](../../08-measurement/02-analytics-attribution-and-tooling.md)).
- **Conversion varies wildly.** Readers skim; a repo star or a copy-paste install converts, a signup form mostly does not (heuristic). The Abdellatif result is exceptional.

## Mistakes that kill it

1. Asking anyone to upvote or comment, or letting colleagues and fans do it unasked.
2. Posting from a new, thin or brand-named account.
3. Linking a landing page, waitlist or signup wall.
4. Text or replies written or polished by an LLM.
5. Marketing voice: superlatives, feature lists, "we're excited to announce".
6. Posting and leaving.
7. Arguing with critics, or complaining about votes, flags or moderators in the thread.
8. Deleting and reposting, or reposting daily.
9. Calling a minor release, a blog post or a list a Show HN.
10. Hiding pricing or springing a sales call.
11. Timing the post to a press embargo instead of to your own availability.

## Advanced / Tier M–L tactics

- **YC startups:** apply for a Launch HN through the [official process](https://news.ycombinator.com/yli.html); you get one, so spend it when the product can be tried.
- **Companies:** a founder or engineer posts from a personal account. Co-makers may answer questions under their own names and state their role; none may post praise. Send the written "do not upvote, do not comment" notice to staff and investors before posting.
- **Press and other channels:** "Don't coordinate your HN launch with other events, e.g. press articles. It does no good and is a pain... If you've granted a press exclusive, wait till you're free and do HN then" ([Launch HN instructions](https://news.ycombinator.com/yli.html)). Put HN and [Product Hunt](product-hunt.md) on different days; each needs your full attention (inference).
- **Compounding use:** substantive engineering posts are legitimate repeat entries, and two of the four traffic cases above were blog posts, not Show HNs.
- **Funding signal (O5):** "Some startups get funded by YC after a successful Show HN" ([Launch HN instructions](https://news.ycombinator.com/yli.html)), and when dang asks a Show HN author to email him, "it's probably that I want to ask if they've considered applying to YC" ([2023](https://news.ycombinator.com/item?id=34886575)). See [accelerators and programs](../../07-monetization-and-funding/04-accelerators-programs-and-credits.md).

## Related

- [Show HN post template](../../11-templates/show-hn-post.md)
- [Product Hunt](product-hunt.md) · [Reddit](reddit.md) · [Lobsters and tech aggregators](lobsters-and-tech-aggregators.md)
- [Channel map and prioritization](../00-channel-map-and-prioritization.md)
- [GitHub discovery and trending](../developer-ecosystem/github-discovery-and-trending.md)
- [Launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md) · [Crisis and failure recovery](../../05-launch-execution/04-crisis-and-failure-recovery.md)
- [Supporter and relationship mobilization](../../02-pre-launch/04-supporter-and-relationship-mobilization.md) (HN is the channel where supporters must stay silent)
- [Ethics, legal and platform rules](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [Scenario: solo developer open-source tool](../../09-scenarios/01-solo-developer-open-source-tool.md)

## Sources

Official pages (read 2026-11-28):

- [Hacker News Guidelines](https://news.ycombinator.com/newsguidelines.html) — title rules, promotion limit, generated-text ban, no soliciting, no delete-and-repost
- [Show HN Guidelines](https://news.ycombinator.com/showhn.html) — what qualifies, `/shownew` and `/show`, no asking friends
- [Hacker News FAQ](https://news.ycombinator.com/newsfaq.html) — ranking factors, karma, flags, dead and vouch, reposts, vote and comment solicitation, two-week comment window
- [Launch HN Instructions](https://news.ycombinator.com/yli.html) — writing template, comment conduct, booster comments, 80-character title, press coordination
- [Update re Show HNs (/showlim)](https://news.ycombinator.com/showlim) — the 2026 Show HN restriction notice
- [Second-chance pool list](https://news.ycombinator.com/pool) and [invited reposts](https://news.ycombinator.com/invited) — public lists named in dang's explanation

Moderator statements:

- [dang: tips for Show HN (2020, edited 2026-03-28)](https://news.ycombinator.com/item?id=22336638) — hand-written text, text placement, usernames, profile email, booster comments, repeat Show HNs, email capacity
- [dang: Show HN: Second-Chance Pool (2021)](https://news.ycombinator.com/item?id=26998308) — how the pool works and how to nominate
- [dang: reposts are fine after a year or so (2024)](https://news.ycombinator.com/item?id=39004421) — duplicate redirect
- [dang: "We're going to at least restrict Show HNs for a while" (Mar 2026)](https://news.ycombinator.com/item?id=47300772) — start of the restriction
- [dang on /showlim: "It's vague, I know" (Mar 2026)](https://news.ycombinator.com/item?id=47389960) — no published threshold
- [dang: what low-history accounts now see (Apr 2026)](https://news.ycombinator.com/item?id=47866332) — scope of the restriction
- [dang: barriers still in place; raw video advice (Oct 2026)](https://news.ycombinator.com/item?id=49938039) — restriction still active
- [dang: voting ring detector fired on a story (Mar 2026)](https://news.ycombinator.com/item?id=47458276) and [why it is not published](https://news.ycombinator.com/item?id=47458525) — detector exists, is automatic and imperfect
- [tomhow: green accounts and post killed after a Discord vote request (Nov 2025)](https://news.ycombinator.com/item?id=45842997) — enforcement; second-chance pool for Show HNs
- [tomhow: new accounts posting praise get banned (Nov 2025)](https://news.ycombinator.com/item?id=46090767) — booster comments
- [dang: friends-upvoting still breaks the rules (Apr 2026)](https://news.ycombinator.com/item?id=47681687) — unintentional violations
- [tomhow: experimental LLM-content filter (Apr 2026)](https://news.ycombinator.com/item?id=47907069) — automated kills and misfires
- [dang: flamewar detector (Feb 2025)](https://news.ycombinator.com/item?id=43173875) — overheated-discussion penalty
- [dang: posts without a URL get penalized (2018)](https://news.ycombinator.com/item?id=17639005) — text-post penalty
- [dang: conditional repost invite (2023)](https://news.ycombinator.com/item?id=37795065) — invites and barriers
- [dang: Show HN authors and YC (2023)](https://news.ycombinator.com/item?id=34886575) — funding signal
- [dang: negative comments arrive first (Jun 2026)](https://news.ycombinator.com/item?id=48739295) — thread dynamics
- [HN thread: Don't post generated/AI-edited comments (Mar 2026)](https://news.ycombinator.com/item?id=47340079) — guideline change and its reception

Data and analyses:

- [The Growth List: Best time to post on Hacker News](https://www.thegrowthlist.co/launch/best-time-to-post-on-hacker-news) — 49,635 Show HN posts: base rates, hours, days, link type, monthly volume
- [Syften: Best Time to Post on Hacker News](https://syften.com/blog/best-time-to-post-on-hacker-news/) — 216,816 submissions: replies by hour, day and type
- [Dan Ankle: I tracked and analyzed 13,159 Hacker News posts](https://www.ankle.io/posts/hacker-news-analysis/) — 2020 front-page hit rate, votes and minutes to reach it
- [When to Post on HN: Analyzed 23k posts (June 2025)](https://news.ycombinator.com/item?id=44569046) — the contrarian US-night result
- [Kraishan: Launch-Day Diffusion (arXiv 2511.04453)](https://arxiv.org/abs/2511.04453) — GitHub star gains after HN exposure
- [Ken Shirriff: How Hacker News ranking really works (2013)](http://www.righto.com/2013/11/how-hacker-news-ranking-really-works.html) — historical formula and penalties
- [Arthur Cnops: Is Show HN Dead? No, But It's Drowning](https://www.arthurcnops.blog/death-of-show-hn/) — 2026 volume and attention squeeze
- [Marco Maier: Stats of being on the Hacker News front page](https://marcotm.com/articles/stats-of-being-on-the-hacker-news-front-page/) — visitors per minute, devices, long tail
- [Vincent Schmalbach: Analyzing a Year of Hacker News Traffic](https://www.vincentschmalbach.com/analyzing-a-year-of-hacker-news-traffic/) — visitors, bounce, devices
- [Abdellatif: Hacker News Front Page: what 26 hours of traffic got us](https://blog.abdellatif.io/hackernews-front-page-26-hours-traffic) — stars and customers from a long run
- [HN thread: How much traffic does a #1 spot on HN typically bring? (2024)](https://news.ycombinator.com/item?id=41808941) — user-reported visitor counts
- [Ask HN: How much traffic to expect if your project hits HN front page? (2014)](https://news.ycombinator.com/item?id=8107658) — server load anecdote
