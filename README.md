# fjell-lib-firestore · Python

Map keys to Firestore paths with the Python SDK. A conditional write checks the expected Item in a transaction that can be retried.

[Source preview 0.1.0a1](https://github.com/fjellgrunn/python-lib-firestore/tree/4e9c825a0abc87eccd5b9368979a674735c71f24) · [Tests](tests) · [Integration checks](docs/playbooks.md)

## Guard a document update

Keep the complete key in the document path. Read the current Item, replace it only if its value still matches the expected snapshot and check the stored key on return. Retryable transaction handlers must avoid external side effects.

**Public API** · `Firestore`

## Install in an application

Use Python 3.11 or later with Git. Run this in a virtual environment.

```sh
python -m pip install 'fjell-lib-firestore @ git+https://github.com/fjellgrunn/python-lib-firestore@4e9c825a0abc87eccd5b9368979a674735c71f24'
```

[API reference](https://getfjell.com/lib-firestore.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-lib-firestore) · [Dependencies](https://getfjell.com/architecture.html?language=python#part-lib-firestore)

## Implementation details

A document path combines a dedicated prefix and a validated root-first route.
Each Item is a separate document with its complete key and a JSON-compatible field map.
The Python adapter compares inside an SDK transaction. The Rust adapter uses a document
update time as a precondition. Their wire format uses ISO string event times.
Choose one ID type per route. Plan for Firestore field limits and avoid nested arrays.
Removing a parent does not remove subcollections.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

Pass an authenticated Firestore SDK client and a typed Route to
`Firestore(client, route, namespace="sample")`. The host chooses the project and
credential scope. The adapter never lists collections or deletes descendants.

## Component boundary

- Python distribution `fjell-lib-firestore` exposes `fjell_lib_firestore`. See the [implementation](src/fjell_lib_firestore/__init__.py) and [contract tests](tests).
- Related libraries · [types](https://github.com/fjellgrunn/python-types) · [core](https://github.com/fjellgrunn/python-core) · [validation](https://github.com/fjellgrunn/python-validation) · [http-api](https://github.com/fjellgrunn/python-http-api)
- The [component guide](https://getfjell.com/lib-firestore.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-lib-firestore)

## Test with an isolated emulator

On Linux with Docker, Bash, curl and sha256sum, run the same test used in CI.

```sh
bash tests/with-emulator.sh python -m pytest
```

The script starts a pinned, disposable emulator on loopback port 8787,
runs the tests and stops that container. Reserve the port before starting. No
cloud credentials are needed. The regular offline tests omit the emulator exercise.
An emulator cannot establish live IAM, quota or production consistency behavior.
