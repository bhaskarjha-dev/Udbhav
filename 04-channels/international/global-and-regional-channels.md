# Global and Regional Channels

> **Phase:** P1–P4 · **Outcomes:** O1, O2, O8, O10 (O6 and O9 at Tier M–L) · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-11-28)

## TL;DR

- **Win in English first, then prepare for readers who do not use English.** Bilingual curators carry English-language spikes into other language spheres unprompted (inference). The cheapest international move is a native-reviewed README and quickstart on a product that handles Unicode, input methods and right-to-left text.
- **Each language sphere has its own aggregator, writing platform, messenger and press.** Nearest to Hacker News: Hatena Bookmark (Japan), GeekNews (Korea), V2EX (China), Habr (Russian), TabNews (Brazil), LinuxFr.org (French). The tables give language, Western equivalent and submission norm for each venue.
- **Choose one or two markets by observed pull, not population:** stars, traffic and issues already arriving in that language.
- **The messenger matters more than the message.** A native user writing in their own words beats a translated vendor announcement (heuristic). Never post where nobody can reply in the language that day.
- **Access decides feasibility before copy does:** China (firewall, phone-verified accounts, hosting filings), Russia (sanctions, blocked platforms) and local payment rails everywhere. None of this is legal advice.
- **Relay, do not blast.** Keep the single Pacific-time ignition from the [launch-day runbook](../../05-launch-execution/02-launch-day-runbook.md), then follow the sun through each market's next morning. Solo makers take one market per day.
- **Nothing here was checked online.** Before planning around a venue, open its home page, confirm posts from the past week and read its current rules.

## Scorecard

*Editorial judgment*, not measurement.

| Dimension | Assessment |
|---|---|
| Allocators | Ranking algorithms of regional aggregators and search engines (Baidu, Naver, Yandex); human gatekeepers (regional editors, curators, moderators); dark social (WeChat, KakaoTalk, LINE, Telegram and WhatsApp groups); regional AI answer engines |
| Class | Earned and Borrowed; Owned for the translated README, docs and site; Paid at Tier M–L |
| Spike or compounding | Small spikes per venue; translated docs and local-language articles compound through local search and assistants |
| Impact (1–5) | 4–5 for language-neutral products (developer tools, open source, AI models, games, hardware) where a market already shows pull; 1–2 where the product needs local content, compliance or payment you cannot supply |
| Effort (1–5) | 2 for a translated README plus one native champion; 4–5 for a full regional launch |
| Cost | Tier S: favours and volunteer translators. Tier M: paid translation review and a part-time community lead. Tier L: local entity, hosting, agency |
| Time to result | Hours to days on aggregators; weeks to months for search, word of mouth and press |
| Best for | Open-source and developer tools, AI models and tools, games, consumer apps light on text |
| Poor fit | Regulated products (finance, health), products that depend on services blocked in the target country, makers with no native-speaking ally |

## How it really works

### Five mechanisms that hold in every region

1. **Same allocators, different venues.** The seven attention allocators apply everywhere; only the names change.
2. **English spikes leak.** Curators in every language read Hacker News, GitHub Trending and X and summarise in their own: GeekNews in Korean, HelloGitHub and Ruan Yifeng's weekly in Chinese, translated articles on Habr. A GitHub star counts the same whichever country it comes from (both inference; see [github-discovery-and-trending.md](../developer-ecosystem/github-discovery-and-trending.md)).
3. **Dark social is bigger than the public venue (heuristic).** WeChat groups, KakaoTalk open chats, LINE groups, Telegram channels and WhatsApp groups carry recommendations and are closed to outsiders: you enter through a member ([discord-slack-telegram-communities.md](../social/discord-slack-telegram-communities.md)).
4. **Local promotion norms are as strict as on Hacker News or Reddit (heuristic).** Some venues add structural gates: a moderated sandbox for first posts (Habr), dedicated nodes for self-promotion (V2EX), phone-verified registration (mainland China).
5. **Search and answer engines differ.** Baidu in China, Naver in Korea, Yandex in Russia, Google almost everywhere else. Mainland China uses domestic assistants (DeepSeek, Doubao, Kimi, Qwen and others) because the Western ones do not operate there, so being cited takes Chinese-language pages on hosts reachable from China (inference): see [ai-and-llm-discovery.md](../developer-ecosystem/ai-and-llm-discovery.md).

### Venues by region

Links go to home pages only: find each site's rules page from there. An unmarked venue is long-established and operating to the author's knowledge. † marks one that existed and was active to the author's knowledge but is smaller or more volatile. "Roughly equivalent to" is an analogy for orientation, not a claim of equal size. Languages use standard codes (zh-Hans is Simplified Chinese, es-419 Latin American Spanish).

#### China (Simplified Chinese; UTC+8)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [V2EX](https://www.v2ex.com/) | zh-Hans | Hacker News crossed with Reddit | Post in the right topic node: your own work in the share-your-creation node (分享创造), promotion only in the promotion node (推广). New accounts are limited |
| [Juejin 掘金](https://juejin.cn/); [CSDN](https://www.csdn.net/); [SegmentFault 思否](https://segmentfault.com/) | zh-Hans | DEV; an older, larger DEV; Stack Overflow | Tagged technical articles and Q&A. Tutorials beat announcements; CSDN matters mainly for Baidu coverage (heuristic) |
| [OSCHINA 开源中国](https://www.oschina.net/) and its code host [Gitee](https://gitee.com/) | zh-Hans | An open-source news site with a software directory; GitHub | Propose your project for the directory. Mirror the repository on Gitee for mainland speed; public repositories there have been subject to review (reported since 2022) |
| [Zhihu 知乎](https://www.zhihu.com/) | zh-Hans | Quora with long-form columns | Answer existing questions in depth; bare links are ignored |
| [WeChat Official Accounts 微信公众号](https://mp.weixin.qq.com/) | zh-Hans | Email newsletters and Substack | Closed ecosystem: articles travel by shares in chats. Outsiders usually get in through an existing account's write-up |
| [Bilibili](https://www.bilibili.com/) | zh-Hans | YouTube | Demos and tutorials with Chinese subtitles |
| [Xiaohongshu 小红书](https://www.xiaohongshu.com/); [Jike 即刻](https://okjike.com/) † | zh-Hans | Instagram with Pinterest; X for product people and indie makers | Consumer apps and gadgets on the first; maker updates on the second |
| [36Kr](https://36kr.com/); [sspai 少数派](https://sspai.com/) | zh-Hans | TechCrunch; an app and productivity review magazine | Editorial, needs a China angle; sspai takes contributed articles reviewed by editors |
| [Ruan Yifeng's weekly 科技爱好者周刊](https://github.com/ruanyf/weekly); [HelloGitHub](https://hellogithub.com/) | zh-Hans | A leading developer newsletter; a monthly digest of open-source projects | Both invite self-recommendation: through the repository's issues for the weekly, through the site for HelloGitHub |
| [ModelScope 魔搭](https://www.modelscope.cn/) | zh-Hans, en | Hugging Face Hub | Publish models and datasets here as well as on Hugging Face |

**Localise:** Simplified Chinese README and quickstart first. Traditional Chinese (Taiwan, Hong Kong) is another script and a separate, unfirewalled market with its own venues (PTT, Dcard, iThome): do not machine-convert. **Access:** Google services, YouTube, X, Facebook, Instagram, Reddit, Discord, Telegram, WhatsApp, Medium and Hugging Face are reported as blocked on the mainland; GitHub is usually reachable but slow, and V2EX itself is reported as often unreachable without a proxy. Developers install through domestic mirrors of npm, PyPI and container registries, so test against them. OpenAI, Anthropic and Google do not serve AI APIs to the mainland, so products that call them fail there. Mainland hosting needs an ICP filing (in practice a local entity), apps need filings, and Android ships through handset-vendor stores because Google Play is absent. Accounts usually need a verified mobile number, often a mainland one. Checkout is Alipay or WeChat Pay; support lives in WeChat and QQ groups.

#### Japan (Japanese; UTC+9)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [Hatena Bookmark はてなブックマーク](https://b.hatena.ne.jp/) | ja | The Hacker News front page (its Technology category) | Nobody submits: readers bookmark your URL, and pages that gather bookmarks quickly enter the hot-entry lists. Bookmark rings break its rules |
| [Qiita](https://qiita.com/); [Zenn](https://zenn.dev/) | ja | DEV; Hashnode | Technical how-to articles with tags. Qiita's guidelines discourage posts that only advertise; Zenn can publish from a GitHub repository |
| [note](https://note.com/) | ja | Medium or Substack | Maker stories for non-developer readers |
| X in Japanese | ja | Same platform | Japan is one of X's largest markets (widely reported) and most Japanese tech talk happens there: see [x-twitter.md](../social/x-twitter.md) |
| [connpass](https://connpass.com/) | ja | Meetup | Study meetups (勉強会); a five-minute lightning talk is the entry format |
| [Publickey](https://www.publickey1.jp/) | ja | The New Stack | Independent editor; pitch news with cloud or developer significance |
| [GIGAZINE](https://gigazine.net/); [ITmedia](https://www.itmedia.co.jp/) | ja | General tech news; trade press | Editorial tips |
| [PR TIMES](https://prtimes.jp/) | ja | PR Newswire | Paid corporate press releases, the standard format for Japanese company news |

**Localise:** Japanese documentation changes adoption materially (heuristic): translate install steps, error messages and the FAQ, and make a ten-minute tutorial easy, because detailed "tried it" (やってみた) write-ups are how tools spread. In December developers publish daily themed "Advent Calendar" articles on Qiita and Adventar; taking a slot with a real how-to is an accepted way in. **Access:** no blocks. LINE is the default messenger; Yahoo! Japan's results come from Google's engine (to the author's knowledge), so Google-oriented SEO carries over.

#### Korea (Korean; UTC+9)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [GeekNews](https://news.hada.io/) | ko | Hacker News | A link plus a short Korean summary; your own work goes under "Show GN" |
| [velog](https://velog.io/); [Tistory](https://www.tistory.com/) | ko | DEV; Blogger | Developer posts with a trending list; personal blogs |
| [OKKY](https://okky.kr/) | ko | Stack Overflow with a career forum | Q&A and community boards; read the board rules before mentioning your own work |
| [Disquiet](https://disquiet.io/) † | ko | Product Hunt crossed with Indie Hackers | Product pages and maker logs |
| [Naver](https://www.naver.com/) blogs and cafés; KakaoTalk open chats | ko | Google, Blogger and Facebook Groups in one; Slack and Discord communities | Naver search favours Naver-hosted content (heuristic). Cafés and open chats are member communities: ask the admin first |
| [Platum](https://platum.kr/) | ko | TechCrunch | Editorial; needs a Korea angle |

**Localise:** Korean README and quickstart; developers read English documentation but discuss in Korean (heuristic). **Access:** no blocks. Consumer products need Naver visibility and Kakao or Naver sign-in to feel native (heuristic).

#### India (English first, then Hindi and regional languages; UTC+5:30)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| Subreddits such as r/developersIndia and r/StartUpIndia on [Reddit](https://www.reddit.com/) | en | Same platform | Each sets its own self-promotion rule: see [reddit.md](../launch-platforms/reddit.md) |
| [YourStory](https://yourstory.com/); [Inc42](https://inc42.com/); [Entrackr](https://entrackr.com/) | en | TechCrunch | Editorial; founder-story or funding angle |
| [The Ken](https://the-ken.com/); [Analytics India Magazine](https://analyticsindiamag.com/) | en | The Information; AI trade press | Subscription analysis, not launch coverage; AI and data launches |
| [Hasgeek](https://hasgeek.com/); [FOSS United](https://fossunited.org/) | en | Community-run technical conferences; an open-source foundation | Talk proposals; city meetups and grants for open-source projects |
| [Peerlist](https://peerlist.io/); [Devfolio](https://devfolio.co/) | en | A weekly launchpad; Devpost | Both covered in [maker-and-indie-communities.md](../launch-platforms/maker-and-indie-communities.md) |
| LinkedIn, X, YouTube, WhatsApp groups | en, hi, regional | Same platforms | India is among the largest national audiences on each (widely reported; check current figures) |

**Localise:** nothing for developers and B2B, who work in English; consumer products need Hindi and regional languages plus local price points. **Access:** TikTok has been banned since 2020, so short video means Instagram Reels and YouTube Shorts. UPI is the default payment rail, and recurring card payments fall under central-bank mandate rules: read your payment provider's India documentation. **Timing:** the default 08:00 PT ignition is 21:30 IST in winter, so Indian users can join live.

#### Russia and the Russian-speaking sphere (Moscow UTC+3)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [Habr Хабр](https://habr.com/) | ru, some en | DEV crossed with Hacker News | A newcomer's first post passes a moderated sandbox; karma gates what you can do; posts sit in topical hubs, one of them for self-promotion; company blogs are a paid product |
| [vc.ru](https://vc.ru/) | ru | Indie Hackers with Medium, for startups and business | Open posting by registered users |
| Telegram channels ([telegram.org](https://telegram.org/)) | ru | Newsletters | Each admin decides. Many sell placements, which local rules require to be labelled as advertising |
| [VK](https://vk.com/) | ru | Facebook | Community pages; consumer reach |
| [DOU](https://dou.ua/) | uk | Ukraine's developer community | A separate market: write in Ukrainian or English |

**Localise:** one long, technical, first-person article in Russian; Habr rewards depth over announcement (heuristic). Russian also reaches Kazakhstan, Belarus, the Caucasus, Central Asia and a large diaspora. **Access:** since 2022 the international card networks have suspended Russian operations, and many Western platforms are blocked or throttled inside Russia (Facebook, Instagram, X, LinkedIn; later Discord and YouTube, as reported). Sanctions may restrict what you can sell and to whom: take legal advice before any commercial activity.

#### German-speaking markets (UTC+1, summer UTC+2)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [heise online](https://www.heise.de/); [Golem.de](https://www.golem.de/) | de | Ars Technica plus print magazines (c't, iX); The Register | Editorial tips; active reader forums |
| [t3n](https://t3n.de/) | de | A digital-business magazine | Editorial and guest articles |
| [OMR](https://omr.com/) | de | Marketing media plus a G2-style review site (OMR Reviews) | Software listings and user reviews for B2B tools |
| [deutsche-startups.de](https://www.deutsche-startups.de/); Gründerszene (part of Business Insider Deutschland) | de | TechCrunch | Editorial; needs a local angle |
| [XING](https://www.xing.com/) | de | LinkedIn | Profiles and company pages; LinkedIn now carries more B2B reach (heuristic) |
| German-language subreddits such as r/de_EDV; Mastodon instances | de | Same platforms | Per-subreddit rules. German tech readers over-index on the fediverse (heuristic): see [bluesky-mastodon-threads.md](../social/bluesky-mastodon-threads.md) |

**Localise:** developers read English; buyers, procurement and press expect German. Choose "du" or "Sie" and keep to it. **Access:** no blocks. A commercial site aimed at Germany needs a legal notice (Impressum); privacy expectations are strict, and EU hosting with a plain data-processing statement sells (heuristic). Not legal advice.

#### French-speaking markets (France UTC+1, summer UTC+2)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [LinuxFr.org](https://linuxfr.org/) | fr | Slashdot or LWN for free software | Draft a news item (dépêche) in the collaborative space for moderators to publish, or self-publish a journal entry. Free and open-source topics only |
| [Journal du Hacker](https://www.journalduhacker.net/) †; [Human Coders News](https://news.humancoders.com/) † | fr | Lobsters (same software); a small Hacker News | Link submission; French-language articles |
| [Developpez.com](https://www.developpez.com/) | fr | A developer portal with forums and news | Forums by technology; editorial news |
| [Korben](https://korben.info/) | fr | A one-person blog on tools, open source and security | The author chooses: send a short personal pitch |
| [Maddyness](https://www.maddyness.com/); [FrenchWeb](https://www.frenchweb.fr/) | fr | TechCrunch | Editorial; French startup angle |
| [Journal du Net](https://www.journaldunet.com/); [L'Usine Digitale](https://www.usine-digitale.fr/); [Numerama](https://www.numerama.com/) | fr | Business tech press; enterprise tech press; The Verge | Editorial |

**Localise:** one French version serves France, Belgium, Switzerland, Quebec and francophone Africa. Language laws in France and Quebec can require French for consumer-facing products: not legal advice. LinkedIn is the main B2B venue (heuristic). **Access:** no blocks; EU privacy rules as above.

#### Spanish-speaking markets (Spain UTC+1, summer UTC+2; Latin America mostly UTC−6 to UTC−3)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [Menéame](https://www.meneame.net/) | es | Digg | Community voting; self-promotion from new accounts is voted down as spam |
| [Xataka](https://www.xataka.com/); [Genbeta](https://www.genbeta.com/) | es | The Verge; a software and apps news site | Editorial |
| [Hipertextual](https://hipertextual.com/); [Microsiervos](https://www.microsiervos.com/) | es | Tech news; a long-running geek blog | Editorial |
| [Platzi](https://platzi.com/) | es | A course platform with a large Latin American community | Community forums; partnerships at Tier M–L |
| [Contxto](https://contxto.com/) †; [LatamList](https://latamlist.com/) † | es, en | Latin American startup news | Editorial |
| Subreddits such as r/programacion and r/devsarg; developer streamers on Twitch and YouTube | es | Same platforms | Per-subreddit rules. Live coding in Spanish is unusually strong (heuristic): see [influencers-and-creators.md](../amplification/influencers-and-creators.md) |

**Localise:** neutral Latin American Spanish (es-419) for documentation unless Spain is the target; vocabulary and verb forms differ. **Access:** no blocks. WhatsApp is the default messenger. Paid products need local methods (cash vouchers, instalments, regional wallets) and tolerance for currency swings: pick a payment provider that covers them.

#### Portuguese-speaking markets (Brazil UTC−3; Portugal UTC+0, summer UTC+1)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [TabNews](https://www.tabnews.com.br/) | pt-BR | Hacker News | Open posting; posts are expected to teach something; voting runs on the site's own credits |
| [Tecnoblog](https://tecnoblog.net/); [Canaltech](https://canaltech.com.br/) | pt-BR | The Verge; CNET | Editorial |
| r/brdev on Reddit | pt-BR | Same platform | Per-subreddit rules |
| [Pplware](https://pplware.sapo.pt/) | pt-PT | Portugal's main tech blog | Editorial |

**Localise:** Brazilian Portuguese first: Brazil is by far the larger market, and readers in Portugal notice Brazilian phrasing but read it. LinkedIn, Instagram, YouTube and WhatsApp carry most reach (heuristic). **Access:** Pix instant payments and card instalments are expected at checkout; LGPD is the data-protection law. X was suspended nationwide by court order for several weeks in 2024: never rest a regional launch on one network.

#### Southeast Asia (mostly UTC+7 and UTC+8)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [Tech in Asia](https://www.techinasia.com/); [e27](https://e27.co/) | en | TechCrunch; startup media with contributor posts | Editorial, partly paywalled; e27 takes contributed articles and startup profiles |
| [Vulcan Post](https://vulcanpost.com/); [DealStreetAsia](https://www.dealstreetasia.com/) | en | Startup features (Singapore, Malaysia); funding news | Editorial |
| [Viblo](https://viblo.asia/); [Tinhte](https://tinhte.vn/) | vi | DEV or Qiita; a large consumer-tech forum | Technical articles; forum rules |
| [Blognone](https://www.blognone.com/) | th | A Slashdot-style tech news community | Editorial and member posts |
| [Dicoding](https://www.dicoding.com/) † | id | A developer academy with a community | Events and challenges; partnerships |
| Facebook groups; Zalo (Vietnam); LINE (Thailand); WhatsApp and Telegram (Indonesia, Malaysia) | local | Slack and Discord communities | Developer communities live in groups: ask the admin first |

**Localise:** not one market. English reaches Singapore, Malaysia and the Philippines; Indonesia, Vietnam and Thailand need their own languages. Mobile-first, Android-heavy, price-sensitive. **Access:** Indonesia requires online services to register as electronic system operators and briefly blocked several unregistered Western services in 2022: check before a commercial launch.

#### Middle East (UTC+2 to UTC+4)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [Wamda](https://www.wamda.com/); [MAGNiTT](https://magnitt.com/) | en, ar | Regional startup media; Crunchbase | Editorial; startup profile |
| [Hsoub I/O](https://io.hsoub.com/) † | ar | Reddit-style topic communities | Member posts |
| [Geektime](https://www.geektime.co.il/); [CTech](https://www.calcalistech.com/) | he; en | Israeli tech news | Editorial |
| [Webrazzi](https://webrazzi.com/) | tr | TechCrunch for Turkey | Editorial |
| X, Snapchat, Instagram, YouTube, WhatsApp, Telegram | ar | Same platforms | Consumer reach in the Gulf runs through social video and messengers (heuristic) |

**Localise:** Arabic and Hebrew run right to left: mirror the layout and test mixed-direction text. Write interface and documentation in Modern Standard Arabic and leave dialect to local creators; Israeli developers work in English. **Access:** sanctions restrict dealings with some countries in the region, and content rules are stricter than in the West: take advice. Work weeks differ (calendar table under the relay plan).

#### Africa (UTC+0 to UTC+3)

| Venue | Language | Roughly equivalent to | Submission norm |
|---|---|---|---|
| [TechCabal](https://techcabal.com/); [Techpoint Africa](https://techpoint.africa/) | en | TechCrunch | Editorial; African startup angle |
| [MyBroadband](https://mybroadband.co.za/); [TechCentral](https://techcentral.co.za/) | en | South African tech news; the first has a large forum | Editorial; forum rules |
| [Nairaland](https://www.nairaland.com/) | en | A general forum at national scale (Nigeria) | Board rules; suits consumer products |
| [Zindi](https://zindi.africa/) | en | Kaggle | Enter or host data-science challenges |
| Google Developer Group chapters; X; WhatsApp and Telegram groups | en, fr, ar, pt | Meetup; same platforms | Meetup talks. Tech conversation in Nigeria and Kenya is concentrated on X (heuristic) |

**Localise** by language bloc: English (Nigeria, Kenya, Ghana, South Africa), French (West and Central Africa, the Maghreb), Arabic (North Africa), Portuguese (Angola, Mozambique). **Access:** mobile-first and Android-first, with data expensive relative to income: small downloads, light pages and offline tolerance are product requirements. Payments run on mobile money and local processors more than international cards. Nigeria blocked Twitter for months in 2021–22. Time zones sit inside Europe's, so run Africa in the Europe block.

## Before you post

### Choose the market by pull

A market qualifies when two or more of these are true and you have one native-speaking ally (heuristic): a visible share of traffic or stargazers from the country; referrers from its venues; issues or questions in the language; an unsolicited translation or write-up; a user offering help. Tier S: one or two markets. See [04-audience-icp-and-beachhead.md](../../01-foundations/04-audience-icp-and-beachhead.md).

### Localisation priorities

Work down the ladder and stop where your tier ends.

| # | Step | Tier | See |
|---|---|---|---|
| 1 | Locale-safe product: Unicode end to end, input-method composition (Enter while composing must not submit), right-to-left layout, local date, number and name formats | S | W3C Internationalization guidance |
| 2 | Reachable product: install path, docs and site load from the country without blocked or slow third-party hosts | S | The access notes above |
| 3 | Translated README and quickstart, a language switcher on the first line, a note of the commit each translation tracks | S | [03-github-repo-and-readme.md](../../03-assets/03-github-repo-and-readme.md), [04-docs-quickstart-and-onboarding.md](../../03-assets/04-docs-quickstart-and-onboarding.md) |
| 4 | One native-written launch post per market | S | The venue tables |
| 5 | Localised landing page: `hreflang`, a visible switcher instead of forced redirects by IP address, local currency and payment methods | M | Google Search Central's documentation on multilingual sites; [seo-and-content-marketing.md](../amplification/seo-and-content-marketing.md); [01-monetization-models.md](../../07-monetization-and-funding/01-monetization-models.md) |
| 6 | Full docs and interface translation with a named maintainer per language | M | [02-community-and-contributors.md](../../06-post-launch-growth/02-community-and-contributors.md) |
| 7 | Local community channel and support hours | M | Same file |
| 8 | Local entity, hosting, filings, press agency | L | Advanced tactics below |

Machine translation is fine for drafts and for reading replies. Anything public gets a native review, and you say so when a text is machine-assisted.

### Access pre-flight

- [ ] A user in the country has done a clean install and loaded the site and docs on an ordinary connection.
- [ ] Venue accounts exist and have history; phone verification, sandboxes and karma gates are cleared.
- [ ] Your payment provider supports the local rail (paid products).
- [ ] Sanctions, filings, data-protection and language-law questions have gone to a lawyer where money or personal data is involved ([03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- [ ] The holiday calendar is clear, and a writer of the language is free for three to four hours after each post.

## Playbook

1. **T-60: pick the market.** Apply the pull test; cap at one or two markets (Tier S).
2. **T-45: recruit a champion.** A real user from that market. Ask for three things: a review of the translation, the two venues that matter for your category, and a clean-install test from their country. Credit them in the README and release notes. If money changes hands, both of you disclose it.
3. **T-30: remove blockers.** Fix locale bugs and reachability, publish the translated README and quickstart, register venue accounts and start taking part as a reader and commenter.
4. **T-14: draft per venue, not per language.** A tutorial for Qiita, Zenn, Juejin, velog or Viblo; a long technical first-person article for Habr; a short plain post for V2EX's creation node; a link with summary for GeekNews; a post that teaches for TabNews; a drafted dépêche for LinuxFr.org. The champion edits, or writes their own if they want to. A translation is a new document; if you also host it yourself, the own-domain-first rule in [developer-blogging-platforms.md](../developer-ecosystem/developer-blogging-platforms.md) applies.
5. **T-7: curated lists and press.** Self-recommend to the lists that invite it (Ruan Yifeng's weekly, HelloGitHub). Tier M–L: brief regional press under embargo with a local angle ([press-and-media-relations.md](../amplification/press-and-media-relations.md)).
6. **T0: ignite in English** per the runbook and log proof with numbers and links.
7. **T+1 → T+7: run the relay** below. Every post says who you are, who helped with the language, and that replies in either language are welcome. Never ask for votes, bookmarks or stars: the rule in [hacker-news.md](../launch-platforms/hacker-news.md) is the safe default on regional venues too (heuristic).
8. **Same days: answer in-language** within the local working day. Route bugs to GitHub with a language label and turn repeated questions into a translated FAQ.
9. **T+8 → T+30: second wave.** One tutorial per language, a lightning talk at a local meetup (connpass, a Google Developer Group, a FOSS United city meetup), pitches to local newsletters citing regional usage ([developer-newsletters.md](../developer-ecosystem/developer-newsletters.md)). Log every submission in the [channel submission tracker](../../12-checklists/channel-submission-tracker.md).
10. **P4: maintain.** Sync translations at each release, name a maintainer per language, and treat a major localisation as a small launch of its own ([05-relaunching-and-continuous-launching.md](../../05-launch-execution/05-relaunching-and-continuous-launching.md)).

### Time-zone relay plan

The [runbook](../../05-launch-execution/02-launch-day-runbook.md) ignites once, by default at 08:00 PT: 16:00 UTC in northern winter, 15:00 UTC in summer. At that moment it is 10:00 in Mexico City, 13:00 in São Paulo, 17:00 in Berlin and Lagos, 19:00 in Moscow, 21:30 in India, midnight in Beijing and 01:00 in Tokyo. Latin America is at work, Europe is leaving and Asia is asleep, so do not fire regional posts at ignition. Hand the launch on through each market's next morning, when the local post can cite yesterday's proof (the Amplify stage). "Morning" means a working day, 09:00–11:00 local (heuristic); the hard requirement is a person who writes the language and stays for three to four hours.

| Block | UTC (northern winter) | Local time | Markets | First move |
|---|---|---|---|---|
| 0 | T0 16:00 | 08:00 PT | English-language ignition | Per the runbook |
| 1 | T0 19:00–21:00 | 13:00–15:00 Mexico City; 16:00–18:00 São Paulo | Latin America, same day | TabNews post and Spanish or Portuguese posts by a champion, once there is proof to cite |
| 2 | T+1 00:00 | 09:00 Tokyo, Seoul | Japan, Korea | Qiita or Zenn tutorial; GeekNews Show GN |
| 3 | T+1 01:00 | 09:00 Beijing, Singapore, Manila | China, Singapore, Malaysia, Philippines | V2EX creation node; Juejin article |
| 4 | T+1 02:00 | 09:00 Jakarta, Bangkok, Hanoi | Indonesia, Thailand, Vietnam | Viblo article; group posts through admins |
| 5 | T+1 04:30 | 10:00 India | India | LinkedIn post; India subreddits |
| 6 | T+1 06:00 | 09:00 Riyadh, Moscow, Istanbul, Nairobi; 10:00 Dubai | Gulf, Russian-speaking markets, Turkey, East Africa | Habr article; Telegram channel pitches |
| 7 | T+1 08:00 | 09:00 Berlin, Paris, Madrid, Lagos; 10:00 Johannesburg | Europe, West and Southern Africa | LinuxFr.org draft; German and French posts; press pitches |
| 8 | T+1 12:00 | 09:00 São Paulo, Buenos Aires | Brazil, Argentina | Replies and second posts |
| 9 | T+1 15:00 | 09:00 Mexico City; 07:00 PT | Mexico, then back to the US | "24 hours in numbers" recap in English |

1. **Tier S: rolling relay.** One market per day from T+1 to T+7, in its morning, with you or your champion present. Regional venues do not reward simultaneity (inference), and the runbook's one-spike-channel-per-day rule for solo makers still holds.
2. **Tier M–L: follow the sun.** One named owner per block, fluent in the language. Each appends to the launch log (`time (UTC) · event · number`) and leaves a three-line handover: what was posted, what is unanswered, what broke.
3. **East-first variant.** If the beachhead is in Asia, start at T0 00:00 UTC in Tokyo, run blocks 2–7 on T0 and let the 16:00 UTC English ignition cite Asian traction.
4. **Product Hunt overlay.** The Product Hunt day opens at 00:01 PT (the runbook's clock), which in winter is 09:01 in Central Europe, 13:31 in India, 16:01 in Beijing and 17:01 in Tokyo. Europe gets a full working day, India an afternoon and evening, and East Asia's next morning falls in the last seven to eight hours. Tell regional supporters it is live; [product-hunt.md](../launch-platforms/product-hunt.md) sets out what you may ask of them.
5. **Daylight saving.** North America, Europe and a few others (Israel, Chile) move their clocks; most of Asia, Africa and Latin America do not. In northern summer the ignition moves to 15:00 UTC and block 7 to 07:00 UTC; the rest stay. The US and Europe change on different weekends, so recheck every conversion in March and from late October to early November against the IANA Time Zone Database or a converter.
6. **Calendar.** Do not relay into a holiday:

| Market | Low-attention periods (dates move: check each year) |
|---|---|
| China | Spring Festival (late January or February); National Day week (early October); the 6.18 and 11.11 shopping festivals for consumer products |
| Japan | New Year (about 29 December–3 January); Golden Week (late April–early May); Obon (mid-August) |
| Korea | Seollal (Lunar New Year); Chuseok (September or October) |
| India | Diwali (October or November); Holi (around March) |
| Muslim-majority markets | Ramadan (attention moves to late evening) and the Eid holidays; about 11 days earlier each year |
| Europe | August, especially France, Spain and Italy; late December to early January |
| Russian-speaking markets | 1–8 January; the early-May holidays |
| Latin America | Carnival in Brazil (February or March); Holy Week; late December to January |
| Work weeks | Saudi Arabia: Friday–Saturday weekend. Israel: Sunday–Thursday week. UAE public sector: Saturday–Sunday weekend since 2022 |

## Copy and format examples

Full templates live in [readme-template.md](../../11-templates/readme-template.md) and [supporter-mobilization-messages.md](../../11-templates/supporter-mobilization-messages.md). These pieces are specific to regional work.

**README language switcher** (first line under the title). Name each language in itself and never use flags: a flag is a country, not a language.

```markdown
[English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [한국어](README.ko.md) | [Português (Brasil)](README.pt-BR.md)
```

**Champion request** (one person at a time, never a mass message; Flakehound is the fictional running example):

```text
Subject: Would you check our Japanese README?

Hi <name>, you opened issue #<n> on Flakehound and wrote about it on Qiita. Thank you.
I am preparing README.ja.md and a Japanese quickstart, and I do not read Japanese.
Could you (1) review the draft for errors and tone, about 20 minutes,
(2) tell me which two Japanese venues matter for a testing tool, and
(3) tell me whether anything fails when you install it from Japan?
I will credit you in the README and release notes. There is no obligation to post or share anything.
```

**Regional post skeleton** (five parts, any language): what it is and who it is for in one sentence; why you built it; one concrete example with output; one command to try it; then a disclosure that you are the author, who helped with the language, and that replies are welcome in either language.

**Worked example (fictional).** A week after its Show HN, Flakehound's GitHub traffic lists `qiita.com` and `b.hatena.ne.jp` among its referrers and three issues arrive in Japanese. The maker asks the author of the Qiita post to review `README.ja.md`, fixes a bug that garbled Japanese test names in reports, and publishes a Zenn tutorial at 09:00 JST on a Tuesday. The maker reads replies through a translation tool, says so in the first comment, and adds the reviewer as translation maintainer.

## After you post

- Reply in-language inside the local working day. If you read and answer through machine translation, say so: a short honest reply beats fluent silence.
- Capture to the same owned assets as everywhere else (star, install, email list). Open a per-language discussion category or chat group only when a native moderator exists.
- Credit champions publicly and offer them maintainer rights over the translation.
- Carry local proof back to English channels only when it is true and linkable.
- Record venue, date, URL and outcome in the tracker.

## Metrics and realistic expectations

- **Track per market:** referrers by domain, country split, stars and installs in the 72 hours after each regional post, issues and questions in the language, and views of the translated README (GitHub's traffic page lists popular paths). Tooling: [02-analytics-attribution-and-tooling.md](../../08-measurement/02-analytics-attribution-and-tooling.md).
- **Honest odds:** most regional posts by outsiders draw little, so plan for almost none, as the runbook does for ignition. The realistic win is one local curator or a handful of engaged users picking it up, plus a translated README that converts the foreign visitors the English launch already sends (inference).
- **Lag:** aggregators respond within a day; curated monthlies, meetups and search take weeks.
- **Press:** regional outlets rarely cover a foreign launch without a local angle: local customers, team, funding or a local-language release (heuristic).
- This file gives no audience sizes. Where one matters, read the venue's own about or advertising page.

## Mistakes that kill it

- A machine-translated announcement from a day-old account.
- Posting where nobody can reply in the language.
- Translating the interface while the install path depends on hosts the country cannot reach.
- Treating a language as one market: Simplified and Traditional Chinese, Spain and Latin America, Brazil and Portugal, Russia and Ukraine.
- Letting translations go stale, or redirecting visitors by IP address instead of offering a switcher.
- Launching into a national holiday.
- Paying for undisclosed posts, buying engagement, or organising vote and bookmark rings ([03-ethics-legal-and-platform-rules.md](../../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)).
- Leaving sanctions, filings and language laws until after the launch.
- Six languages at once at Tier S.

## Advanced / Tier M–L tactics

- **China entry (L):** local entity or partner, ICP filing and mainland hosting, a Gitee mirror, a WeChat Official Account, domestic app stores, a ModelScope listing for models. See [06-consumer-mobile-app.md](../../09-scenarios/06-consumer-mobile-app.md) and [04-ai-product-model-or-agent.md](../../09-scenarios/04-ai-product-model-or-agent.md).
- **Japan (M–L):** a PR TIMES release with a Japanese customer, a connpass meetup series, a Japanese-speaking developer advocate.
- **Regional press (M–L):** embargoed briefings built on local proof ([press-and-media-relations.md](../amplification/press-and-media-relations.md)).
- **Creators and paid placements (M–L):** disclosed sponsorships with regional creators, channel owners and newsletters, after checking local advertising-label rules and sanctions ([influencers-and-creators.md](../amplification/influencers-and-creators.md), [paid-advertising-and-sponsorships.md](../amplification/paid-advertising-and-sponsorships.md)).
- **Partners (L):** regional clouds, distributors and marketplaces ([partnerships-integrations-and-comarketing.md](../amplification/partnerships-integrations-and-comarketing.md)).
- **Pricing (M–L):** purchasing-power pricing and local payment methods, usually through a merchant of record ([01-monetization-models.md](../../07-monetization-and-funding/01-monetization-models.md)).
- **Events (M–L):** speak at or sponsor regional conferences ([events-conferences-and-talks.md](../amplification/events-conferences-and-talks.md)).
- **Regional relaunch:** "now in Japanese" or "now hosted in the EU" is a launch of its own.

## Related

- [00-channel-map-and-prioritization.md](../00-channel-map-and-prioritization.md) — where regional channels rank against the rest.
- [02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md) and [01-master-timeline.md](../../05-launch-execution/01-master-timeline.md) — the clock and schedule this file plugs into.
- [hacker-news.md](../launch-platforms/hacker-news.md), [reddit.md](../launch-platforms/reddit.md), [product-hunt.md](../launch-platforms/product-hunt.md), [lobsters-and-tech-aggregators.md](../launch-platforms/lobsters-and-tech-aggregators.md) — the Western venues the tables compare against.
- [developer-blogging-platforms.md](../developer-ecosystem/developer-blogging-platforms.md), [developer-newsletters.md](../developer-ecosystem/developer-newsletters.md), [ai-and-llm-discovery.md](../developer-ecosystem/ai-and-llm-discovery.md) — writing platforms, newsletters and answer engines.
- [x-twitter.md](../social/x-twitter.md), [linkedin.md](../social/linkedin.md), [youtube.md](../social/youtube.md), [short-form-video.md](../social/short-form-video.md), [bluesky-mastodon-threads.md](../social/bluesky-mastodon-threads.md) — global platforms with regional audiences.
- [03-github-repo-and-readme.md](../../03-assets/03-github-repo-and-readme.md) and [01-website-and-landing-page.md](../../03-assets/01-website-and-landing-page.md) — where translations live.
- [01-solo-developer-open-source-tool.md](../../09-scenarios/01-solo-developer-open-source-tool.md) and [10-games.md](../../09-scenarios/10-games.md) — scenarios where regional demand often appears first.

## Sources and verification

This file was written on 2026-11-28 from the author's knowledge, without web verification: no venue, rule, date or figure in it was checked online.

**Repository files relied on**

- [02-launch-day-runbook.md](../../05-launch-execution/02-launch-day-runbook.md) — the Pacific-time clock, the 00:01 PT Product Hunt day start, the default 08:00 PT ignition, the launch-log format and the one-spike-channel-per-day rule for solo makers.
- [hacker-news.md](../launch-platforms/hacker-news.md) — no vote solicitation; the maker writes their own posts and replies.
- [developer-blogging-platforms.md](../developer-ecosystem/developer-blogging-platforms.md) — own domain first, then syndicate.
- [maker-and-indie-communities.md](../launch-platforms/maker-and-indie-communities.md) — the status of Peerlist and Devfolio.

**Canonical references named in the text**

- The home pages linked in the venue tables, and each venue's own rules, guidelines or help pages.
- W3C Internationalization guidance (language naming, bidirectional text) and Google Search Central's documentation on multi-regional and multilingual sites (`hreflang`, redirects).
- The IANA Time Zone Database for offsets and daylight-saving rules.
- The sanctions lists and guidance published by your own government.

**Verify before relying on them**

- That each venue is active (posts from the past week) and what its submission and self-promotion rules say now. Check † venues first.
- V2EX: node names, limits on new accounts, reachability from mainland China. Gitee: review of public repositories. OSCHINA, HelloGitHub and Ruan Yifeng's weekly: how submissions are taken.
- China: which foreign services are blocked, AI API availability, ICP and app-filing requirements, phone-number rules for registration.
- Hatena Bookmark: how pages reach the hot-entry lists and the rule against bookmark rings. Qiita: the wording of its guideline on promotional posts. Zenn: GitHub publishing. GeekNews: the "Show GN" category.
- Habr: sandbox, karma, self-promotion hub and paid company blogs. Russia: sanctions, payment rails, platform blocks and advertising-label rules.
- LinuxFr.org's moderation workflow; Journal du Hacker's language rule; how Menéame and TabNews treat self-promotion.
- Events dated from memory: Gitee's review (2022), India's TikTok ban (2020), Indonesia's blocks (2022), X's suspension in Brazil (2024), Nigeria's Twitter block (2021–22), the UAE weekend change (2022).
- "Largest market" statements for X in Japan and for LinkedIn, X, YouTube and WhatsApp in India; Yahoo! Japan's use of Google's search results.
- Every time conversion, against a converter for your actual date, and each year's holiday dates.
- Legal points (Impressum, French and Quebec language laws, LGPD, India's payment mandates, Indonesia's registration rule): with a qualified adviser.
