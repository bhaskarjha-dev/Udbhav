#!/usr/bin/env python3
"""Show which files in the Udbhav knowledge base are web-researched and which still need research, and regenerate the status pages.

Usage:
  python3 tools/build_research_status.py            rewrite 14-future-research/03-status-and-claims-by-file.md
                                                    and 14-future-research/research-status.csv
  python3 tools/build_research_status.py --print    print the summary and the work packages; write nothing

The evidence basis of a file is read from its header:
  web-researched    the header says "Last researched"
  knowledge-based   the header says "not web-verified": written from the author's knowledge, research still to do
  lead synthesis    entry documents written by the lead author from the other files
  not written       planned in tools/manifest.txt but absent
Work packages and priorities come from 14-future-research/01-research-work-packages.md. For each
knowledge-based file, the claims its author listed under "Verify before relying on this" (or, failing
that, its whole "Sources and verification" section) are copied into the status page.
"""
import csv
import os
import re
import sys
import time
import urllib.parse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import check_kb  # noqa: E402

ROOT = check_kb.ROOT
OUT_DIR = "14-future-research"
PACKAGES_PAGE = os.path.join(ROOT, OUT_DIR, "01-research-work-packages.md")
STATUS_PAGE = os.path.join(ROOT, OUT_DIR, "03-status-and-claims-by-file.md")
STATUS_CSV = os.path.join(ROOT, OUT_DIR, "research-status.csv")
LEAD_FILES = {"README.md", "PLAYBOOK.md", "04-channels/00-channel-map-and-prioritization.md"}
SKIP_FILES = {"STRUCTURE.md", "SOURCES.md"}
BASES = [
    ("web-researched", "Written from web research, with sources cited where they are used."),
    ("knowledge-based", "Written from the author's knowledge without web research. Research still to do."),
    ("lead synthesis", "Entry documents written by the lead author from the other files."),
    ("unlabelled", "No evidence basis stated in the header. Treat as knowledge-based."),
    ("not written", "Planned but absent."),
]
BACKLOG = ("knowledge-based", "unlabelled", "not written")
VERIFY_RE = re.compile(r"\*\*Verify before relying on this:?\*\*:?", re.I)
LINK_TARGET_RE = re.compile(r"(\]\(\s*<?)([^)\s>]+)")


def planned_files():
    return [rel for rel in check_kb.load_manifest()
            if rel.endswith(".md") and rel not in SKIP_FILES and not rel.startswith(("tools/", OUT_DIR + "/"))]


def read(rel):
    full = os.path.join(ROOT, rel)
    if not os.path.exists(full):
        return None
    with open(full, encoding="utf-8") as f:
        return f.read()


def basis_of(rel, raw):
    """Return (evidence basis, date) for one file."""
    if raw is None:
        return "not written", ""
    if rel in LEAD_FILES or rel.startswith("00-intent/"):
        return "lead synthesis", ""
    head = raw[:3000]
    if "Last researched" in head:
        m = re.search(r"Last researched\W*(\d{4}-\d{2}-\d{2})", head)
        return "web-researched", m.group(1) if m else ""
    if "not web-verified" in head:
        m = re.search(r"not web-verified\W*(\d{4}-\d{2}-\d{2})", head)
        return "knowledge-based", m.group(1) if m else ""
    if "not web-verified" in raw or "without web verification" in raw:
        return "knowledge-based", ""
    return "unlabelled", ""


def load_packages():
    """Parse the work-packages page. Returns (packages in page order, {file: package})."""
    packages, current = [], None
    if not os.path.exists(PACKAGES_PAGE):
        return packages, {}
    with open(PACKAGES_PAGE, encoding="utf-8") as page:
        for line in page:
            heading = re.match(r"###\s+(RP-\d+)\s+\S+\s+(.+)", line)
            if heading:
                current = {"id": heading.group(1), "title": heading.group(2).strip(), "priority": "", "task": "", "files": []}
                packages.append(current)
                continue
            if line.startswith("## "):
                current = None
            if current is None:
                continue
            file_item = re.match(r"-\s+\[`([^`]+)`\]\(", line)
            if file_item:
                current["files"].append(file_item.group(1))
            priority = re.search(r"\*\*Priority:\*\*\s*(P\d)", line)
            if priority:
                current["priority"] = priority.group(1)
            task = re.search(r"\*\*Workflow task:\*\*\s*`([^`]+)`", line)
            if task:
                current["task"] = task.group(1)
    return packages, {rel: p for p in packages for rel in p["files"]}


def section(raw, heading):
    m = re.search(r"^##\s+" + heading + r"[^\n]*\n", raw, re.M | re.I)
    if not m:
        return None
    rest = raw[m.end():]
    nxt = re.search(r"^##\s", rest, re.M)
    return rest[:nxt.start() if nxt else len(rest)].strip()


def claims_of(raw):
    """Return (text, kind): the file's own list of claims to verify, or its whole verification section."""
    last = None
    for last in VERIFY_RE.finditer(raw):
        pass
    if last:
        rest = raw[last.end():]
        nxt = re.search(r"^#{1,6}\s", rest, re.M)
        text = rest[:nxt.start() if nxt else len(rest)].strip()
        if text:
            return text, "list"
    body = section(raw, "Sources and verification")
    if body:
        return body, "section"
    return "", "none"


def rebase_links(text, src_rel):
    """Rewrite relative links copied from src_rel so that they work from OUT_DIR."""
    def fix(m):
        target = m.group(2)
        if re.match(r"^(https?:|mailto:|tel:|#)", target):
            return m.group(0)
        path, sep, fragment = target.partition("#")
        if not path:
            return m.group(0)
        absolute = os.path.normpath(os.path.join(os.path.dirname(src_rel), urllib.parse.unquote(path)))
        return m.group(1) + os.path.relpath(absolute, OUT_DIR).replace(os.sep, "/") + sep + fragment
    return LINK_TARGET_RE.sub(fix, text)


def demote_headings(text):
    return re.sub(r"^#{1,6}\s+(.*)$", r"**\1**", text, flags=re.M)


def cell(text):
    return re.sub(r"[\[\]|]", " ", text).strip()


def build_rows(mapping):
    rows = []
    for rel in planned_files():
        raw = read(rel)
        basis, date = basis_of(rel, raw)
        package = mapping.get(rel)
        claims, kind = claims_of(raw) if raw and basis in ("knowledge-based", "unlabelled") else ("", "none")
        rows.append({
            "file": rel,
            "title": next((ln[2:].strip() for ln in (raw or "").split("\n") if ln.startswith("# ")), rel),
            "basis": basis,
            "date": date,
            "words": len(re.findall(r"\S+", raw)) if raw else 0,
            "urls": len({check_kb.clean_url(u) for u in check_kb.URL_RE.findall(check_kb.strip_code(raw))}) if raw else 0,
            "package": package["id"] if package else "",
            "priority": package["priority"] if package else "",
            "claims": demote_headings(rebase_links(claims, rel)) if claims else "",
            "claims_kind": kind,
        })
    return rows


def render(rows, packages):
    link = lambda rel: "../" + urllib.parse.quote(rel)
    basis_of_file = {r["file"]: r["basis"] for r in rows}
    backlog = [r for r in rows if r["basis"] in BACKLOG]
    out = [
        "# Status and Claims to Verify, by File",
        "",
        f"> Generated by `tools/build_research_status.py` on {time.strftime('%Y-%m-%d')}. Do not edit by hand: change the "
        "files, then run the tool again. It reads each file's header to tell web-researched files from files written "
        "without web research, and copies the claims that each of the latter asks a researcher to verify.",
        "",
        "## Summary",
        "",
        "| Evidence basis | Files | Words | What it means |",
        "|---|---|---|---|",
    ]
    for basis, meaning in BASES:
        group = [r for r in rows if r["basis"] == basis]
        if group or basis in ("web-researched", "knowledge-based"):
            out.append(f"| {basis} | {len(group)} | {sum(r['words'] for r in group):,} | {meaning} |")
    out += ["", f"**Research still to do:** {len(backlog)} of {len(rows)} files.", ""]

    out += ["## Work packages", "",
            "Briefs are in [01-research-work-packages.md](01-research-work-packages.md).", "",
            "| Package | Priority | Workflow task | Files | Researched | Still to research |", "|---|---|---|---|---|---|"]
    for p in packages:
        done = sum(1 for rel in p["files"] if basis_of_file.get(rel) == "web-researched")
        out.append(f"| {p['id']} {cell(p['title'])} | {p['priority']} | `{p['task']}` | {len(p['files'])} | {done} | {len(p['files']) - done} |")
    orphans = [r["file"] for r in backlog if not r["package"]]
    if orphans:
        out += ["", "Files in the backlog that belong to no package: " + ", ".join(f"`{rel}`" for rel in orphans) + "."]

    out += ["", "## Every file", "", "| File | Evidence basis | Date | Words | External URLs | Package |", "|---|---|---|---|---|---|"]
    for r in rows:
        name = f"[{r['file']}]({link(r['file'])})" if r["basis"] != "not written" else f"`{r['file']}`"
        out.append(f"| {name} | {r['basis']} | {r['date']} | {r['words']:,} | {r['urls']} | {r['package']} |")

    out += ["", "## Claims to verify in the knowledge-based files", "",
            "Each list is copied from the file itself, in priority order. Verifying these claims is the first job of "
            "the file's work package; the package brief says what else to research.", ""]
    ordered = sorted((r for r in backlog if r["basis"] != "not written"),
                     key=lambda r: (r["priority"] or "P9", r["package"] or "RP-99", r["file"]))
    for r in ordered:
        tag = f"`{r['file']}`" + (f" · package {r['package']} ({r['priority']})" if r["package"] else "")
        out += [f"### [{cell(r['title'])}]({link(r['file'])})", "", tag, ""]
        if r["claims"] and r["claims_kind"] == "section":
            out += ["*The file has no separate list of claims; this is its whole \"Sources and verification\" section.*", ""]
        out += [r["claims"] or "*The file lists no claims to verify. Work from its package brief.*", ""]
    return "\n".join(out).rstrip("\n") + "\n"


def main(argv):
    packages, mapping = load_packages()
    rows = build_rows(mapping)
    counts = {}
    for r in rows:
        counts[r["basis"]] = counts.get(r["basis"], 0) + 1
    summary = ", ".join(f"{counts[b]} {b}" for b, _ in BASES if counts.get(b))
    if "--print" in argv:
        print(f"{len(rows)} files: {summary}")
        basis_of_file = {r["file"]: r["basis"] for r in rows}
        for p in packages:
            done = sum(1 for rel in p["files"] if basis_of_file.get(rel) == "web-researched")
            print(f"{p['id']}  {p['priority'] or '--'}  task {p['task'] or '-':<4} {done}/{len(p['files'])} researched  {p['title']}")
        orphans = [r["file"] for r in rows if r["basis"] in BACKLOG and not r["package"]]
        if orphans:
            print("in the backlog but in no package: " + ", ".join(orphans))
        return 0
    with open(STATUS_PAGE, "w", encoding="utf-8", newline="\n") as f:
        f.write(render(rows, packages))
    with open(STATUS_CSV, "w", encoding="utf-8", newline="") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["file", "title", "evidence_basis", "date", "words", "external_urls", "work_package", "priority"])
        for r in rows:
            writer.writerow([r["file"], r["title"], r["basis"], r["date"], r["words"], r["urls"], r["package"], r["priority"]])
    print(f"research status written: {len(rows)} files: {summary}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
