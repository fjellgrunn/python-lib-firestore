# Verify fjell-lib-firestore 0.1.0a1

## Reproduce from source

[Baseline 0.1.0a1 at 4e9c825a0abc](https://github.com/fjellgrunn/python-lib-firestore/tree/4e9c825a0abc87eccd5b9368979a674735c71f24) · [Evidence file](https://github.com/fjellgrunn/python-lib-firestore/blob/4e9c825a0abc87eccd5b9368979a674735c71f24/tests/test_contract.py)

Run source checks only from a clean, trusted checkout. An installed package may omit the test suite. Read the test file, fixtures, hooks and service requirements before running any commands. Installation may download dependencies and execute project build steps.

Start in a fresh Python 3.11+ virtual environment with Git available. Read skipped-test reasons. A skipped service case gives no backend result. Keep cloud credentials out of the test. Use a disposable emulator and test namespace for any actual write.

```sh
python -m pip install -e '.[dev]'
python -m pip check
python -m pytest -q tests/test_contract.py
```

## Test the consumer separately

The following is a proposed application exercise. The linked source check covers one part of the problem. It cannot certify the consuming application.

1. Use an emulator and an empty namespace. Create a root record and a child, then read both. Keep the child's complete key and observed document version.
2. **Observe success.** A second client can read the committed values and the child remains associated with its original owner.
3. **Break one assumption.** Race creates with different payloads and then replay an obsolete change. Check that the loser cannot overwrite the winner. State which condition the adapter actually enforces.
4. **Check the boundary.** An emulator can exercise data operations. Production IAM, indexes, composite query costs and service contention still need separate verification.

Start with an assertion that fails for the intended reason. A missing tool, permission failure or skipped case cannot serve as that failure. Restore the correct implementation, repeat both checks and keep the failing fixture in the suite.

## Handoff

Return the emulator version, precondition used, winner readback and any missing live-service evidence.

Record the revision, runtime, command, exit status and skipped services. Separate the observed baseline, the observed application result and what remains unverified. Stop when the version or surface differs from the one reviewed. Request an updated source reference before proceeding.

[Integration](use.md) · [Machine contract](../FJELL_AGENT.json)
