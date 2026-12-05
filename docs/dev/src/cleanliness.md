# #47 — Clean and bathe the pet — Developer notes

## Module contract

`src/hygiene.py` owns CLEAN_GAIN, BATH_ENERGY_COST, DIRT_PER_TICK, DIRTY_THRESHOLD and HEALTH_LOSS_PER_DIRTY_TICK. `advance_hygiene` applies damage tick by tick, preventing damage before the threshold is crossed.

## Regression tests

Run `python -m pytest -v tests/test_hygiene.py` from the repository root, followed by `python -m pytest -q`.

## Verification

Review the issue acceptance criteria, preserve the existing public interfaces, and use an MR with a teammate reviewer. After committing, copy a GitLab commit-specific permalink to a relevant docstring or explanatory source comment for issue evidence.
