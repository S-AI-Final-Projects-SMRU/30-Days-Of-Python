# Verification Evidence: R27-T006

## Tool Versions

* Python: `Python 3.14.7`
* Git: `git version 2.56.0`
* Test runner: `python3 -m unittest` (standard library); parser: stdlib `html.parser`, `urllib.parse.urljoin`

## Commands

```bash
python3 22_Day_Web_scraping/applied-labs/r27-t006/example.py
python3 -m unittest discover -s 22_Day_Web_scraping/applied-labs/r27-t006 -p "test_*.py" -v
./work/R27-T006/run_checks.sh   # runs both; exits non-zero on any failure
```

## Inputs, Expected vs. Actual

| Case | Input (base `https://example.invalid`) | Expected | Actual | Status |
| :--- | :--- | :--- | :--- | :--- |
| Relative link | `<a href="/docs">Docs</a>` | `https://example.invalid/docs` | `https://example.invalid/docs` | Pass |
| No href | `<a>Coming soon</a>` | skipped | skipped | Pass |
| Fixture | `fixture.html` | 3 records (Docs, Getting started, Blog), equal to `CAPTURED` | 3 matching records | Pass |
| No network | `socket.socket` patched to fail | extraction still succeeds | succeeds | Pass |
| Refactor keeps contract | fixture + 6 extra samples (empty href, nested tags, `../`, `?q=1`, empty page) | refactored == `before_refactor.py` | identical for all | Pass |
| Unit tests | 8 test methods (15+ assertions) | All pass, exit code `0` | `Ran 8 tests — OK`, exit code `0` | Pass |
| Failure check | Copy where `resolve_link` returns the raw href (no `urljoin`) | Non-zero exit | exit code `1` | Pass |

## Raw Output

```text
{'title': 'Docs', 'url': 'https://example.invalid/docs'}
{'title': 'Getting started', 'url': 'https://example.invalid/guide/start.html'}
{'title': 'Blog', 'url': 'https://other.invalid/blog'}
test_absolute_url_kept_and_whitespace_collapsed (test_extract_links.TestContract.test_absolute_url_kept_and_whitespace_collapsed) ... ok
test_docs_resolves_to_origin_plus_docs (test_extract_links.TestContract.test_docs_resolves_to_origin_plus_docs) ... ok
test_fixture_matches_captured_behavior (test_extract_links.TestContract.test_fixture_matches_captured_behavior) ... ok
test_link_without_href_is_skipped (test_extract_links.TestContract.test_link_without_href_is_skipped) ... ok
test_example_runs_in_fresh_process (test_extract_links.TestNoNetwork.test_example_runs_in_fresh_process) ... ok
test_no_socket_is_opened (test_extract_links.TestNoNetwork.test_no_socket_is_opened) ... ok
test_refactored_matches_working_version (test_extract_links.TestRefactorKeepsContract.test_refactored_matches_working_version) ... ok
test_resolve_link (test_extract_links.TestRefactorKeepsContract.test_resolve_link) ... ok

----------------------------------------------------------------------
Ran 8 tests in 0.021s

OK
```
