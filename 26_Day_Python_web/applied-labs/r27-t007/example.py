"""Pure request handler that adds two JSON numbers (R27-T007, Day 26).

handle_add('{"a": 2, "b": 3}') returns (200, {"sum": 5}).
A missing field gives 400, and string inputs such as {"a": "2", "b": 3} are
rejected with 400. The handler takes the raw request body (text) and returns
(status, payload), so it needs no web framework and can be tested directly.
flask_app.py adapts it to Flask only after these pure tests pass.

Contribution focus: add_with_trace() records every intermediate state
(input -> parsed -> validated -> sum -> output), which gives the worked
explanation in the README. The README example is run by the tests.
"""

from __future__ import annotations

import json


def _is_number(value) -> bool:
    # bool is a subclass of int, so True/False must be excluded explicitly.
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def add_with_trace(body: str) -> tuple[int, dict, list[tuple[str, object]]]:
    """Handle the request body and record each step as (stage, value)."""
    trace: list[tuple[str, object]] = [("input", body)]

    def finish(status: int, payload: dict):
        trace.append(("output", (status, payload)))
        return status, payload, trace

    try:
        data = json.loads(body)
    except (json.JSONDecodeError, TypeError):
        return finish(400, {"error": "body must be valid JSON"})
    trace.append(("parsed", data))

    if not isinstance(data, dict):
        return finish(400, {"error": "body must be a JSON object"})
    for name in ("a", "b"):
        if name not in data:
            return finish(400, {"error": f"missing field: {name}"})
        if not _is_number(data[name]):
            return finish(400, {"error": f"{name} must be a number"})
    a, b = data["a"], data["b"]
    trace.append(("validated", (a, b)))

    total = a + b
    trace.append(("sum", total))
    return finish(200, {"sum": total})


def handle_add(body: str) -> tuple[int, dict]:
    """The pure handler: request body in, (status, payload) out."""
    status, payload, _ = add_with_trace(body)
    return status, payload


if __name__ == "__main__":
    for body in ['{"a": 2, "b": 3}', '{"a": 2}', '{"a": "2", "b": 3}']:
        print(f"{body:<22} -> {handle_add(body)}")
    print()
    print("Worked trace for {\"a\": 2, \"b\": 3}:")
    for stage, value in add_with_trace('{"a": 2, "b": 3}')[2]:
        print(f"  {stage}: {value!r}")
