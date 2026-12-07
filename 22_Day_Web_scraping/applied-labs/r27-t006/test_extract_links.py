"""Tests for R27-T006: title/link records from a local HTML fixture.

The CAPTURED list is the behavior of the working version, recorded before the
refactor. The refactored code must keep producing exactly the same records.
"""

import socket
import subprocess
import sys
import unittest
from pathlib import Path
from unittest import mock

from example import BASE_URL, FIXTURE_PATH, extract_links

HERE = Path(__file__).resolve().parent

CAPTURED = [
    {"title": "Docs", "url": "https://example.invalid/docs"},
    {"title": "Getting started", "url": "https://example.invalid/guide/start.html"},
    {"title": "Blog", "url": "https://other.invalid/blog"},
]


def fixture_html():
    return FIXTURE_PATH.read_text(encoding="utf-8")


class TestContract(unittest.TestCase):
    def test_docs_resolves_to_origin_plus_docs(self):
        html = '<a href="/docs">Docs</a>'
        self.assertEqual(
            extract_links(html, "https://example.invalid"),
            [{"title": "Docs", "url": "https://example.invalid/docs"}],
        )

    def test_link_without_href_is_skipped(self):
        self.assertEqual(extract_links("<a>Coming soon</a>", BASE_URL), [])
        titles = [r["title"] for r in extract_links(fixture_html())]
        self.assertNotIn("Coming soon", titles)

    def test_fixture_matches_captured_behavior(self):
        self.assertEqual(extract_links(fixture_html()), CAPTURED)

    def test_absolute_url_kept_and_whitespace_collapsed(self):
        records = extract_links(fixture_html())
        self.assertEqual(records[2]["url"], "https://other.invalid/blog")
        self.assertEqual(records[1]["title"], "Getting started")


class TestNoNetwork(unittest.TestCase):
    def test_no_socket_is_opened(self):
        with mock.patch.object(socket, "socket", side_effect=AssertionError("network used")):
            self.assertEqual(extract_links(fixture_html()), CAPTURED)

    def test_example_runs_in_fresh_process(self):
        out = subprocess.run(
            [sys.executable, str(HERE / "example.py")],
            capture_output=True, text=True, check=True,
        ).stdout
        self.assertIn("https://example.invalid/docs", out)
        self.assertEqual(len(out.strip().splitlines()), 3)


if __name__ == "__main__":
    unittest.main()
