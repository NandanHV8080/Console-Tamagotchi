# #48 — Interactive minigames — Developer notes

## Module contract

`src/minigames.py` exports `begin` and `respond` with a `MiniGame` dataclass. `GameSession` owns the temporary minigame mode. Random choice is injectable for deterministic testing, and cancellation never calls the reward function.

## Regression tests

Run `python -m pytest -v tests/test_minigames.py` from the repository root, followed by `python -m pytest -q`.

## Verification

Review the issue acceptance criteria, preserve the existing public interfaces, and use an MR with a teammate reviewer. After committing, copy a GitLab commit-specific permalink to a relevant docstring or explanatory source comment for issue evidence.
