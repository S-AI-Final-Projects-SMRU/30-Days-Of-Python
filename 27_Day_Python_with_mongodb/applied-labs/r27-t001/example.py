"""Minimal document-store interface and in-memory test adapter (R27-T001).

Unlike a real MongoDB integration (which uses ``pymongo.MongoClient``,
network I/O, BSON ``ObjectId`` keys, and ``$set`` update operators against a
live database cluster), ``InMemoryDocumentStore`` keeps all documents in a
local Python dictionary for fast, deterministic unit testing.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from copy import deepcopy
from typing import Any


class DuplicateDocumentError(ValueError):
    """Raised when inserting a document whose ``id`` already exists."""


class DocumentNotFoundError(KeyError):
    """Raised when updating a document ``id`` that does not exist."""


class DocumentStore(ABC):
    """Small contract for basic document-store operations."""

    @abstractmethod
    def insert(self, document: dict[str, Any]) -> dict[str, Any]:
        """Insert a document containing a unique ``id`` field."""

    @abstractmethod
    def find(self, doc_id: Any) -> dict[str, Any] | None:
        """Return the document matching ``doc_id``, or ``None`` if absent."""

    @abstractmethod
    def update(self, doc_id: Any, updates: dict[str, Any]) -> dict[str, Any]:
        """Apply ``updates`` to the document identified by ``doc_id``."""


class InMemoryDocumentStore(DocumentStore):
    """In-memory test adapter implementing ``DocumentStore`` without MongoDB."""

    is_real_mongodb: bool = False

    def __init__(self) -> None:
        self._documents: dict[Any, dict[str, Any]] = {}

    def insert(self, document: dict[str, Any]) -> dict[str, Any]:
        if "id" not in document:
            raise ValueError("Document must include an 'id' field.")
        doc_id = document["id"]
        if doc_id in self._documents:
            raise DuplicateDocumentError(f"Duplicate document id: {doc_id!r}")
        stored = deepcopy(document)
        self._documents[doc_id] = stored
        return deepcopy(stored)

    def find(self, doc_id: Any) -> dict[str, Any] | None:
        doc = self._documents.get(doc_id)
        return deepcopy(doc) if doc is not None else None

    def update(self, doc_id: Any, updates: dict[str, Any]) -> dict[str, Any]:
        if doc_id not in self._documents:
            raise DocumentNotFoundError(f"Document id not found: {doc_id!r}")
        if "id" in updates and updates["id"] != doc_id:
            raise ValueError("Document 'id' cannot be changed during update.")
        self._documents[doc_id].update(deepcopy(updates))
        return deepcopy(self._documents[doc_id])


def run_example() -> dict[str, Any]:
    """Run the smallest complete contract example and return final lookup."""
    store: DocumentStore = InMemoryDocumentStore()
    inserted = store.insert({"id": 1, "name": "Ada"})
    updated = store.update(1, {"name": "Grace"})
    found = store.find(1)

    duplicate_rejected = False
    try:
        store.insert({"id": 1, "name": "Duplicate"})
    except DuplicateDocumentError:
        duplicate_rejected = True

    return {
        "inserted": inserted,
        "updated": updated,
        "found": found,
        "duplicate_rejected": duplicate_rejected,
    }


if __name__ == "__main__":
    result = run_example()
    print("Inserted:", result["inserted"])
    print("Updated:", result["updated"])
    print("Find(1):", result["found"])
    print("Duplicate ID rejected:", result["duplicate_rejected"])
