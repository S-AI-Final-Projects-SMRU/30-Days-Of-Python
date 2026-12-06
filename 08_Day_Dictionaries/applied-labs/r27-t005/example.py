"""Inventory mapping with signed stock changes (R27-T005, Day 8).

apply_changes({"tea": 3}, {"tea": -2, "coffee": 4}) returns {"tea": 1, "coffee": 4}.
A change that would make any stock negative, such as {"tea": -4}, raises
NegativeStockError and the original dictionary is left unchanged.

Contribution focus: time, storage and events are injected, not hidden.
InventoryService takes a storage object, a clock and an event list, so a run
uses only local, repeatable fixtures. run_scenario() runs the fixture in its
own folder, and two isolated runs produce exactly the same result.
"""

from __future__ import annotations

import json
from pathlib import Path

FIXTURE = {
    "start": {"tea": 3},
    "changes": [{"tea": -2, "coffee": 4}, {"tea": -4}],
    "expected_after_first": {"tea": 1, "coffee": 4},
}


class NegativeStockError(ValueError):
    """A change would make an item's stock go below zero."""


def apply_changes(stock: dict[str, int], changes: dict[str, int]) -> dict[str, int]:
    """Return a new dict with the signed changes applied; never modify stock."""
    updated = stock.copy()
    for item, delta in changes.items():
        updated[item] = updated.get(item, 0) + delta
    negative = {item: qty for item, qty in updated.items() if qty < 0}
    if negative:
        raise NegativeStockError(f"stock would go negative: {negative}")
    return updated


class JsonFileStorage:
    """Storage injected into the service: one JSON file in a given folder."""

    def __init__(self, path: str | Path):
        self.path = Path(path)

    def load(self) -> dict[str, int]:
        return json.loads(self.path.read_text(encoding="utf-8"))

    def save(self, stock: dict[str, int]) -> None:
        self.path.write_text(json.dumps(stock, sort_keys=True), encoding="utf-8")


class FixedClock:
    """Injected clock: returns a fixed start time plus one second per call."""

    def __init__(self, start: str = "2026-01-01T00:00:"):
        self.start = start
        self.ticks = 0

    def __call__(self) -> str:
        stamp = f"{self.start}{self.ticks:02d}"
        self.ticks += 1
        return stamp


class InventoryService:
    """Applies changes using injected storage, clock and event list."""

    def __init__(self, storage, clock, events: list):
        self.storage = storage
        self.clock = clock
        self.events = events

    def apply(self, changes: dict[str, int]) -> dict[str, int]:
        stock = self.storage.load()
        try:
            updated = apply_changes(stock, changes)
        except NegativeStockError:
            self.events.append({"time": self.clock(), "type": "rejected", "changes": changes})
            raise
        self.storage.save(updated)
        self.events.append({"time": self.clock(), "type": "applied", "changes": changes})
        return updated


def run_scenario(folder: str | Path) -> dict:
    """Run FIXTURE in folder with a fresh storage file, clock and event list."""
    storage = JsonFileStorage(Path(folder) / "stock.json")
    storage.save(FIXTURE["start"])
    service = InventoryService(storage, FixedClock(), events=[])
    for changes in FIXTURE["changes"]:
        try:
            service.apply(changes)
        except NegativeStockError:
            pass
    return {
        "final_stock": storage.load(),
        "events": service.events,
        "file_text": storage.path.read_text(encoding="utf-8"),
    }


if __name__ == "__main__":
    import tempfile

    stock = {"tea": 3}
    print("apply_changes({'tea': 3}, {'tea': -2, 'coffee': 4}) =", apply_changes(stock, {"tea": -2, "coffee": 4}))
    try:
        apply_changes(stock, {"tea": -4})
    except NegativeStockError as error:
        print("apply_changes({'tea': 3}, {'tea': -4}) raised:", error)
    print("original after both calls:", stock)

    runs = []
    for _ in range(2):
        with tempfile.TemporaryDirectory() as folder:
            runs.append(run_scenario(folder))
    print("scenario result:", json.dumps(runs[0], sort_keys=True))
    print("two isolated runs agree:", runs[0] == runs[1])
