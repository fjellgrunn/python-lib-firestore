# Fjell lib-firestore for Python playbooks

## Change the component

1. Create a disposable namespace and write two entry-zero documents under different accounts.
2. Race two creates for one path. Check exactly one success and compare the complete winner.
3. Replace using a snapshot, then submit a stale replace and delete. Both must fail.
4. Corrupt the key inside a disposable test document. Verify a read fails before projection.
5. Keep external side effects outside retryable transactions. Check production IAM, security rules,
   indexes and quotas separately from the emulator.

## Verify in isolation

Use a clean checkout with Python 3.11+ and Git. The following commands exercise this package.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_lib_firestore --cov-branch
python -m build
```

## Check downstream compatibility

Pin the new commit in a disposable checkout of the [Python integration repository](https://github.com/fjellgrunn/python).
Update each intervening dependent in order so all callers use one copy of each typed contract.
Re-run the account and storage exercises and compare the output with the
[shared fixture](https://github.com/fjellgrunn/graph-api/blob/main/fixtures/items.json).
Read the [cross-language playbook](https://getfjell.com/agents.html#exchange) before
changing identity, wire data or ordering. Preserve the last known working references
until downstream verification finishes. Restore those references if it fails.


## Test with an isolated emulator

On Linux with Docker, Bash, curl and sha256sum, run the same test used in CI.

```sh
bash tests/with-emulator.sh python -m pytest
```

The script starts a pinned, disposable emulator on loopback port 8787,
runs the tests and stops that container. Reserve the port before starting. No
cloud credentials are needed. The regular offline tests omit the emulator exercise.
An emulator cannot establish live IAM, quota or production consistency behavior.
