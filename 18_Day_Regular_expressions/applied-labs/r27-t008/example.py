"""Extract a YYYY-MM-DD token with named groups, then validate it (R27-T008, Day 18).

Two separate steps:
1. The regex only finds something that LOOKS like a date, using the named
   groups year, month and day.
2. datetime.date() checks that it is a REAL calendar date.

So "2024-02-29" is accepted (2024 is a leap year), "2023-02-29" matches the
pattern but is rejected, and text with no token gives no result.

Contribution focus: DateScanner keeps running after an error or an empty
result. The demo shows the invalid state, then the empty state, then a
successful recovery on the next valid input, all in the same scanner and the
same process, without restarting.
"""

from __future__ import annotations

import re
from datetime import date

DATE_TOKEN = re.compile(r"\b(?P<year>\d{4})-(?P<month>\d{2})-(?P<day>\d{2})\b")


def find_token(text: str) -> dict[str, str] | None:
    """Step 1: return the named groups of the first date-like token, or None."""
    match = DATE_TOKEN.search(text)
    return match.groupdict() if match else None


def validate(groups: dict[str, str]) -> date:
    """Step 2: turn the groups into a real date; raises ValueError if impossible."""
    return date(int(groups["year"]), int(groups["month"]), int(groups["day"]))


def extract_date(text: str) -> dict:
    """Return {"status": "ok" | "invalid" | "empty", ...} for one piece of text."""
    groups = find_token(text)
    if groups is None:
        return {"status": "empty", "date": None}
    token = f"{groups['year']}-{groups['month']}-{groups['day']}"
    try:
        return {"status": "ok", "date": validate(groups).isoformat()}
    except ValueError as error:
        return {"status": "invalid", "date": None, "token": token, "error": str(error)}


class DateScanner:
    """Processes inputs one after another; an error never stops it."""

    def __init__(self):
        self.history: list[dict] = []
        self.last_valid: str | None = None

    def process(self, text: str) -> dict:
        result = extract_date(text)
        self.history.append(result)
        if result["status"] == "ok":
            self.last_valid = result["date"]
        return result


SESSION = [
    "Invoice dated 2023-02-29 is overdue",  # matches the pattern, not a real date
    "No date in this line",                 # empty: no token at all
    "Leap day 2024-02-29 works",            # recovery: next valid input
]


if __name__ == "__main__":
    scanner = DateScanner()
    for text in SESSION:
        result = scanner.process(text)
        print(f"{text!r:<40} -> {result}")
    print("last valid date after recovery:", scanner.last_valid)
