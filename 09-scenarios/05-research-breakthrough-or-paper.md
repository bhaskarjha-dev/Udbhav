# Scenario: Launching a Research Breakthrough or Paper

> **Phase:** P0–P4 (T-120 → T+365) · **Outcomes:** O7, O6, O1, O10, O2, O9, O5 · **Tiers:** S / M / L · **Evidence basis:** author knowledge, not web-verified (2026-12-03)

This is the plan for a researcher, lab or research team releasing a result: a paper, a preprint, a dataset, a model, a method or a discovery. The order of operations matters more here than in any other scenario, because three irreversible things happen at first public disclosure: patent novelty can be lost, a journal embargo can be broken, and the first framing of the result sets how it is reported for years. The worked example at the end, *Lumenfold*, is **fictional**. Nothing here is legal advice.

## TL;DR

- **Sequence before you shout.** Decide the IP question (file or deliberately not), then the venue question (journal embargo or preprint-first), then the communication plan. Any public talk, poster, preprint, thesis deposit, tweet or demo can count as disclosure (not legal advice; ask your technology-transfer office before any of them).
- **The preprint is usually the launch, not the paper.** In most of computer science, physics and maths, and increasingly in biology, the arXiv or bioRxiv posting is the moment attention arrives; publication months later is a second, smaller wave (heuristic).
- **Build a launch kit, not a PDF:** a project page with a one-sentence claim and a figure, runnable code, released data or weights with a licence and a DOI, a 60–120-second video, a paper thread, and a plain-language summary your press office can use.
- **Two attention systems, two calendars.** The research community (preprint feeds, paper threads, newsletters, reading groups, conferences) and the public (press offices, embargoed news services such as EurekAlert!, journalists). Journals with embargoes control the second calendar; the preprint server's announcement schedule controls the first.
- **Claim exactly what you showed.** Overclaiming is the main way research launches fail in the long run: retractions, critical threads and journalists who do not call back. Put the limitations on the project page, not only in section 6.
- **Adoption is the durable outcome.** Citations, reuse of your code and data, and follow-up work compound for years; the spike lasts days. Make reuse effortless.

## Who this is for and what winning looks like

You are a PhD student, postdoc, PI, industrial research team or independent researcher with a result you believe matters. Budget is usually near zero (Tier S) unless you have a press office (effectively Tier M support) or a corporate lab's communications team (Tier L).

| Rank | Outcome | What winning looks like at T+90 | At T+365 |
|---|---|---|---|
| 1 | O7 Reputation and career capital | The paper is discussed by the people whose opinion decides your next job, grant or review | Invited talks; the method is known by its name |
| 2 | O2 Adoption (reuse) | Others run your code, download your data, reproduce a figure | Follow-up papers build on it; it becomes a baseline |
| 3 | O10 Durable discoverability | Top search result for the method name; indexed in Google Scholar, Semantic Scholar and field databases; correct summary in AI assistants | Cited in surveys and textbooks |
| 4 | O6 Media | One accurate story in a trusted outlet, or a field news piece | Quoted as the expert on the topic |
| 5 | O1 Attention | A paper thread and project page that reach your field within 48 hours | Each version (code, journal version, talk) earns a second look |
| 6 | O9 Partnerships | Inbound collaboration or industry contact | A licence, a joint project or a dataset partnership |
| 7 | O5 Investment and grants | Evidence for the next grant | A spin-out raise or translational grant, if the result supports one |

Rank your own with the [objectives and outcome map](../01-foundations/03-objectives-and-outcome-map.md). The common mistake is to optimise for O1 (a viral thread) at the cost of O7 (being trusted by your field).

## Launch Equation diagnosis

Using the [Launch Equation](../01-foundations/02-launch-equation-and-master-framework.md):

- **Product truth** is the result itself and its robustness. If a skeptical expert can break it in an afternoon, attention multiplies harm. Run the "hostile reviewer" check before release: have one colleague outside the project try to reproduce the headline number from your repository.
- **Resonance** is the usual bottleneck. Papers are written for reviewers; launches are read by people scrolling. The abstract is not a one-liner. Write one sentence in the form "We show that X, which means Y for Z" and one figure that makes it obvious.
- **Conversion** for research is reuse: `pip install`, a notebook that runs in a hosted environment, a dataset downloadable without an email request. Friction here is why most code releases are never used (heuristic).
- **Reach** is less of a problem than builders expect if the result is good: field communities are small and dense, and a few accounts and newsletters cover most of them.
- **Retention and Referral** become citations, reuse and talks. They are driven by maintained code and a clear name for the method.

## Before anything public: IP, embargo and disclosure order

### Protecting intellectual property (not legal advice)

1. **Ask whether the result could be commercially valuable** (a method, compound, device, process, or software with industrial application). If there is any chance, contact your institution's technology-transfer office (TTO) before any disclosure. Most universities require you to report inventions to them, and your employment or funding terms usually assign ownership to the institution. For US federally funded work, the Bayh-Dole Act places reporting obligations on the institution; your TTO handles them.
2. **Know the novelty basics.** A patent requires the invention to be new at the filing date. Your own publication counts against you.
   - **Europe** (European Patent Office) applies *absolute novelty*: anything made public before filing, anywhere, by anyone including you, generally destroys novelty. There is no general grace period for your own disclosures.
   - **United States** gives a one-year grace period for the inventor's own disclosures before the filing date (35 U.S.C. § 102(b)(1)). Relying on it forfeits most non-US rights.
   - **Other countries** vary; some have limited grace periods. Check with your TTO or a patent attorney; the [WIPO](https://www.wipo.int/) site has country overviews.
3. **File first, then publish.** A provisional application in the US (cheaper and faster than a full application, and it establishes a priority date for 12 months) is the common route to filing before a preprint. Your TTO decides and usually pays. Plan two to eight weeks for this (heuristic), which is why IP sits at T-120 in the timeline.
4. **What counts as disclosure:** preprints, conference talks and posters, thesis deposits, grant reports that become public, slides shared online, demos at open events, social posts, and conversations with outsiders without a confidentiality agreement. Reviewers under a journal's confidentiality are generally not public disclosure, but ask your TTO.
5. **Deliberate non-patenting is a valid choice.** Open release (permissive code licence, open data) maximises adoption and reputation. Make the decision on purpose, write it down, and tell the TTO.

### Journal and conference rules

- **Journal embargoes.** Many high-profile journals (for example *Nature*, *Science*, *Cell*, *PNAS*, *The Lancet*, *NEJM*) send accepted papers to registered journalists under embargo and forbid authors from promoting the findings to the press before the embargo lifts. The historical "Ingelfinger rule" made prior publication grounds for rejection; most journals now explicitly allow posting a preprint, but still forbid press contact and media promotion before publication. Read your journal's own embargo and preprint policy page and your acceptance email; do not rely on memory or field habit. Medical journals tend to be the strictest.
- **Preprint compatibility.** Check the journal's policy before posting, and choose a preprint licence compatible with it. arXiv and bioRxiv let you pick a licence at submission (Creative Commons options or a non-exclusive distribution licence); the choice is hard to undo.
- **Conferences.** Machine-learning and many CS venues are double-blind but generally allow arXiv posting; some restrict promoting the paper on social media during review or set an anonymity period. Each venue's call for papers states its rule for that year. Read it.
- **Clinical and health results** carry extra obligations (trial registration, reporting standards, medRxiv's screening for content that could cause harm if unvetted). Follow your institution's policies and the journal's.

## Channel stack

Canonical channel detail lives in [04-channels/](../04-channels/00-channel-map-and-prioritization.md); this table says which matter here.

| Priority | Channel | Role | Detail |
|---|---|---|---|
| Must | Preprint server ([arXiv](https://arxiv.org/), [bioRxiv](https://www.biorxiv.org/), [medRxiv](https://www.medrxiv.org/), SSRN, field servers) | The release itself; timestamp and priority | Below |
| Must | Project page | The landing page: claim, figure, video, links, BibTeX | [Website and landing page](../03-assets/01-website-and-landing-page.md) |
| Must | Code and data release (GitHub, [Zenodo](https://zenodo.org/) DOI, [Hugging Face](https://huggingface.co/) for models and datasets) | Conversion: reuse and reproduction | [GitHub repo and README](../03-assets/03-github-repo-and-readme.md) |
| Must | Paper thread on X, Bluesky, LinkedIn or Mastodon, wherever your field actually is | Ignition in the research community | [X](../04-channels/social/x-twitter.md), [Bluesky, Mastodon, Threads](../04-channels/social/bluesky-mastodon-threads.md), [LinkedIn](../04-channels/social/linkedin.md) |
| Must | Your own network: co-authors, lab, advisor, collaborators | Seed; early credible reshares | [Supporter mobilization](../02-pre-launch/04-supporter-and-relationship-mobilization.md) |
| Should | Institutional press office and embargoed news services ([EurekAlert!](https://www.eurekalert.org/), run by AAAS; AlphaGalileo in Europe) | Reach to journalists | [Press and media relations](../04-channels/amplification/press-and-media-relations.md) |
| Should | Field newsletters, paper digests, reading groups, Hugging Face daily papers for ML | Amplify | [Developer newsletters](../04-channels/developer-ecosystem/developer-newsletters.md), [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md) |
| Should | Talks: lab seminars, invited talks, conference oral or poster, recorded explainer | Compound reputation | [Events, conferences and talks](../04-channels/amplification/events-conferences-and-talks.md) |
| Could | Hacker News, Reddit field subreddits | Spike for results with broad technical appeal | [Hacker News](../04-channels/launch-platforms/hacker-news.md), [Reddit](../04-channels/launch-platforms/reddit.md) |
| Could | YouTube explainer, podcasts, The Conversation-style articles | Long tail, public understanding | [YouTube](../04-channels/social/youtube.md), [Podcasts](../04-channels/amplification/podcasts-and-interviews.md) |

### How the main pieces work

- **arXiv.** New submitters usually need endorsement in a category; submissions are moderated and can be reclassified or held. Papers are announced in daily batches on weekdays rather than the moment you submit; the submission cut-off and announcement times are published on arXiv's help pages (the cut-off is in the US Eastern afternoon and new listings appear in the evening Eastern time, to the author's knowledge). Every version is kept, so you can correct but not erase. Time your thread, project page and code release to the announcement, not the submission.
- **bioRxiv and medRxiv** (operated by Cold Spring Harbor Laboratory with partners) screen submissions before posting, which takes from about a day to several days (heuristic); medRxiv screening is stricter because of health risk. You cannot pick the exact hour, so prepare to launch within a window.
- **Project page.** One URL you control (a GitHub Pages site on a lab domain is the norm in ML and vision). Top to bottom: title, authors with links, venue, buttons (Paper · Code · Data · Video · Demo), one-sentence claim, teaser figure or video, abstract, key results, limitations, BibTeX. It is what people share, what journalists open and what AI assistants and search engines read; see [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md).
- **Code and data.** Release on the day, not "coming soon"; empty repositories with a promise attract justified criticism (heuristic). Include a licence, a one-command environment, pretrained weights or processed data, a script that reproduces the main table, and a `CITATION.cff` file (GitHub shows a "Cite this repository" button for it). Archive the release on Zenodo to mint a DOI. Papers with Code, long the ML link between papers and code, was shut down in 2025 to the author's knowledge, with Hugging Face's papers pages taking over much of the role; check before relying on either.
- **Press office.** Contact your institution's communications office as soon as the paper is accepted (journal) or two to three weeks before the preprint (if they cover preprints; many prefer peer-reviewed work). They write the release with you, decide whether it goes on EurekAlert! (embargoed distribution to registered journalists; institutions pay to post, per the service's own pages), and coordinate with the journal's press team. Journal press offices also choose a few papers per issue to promote themselves.
- **Science journalism.** Journalists work to embargo times, want an independent expert's comment, a clear "why it matters", a human angle and good visuals. They are wary of preprints in health. Offer a plain-language summary, a figure licensed for reuse, availability for interview during the embargo, and names of independent experts you do not co-author with. Science media centres in some countries collect expert reaction; your press office will know.

## Timeline

| When | Action |
|---|---|
| T-120 | IP decision with TTO; invention disclosure filed if relevant. Choose venue strategy (preprint-first or journal-first). |
| T-90 | Provisional patent filed if pursuing. Read journal and conference preprint, embargo and social-media rules; note them in the plan. |
| T-60 | Hostile-reviewer reproduction from the repository. Name the method (short, searchable, not already taken). |
| T-45 | Draft the one-sentence claim, the teaser figure, the limitations paragraph. Test the claim on three people outside the field. |
| T-30 | Build the project page, clean the repository, prepare data and weights, write the model or data card. Contact press office. |
| T-21 | Record the 60–120-second video. Draft the paper thread. Prepare a plain-language summary and FAQ ("what this does not show"). |
| T-14 | Press office drafts release; agree embargo time (journal path) or decide not to do press (preprint path). Brief co-authors and institution. |
| T-7 | Private heads-up to 5–15 researchers who care (allowed only if it is not press promotion forbidden by the journal); ask for honest feedback, not reshares. |
| T-2 | Submit to arXiv to land on the target announcement day; or confirm bioRxiv posting. Dry-run every link. |
| T0 | Announcement: page, code, data, thread, co-author reshares. Journal path: everything goes live at embargo lift. |
| T+1 to T+7 | Answer every substantive question, especially criticism; fix code issues fast; send to field newsletters and digests; post to HN or Reddit if fit. |
| T+8 to T+30 | Lab seminar circuit; blog post on what you learned; reply to journalists; update preprint with corrections. |
| T+31 to T+90 | Conference talk or poster; tutorial notebook; respond to reproduction attempts; outreach to industry contacts via TTO. |
| T+90 to T+365 | Journal version (second wave), recorded talk, follow-up work, version 2 of code; spin-out or licensing path if pursued. |

The general version of this calendar is in the [master timeline](../05-launch-execution/01-master-timeline.md).

## Launch-day sequence

1. **Morning of announcement (or embargo lift minus one hour):** confirm the preprint listing or journal page is live; switch repository to public; publish Zenodo record; publish project page.
2. **Within 30 minutes of the listing:** post the paper thread from the lead author's account. First post: the one-sentence claim plus the teaser video or figure, with the project page link. Following posts: the problem, the key idea, two or three results, one limitation, code and data links, credit to co-authors.
3. **Co-authors and the lab** quote-post with their own sentence, not a copy. Ask no one outside the team to "boost"; that never helps credibility.
4. **Journal path:** the press office releases on EurekAlert! and its own site at embargo lift; you stay available for interviews all day.
5. **Hours 1–12:** answer questions and criticism in public and calmly. Acknowledge valid points and say what you will check. Log issues in the repository.
6. **Evening:** short update post with links to any coverage or replications; thank people who tried the code.

For the general runbook, see the [launch-day runbook](../05-launch-execution/02-launch-day-runbook.md).

## Communicating without overclaiming

- **State effect size, sample and setting** in the same sentence as the claim. "In mice", "on these four benchmarks", "in simulation", "correlational".
- **Separate what you showed from what it could mean.** Put speculation in a clearly labelled "why this might matter" paragraph.
- **Avoid "first", "solves", "breakthrough", "cure" and "human-level"** unless you can defend the word in front of your harshest reviewer. Ask your press office to keep the headline you approve; you can request corrections to the release, but not to independent coverage.
- **Pre-write the limitations post** and include it in the thread.
- **Read the press release as a skeptic would.** Studies of health-related press releases have found that exaggeration in news often originates in the release itself (Sumner et al., *BMJ*, 2014; check the paper for the figures).
- **Correct in public.** Post updated versions, pin the correction, and thank the person who found the error.

## Budget by tier

| Tier | Spend | What it buys |
|---|---|---|
| S | $0–$200 | Free hosting (GitHub Pages), free arXiv and bioRxiv, Zenodo DOI, a domain if wanted, hosted notebook credits |
| M | $200–$5,000 | Video editing, illustration for the teaser figure, open-access fee contribution (usually much higher and grant-funded), EurekAlert! posting via your institution, travel to present |
| L | $5,000+ | Corporate lab: comms team, launch video, demo hosting at scale, coordinated press briefings |

Open-access article processing charges vary widely by journal; check the journal's own page. Hosting a public demo of a large model can cost more than everything else combined; set rate limits and a budget cap (heuristic).

## Monetization and funding path

Most research launches are not monetized directly. Paths, in rough order of frequency:

1. **Grants and career:** the launch is evidence for the next grant, fellowship or job. Keep a log of coverage, reuse and invitations; see [reputation and career capital](../07-monetization-and-funding/05-reputation-career-and-ecosystem-capital.md).
2. **Licensing via the TTO:** the office markets the patent or know-how to companies; inventors typically receive a share of income under the institution's policy.
3. **Spin-out:** founders license the IP from the university (terms vary widely: equity, royalties, fees), then raise from investors or translational programmes. Start the TTO conversation early; negotiations take months (heuristic). See [fundraising and investor attention](../07-monetization-and-funding/03-fundraising-and-investor-attention.md) and [accelerators and programmes](../07-monetization-and-funding/04-accelerators-programs-and-credits.md).
4. **Open-source sustainability** for research software: sponsorship and grants as in [open-source sponsorship and grants](../07-monetization-and-funding/02-open-source-sponsorship-and-grants.md).
5. **Industry collaboration:** inbound interest after launch; route through your institution's contracts team.

## Metrics and honest expectations

| Metric | Where | Honest expectation (heuristic) |
|---|---|---|
| Project-page visits | Web analytics | Hundreds for a typical paper; tens of thousands only for results with broad appeal |
| Thread reach and quote-posts by domain experts | Platform analytics | The quality of who engages matters more than counts |
| Repository stars, clones, issues | GitHub | Most research repos stay under 100 stars; issues are a better reuse signal |
| Downloads of data and weights | Zenodo, Hugging Face | Track monthly |
| Altmetric-style attention score | Altmetric, PlumX, publisher pages | Useful for grant reports; not a quality measure |
| Citations | Google Scholar, Semantic Scholar | Arrive over one to three years |
| Media stories | Press office tracking | Zero is common without a press office or a striking result |

Most papers receive little attention at release, and that says little about their long-term value. Some important work is recognised years later. Do the launch so the work is findable when its moment arrives.

## Pitfalls specific to this scenario

- **Disclosing before filing**: a conference talk or tweet that ends patent options. Ask first.
- **Breaking an embargo**: risk of the paper being pulled or relations with the journal damaged. Brief every co-author on the rules.
- **"Code coming soon"**: repositories that never ship cost credibility.
- **Hype in the release**: journalist headlines amplify it; you inherit the backlash.
- **Ignoring critique**: an unanswered critical thread becomes the story.
- **Name collision**: a method name that collides with an existing tool or paper makes it unsearchable.
- **Authorship and credit disputes** surfacing during the launch: settle the author list and the thread credits before T-7.
- **Promoting during double-blind review** where the venue forbids it.

## Worked example (fictional)

*Lumenfold* is a **fictional** method from a fictional university materials lab: a folding pattern that lets thin-film solar sheets pack ten times smaller with no measured efficiency loss in 200 lab test cycles. Every name and number here is invented.

1. **T-120.** The PhD lead mentions the result to the TTO before a planned workshop talk. The TTO judges it patentable; the talk is replaced by an unrelated poster. A US provisional application is filed at T-80 and the TTO notes the European filing plan.
2. **T-60.** A postdoc in another group reproduces the fold from the shared CAD files and simulation code, and finds one script that only worked on the lead's laptop. Fixed.
3. **Venue.** Target is a high-profile journal that allows preprints but forbids press contact before publication. The team chooses journal-first for the press value, posting the preprint only once the provisional is on file.
4. **Claim.** "Lumenfold packs thin-film solar sheets ten times smaller, with no efficiency loss over 200 lab fold cycles." Limitations stated on the page: lab conditions, one film type, no outdoor testing.
5. **Kit.** Project page with a looping 20-second folding video; CAD files and simulation code on GitHub under a non-commercial licence chosen with the TTO; Zenodo DOI; FAQ titled "What Lumenfold does not do yet".
6. **Embargo.** On acceptance, the press office writes a release, the journal's press team picks it for its weekly package, and it goes to EurekAlert! under embargo. The lead does three embargoed interviews and suggests two independent experts.
7. **T0.** At embargo lift: journal page, project page and repository live; lead's thread posted within 15 minutes; co-authors quote-post. One outlet headlines "could power satellites"; the lead replies publicly, linking the limitations, and the press office asks for a correction to its own wording.
8. **T+90.** Two aerospace companies contact the TTO; one takes an evaluation licence. The repository has 15 issues from groups trying it. The lead gives four invited talks and starts a fellowship application citing them.

## Related

- [First principles of launch](../01-foundations/01-first-principles-of-launch.md)
- [Positioning, narrative and messaging](../01-foundations/05-positioning-narrative-and-messaging.md)
- [Launch video and demos](../03-assets/02-launch-video-and-demos.md)
- [Brand visuals and press kit](../03-assets/05-brand-visuals-and-press-kit.md)
- [Press release and journalist pitch template](../11-templates/press-release-and-journalist-pitch.md)
- [X launch thread template](../11-templates/x-launch-thread.md)
- [AI product, model or agent scenario](04-ai-product-model-or-agent.md)
- [Ethics, legal and platform rules](../13-risks-ethics-anti-patterns/03-ethics-legal-and-platform-rules.md)
- [AI launches case studies](../10-case-studies/03-ai-launches.md)

## Sources and verification

This file was written from the author's knowledge without web verification on 2026-12-03.

Repository files relied on: [launch equation](../01-foundations/02-launch-equation-and-master-framework.md), [channel map](../04-channels/00-channel-map-and-prioritization.md), [AI and LLM discovery](../04-channels/developer-ecosystem/ai-and-llm-discovery.md), [GitHub repo and README](../03-assets/03-github-repo-and-readme.md), [master timeline](../05-launch-execution/01-master-timeline.md).

Canonical references named in the text: [arXiv](https://arxiv.org/) help pages on endorsement, licences and announcement schedule; [bioRxiv](https://www.biorxiv.org/) and [medRxiv](https://www.medrxiv.org/) submission guides; [EurekAlert!](https://www.eurekalert.org/); [Zenodo](https://zenodo.org/); [Hugging Face](https://huggingface.co/); [European Patent Office](https://www.epo.org/); [USPTO](https://www.uspto.gov/); [WIPO](https://www.wipo.int/); 35 U.S.C. § 102; Sumner et al., "The association between exaggeration in health related science news and academic press releases", *BMJ* (2014).

**Verify before relying on this:**

- arXiv submission cut-off, announcement times and endorsement requirements: arXiv help pages at [arxiv.org](https://arxiv.org/).
- bioRxiv and medRxiv screening times and licence options: [biorxiv.org](https://www.biorxiv.org/) and [medrxiv.org](https://www.medrxiv.org/) submission guides.
- The US one-year inventor grace period and Europe's absolute novelty with no general grace period: [USPTO](https://www.uspto.gov/) (MPEP on 35 U.S.C. 102) and [EPO](https://www.epo.org/) guidance; consult a patent attorney.
- Each named journal's current preprint and press-embargo policy: the journal's own editorial policy page.
- EurekAlert! eligibility, fees and embargo handling: [eurekalert.org](https://www.eurekalert.org/).
- Papers with Code shutdown in 2025 and Hugging Face papers pages as the successor: [huggingface.co](https://huggingface.co/).
- GitHub's "Cite this repository" support for `CITATION.cff`: GitHub Docs at [docs.github.com](https://docs.github.com/).
