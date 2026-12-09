"""Frozen copy of the working version, before the refactor (R27-T006).

Kept only so the tests can compare it with the refactored example.py.
Do not change it.
"""

from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin

BASE_URL = "https://example.invalid"
FIXTURE_PATH = Path(__file__).with_name("fixture.html")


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
            if self._href is not None:
                title = " ".join("".join(self._text).split())
                self.records.append({"title": title, "url": urljoin(self.base_url, self._href)})


def extract_links(html: str, base_url: str = BASE_URL) -> list[dict[str, str]]:
    """Parse html and return title/link records in document order."""
    parser = LinkParser(base_url)
    parser.feed(html)
    parser.close()
    return parser.records
