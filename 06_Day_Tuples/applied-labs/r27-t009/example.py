"""Translate a tuple of 2D points by (dx, dy) (R27-T009, Day 6).

translate(((1, 2), (3, 4)), 2, -1) returns ((3, 1), (5, 3)).
Tuples are immutable, so the function builds NEW tuples; the input is never
changed.

Contribution focus: an input-scale experiment. Instead of timing the code and
demanding it be "fast enough" (which depends on the machine), we run three
bounded input sizes (1, 100 and 10,000 points), check the answer is correct at
every size, and report how many operations were done. The count must be
exactly 2 additions per point (x + dx and y + dy), so the work grows linearly.
"""

from __future__ import annotations

Point = tuple[int, int]

SIZES = (1, 100, 10_000)


class AddCounter:
    """Counts every coordinate addition performed."""

    def __init__(self):
        self.additions = 0

    def add(self, a: int, b: int) -> int:
        self.additions += 1
        return a + b


def translate(points: tuple[Point, ...], dx: int, dy: int, counter: AddCounter | None = None) -> tuple[Point, ...]:
    """Return a new tuple of points, each shifted by (dx, dy)."""
    counter = counter or AddCounter()
    return tuple((counter.add(x, dx), counter.add(y, dy)) for x, y in points)


def make_points(n: int) -> tuple[Point, ...]:
    """Deterministic bounded input: (0, 0), (1, 2), (2, 4), ..."""
    return tuple((i, 2 * i) for i in range(n))


def scale_experiment(dx: int = 2, dy: int = -1) -> list[dict]:
    """Run each size once; report correctness and operation counts (no timing)."""
    report = []
    for n in SIZES:
        points = make_points(n)
        before = points
        counter = AddCounter()
        moved = translate(points, dx, dy, counter)
        correct = all(mx == x + dx and my == y + dy for (x, y), (mx, my) in zip(points, moved))
        report.append({
            "points": n,
            "additions": counter.additions,
            "additions_per_point": counter.additions / n,
            "correct": correct and len(moved) == n,
            "input_unchanged": points is before and points == make_points(n),
        })
    return report


if __name__ == "__main__":
    points = ((1, 2), (3, 4))
    print(f"translate({points}, 2, -1) = {translate(points, 2, -1)}")
    print(f"input after call: {points}")
    print()
    print(f"{'points':>7} {'additions':>10} {'per point':>10} {'correct':>8} {'unchanged':>10}")
    for row in scale_experiment():
        print(f"{row['points']:>7} {row['additions']:>10} {row['additions_per_point']:>10} "
              f"{str(row['correct']):>8} {str(row['input_unchanged']):>10}")
