"""Even numbers -> their squares with a comprehension (R27-T004, Day 13).

even_squares([-2, -1, 0, 1, 2]) returns {-2: 4, 0: 0, 2: 4}. An input with only
odd numbers returns {}. The input list is never modified.

Contribution focus: the invariant that connects the input (state) to the
output, checked after every step of a short sequence of operations:

    output == {n: n * n for every even n in the current list}
    i.e. keys are exactly the even values in the list, each value is key ** 2,
    and building the output never changes the list.
"""

from __future__ import annotations

EXPECTED = [
    {"input": [-2, -1, 0, 1, 2], "output": {-2: 4, 0: 0, 2: 4}},
    {"input": [1, 3, 5], "output": {}},
]


def even_squares(numbers: list[int]) -> dict[int, int]:
    """Map each even integer in numbers to its square, without changing numbers."""
    return {n: n * n for n in numbers if n % 2 == 0}


def invariant_holds(numbers: list[int], mapping: dict[int, int]) -> bool:
    """True when mapping is exactly the evens of numbers mapped to their squares."""
    evens = {n for n in numbers if n % 2 == 0}
    return set(mapping) == evens and all(mapping[n] == n * n for n in evens)


def run_operations(start: list[int], operations: list[tuple[str, int]]) -> list[dict]:
    """Apply ("append", x) / ("remove", x) steps to a copy of start.

    After every step the mapping is rebuilt and the invariant is checked.
    Returns one snapshot per step; start itself is left unchanged.
    """
    state = list(start)
    snapshots = []
    for action, value in operations:
        if action == "append":
            state.append(value)
        elif action == "remove":
            state.remove(value)
        else:
            raise ValueError(f"unknown operation: {action!r}")
        before = list(state)
        mapping = even_squares(state)
        snapshots.append({
            "step": f"{action} {value}",
            "state": list(state),
            "mapping": mapping,
            "invariant": invariant_holds(state, mapping) and state == before,
        })
    return snapshots


if __name__ == "__main__":
    for case in EXPECTED:
        numbers = case["input"]
        copy = list(numbers)
        result = even_squares(numbers)
        print(f"{numbers} -> {result}")
        print(f"  matches expected: {result == case['output']}, input unchanged: {numbers == copy}")

    print("Sequence starting from [-2, -1, 0, 1, 2]:")
    for snap in run_operations([-2, -1, 0, 1, 2], [("append", 4), ("remove", -2), ("append", 7), ("remove", 0)]):
        print(f"  {snap['step']:<10} state={snap['state']} mapping={snap['mapping']} invariant={snap['invariant']}")
