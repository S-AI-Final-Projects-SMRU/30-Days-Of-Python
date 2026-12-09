"""Bounded HTML link extraction from a local fixture (R27-T006, Day 22).

extract_links(html, base_url) turns every <a> tag that has an href into a
{"title": ..., "url": ...} record. Relative URLs are resolved against base_url,
so "Docs" with href "/docs" under https://example.invalid gives
https://example.invalid/docs. An <a> with no href is skipped.

Only the supplied HTML string is parsed (stdlib html.parser). Nothing is
downloaded, so no network request is ever made.

Refactor: the working version resolved URLs inline inside the parser. That one
responsibility is now its own named function, resolve_link(). The contract and
the output are unchanged (see before_refactor.py and the tests).
"""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

BASE_URL = "https://example.invalid"
FIXTURE_PATH = Path(__file__).with_name("fixture.html")


def resolve_link(base_url: str, href: str | None) -> str | None:
    """Turn an href into an absolute URL, or None when the tag has no href.

    "/docs" under "https://example.invalid" -> "https://example.invalid/docs".
    Absolute URLs are returned unchanged. No request is made.
    """
    if href is None:
        return None
    return urljoin(base_url, href)


class LinkParser(HTMLParser):
    """Collects title/link records while the HTML is fed in."""

    def __init__(self, base_url: str):
        super().__init__()
        self.base_url = base_url
        self.records: list[dict[str, str]] = []
        self._in_link = False
        self._href: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            self._in_link = True
            self._href = dict(attrs).get("href")
            self._text = []

    def handle_data(self, data):
        if self._in_link:
            self._text.append(data)

    def handle_endtag(self, tag):
        if tag == "a" and self._in_link:
            self._in_link = False
            url = resolve_link(self.base_url, self._href)
            if url is not None:
                title = " ".join("".join(self._text).split())
                self.records.append({"title": title, "url": url})


def extract_links(html: str, base_url: str = BASE_URL) -> list[dict[str, str]]:
    """Parse html and return title/link records in document order."""
    parser = LinkParser(base_url)
    parser.feed(html)
    parser.close()
    return parser.records


if __name__ == "__main__":
    html = FIXTURE_PATH.read_text(encoding="utf-8")
    for record in extract_links(html):
        print(record)
