"""Pure request handler that adds two JSON numbers (R27-T010, Day 26).

handle_add('{"a": 2, "b": 3}') returns (200, {"sum": 5}).
A missing field gives 400, and string inputs such as {"a": "2", "b": 3} are
rejected with 400. The handler is a plain function (raw body text in,
(status, payload) out), so it is tested without a server. flask_app.py adapts
it to Flask only after the pure tests pass.

Contribution focus: a regression guard. The DECISIVE CONDITION is the one line
that rejects non-numbers (marked below). test_mutant.py builds a temporary
copy of this module with that single line weakened, and checks that a focused
test passes on this file but fails on the mutant.
"""

from __future__ import annotations

import json


def is_number(value) -> bool:
    """Only real JSON numbers count; bool is excluded because bool is a subclass of int."""
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def handle_add(body: str) -> tuple[int, dict]:
    """The pure handler: request body text in, (status, payload) out."""
    try:
        data = json.loads(body)
    except (json.JSONDecodeError, TypeError):
        return 400, {"error": "body must be valid JSON"}
    if not isinstance(data, dict):
        return 400, {"error": "body must be a JSON object"}

    for name in ("a", "b"):
        if name not in data:
            return 400, {"error": f"missing field: {name}"}
        if not is_number(data[name]):  # DECISIVE CONDITION
            return 400, {"error": f"{name} must be a number"}

    return 200, {"sum": data["a"] + data["b"]}


if __name__ == "__main__":
    for body in ['{"a": 2, "b": 3}', '{"a": 2}', '{"a": "2", "b": 3}']:
        print(f"{body:<22} -> {handle_add(body)}")
