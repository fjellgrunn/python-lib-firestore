# Source map · fjell-lib-firestore 0.1.0a1

Inspect `fjell_lib_firestore`. Confirm the distribution and the loaded module belong to the same virtual environment.

## Start here

- [`Firestore`](https://github.com/fjellgrunn/python-lib-firestore/blob/4e9c825a0abc87eccd5b9368979a674735c71f24/src/fjell_lib_firestore/__init__.py#L11) · declaration

Inject a client, route and namespace. Use the emulator to inspect update-time checks and reject a different stored key. Translate absence separately from a client or permission error.

Use these anchors to inspect the declarations and the relevant examples in a single revision. A file path is a reference for reading source. It does not grant a supported deep import. Confirm argument and return types before editing the caller.

## Read a check before implementing

- [`test_reserved_name`](https://github.com/fjellgrunn/python-lib-firestore/blob/4e9c825a0abc87eccd5b9368979a674735c71f24/tests/test_contract.py#L43)
- [`test_invalid_namespace_or_wrong_key`](https://github.com/fjellgrunn/python-lib-firestore/blob/4e9c825a0abc87eccd5b9368979a674735c71f24/tests/test_contract.py#L49)
- [`test_emulator_round_trip_race_and_parent_scope`](https://github.com/fjellgrunn/python-lib-firestore/blob/4e9c825a0abc87eccd5b9368979a674735c71f24/tests/test_contract.py#L59)

The [reference file](https://github.com/fjellgrunn/python-lib-firestore/blob/4e9c825a0abc87eccd5b9368979a674735c71f24/tests/test_contract.py) comes from `4e9c825a0abc87eccd5b9368979a674735c71f24`. Its SHA-256 is `cb9b0b11565a48d80ff2407a6e2ffa76bc276672e11cad721c08d7ae837c592b`. Compare the complete file at that commit with the recorded bytes if there is a version discrepancy.

## Catch the wrong result

Race creates with different payloads and then replay an obsolete change. Check that the loser cannot overwrite the winner. State which condition the adapter actually enforces.

[Run the source checks](verify.md) · [Plan an integration](use.md)
