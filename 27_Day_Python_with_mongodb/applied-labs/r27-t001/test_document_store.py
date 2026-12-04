"""Unit tests for the R27-T001 document-store interface and in-memory adapter."""

import unittest

from example import (
    DocumentNotFoundError,
    DocumentStore,
    DuplicateDocumentError,
    InMemoryDocumentStore,
    run_example,
)


class TestInMemoryDocumentStore(unittest.TestCase):
    def test_insert_update_and_find_contract(self) -> None:
        store = InMemoryDocumentStore()
        inserted = store.insert({"id": 1, "name": "Ada"})
        self.assertEqual(inserted, {"id": 1, "name": "Ada"})

        updated = store.update(1, {"name": "Grace"})
        self.assertEqual(updated, {"id": 1, "name": "Grace"})

        found = store.find(1)
        self.assertIsNotNone(found)
        self.assertEqual(found["name"], "Grace")

    def test_duplicate_id_is_rejected(self) -> None:
        store = InMemoryDocumentStore()
        store.insert({"id": 1, "name": "Ada"})

        with self.assertRaises(DuplicateDocumentError):
            store.insert({"id": 1, "name": "Grace"})

        self.assertEqual(store.find(1), {"id": 1, "name": "Ada"})

    def test_distinguished_from_real_mongodb_and_isolates_mutations(self) -> None:
        store = InMemoryDocumentStore()
        self.assertIsInstance(store, DocumentStore)
        self.assertFalse(store.is_real_mongodb)

        payload = {"id": 1, "name": "Ada"}
        returned = store.insert(payload)
        payload["name"] = "MutatedCaller"
        returned["name"] = "MutatedReturn"

        self.assertEqual(store.find(1), {"id": 1, "name": "Ada"})

    def test_missing_document_and_example_runner(self) -> None:
        store = InMemoryDocumentStore()
        self.assertIsNone(store.find(999))

        with self.assertRaises(DocumentNotFoundError):
            store.update(999, {"name": "Grace"})

        summary = run_example()
        self.assertEqual(summary["found"], {"id": 1, "name": "Grace"})
        self.assertTrue(summary["duplicate_rejected"])


if __name__ == "__main__":
    unittest.main()
