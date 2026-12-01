import unittest

from example import InMemoryDocumentStore


class InMemoryDocumentStoreTests(unittest.TestCase):
    def setUp(self):
        self.store = InMemoryDocumentStore()

    def test_insert_update_and_find(self):
        self.store.insert({"id": 1, "name": "Ada"})

        updated = self.store.update(1, {"name": "Grace"})

        self.assertTrue(updated)
        self.assertEqual(self.store.find(1), {"id": 1, "name": "Grace"})

    def test_duplicate_ids_are_rejected(self):
        self.store.insert({"id": 1, "name": "Ada"})

        with self.assertRaisesRegex(ValueError, "duplicate document id"):
            self.store.insert({"id": 1, "name": "Grace"})

        self.assertEqual(self.store.find(1), {"id": 1, "name": "Ada"})

    def test_missing_ids_are_rejected(self):
        with self.assertRaisesRegex(ValueError, "must include an id"):
            self.store.insert({"name": "Ada"})

    def test_update_of_missing_document_returns_false(self):
        self.assertFalse(self.store.update(99, {"name": "Grace"}))
        self.assertIsNone(self.store.find(99))

    def test_update_cannot_change_document_id(self):
        self.store.insert({"id": 1, "name": "Ada"})

        with self.assertRaisesRegex(ValueError, "id cannot be changed"):
            self.store.update(1, {"id": 2})

        self.assertEqual(self.store.find(1), {"id": 1, "name": "Ada"})


if __name__ == "__main__":
    unittest.main()
