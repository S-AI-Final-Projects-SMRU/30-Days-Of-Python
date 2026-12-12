# R27-T006: Bounded HTML extraction (refactor lab)

Added applied lab for Day 22 (`22_Day_Web_scraping`). It is not one of the original numbered exercises.

## What it does

`extract_links(html, base_url)` parses a **local** HTML string with the standard library's `html.parser` and returns one `{"title", "url"}` record per `<a>` tag that has an `href`. Relative URLs are resolved with `urllib.parse.urljoin`. Nothing is downloaded, so no network request is made and `requests`/`beautifulsoup4` are not needed.

Input: [`fixture.html`](fixture.html), base `https://example.invalid`

| Link in fixture | Expected record |
| :--- | :--- |
| `<a href="/docs">Docs</a>` | `{"title": "Docs", "url": "https://example.invalid/docs"}` |
| `<a>Coming soon</a>` (no href) | skipped |
| `<a href="guide/start.html">Getting started</a>` | `{"title": "Getting started", "url": "https://example.invalid/guide/start.html"}` |
| `<a href="https://other.invalid/blog">Blog</a>` | `{"title": "Blog", "url": "https://other.invalid/blog"}` |

## Refactor (contribution focus)

1. **Working version first:** the parser resolved URLs inline. It is kept unchanged in `before_refactor.py`.
2. **Capture behavior:** `CAPTURED` in the tests records its exact output on the fixture.
3. **Extract one responsibility:** URL resolution is now its own function, `resolve_link(base_url, href)`, which returns `None` when there is no href. The parser just calls it.
4. **Contract unchanged:** tests check that the refactored code still gives `CAPTURED`, and gives the same output as `before_refactor.py` on extra samples (empty href, nested tags, `../`, `?query`, empty page).

## Run

```bash
python3 22_Day_Web_scraping/applied-labs/r27-t006/example.py
python3 -m unittest discover -s 22_Day_Web_scraping/applied-labs/r27-t006 -p "test_*.py"
```
