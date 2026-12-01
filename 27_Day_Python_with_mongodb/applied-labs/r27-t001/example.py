"""A small, local document store for practicing MongoDB-style operations."""

from copy import deepcopy


class DocumentStore:
    """Interface for the document operations used by this example."""

    def insert(self, document):
        raise NotImplementedError

    def find(self, document_id):
        raise NotImplementedError

    def update(self, document_id, changes):
        raise NotImplementedError


class InMemoryDocumentStore(DocumentStore):
    """Test adapter that keeps documents in memory instead of MongoDB."""

    def __init__(self):
        self._documents = {}

    def insert(self, document):
        if "id" not in document:
            raise ValueError("document must include an id")

        document_id = document["id"]
        if document_id in self._documents:
            raise ValueError("duplicate document id: {!r}".format(document_id))

        self._documents[document_id] = deepcopy(document)

    def find(self, document_id):
        document = self._documents.get(document_id)
        return deepcopy(document) if document is not None else None

    def update(self, document_id, changes):
        if document_id not in self._documents:
            return False
        if "id" in changes and changes["id"] != document_id:
            raise ValueError("document id cannot be changed")

        self._documents[document_id].update(deepcopy(changes))
        return True


def main():
    store = InMemoryDocumentStore()
    store.insert({"id": 1, "name": "Ada"})
    store.update(1, {"name": "Grace"})
    print(store.find(1))


if __name__ == "__main__":
    main()
