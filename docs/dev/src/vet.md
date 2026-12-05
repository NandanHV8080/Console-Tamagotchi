# #36 — Take the pet to the vet — Developer notes

## Module contract

`src/vet.py` exports `HEAL_AMOUNT` and `heal(pet)`. It returns user text and only mutates health when permitted.

## Regression tests

Run `python -m pytest -v tests/test_vet.py` from the repository root, followed by `python -m pytest -q`.

## Verification

Review the issue acceptance criteria, preserve the existing public interfaces, and use an MR with a teammate reviewer. After committing, copy a GitLab commit-specific permalink to a relevant docstring or explanatory source comment for issue evidence.
