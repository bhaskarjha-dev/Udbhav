#!/usr/bin/env python3
"""Turn search-result redirect links into direct URLs.

Usage:
  python3 tools/resolve_urls.py --conversation ID     direct URLs for the sources of that conversation's searches
                                                      that were not listed before (add --all to list every search)
  python3 tools/resolve_urls.py --match "words from one of your search queries"
                                                      same, for the most recent conversation that ran such a search
  python3 tools/resolve_urls.py --whoami              show which conversation is used when none is given
  python3 tools/resolve_urls.py URL [URL ...]         resolve explicit redirect URLs ("-" reads them from stdin)

The search tool returns its sources as opaque "grounding-api-redirect" links. The first two forms read the
search results recorded in an agent conversation's transcript (under ~/.gemini/jetski/brain), so nothing has
to be copied by hand; with no arguments the conversation ID is looked up in the environment. Only the
redirector is contacted (one request per link, redirect not followed); destination sites are not fetched.
"""
import concurrent.futures
import hashlib
import json
import os
import re
import sys
import tempfile
import time
import urllib.error
import urllib.request

BRAIN = os.environ.get("JETSKI_BRAIN_DIR") or os.path.expanduser("~/.gemini/jetski/brain")
STATE_DIR = os.path.join(tempfile.gettempdir(), "udbhav-kb")
MARKER = "grounding-api-redirect"
UUID_RE = re.compile(r"[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}")
SEARCH_RE = re.compile(r'The search for "(.*?)" returned the following summary:', re.S)
SOURCE_RE = re.compile(r"\[(\d+)\]\s*\[([^\]]*)\]\((https?://[^)\s]+)\)")
HINT = 'Pass --conversation ID or --match "words from one of your search queries".'


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None


_OPENER = urllib.request.build_opener(_NoRedirect)


def resolve(url):
    """Return (True, direct_url) or (False, reason)."""
    if MARKER not in url:
        return True, url
    reason = "no Location header"
    for attempt in range(3):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "udbhav-kb/1.0"})
            resp = _OPENER.open(req, timeout=15)
            loc = resp.headers.get("Location")
            if loc:
                return True, loc
            reason = f"HTTP {resp.status} without Location"
        except urllib.error.HTTPError as e:
            loc = e.headers.get("Location") if e.headers else None
            if loc:
                return True, loc
            reason = f"HTTP {e.code}"
        except Exception as e:  # timeouts and other network errors
            reason = f"{type(e).__name__}: {e}"
        time.sleep(0.5 * (attempt + 1))
    return False, reason


def resolve_many(urls):
    urls = list(dict.fromkeys(urls))
    if not urls:
        return {}
    with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
        return dict(zip(urls, pool.map(resolve, urls)))


def transcript_path(conv):
    logs = os.path.join(BRAIN, conv, ".system_generated", "logs")
    for name in ("transcript_full.jsonl", "transcript.jsonl"):
        path = os.path.join(logs, name)
        if os.path.exists(path):
            return path
    return None


def _strings(obj):
    if isinstance(obj, str):
        yield obj
    elif isinstance(obj, dict):
        for value in obj.values():
            yield from _strings(value)
    elif isinstance(obj, list):
        for value in obj:
            yield from _strings(value)


def _key(query, sources):
    raw = query + "|" + "|".join(url for _, _, url in sources)
    return hashlib.sha1(raw.encode("utf-8")).hexdigest()


def searches_in(path):
    """Return [(query, [(n, label, redirect_url), ...]), ...] in transcript order."""
    found, seen = [], set()
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            if MARKER not in line:
                continue
            try:
                obj = json.loads(line)
            except ValueError:
                continue
            for text in _strings(obj):
                if MARKER not in text:
                    continue
                matches = list(SEARCH_RE.finditer(text))
                for i, m in enumerate(matches):
                    end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
                    block = text[m.end():end]
                    cut = block.rfind("Sources:")
                    listed = SOURCE_RE.findall(block[cut:] if cut >= 0 else block)
                    sources = [(int(n), label, url) for n, label, url in listed if MARKER in url]
                    key = _key(m.group(1), sources)
                    if sources and key not in seen:
                        seen.add(key)
                        found.append((m.group(1), sources))
    return found


def detect_conversation():
    for name, value in os.environ.items():
        for candidate in UUID_RE.findall(value):
            if transcript_path(candidate):
                return candidate, f"environment variable {name}"
    return None, None


def find_by_match(phrase, max_age_hours=24):
    phrase = " ".join(phrase.lower().split())
    cutoff = time.time() - max_age_hours * 3600
    best = None
    try:
        entries = list(os.scandir(BRAIN))
    except OSError:
        return None
    for entry in entries:
        if not entry.is_dir() or not UUID_RE.fullmatch(entry.name):
            continue
        path = transcript_path(entry.name)
        if not path:
            continue
        mtime = os.path.getmtime(path)
        if mtime < cutoff or (best and mtime <= best[0]):
            continue
        try:
            if any(phrase in " ".join(q.lower().split()) for q, _ in searches_in(path)):
                best = (mtime, entry.name)
        except OSError:
            continue
    return best[1] if best else None


def _state_file(conv, kind):
    os.makedirs(STATE_DIR, exist_ok=True)
    return os.path.join(STATE_DIR, f"{kind}-{conv}.json")


def _load(path, default):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return default


def _save(path, data):
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(data, f)
    os.replace(tmp, path)


def list_conversation(conv, how, show_all):
    path = transcript_path(conv)
    if not path:
        print(f"No transcript found for conversation {conv} under {BRAIN}. {HINT}")
        return 1
    found = searches_in(path)
    seen_path, cache_path = _state_file(conv, "seen"), _state_file(conv, "urls")
    seen = set(_load(seen_path, []))
    cache = _load(cache_path, {})
    todo = [(q, s) for q, s in found if show_all or _key(q, s) not in seen]
    print(f"Conversation {conv} ({how}): {len(found)} searches recorded, {len(todo)} listed below.")
    if not todo:
        print("Nothing new. Use --all to list every search again. If a search you just ran is missing, "
              "pass its redirect links as arguments instead.")
        return 0
    need = [url for _, sources in todo for _, _, url in sources if url not in cache]
    for url, (ok, value) in resolve_many(need).items():
        if ok:
            cache[url] = value
    for query, sources in todo:
        print(f"\nQ: {' '.join(query.split())[:120]}")
        for n, label, url in sources:
            print(f"  [{n}] {cache.get(url) or 'UNRESOLVED (' + label + ')'}")
        seen.add(_key(query, sources))
    _save(seen_path, sorted(seen))
    _save(cache_path, cache)
    return 0


def main(argv):
    conv = phrase = None
    show_all = whoami = False
    urls = []
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--conversation" and args:
            conv = args.pop(0).strip()
        elif a == "--match" and args:
            phrase = args.pop(0)
        elif a == "--all":
            show_all = True
        elif a == "--whoami":
            whoami = True
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        elif a == "-":
            urls.extend(sys.stdin.read().split())
        else:
            urls.append(a)
    urls = [u.strip() for u in urls if u.strip()]
    if urls:
        results = resolve_many(urls)
        for url in urls:
            ok, value = results[url]
            print(value if ok else f"UNRESOLVED {value} {url}")
        return 0
    how = "given"
    if conv and not UUID_RE.fullmatch(conv):
        print(f"'{conv}' is not a conversation ID. {HINT}")
        return 2
    if not conv and phrase:
        conv, how = find_by_match(phrase), "matched by search query"
        if not conv:
            print(f'No recent conversation ran a search containing "{phrase}".')
            return 1
    if not conv:
        conv, how = detect_conversation()
    if whoami:
        print(f"{conv} ({how})" if conv else f"No conversation ID found in the environment. {HINT}")
        return 0 if conv else 1
    if not conv:
        print(f"No conversation ID found in the environment. {HINT}")
        return 2
    return list_conversation(conv, how, show_all)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
