#!/usr/bin/env python3
"""Check that the external URLs cited in the Udbhav knowledge base still resolve.

Usage:
  python3 tools/check_links.py [paths ...] [--workers 12] [--out report.tsv]

One polite request per URL (HEAD, then a small GET when HEAD is not supported or reports "not found"),
at most two at a time per site. Each URL ends in one of four classes:

  OK       2xx or 3xx
  GONE     404 or 410: the link is wrong or dead and should be fixed
  BLOCKED  401, 403, 429 or 999: the site refuses automated requests, which says nothing about the link
  ERROR    DNS failure, timeout, TLS problem or 5xx

Sites that refuse the request are not retried and not worked around. GONE and ERROR lines are printed
with the files that cite them; --out writes every result as tab-separated text.
"""
import concurrent.futures
import os
import socket
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_sources  # noqa: E402
import check_kb  # noqa: E402

ROOT = check_kb.ROOT
UA = "udbhav-kb/1.0 (link check; python-urllib)"
BLOCKED = {401, 403, 429, 999}
_host_locks = defaultdict(lambda: threading.Semaphore(2))
_registry_lock = threading.Lock()


def _request(url, method):
    headers = {"User-Agent": UA, "Accept": "*/*"}
    if method == "GET":
        headers["Range"] = "bytes=0-1023"
    req = urllib.request.Request(url, method=method, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, ""
    except urllib.error.HTTPError as e:
        return e.code, ""
    except urllib.error.URLError as e:
        return None, f"{type(e.reason).__name__}: {e.reason}"
    except (socket.timeout, TimeoutError):
        return None, "timeout"
    except Exception as e:  # malformed responses, TLS problems and the like
        return None, f"{type(e).__name__}: {e}"


def classify(status, detail):
    if status is None:
        return "ERROR", detail
    if 200 <= status < 400:
        return "OK", str(status)
    if status in (404, 410):
        return "GONE", str(status)
    if status in BLOCKED:
        return "BLOCKED", str(status)
    return "ERROR", str(status)


def check(url):
    target = url.split("#", 1)[0]
    host = urllib.parse.urlsplit(target).netloc.lower()
    with _registry_lock:
        lock = _host_locks[host]
    with lock:
        status, detail = _request(target, "HEAD")
        if status in (400, 404, 405, 406, 501) or (status is None and "timeout" not in detail):
            time.sleep(0.2)
            status, detail = _request(target, "GET")
        if status is None:
            time.sleep(1.0)
            status, detail = _request(target, "GET")
        time.sleep(0.2)
    return (url,) + classify(status, detail)


def main(argv):
    workers, out_path, paths = 12, None, []
    args = list(argv)
    while args:
        a = args.pop(0)
        if a == "--workers" and args:
            workers = int(args.pop(0))
        elif a == "--out" and args:
            out_path = args.pop(0)
        elif a in ("-h", "--help"):
            print(__doc__)
            return 0
        else:
            paths.append(a.rstrip("/"))
    cited = defaultdict(list)
    for rel in check_kb.collect_files(paths):
        if not rel.endswith(".md") or rel == "SOURCES.md" or rel.startswith("tools/"):
            continue
        with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
            text = check_kb.strip_code(f.read())
        for url in {check_kb.clean_url(u) for u in check_kb.URL_RE.findall(text)}:
            if not build_sources.is_placeholder(url):
                cited[url].append(rel)
    urls = sorted(cited)
    print(f"checking {len(urls)} URLs from {len({r for v in cited.values() for r in v})} files ...", flush=True)
    results, counts = [], defaultdict(int)
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for n, result in enumerate(pool.map(check, urls), 1):
            results.append(result)
            counts[result[1]] += 1
            if n % 250 == 0:
                print(f"  {n}/{len(urls)}", flush=True)
    for url, kind, detail in results:
        if kind in ("GONE", "ERROR"):
            print(f"{kind}\t{detail}\t{url}\t{', '.join(sorted(set(cited[url])))}")
    if out_path:
        with open(out_path, "w", encoding="utf-8") as f:
            for url, kind, detail in results:
                f.write(f"{kind}\t{detail}\t{url}\t{', '.join(sorted(set(cited[url])))}\n")
    print("summary: " + ", ".join(f"{k} {counts[k]}" for k in ("OK", "GONE", "BLOCKED", "ERROR")))
    return 1 if counts["GONE"] else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
