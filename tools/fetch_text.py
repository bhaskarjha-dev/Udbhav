#!/usr/bin/env python3
"""Fetch a public web page and print its readable text, to check a source first-hand.

Usage:
  python3 tools/fetch_text.py URL [--grep "WORD|OTHER PHRASE"] [--max 6000]

A plain HTTP GET with an honest User-Agent, a 20-second timeout and a 2 MB cap.
If the site refuses the request (401/403/429), needs a login, or answers with a CAPTCHA
or other anti-bot challenge, the tool says so and stops. Do not try to work around that:
rely on search results instead, or mark the claim (unverified).
"""
import re
import sys
import urllib.error
import urllib.request
from html.parser import HTMLParser

MAX_BYTES = 2_000_000
CHALLENGE_MARKERS = (
    "verify you are human", "verifying you are human", "are you a robot", "captcha",
    "cf-challenge", "just a moment...", "enable javascript and cookies to continue",
    "unusual traffic", "access denied",
)
ADVICE = "Do not work around this; rely on search results or mark the claim (unverified)."


class _Text(HTMLParser):
    SKIP = {"script", "style", "noscript", "svg", "template"}
    BLOCK = {"p", "div", "br", "li", "tr", "h1", "h2", "h3", "h4", "h5", "h6", "section",
             "article", "table", "ul", "ol", "pre", "blockquote", "dt", "dd", "title", "header", "footer"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.parts = []
        self.skip_depth = 0

    def handle_starttag(self, tag, attrs):
        if tag in self.SKIP:
            self.skip_depth += 1
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if tag in self.SKIP:
            self.skip_depth = max(0, self.skip_depth - 1)
        elif tag in self.BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip_depth:
            self.parts.append(data)


def fetch(url):
    req = urllib.request.Request(url, headers={
        "User-Agent": "udbhav-kb/1.0 (source verification; python-urllib)",
        "Accept": "text/html,application/xhtml+xml,text/plain,text/markdown;q=0.9,*/*;q=0.5",
        "Accept-Language": "en",
    })
    with urllib.request.urlopen(req, timeout=20) as resp:
        raw = resp.read(MAX_BYTES)
        ctype = resp.headers.get("Content-Type", "")
        charset = resp.headers.get_content_charset() or "utf-8"
        try:
            body = raw.decode(charset, errors="replace")
        except LookupError:
            body = raw.decode("utf-8", errors="replace")
        return resp.geturl(), resp.status, ctype, body


def to_lines(body, ctype):
    if "html" in ctype.lower() or "<html" in body[:3000].lower():
        parser = _Text()
        parser.feed(body)
        body = "".join(parser.parts)
    lines = [re.sub(r"[ \t\r\f\v\u00a0]+", " ", ln).strip() for ln in body.split("\n")]
    return [ln for ln in lines if ln]


def main(argv):
    if not argv or argv[0].startswith("--"):
        print(__doc__)
        return 2
    url, grep, limit = argv[0], None, 6000
    i = 1
    while i < len(argv):
        if argv[i] == "--grep" and i + 1 < len(argv):
            grep, i = argv[i + 1], i + 2
        elif argv[i] == "--max" and i + 1 < len(argv):
            limit, i = int(argv[i + 1]), i + 2
        else:
            i += 1
    try:
        final_url, status, ctype, body = fetch(url)
    except urllib.error.HTTPError as e:
        print(f"FETCH FAILED: HTTP {e.code} for {url}. {ADVICE}")
        return 1
    except Exception as e:
        print(f"FETCH FAILED: {type(e).__name__}: {e} for {url}. {ADVICE}")
        return 1
    if not any(t in ctype.lower() for t in ("text", "html", "json", "xml", "markdown")) and ctype:
        print(f"NOT A TEXT PAGE: Content-Type {ctype} at {final_url}.")
        return 1
    lines = to_lines(body, ctype)
    text = "\n".join(lines)
    lowered = text.lower()
    if len(text) < 2500 and any(m in lowered for m in CHALLENGE_MARKERS):
        print(f"BLOCKED: {final_url} answered with a login wall or anti-bot challenge. {ADVICE}")
        return 1
    print(f"URL: {final_url}\nSTATUS: {status}\nCHARS: {len(text)}")
    if len(text) < 600:
        print("NOTE: very little static text; the page is probably rendered with JavaScript.")
    print("-" * 60)
    if grep:
        needles, out, last = [n.strip().lower() for n in grep.split("|") if n.strip()], [], -10
        for idx, ln in enumerate(lines):
            if any(n in ln.lower() for n in needles):
                lo, hi = max(0, idx - 1), min(len(lines), idx + 2)
                if lo > last + 1 and out:
                    out.append("--")
                out.extend(lines[max(lo, last + 1):hi])
                last = hi - 1
        if not out:
            print(f"NO MATCH for '{grep}' in the page text.")
            return 0
        text = "\n".join(out)
    print(text[:limit])
    if len(text) > limit:
        print(f"... [truncated at {limit} of {len(text)} chars; use --grep or --max]")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
