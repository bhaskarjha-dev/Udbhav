# Developer Blogging Platforms

> **Phase:** P1–P4 · **Outcomes:** O1, O7, O10 · **Tiers:** S / M / L · **Last researched:** 2026-11-28

## TL;DR

- Publish every post on your own domain first and treat every other platform as a copy that points home. Platforms change terms: Hashnode moved custom domains behind a paid plan in June 2026, and freeCodeCamp itself left Medium for a self-hosted site in 2019.
- A canonical tag is a hint, not a guarantee. Google says canonical preference "is a hint, not a rule" and that the canonical element "is not recommended for those who want to avoid duplication by syndication partners"; the copy on a stronger domain can still outrank you. Publish at home first, let it get indexed, then syndicate.
- Open platforms that accept a canonical URL: DEV, Hashnode, Medium and HackerNoon (personal sites only, reviewed by editors). Substack has no canonical setting according to user reports, so send Substack readers a summary and a link.
- Edited publications want originals. freeCodeCamp says "No Cross-Posting, Please", Smashing Magazine wants work you have not "published elsewhere", and DZone gives originals priority while quoting review times of "approximately 30 business days". Write something new for them; do not recycle the launch post.
- Promotion rules are strict everywhere. DEV's terms ban content "designed primarily for the purposes of promotion or creating backlinks", HackerNoon caps brand links at one per 300 words, DZone rejects "links to paid tools, products, or services", and freeCodeCamp allows "a one-sentence call-to-action" at the end.
- AI-written text is rejected by freeCodeCamp and DZone and filtered or down-ranked elsewhere. Write it yourself.
- Expect small, slow, compounding returns: search traffic, AI-assistant citations and credibility, not a launch-day spike (heuristic).

## Scorecard

*Editorial judgment*, not measurement.

| Option | Allocators | Class | Spike or compounding | Impact (1–5) | Effort (1–5) | Cost | Time to result | Best for | Poor fit |
|---|---|---|---|---|---|---|---|---|---|
| Own blog on your domain | Search ranking, AI answer engines, owned audience | Owned | Compounding | 5 | 3 | Domain plus hosting, often under US$50 a year | Weeks to months | Everyone | Nobody |
| Open cross-post platforms (DEV, Hashnode, Medium) | Platform feeds, tag followers, search | Borrowed | Small spike, then long tail | 2–3 | 1 per post | Free | Hours to days | Tutorials, lessons learned, Tier S reach | Pure announcements |
| Edited publications (HackerNoon, DZone, freeCodeCamp, InfoQ, Smashing) | Human gatekeepers, then their audience and search | Earned | Compounding | 3–4 | 4 | Free; some pay you | 3 business days to 6 weeks or more | Original tutorials and experience reports | Product pitches |
| Aggregators (daily.dev) | Ranking algorithm, human review | Borrowed | Spike | 2 | 2 | Free; verified company squads are paid | Up to 30 days to be listed | Established publications | New personal or company blogs as sources |

## How it really works

Everything here is "as of Nov 2026". dev.to, help.medium.com, support.substack.com and towardsdatascience.com refused our automated fetch on 2026-11-28, so their rules are taken from alternative primary sources where one exists (for DEV, the open-source Forem code it runs on) and are otherwise marked (unverified).

### Why your own domain comes first

- **You keep the asset.** Search rankings, inbound links and AI-assistant citations accrue to the domain that hosts the canonical copy. That is the Compound stage of the cascade; see [seo-and-content-marketing.md](../amplification/seo-and-content-marketing.md) and [ai-and-llm-discovery.md](ai-and-llm-discovery.md).
- **Platforms change the deal.** Hashnode's June 2026 changelog moved custom domains, the API and headless mode into Hashnode Pro; publications that already had them "are grandfathered" ([Hashnode changelog](https://hashnode.com/changelog/2026-06-11-introducing-hashnode-pro)). freeCodeCamp wrote that "Medium was a convenient tool for blogging, but the community has outgrown it" when it moved to a self-hosted site ([freeCodeCamp forum](https://forum.freecodecamp.org/t/how-we-can-submit-an-article-to-fcc/337794)).
- **Hacker News wants the source.** Its guidelines say "Please submit the original source" ([HN guidelines](https://news.ycombinator.com/newsguidelines.html)), so the link you submit should be your own page, not a syndicated copy.
- **Capture only works at home.** Your site can carry the install command, the email signup and analytics; a platform copy cannot ([email-and-owned-audience.md](../amplification/email-and-owned-audience.md)).

Minimum viable setup (Tier S): a static site or hosted blog on a domain you control, an RSS or Atom feed, a self-referencing canonical tag on every post, and an email signup. A free Hashnode blog lives "on your own hashnode.dev address" ([Hashnode](https://hashnode.com/)), which is not your domain.

### What a canonical tag does and does not do

- Google lists `rel="canonical"` as "a strong signal that the specified URL should become canonical" ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls)).
- But "Google may choose a different page as canonical than you do"; "indicating a canonical preference is a hint, not a rule" ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/canonicalization)).
- For syndication specifically: "The canonical link element is not recommended for those who want to avoid duplication by syndication partners, because the pages are often very different. The most effective solution is for partners to block indexing of your content" ([Google Search Central](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting)). The developer platforms below do not offer you a noindex switch (unverified), so a cross-domain canonical is the best available tool, not a guarantee.

Practical consequence (inference): publish at home, wait until your page is indexed, then syndicate with the canonical set; accept that a copy on a large platform may sometimes rank above you, and decide per post whether the extra readers are worth it.

### Rules by platform

| Platform | Canonical to your site | Rules that matter | Review and timing | Use it for |
|---|---|---|---|---|
| DEV (dev.to) | Yes: a `canonical_url` line in the post front matter, or RSS import with the source marked canonical (per search results; dev.to refused our fetch, unverified first-hand). RSS imports are managed on a Feed Imports dashboard ([Forem source](https://github.com/forem/forem/blob/main/config/locales/views/settings/en.yml)). | "Users must make a good-faith effort to share content that is on-topic, of high-quality, and is not designed primarily for the purposes of promotion or creating backlinks" ([Forem terms source](https://github.com/forem/forem/blob/main/app/views/pages/_terms_text.en.html.erb)). "Add up to four comma-separated tags per post"; "the best size for your cover image is 1000 x 420" ([Forem editor guide source](https://github.com/forem/forem/blob/main/app/views/pages/_editor_guide_text.en.html.erb)). Readers can choose how AI-disclosed content appears in their feed. | Instant; community moderation after the fact. | Full-text tutorials and lessons learned; tags are the distribution. |
| Hashnode | Yes: paste the original URL before publishing; the RSS importer "also sets the canonical URL" ([Hashnode Townhall](https://townhall.hashnode.com/increase-your-custom-blog-traffic-by-republishing-on-hashnode), a 2021 post; current importer availability unverified). Bulk Markdown import maps canonical URLs from front matter on Pro. | Free plan: one blog on a hashnode.dev address, unlimited articles, Markdown export. Custom domain, API, headless mode and scheduled publishing need Pro at "$5 a month". On Pro, "off-topic posts are excluded from automoderation removal", which implies free-plan off-topic posts can be removed ([changelog](https://hashnode.com/changelog/2026-06-11-introducing-hashnode-pro)). | Instant. | A second home for technical posts; do not make it your only home. |
| Medium | Yes: the API field `canonicalUrl` is "the original home of this content, if it was originally published elsewhere", although "the Medium API is no longer supported" ([Medium API docs](https://github.com/Medium/medium-api-docs)). The story-settings option and import tool are described in Medium's help centre ([Set a canonical link](https://help.medium.com/hc/en-us/articles/360033930293-Set-a-canonical-link); refused our fetch, unverified). | Medium's AI policy reportedly bars mostly AI-generated stories from the paywall and limits undisclosed AI writing to followers ([AI content policy](https://help.medium.com/hc/en-us/articles/22576852947223-Artificial-Intelligence-AI-content-policy); unverified). Readers may hit a paywall on member-only stories; Hashnode, a competitor, makes that its main argument against Medium ([vendor comparison](https://hashnode.com/alternatives/medium)). | Instant. | General-audience essays; weak for code-heavy posts (heuristic). |
| HackerNoon | Yes, for individuals: enter the original link in the "First seen at" box; "editors will then review to ensure that the link is the source and not promotional". Canonical links are supported only "to personal sites in good standing" and for companies in its brand programme ([republishing guide](https://help.hackernoon.com/republishing-guide)). A story from a company domain must be reposted from a branded company account ([rule 4.c.i](https://help.hackernoon.com/editing-protocal/4ci-canonical-links-to-company-domain)). | Backlink cap: "1 link to your brand's websites/profiles per 300 words", and the same ratio for personal blogs ([backlink limits](https://help.hackernoon.com/editing-protocal/4a-backlink-limits)). Writers keep ownership and may republish elsewhere. | Every story is edited by a human; "our general time to review is 3-5 business days" ([time to review](https://help.hackernoon.com/editing-protocal/1b-time-to-review)). | Reposting a strong personal-blog article with editorial polish. |
| DZone | The other way round: if you later repost a DZone article, wait "at least one week" and "include a canonical tag pointing to the DZone article as the original source". | "Original articles that have not been published elsewhere receive priority during moderation. Syndicated articles are accepted but may take longer". No promotional intent, no "excessive backlinks or UTM tracking links", no "links to paid tools, products, or services", no AI-generated writing; real name required ([submission guidelines](https://dzone.com/articles/dzones-article-submission-guidelines)). | "Current review times are approximately 30 business days." | Evergreen experience reports for an enterprise developer audience; never time-sensitive launches. |
| freeCodeCamp | No: "No Cross-Posting, Please." You may repost on your own blog with a canonical URL pointing back to freeCodeCamp, or inside a walled garden such as LinkedIn ([style guide](https://www.freecodecamp.org/news/developer-news-style-guide/)). | Apply first, linking to three articles you have written; they "only approve a small percentage" of applicants ([how to write for freeCodeCamp](https://www.freecodecamp.org/news/how-to-write-for-freecodecamp/)). "Don't submit any text written by AI." No branded accounts, no ghost writing, no guest posts or link placements; "a one-sentence call-to-action for your product at the end" is fine. | Application, then editorial review of each draft; no time stated. | A deep original tutorial in which your tool is one honest step. |
| Substack | Reported no: "Substack doesn't allow to set canonical urls on posts" ([HN comment, December 2022](https://news.ycombinator.com/item?id=34178746)); search results in November 2026 say the same (unverified, support.substack.com refused our fetch). | A custom domain reportedly costs a one-time US$50 ([Substack support](https://support.substack.com/hc/en-us/articles/360051222571-How-do-I-set-up-my-custom-domain-on-Substack); unverified). | Instant. | A newsletter that summarises and links to the canonical post; not a mirror. |
| daily.dev | Not applicable: it links out to sources. | To suggest a source "you need 250 reputation", and "company blogs and personal blogs aren't eligible"; companies use a paid Verified Company Squad that posts from RSS, individuals a free Squad ([suggest a source](https://docs.daily.dev/suggest-new-source/)). It rejects "content used primarily for self-promotion" and content "made primarily for SEO or AI visibility" ([content guidelines](https://docs.daily.dev/content-guidelines/)). | "Reviews can take up to 30 days." | Reach, once you publish through an eligible publication or run a Squad. |

### Edited publications that want originals

| Publication | What they ask for | Notes |
|---|---|---|
| [InfoQ](https://www.infoq.com/write-for-infoq/) | Propose an article about production lessons; peer-reviewed by an engineer-editor. | Claims 1.5 million monthly readers (their figure). |
| [Smashing Magazine](https://www.smashingmagazine.com/write-for-us/) | Pitch an outline; "an original piece of work for Smashing Magazine, not something you have published elsewhere". | Pays "a honorarium"; sponsored posts are a separate paid option. |
| [DigitalOcean Write for DOnations](https://www.digitalocean.com/community/pages/write-for-digitalocean) | Open-source tutorials at US$400 each. | The page still reads "Paused until 2025" in November 2026; treat as closed until it changes. |
| [Towards Data Science](https://towardsdatascience.com/submissions/) | Original data and ML articles (per search results). | Refused our fetch; unverified. |
| [The New Stack](https://thenewstack.io/contributions/) | Original contributed articles (per search results). | Page content not readable by our tool; unverified. |

Newsletter editors are a separate and often larger channel; see [developer-newsletters.md](developer-newsletters.md).

### Post types and where each belongs

Heuristics, not platform rules.

| Post type | Canonical home | Syndicate to | Notes |
|---|---|---|---|
| Launch announcement | Own blog | Newsletter summary only | Platforms treat it as promotion; use [launch-blog-post.md](../../11-templates/launch-blog-post.md). |
| "How we built it" or technical deep dive | Own blog | DEV, Hashnode, HackerNoon | The usual Hacker News submission ([hacker-news.md](../launch-platforms/hacker-news.md)). |
| Tutorial ("How to do X with Y") | Own blog, or written fresh for freeCodeCamp or DZone | DEV, Hashnode if it started at home | Best long-tail search performer (heuristic). |
| Benchmark or comparison with method | Own blog | DEV, Hashnode | Publish the data and scripts; expect scrutiny. |
| Post-mortem or lessons learned | Own blog | DEV, Medium, HackerNoon | Travels on honesty. |
| Experience report for architects | Written fresh for InfoQ or DZone | — | Original only. |

## Before you post

- [ ] The post is live on your domain with a self-referencing canonical tag, a working RSS feed entry, the install command and an email signup.
- [ ] Your page is indexed (search for its exact title) before any copy goes out.
- [ ] Code samples run; images have absolute URLs so they survive import.
- [ ] You have a per-platform note of tag limits, link limits and promotion rules from the table above.
- [ ] The call to action is one sentence at the end, and any company affiliation is disclosed.
- [ ] No text is AI-generated where the publication forbids it.

## Playbook

1. **T-60 to T-30: build the home.** Own domain, feed, signup, analytics. Publish two or three non-launch posts so the blog is not empty on launch day.
2. **T-45: apply to edited publications.** Send the freeCodeCamp author application (three writing samples) and pitch InfoQ or Smashing with an outline of an original piece. DZone's queue is about 30 business days, so submit an evergreen article now, not at launch.
3. **T0: publish the launch post at home** and submit that URL to launch platforms. Do not cross-post on T0; let the canonical page collect the links.
4. **T+3 to T+7: syndicate the technical post** (the deep dive or tutorial, not the announcement) to DEV and Hashnode with the canonical URL set, four precise tags on DEV, and a cover image at 1000 x 420.
5. **T+7 to T+14: HackerNoon repost** of your best article with the "First seen at" link from a personal account, within the one-link-per-300-words limit. Allow 3–5 business days.
6. **T+14 onward: one original tutorial per month** for an edited publication, and one technical post per release at home. Re-syndicate only posts that earned readers at home.
7. **Every post: send a short summary with a link** to your email list or Substack rather than mirroring the full text.

## Copy and format examples

DEV front matter for a syndicated post. Flakehound is the knowledge base's **fictional** running example; the `canonical_url` key is taken from search results because dev.to refused our fetch (unverified):

```yaml
---
title: "How to reproduce a flaky test locally in under a minute"
published: true
tags: testing, ci, rust, tutorial
canonical_url: https://flakehound.dev/blog/reproduce-flaky-tests
cover_image: https://flakehound.dev/img/blog/reproduce-flaky-tests-1000x420.png
---
```

Titles that travel:

- freeCodeCamp's editors, with "years of data", recommend "How to…" headlines and advise against starting with an "-ing" verb: write "How to Build X with Y", not "Building X with Y" ([style guide](https://www.freecodecamp.org/news/developer-news-style-guide/)).
- Hacker News asks for the original title "unless it is misleading or linkbait; don't editorialize", and crops a "gratuitous number or number + adjective" ([HN guidelines](https://news.ycombinator.com/newsguidelines.html)). A title that needs editing there was the wrong title.
- Name the concrete thing and the result: "We cut CI retries by 40% by quarantining flaky tests" (fictional) beats "Introducing Flakehound 1.0" (heuristic).
- Put the search phrase in the title and the first sentence; DEV's own guide asks for "a clear, descriptive post title with relevant keywords".

Closing line that passes every rule above: "I maintain Flakehound, the open-source tool used in this post; the install command is in the README." (fictional)

## After you post

- Answer every comment on each platform within a day for the first week; comment threads are where platform readers decide to click through (heuristic).
- Check the copies: view source, confirm the canonical tag points to your URL, and fix broken images.
- If a syndicated copy outranks your page for the title after two weeks, link to the original from the top of the copy and add internal links at home; if it persists, stop syndicating that kind of post (inference).
- Capture: measure signups and installs from each platform with tagged links where the platform allows them (DZone rejects UTM links), per [02-analytics-attribution-and-tooling.md](../../08-measurement/02-analytics-attribution-and-tooling.md).
- Add the post to your content inventory and reuse it in docs and newsletters ([06-launch-content-inventory.md](../../03-assets/06-launch-content-inventory.md)).

## Metrics and realistic expectations

- Track per post: views at home, search impressions, referral visits from each platform, signups and installs. Platform view counts are not comparable with each other.
- No reliable public base rates exist for views per post on these platforms; numbers quoted in "how I got 100k views" posts are survivors.
- Typical shape (heuristic): a cross-post earns a small burst over one to three days and then a thin long tail; an own-domain tutorial that ranks earns more over a year than the launch post did in its first week.
- Edited publications have real rejection rates: freeCodeCamp approves "a small percentage" of applicants, and DZone lists AI writing, promotion and duplication as rejection reasons. Plan for a no.
- Career capital (O7) is often the larger return: a body of signed technical writing is what the freeCodeCamp application, conference committees and hiring managers ask to see.

## Mistakes that kill it

1. Publishing only on a platform, with no copy on a domain you own.
2. Cross-posting on launch day, splitting links and letting the copy be indexed first.
3. Posting a teaser that says "read the rest on my blog"; DEV's terms target content made "primarily for the purposes of promotion or creating backlinks".
4. Sending the same article to freeCodeCamp, Smashing or InfoQ that already lives on your blog.
5. Mirroring full posts to Substack, where you reportedly cannot set a canonical.
6. Stuffing links: more than one per 300 words on HackerNoon, UTM links on DZone, a product link in the first paragraph on freeCodeCamp.
7. Submitting AI-written text to publications that reject it.
8. Publishing from a company account where personal accounts are required (freeCodeCamp bans branded accounts) or from a personal account where a company account is required (HackerNoon for company-domain canonicals).
9. Undisclosed paid placement; freeCodeCamp asks you to tell the editors if a company is paying you, and daily.dev bans paid promotion outright. See [03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md).

## Advanced / Tier M–L tactics

- **Paid company presence where it is the sanctioned route:** HackerNoon's business blogging programme, daily.dev Verified Company Squads and Smashing's sponsored posts exist precisely because unpaid brand promotion is filtered. Budget them under [paid-advertising-and-sponsorships.md](../amplification/paid-advertising-and-sponsorships.md) and label them as sponsored.
- **An engineering blog with named authors.** Several publications require a real person; build individual bylines, not a faceless brand.
- **A syndication calendar.** One owner, one sheet: canonical URL, date indexed, each copy's URL, canonical check, results.
- **Translate, do not duplicate.** Regional developer platforms need native-language originals; see [global-and-regional-channels.md](../international/global-and-regional-channels.md).
- **Feed the registries.** Link tutorials from your package pages and README so the post and the install path reinforce each other ([package-registries-and-marketplaces.md](package-registries-and-marketplaces.md)).

## Related

- [seo-and-content-marketing.md](../amplification/seo-and-content-marketing.md)
- [developer-newsletters.md](developer-newsletters.md)
- [ai-and-llm-discovery.md](ai-and-llm-discovery.md)
- [package-registries-and-marketplaces.md](package-registries-and-marketplaces.md)
- [github-discovery-and-trending.md](github-discovery-and-trending.md)
- [hacker-news.md](../launch-platforms/hacker-news.md)
- [linkedin.md](../social/linkedin.md)
- [email-and-owned-audience.md](../amplification/email-and-owned-audience.md)
- [launch-blog-post.md](../../11-templates/launch-blog-post.md)
- [06-launch-content-inventory.md](../../03-assets/06-launch-content-inventory.md)
- [01-converting-spikes-into-compounding-assets.md](../../06-post-launch-growth/01-converting-spikes-into-compounding-assets.md)
- [05-reputation-career-and-ecosystem-capital.md](../../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md)

## Sources

- [Google Search Central: What is URL canonicalization](https://developers.google.com/search/docs/crawling-indexing/canonicalization) — canonical is a hint, not a rule
- [Google Search Central: How to specify a canonical URL](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls) — rel="canonical" as a strong signal
- [Google Search Central: Fix canonicalization issues](https://developers.google.com/search/docs/crawling-indexing/canonicalization-troubleshooting) — syndicated content guidance
- [Hacker News Guidelines](https://news.ycombinator.com/newsguidelines.html) — original source and title rules
- [Forem source: terms text](https://github.com/forem/forem/blob/main/app/views/pages/_terms_text.en.html.erb) — DEV content policy on promotion and backlinks
- [Forem source: editor guide text](https://github.com/forem/forem/blob/main/app/views/pages/_editor_guide_text.en.html.erb) — four tags, cover image size, title advice
- [Forem source: settings locale](https://github.com/forem/forem/blob/main/config/locales/views/settings/en.yml) — Feed Imports dashboard, AI content feed preference
- [DEV Help: Writing, editing and scheduling](https://dev.to/help/writing-editing-scheduling) — canonical and RSS options (refused our fetch; unverified)
- [Hashnode changelog: Introducing Hashnode Pro](https://hashnode.com/changelog/2026-06-11-introducing-hashnode-pro) — Pro features, grandfathering, automoderation
- [Hashnode home page](https://hashnode.com/) — free plan and Pro price
- [Hashnode Townhall: Increase your custom blog traffic by republishing on Hashnode](https://townhall.hashnode.com/increase-your-custom-blog-traffic-by-republishing-on-hashnode) — original URL field, RSS importer
- [Hashnode: Medium alternative](https://hashnode.com/alternatives/medium) — vendor comparison with Medium
- [Medium API documentation](https://github.com/Medium/medium-api-docs) — `canonicalUrl` field, API no longer supported
- [Medium Help: Set a canonical link](https://help.medium.com/hc/en-us/articles/360033930293-Set-a-canonical-link) — canonical setting (refused our fetch; unverified)
- [Medium Help: Artificial Intelligence (AI) content policy](https://help.medium.com/hc/en-us/articles/22576852947223-Artificial-Intelligence-AI-content-policy) — AI rules (refused our fetch; unverified)
- [HackerNoon Help: Republishing Guide](https://help.hackernoon.com/republishing-guide) — "First seen at" canonical field and limits
- [HackerNoon Help: Time to Review](https://help.hackernoon.com/editing-protocal/1b-time-to-review) — 3–5 business days
- [HackerNoon Help: Backlink Limits](https://help.hackernoon.com/editing-protocal/4a-backlink-limits) — one link per 300 words
- [HackerNoon Help: Canonical links to company domain](https://help.hackernoon.com/editing-protocal/4ci-canonical-links-to-company-domain) — company account rule
- [DZone: Article Submission Guidelines](https://dzone.com/articles/dzones-article-submission-guidelines) — review time, original versus syndicated, promotion and AI rules
- [freeCodeCamp: Publication Style Guide](https://www.freecodecamp.org/news/developer-news-style-guide/) — no cross-posting, AI ban, self-promotion, headlines
- [freeCodeCamp: How to write for freeCodeCamp](https://www.freecodecamp.org/news/how-to-write-for-freecodecamp/) — application and acceptance rate
- [freeCodeCamp forum: How we can submit an article](https://forum.freecodecamp.org/t/how-we-can-submit-an-article-to-fcc/337794) — move from Medium to a self-hosted site
- [Hacker News comment on Substack canonical URLs](https://news.ycombinator.com/item?id=34178746) — user report, December 2022
- [Substack Support: How do I set up my custom domain](https://support.substack.com/hc/en-us/articles/360051222571-How-do-I-set-up-my-custom-domain-on-Substack) — custom domain fee (refused our fetch; unverified)
- [daily.dev docs: How to suggest a new source](https://docs.daily.dev/suggest-new-source/) — reputation, eligibility, review time
- [daily.dev docs: Content guidelines](https://docs.daily.dev/content-guidelines/) — self-promotion and paid content rules
- [InfoQ: Write for InfoQ](https://www.infoq.com/write-for-infoq/) — article proposals and peer review
- [Smashing Magazine: Write for us](https://www.smashingmagazine.com/write-for-us/) — originality and honorarium
- [DigitalOcean: Write for DOnations](https://www.digitalocean.com/community/pages/write-for-digitalocean) — payout and paused status
- [Towards Data Science: Submissions](https://towardsdatascience.com/submissions/) — submission page (refused our fetch; unverified)
- [The New Stack: Contributions](https://thenewstack.io/contributions/) — contribution page (unverified)
