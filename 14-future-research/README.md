# Future Research

> Web research for **Udbhav** (*The Ultimate Launch*) was paused on 28 November 2026 at the owner's request. The remaining files were written from the authors' knowledge, without web verification. This folder is the plan for resuming that research and for keeping the researched files current.

## What is here

| File | What it is |
|---|---|
| [01-research-work-packages.md](01-research-work-packages.md) | Thirty research packages, one per group of unresearched files, in priority order, each with a brief and the sources to start from, plus cross-cutting passes (link check, pages that refuse automated reading, consistency audit) |
| [02-open-items-in-researched-files.md](02-open-items-in-researched-files.md) | What the researchers of the 27 web-researched files could not confirm |
| [03-status-and-claims-by-file.md](03-status-and-claims-by-file.md) | Generated. The evidence basis of every file, package progress, and the claims each knowledge-based file asks to be verified |
| [04-method-tools-and-lessons.md](04-method-tools-and-lessons.md) | How the research is done, the tools, how to run research agents, lessons from the first pass, the refresh schedule, and the research only you can do |
| [research-status.csv](research-status.csv) | Generated. The same status as a spreadsheet |

## How to resume

1. Run `python3 tools/build_research_status.py --print` to see the backlog.
2. Take the next packages from [01-research-work-packages.md](01-research-work-packages.md), Priority 1 first.
3. Research by hand following [04-method-tools-and-lessons.md](04-method-tools-and-lessons.md), or ask an agent to run `tools/research_workflow.py` with those packages' workflow tasks, six at a time at most.
4. Afterwards run `python3 tools/check_kb.py && python3 tools/build_sources.py && python3 tools/build_research_status.py`.

A file leaves the backlog when its header says `Last researched`.
