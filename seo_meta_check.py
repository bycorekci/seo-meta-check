#!/usr/bin/env python3
"""Check a page's basic on-page SEO tags. Standard library only.

Usage:
    python seo_meta_check.py https://example.com/ [more urls...]
"""
import sys
import urllib.request
from html.parser import HTMLParser


class MetaParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.title = ""
        self.description = None
        self.canonical = None
        self.robots = None
        self.h1_count = 0
        self._in_title = False
        self._in_h1 = False

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "title":
            self._in_title = True
        elif tag == "h1":
            self.h1_count += 1
            self._in_h1 = True
        elif tag == "meta" and (a.get("name") or "").lower() == "description":
            self.description = a.get("content") or ""
        elif tag == "meta" and (a.get("name") or "").lower() == "robots":
            self.robots = a.get("content") or ""
        elif tag == "link" and "canonical" in (a.get("rel") or "").lower():
            self.canonical = a.get("href") or ""

    def handle_endtag(self, tag):
        if tag == "title":
            self._in_title = False
        elif tag == "h1":
            self._in_h1 = False

    def handle_data(self, data):
        if self._in_title:
            self.title += data


def check(url: str) -> list[str]:
    req = urllib.request.Request(url, headers={"User-Agent": "seo-meta-check/0.1"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        html = resp.read().decode("utf-8", errors="replace")

    p = MetaParser()
    p.feed(html)
    title = p.title.strip()
    issues = []
    if not title:
        issues.append("missing <title>")
    elif not 30 <= len(title) <= 60:
        issues.append(f"title length {len(title)} (aim for 30-60)")
    if p.description is None:
        issues.append("missing meta description")
    elif not 70 <= len(p.description) <= 160:
        issues.append(f"description length {len(p.description)} (aim for 70-160)")
    if p.h1_count != 1:
        issues.append(f"{p.h1_count} <h1> tags (expected 1)")
    if p.canonical is None:
        issues.append("no canonical link")
    if p.robots and "noindex" in p.robots.lower():
        issues.append("robots meta contains noindex")
    return issues


def main(urls: list[str]) -> int:
    if not urls:
        print(__doc__)
        return 1
    exit_code = 0
    for url in urls:
        try:
            issues = check(url)
        except Exception as e:  # network or HTTP error
            print(f"{url}: ERROR {e}")
            exit_code = 1
            continue
        print(f"{url}: {'OK' if not issues else ''}")
        for i in issues:
            print(f"  - {i}")
        exit_code = exit_code or (1 if issues else 0)
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
