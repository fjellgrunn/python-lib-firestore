import os
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from uuid import uuid4

import pytest
from fjell_core import Conflict, Duplicate
from fjell_http_api import Route, Segment
from fjell_types import Invalid, Item, Key, loads
from google.auth.credentials import AnonymousCredentials
from google.cloud import firestore

from fjell_lib_firestore import Firestore

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]

ROUTE = Route(
    (
        Segment("accounts", "account"),
        Segment("statements", "statement"),
        Segment("entries", "entry", "int"),
    )
)
PATH = "/accounts/acct-7/statements/2026-11/entries/0"
HOST = "127.0.0.1:8787"
ENV = "FIRESTORE_EMULATOR_HOST"


def make(namespace):
    assert os.environ[ENV] == HOST
    return Firestore(
        firestore.Client(project="demo-fjell", credentials=AnonymousCredentials()),
        ROUTE,
        namespace=namespace,
    )


def corrupt(store, wrong):
    store._doc(ENTRY.key).set(wrong.to_dict())


def test_reserved_name():
    bad = Key("account", "__reserved__").child("statement", "2026-11").child("entry", 0)
    with pytest.raises(Invalid):
        Firestore(None, ROUTE, namespace="lab").get(bad)


def test_invalid_namespace_or_wrong_key():
    with pytest.raises(Invalid):
        Firestore(None, ROUTE, namespace="../escape")
    with pytest.raises(Invalid):
        Firestore(None, ROUTE, namespace="lab").replace(ENTRY, ITEMS[-1])
    with pytest.raises(Invalid):
        Firestore(None, ROUTE, namespace="lab").get(ITEMS[0].key)


@pytest.mark.skipif(not os.getenv(ENV), reason="use tests/with-emulator.sh")
def test_emulator_round_trip_race_and_parent_scope():
    store = make("run" + uuid4().hex)
    assert store.get(ENTRY.key) is None
    store.create(ENTRY)
    changed = ENTRY.with_fields(category="updated")
    with pytest.raises(Duplicate):
        store.create(changed)
    assert store.get(ENTRY.key) == ENTRY
    store.replace(ENTRY, changed)
    with pytest.raises(Conflict):
        store.replace(ENTRY, ENTRY)
    with pytest.raises(Conflict):
        store.remove(ENTRY)
    assert store.get(ENTRY.key) == changed
    store.remove(changed)
    with pytest.raises(Conflict):
        store.remove(changed)
    assert store.get(ENTRY.key) is None
    other = Key("account", "acct-8").child("statement", "2026-11").child("entry", 0)
    foreign = Item({**ENTRY.to_dict(), "key": other.to_dict()})
    store.create(foreign)

    def attempt(n):
        item = ENTRY.with_fields(revision=n)
        try:
            store.create(item)
        except Duplicate:
            return None
        return item

    with ThreadPoolExecutor(2) as pool:
        winners = [i for i in pool.map(attempt, [1, 2]) if i is not None]
    assert winners == [store.get(ENTRY.key)]
    assert store.get(other) == foreign
    corrupt(store, foreign)
    with pytest.raises(Invalid):
        store.get(ENTRY.key)
