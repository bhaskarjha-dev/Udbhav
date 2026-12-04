#!/usr/bin/env python3
"""Checker for the Udbhav (The Ultimate Launch) knowledge base.

Usage (run from anywhere):
  python3 tools/check_kb.py                     # check every file + manifest completeness
  python3 tools/check_kb.py 04-channels/social  # check only the given dirs/files (relative to the KB root)
  python3 tools/check_kb.py --stats [paths]     # also print per-file word and URL counts
  python3 tools/check_kb.py --urls [paths]      # print every external URL as "url<TAB>file" and exit

Exit code is 1 if any ERROR is found. WARN lines do not fail the check.
"""
import os
import re
import sys
import urllib.parse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MANIFEST = os.path.join(ROOT, "tools", "manifest.txt")

# Fill-in or meta material: no TL;DR / Sources requirement, placeholders only warn.
RELAXED_DIRS = ("11-templates/", "12-checklists/", "00-intent/", "14-future-research/", "tools/")
RELAXED_ROOT_FILES = {"README.md", "PLAYBOOK.md", "STRUCTURE.md", "SOURCES.md"}

LINK_RE = re.compile(r'(?<!\!)\[(?:[^\[\]\n]|\[[^\[\]\n]*\])*\]\(\s*<?([^)\s>]+)>?(?:\s+"[^"]*")?\s*\)')
URL_RE = re.compile(r'https?://[^\s<>"\'`\]\)]+(?:\([^\s<>"\'`\]\)]*\)[^\s<>"\'`\]\)]*)*')
HARD_PLACEHOLDER_RE = re.compile(r'\b(?:TODO|TBD|FIXME)\b|[Ll]orem ipsum|\[citation needed\]')
MIN_WORDS = 900
MIN_URLS = 5


def load_manifest():
    with open(MANIFEST, encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]


def strip_code(text):
    """Remove fenced code blocks and inline code so examples are not linted."""
    out, in_fence, fence = [], False, None
    for line in text.split("\n"):
        m = re.match(r'\s*(`{3,}|~{3,})', line)
        if m:
            tok = m.group(1)[0]
            if not in_fence:
                in_fence, fence = True, tok
            elif tok == fence:
                in_fence, fence = False, None
            out.append("")
            continue
        out.append("" if in_fence else line)
    return re.sub(r'`[^`\n]*`', '', "\n".join(out))


def clean_url(url):
    url = url.rstrip('.,;:!?*_|')
    while url.endswith(')') and url.count(')') > url.count('('):
        url = url[:-1]
    return url.rstrip('.,;:!?*_|')


def is_relaxed(rel):
    if rel in RELAXED_ROOT_FILES:
        return True
    if os.path.basename(rel) == "README.md":
        return True
    return rel.startswith(RELAXED_DIRS)


def collect_files(paths):
    files = []
    for dirpath, dirnames, filenames in os.walk(ROOT):
        dirnames[:] = sorted(d for d in dirnames if not d.startswith('.') and d != '__pycache__')
        for name in sorted(filenames):
            if name.startswith('.'):
                continue
            rel = os.path.relpath(os.path.join(dirpath, name), ROOT).replace(os.sep, '/')
            if paths and not any(rel == p or rel.startswith(p.rstrip('/') + '/') for p in paths):
                continue
            files.append(rel)
    return files


def check_file(rel, manifest_set, errors, warnings, stats):
    full = os.path.join(ROOT, rel)
    if not rel.endswith('.md'):
        return
    with open(full, encoding="utf-8") as f:
        raw = f.read()
    text = strip_code(raw)
    relaxed = is_relaxed(rel)
    words = len(re.findall(r'\S+', raw))
    urls = sorted({clean_url(u) for u in URL_RE.findall(text)})
    stats[rel] = (words, len(urls))

    lines = [ln for ln in raw.split("\n") if ln.strip()]
    if not lines or not lines[0].startswith("# "):
        errors.append(f"{rel}: first non-empty line must be an H1 ('# Title')")
    if not raw.endswith("\n"):
        warnings.append(f"{rel}: no final newline")

    if not relaxed:
        if not re.search(r'^##\s+TL;DR', raw, re.M | re.I):
            errors.append(f"{rel}: missing '## TL;DR' section")
        if not re.search(r'^##\s+Sources', raw, re.M | re.I):
            errors.append(f"{rel}: missing '## Sources' section")
        if len(urls) < MIN_URLS and "not web-verified" not in raw[:2500]:
            warnings.append(f"{rel}: only {len(urls)} external URLs (expected >= {MIN_URLS})")
        if words < MIN_WORDS:
            warnings.append(f"{rel}: only {words} words (expected >= {MIN_WORDS})")

    if any("grounding-api-redirect" in u or "vertexaisearch.cloud.google.com" in u for u in URL_RE.findall(raw)):
        errors.append(f"{rel}: contains search-redirect URLs; resolve them with tools/resolve_urls.py and cite the direct URL")

    for m in HARD_PLACEHOLDER_RE.finditer(text):
        msg = f"{rel}: placeholder text '{m.group(0)}'"
        (warnings if relaxed else errors).append(msg)

    for m in LINK_RE.finditer(text):
        target = m.group(1)
        if re.match(r'^(https?:|mailto:|tel:|#)', target):
            continue
        path = urllib.parse.unquote(target.split('#', 1)[0].split('?', 1)[0])
        if not path:
            continue
        resolved = os.path.normpath(os.path.join(os.path.dirname(full), path))
        rel_target = os.path.relpath(resolved, ROOT).replace(os.sep, '/')
        if rel_target.startswith('..'):
            errors.append(f"{rel}: link escapes the knowledge base -> {target}")
            continue
        planned = rel_target in manifest_set or any(p.startswith(rel_target.rstrip('/') + '/') for p in manifest_set)
        if not (os.path.exists(resolved) or planned):
            errors.append(f"{rel}: broken relative link -> {target}")


def main(argv):
    flags = {a for a in argv if a.startswith('--')}
    paths = [a.rstrip('/') for a in argv if not a.startswith('--')]
    manifest = load_manifest()
    manifest_set = set(manifest)
    files = collect_files(paths)

    if '--urls' in flags:
        for rel in files:
            if not rel.endswith('.md'):
                continue
            with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
                text = strip_code(f.read())
            for url in sorted({clean_url(u) for u in URL_RE.findall(text)}):
                print(f"{url}\t{rel}")
        return 0

    errors, warnings, stats = [], [], {}
    for rel in files:
        check_file(rel, manifest_set, errors, warnings, stats)

    if not paths:
        existing = set(collect_files([]))
        for rel in manifest:
            if rel not in existing:
                errors.append(f"{rel}: planned file is missing")
        for rel in sorted(existing - manifest_set):
            warnings.append(f"{rel}: file is not in tools/manifest.txt")
    else:
        for rel in manifest:
            in_scope = any(rel == p or rel.startswith(p + '/') for p in paths)
            if in_scope and not os.path.exists(os.path.join(ROOT, rel)):
                warnings.append(f"{rel}: planned file not written yet")

    if '--stats' in flags:
        print(f"{'words':>7} {'urls':>5}  file")
        for rel in sorted(stats):
            print(f"{stats[rel][0]:>7} {stats[rel][1]:>5}  {rel}")
        total_words = sum(w for w, _ in stats.values())
        print(f"{total_words:>7}        TOTAL ({len(stats)} markdown files)")

    for w in warnings:
        print(f"WARN   {w}")
    for e in errors:
        print(f"ERROR  {e}")
    print(f"checked {len(files)} files: {len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
