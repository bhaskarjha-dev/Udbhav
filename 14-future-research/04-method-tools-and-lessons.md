# Research Method, Tools and Lessons

> How the 27 web-researched files were produced, written down so that the remaining research can be done the same way and to the same standard. The rules themselves are in [STRUCTURE.md](../STRUCTURE.md), section 5.

## The method, one file at a time

1. **Read the contract.** [STRUCTURE.md](../STRUCTURE.md) sections 1 to 6, and the file's package in [01-research-work-packages.md](01-research-work-packages.md).
2. **Read the draft.** If the file exists as a knowledge-based draft, read it. Start from the claims it lists under "Verify before relying on this"; they are collected in [03-status-and-claims-by-file.md](03-status-and-claims-by-file.md).
3. **Search.** Four to seven targeted queries per file. Prefer the platform's own pages, founders' own accounts, papers and datasets, and sources from the last two years.
4. **Resolve.** Search results arrive as opaque redirect links. `python3 tools/resolve_urls.py` prints the direct address behind each one. Never cite a redirect link, and never cite an address that appears only in the prose of a search summary: those are guesses.
5. **Read the primary page.** `python3 tools/fetch_text.py URL --grep "word|other phrase"` prints the page text around the words you need. A rule, a price, a number or a quotation goes into a file only after it was read on the page.
6. **Write.** Cite at the point of use. Label what is not sourced: `(heuristic)`, `(inference)`, `(unverified)`. Date what changes.
7. **Mark the file as researched.** In the header, replace the "Evidence basis" entry with `**Last researched:** YYYY-MM-DD`. Rename the last section from "Sources and verification" to "Sources".
8. **Check and regenerate.**

```bash
python3 tools/check_kb.py path/to/file.md      # structure, sections, internal links
python3 tools/build_sources.py                 # SOURCES.md
python3 tools/build_research_status.py         # the status page and CSV in this folder
```

## Tools

| Tool | Use |
|---|---|
| `tools/check_kb.py` | Checks headings, required sections, internal links and leftover placeholders. `--stats` prints word and source counts. |
| `tools/resolve_urls.py` | Turns search-result redirect links into direct URLs. For agent sessions it reads the searches recorded in the agent's own transcript. |
| `tools/fetch_text.py` | Prints the readable text of a public page, optionally only the lines around given words. It stops when a site refuses the request. |
| `tools/build_sources.py` | Regenerates [SOURCES.md](../SOURCES.md) from the links in every file. |
| `tools/check_links.py` | Tests that cited URLs still resolve and lists the dead ones. Not yet run on this knowledge base: see the cross-cutting passes in [01-research-work-packages.md](01-research-work-packages.md). |
| `tools/build_research_status.py` | Reads every file's header and regenerates [03-status-and-claims-by-file.md](03-status-and-claims-by-file.md) and `research-status.csv`. `--print` shows the backlog without writing. |
| `tools/research_workflow.py` | Starts one research agent per work package. See the next section. |

## Running a batch with research agents

`tools/research_workflow.py` is an orchestration script for the agent harness's `run_workflow` tool. Ask the agent to run it, naming the workflow tasks of the packages you want:

```text
run_workflow(ScriptPath="<repository>/tools/research_workflow.py",
             Args={"only": ["K2b", "K1a", "F2a"], "max_parallel": 6})
```

- **It is safe to run again.** A file is skipped once its header says "Last researched", so an interrupted batch resumes where it stopped. With no `only`, it takes every package that still has work.
- **Start with six agents at a time.** In the first pass, twelve research agents produced the 27 researched files in about 37 minutes, and that batch, together with the writing agents started after it, used up the account's quota for the day. For the thirty packages that remain, plan three or four batches of six to eight packages on separate days. This is an observation from one run, not a guarantee.
- **Put every instruction in the brief.** Agents in the first pass did not act on messages that reached them in the middle of a run, which is the right behaviour. To change the plan, stop the run, edit the script and start it again.
- **Review before you trust.** Read each agent's `unverified` report when the batch ends, and add what matters to [02-open-items-in-researched-files.md](02-open-items-in-researched-files.md).

## Lessons from the first pass

1. **Search summaries are not sources.** They are machine-written. In the first pass one summary named the wrong person as a site's moderator and another printed a wrong address for a real article. Only pages that were opened count.
2. **Many important pages refuse automated reading.** Product Hunt, Reddit, the help centres of X, Medium and Substack, DEV, and several publishers and paywalled journals returned errors to the reading tool. The tool stops when that happens and nobody should work around it. Read those pages by hand in a browser, and record the date and the exact wording. The list is in [02-open-items-in-researched-files.md](02-open-items-in-researched-files.md).
3. **Much launch "data" is vendor data.** Timing studies, traffic estimates and benchmark figures mostly come from companies that sell launch services. Use them, say who published them, and prefer a range to a point.
4. **Rules move fast.** Changes recorded by the channel files within about a year: Hacker News began restricting Show HN posts from accounts without history; X closed Communities and its leadership said link posts are not penalised; Product Hunt removed its teaser pages. Anything about ranking, limits or programme terms needs a date and a re-check.
5. **Canonical files grow.** Several ran to between 5,000 and 10,000 words. Set a ceiling in the brief, and move a long table into its own file when it passes the ceiling.
6. **Classic sources are often paywalled.** Cite the original, say plainly that it was read through a summary, and name the summary.

## Keeping the researched files current

| What | When | How |
|---|---|---|
| The rules of the channels in your next launch | Before every launch | Open the official rules page of each ignition channel and compare it with the channel file |
| Channel files under `04-channels/` | Every three months | Re-run the package for the file, or re-read its sources by hand |
| Prices, fees, limits and programme terms | Every six months | The monetization, funding, asset and measurement files |
| Dead links | Every three months | `python3 tools/check_links.py` |
| Case studies | Once a year | Add notable launches from the last twelve months; re-check what changed in older cases |

## Research only you can do

No amount of desk research replaces these, and the launch plan depends on them. They follow from the open questions in [assumptions and open questions](../00-intent/03-assumptions-and-open-questions.md).

- **Your first audience.** Ten conversations with people who have the problem: how they describe it, what they use today, where they heard of the last tool they adopted.
- **Their watering holes.** The specific communities, newsletters and creators they named, and each one's rules. Enter them in the [channel submission tracker](../12-checklists/channel-submission-tracker.md).
- **Your message.** The five-second and email tests in [validation and message testing](../02-pre-launch/05-validation-and-message-testing.md), run on your own one-liner.
- **Your baseline.** Time to first value on a clean machine, and the current traffic, stars, installs and subscribers, recorded before launch so that the effect can be measured.
- **Comparable launches.** Three launches of products like yours in the last year: where they launched, what they posted and what happened.
