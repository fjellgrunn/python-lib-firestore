from __future__ import annotations

from typing import Any

from fjell_core import Conflict, Duplicate
from fjell_http_api import Route
from fjell_types import Item, Key, check, kind
from fjell_validation import same_identity


class Firestore:
    """One JSON-compatible Fjell item per Firestore document."""

    def __init__(self, client: Any, route: Route, *, namespace: str):
        self.client = client
        self.route = route
        self.prefix = "fjell/" + kind(namespace)

    def _doc(self, key: Key) -> Any:
        path = self.route.path(key)
        check(
            not any(s.startswith("__") and s.endswith("__") for s in path.split("/")),
            "reserved document segment",
        )
        return self.client.document(self.prefix + path)

    def create(self, item: Item) -> None:
        from google.api_core.exceptions import AlreadyExists

        try:
            self._doc(item.key).create(item.to_dict())
        except AlreadyExists as exc:
            raise Duplicate from exc

    def get(self, key: Key) -> Item | None:
        snapshot = self._doc(key).get()
        if not snapshot.exists:
            return None
        item = Item(snapshot.to_dict())
        check(item.key == key, "document identity mismatch")
        return item

    def _change(self, expected: Item, replacement: Item | None) -> None:
        from google.cloud.firestore import transactional

        ref = self._doc(expected.key)

        def operation(transaction: Any) -> None:
            current = ref.get(transaction=transaction)
            if not current.exists or Item(current.to_dict()) != expected:
                raise Conflict
            if replacement is None:
                transaction.delete(ref)
            else:
                transaction.set(ref, replacement.to_dict())

        transactional(operation)(self.client.transaction())

    def replace(self, expected: Item, replacement: Item) -> None:
        same_identity(expected, replacement)
        self._change(expected, replacement)

    def remove(self, expected: Item) -> None:
        self._change(expected, None)
