# #34 — Save/load compatibility with new fields — Developer notes

## Module contract

`src/persistence.py` validates optional new breed and cleanliness values when reading saves, while required legacy fields remain unchanged. The version number and file location are preserved. `main()` checks for an existing save and offers startup restoration before prompting for a new pet. Invalid files produce a helpful error and a new-pet flow.

## Regression tests

Run `python -m pytest -v tests/test_new_integration.py` from the repository root, followed by `python -m pytest -q`.

## Verification

Review the issue acceptance criteria, preserve the existing public interfaces, and use an MR with a teammate reviewer. After committing, copy a GitLab commit-specific permalink to a relevant docstring or explanatory source comment for issue evidence.
