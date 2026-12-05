# Test results — Console Tamagotchi

[README](../../../README.md#testing-and-quality-assurance) · [Testing guide](index.md) · [Bug fix evidence](bug-fixes.md) · [Acceptance checklist](acceptance-checklist.md)

## Summary

The combined source snapshot passed **140 of 140 automated pytest cases across 16 files, with 0 failures**. Tests cover aging, shared state, naming, core command dispatch, care, feelings, persistence, breeds, renaming, hygiene, veterinary care and minigames. Additional direct assertions and terminal transcripts verify selected behavior independently. The final CLI acceptance run is not yet available; this result does not certify every final feature as reachable through the terminal.

## Environment and scope

| Item | Recorded value |
| --- | --- |
| Base repository | `56e370c4bd4fedf6c81ced6f672d0da1ec3d10e8` (archive commit identifier) |
| Combined test inputs | Base plus the four supplied feature-code sets, preserving their paths |
| OS | Linux (x86_64) |
| Python | 3.13.5 |
| pytest | pytest 9.0.2 |
| Command | `python -m pytest -v` |
| Result | `140 passed in 0.19s` |
| Baseline | 124 passed on the unmodified base archive |

The combined files are a local test assembly, not a verified remote commit. This run used Python 3.13.5; the project's recommended runtime remains Python 3.12. Final tests should be rerun on the team's target machines after all code is merged.

## Automated tests by file

| Test file | Coverage focus | Passed | Failed |
| --- | --- | ---: | ---: |
| [test_aging.py](../../../tests/test_aging.py) | Stages, clock and aging restore validation | 45 | 0 |
| [test_breeds.py](../../../tests/test_breeds.py) | Presets, initial needs and invalid menu choices | 2 | 0 |
| [test_care.py](../../../tests/test_care.py) | Feed, sleep and recovery restrictions | 6 | 0 |
| [test_feeding_full_bug.py](../../../tests/test_feeding_full_bug.py) | Full pet message and ordinary feeding regression | 2 | 0 |
| [test_feelings.py](../../../tests/test_feelings.py) | Contextual feedback and non-mutation | 7 | 0 |
| [test_game.py](../../../tests/test_game.py) | Wait, help and input validation | 12 | 0 |
| [test_hygiene.py](../../../tests/test_hygiene.py) | Cleaning, bathing, decay, dirty mood and death guard | 4 | 0 |
| [test_integration.py](../../../tests/test_integration.py) | Core command routing and care loop | 7 | 0 |
| [test_minigames.py](../../../tests/test_minigames.py) | Win/loss, invalid input, cancellation and entry guards | 4 | 0 |
| [test_naming.py](../../../tests/test_naming.py) | Name boundaries and retries | 11 | 0 |
| [test_persistence.py](../../../tests/test_persistence.py) | Save/load, corrupt files, rollback and sleep restoration | 17 | 0 |
| [test_play.py](../../../tests/test_play.py) | Energy cost, clamps and blocked actions | 6 | 0 |
| [test_rename_pet.py](../../../tests/test_rename_pet.py) | Name changes and invalid input | 2 | 0 |
| [test_shared_pet_state.py](../../../tests/test_shared_pet_state.py) | Shared defaults and boredom bounds | 4 | 0 |
| [test_tamagotchi_status.py](../../../tests/test_tamagotchi_status.py) | Read-only status, mood and ranges | 9 | 0 |
| [test_vet.py](../../../tests/test_vet.py) | Healing cap, full-health and dead-pet guards | 2 | 0 |
| **Total** | **16 test files** | **140** | **0** |

[Full verbose pytest output](evidence/pytest-results.txt) · [Baseline test output](evidence/baseline-pytest.txt)

## Additional module verification

Six direct assertion scenarios passed separately from the pytest count: breed/cleanliness and clock round trip, legacy defaults, invalid breed, invalid cleanliness, 30-point vet recovery plus sleeping guard, and hygiene-induced death. [Exact script and output](evidence/additional-module-checks.txt).

## Black-box evidence

| Scenario | Expected | Observed | Result |
| --- | --- | --- | --- |
| Start fresh pet, status, feed/play, sleep, wait, feelings | Valid responses; care and age update | Core commands accepted, sleep finishes and age advances | Pass |
| Save, quit, restart, load, status | Original named pet and saved stats restored | `Game saved.` then `Game loaded. Welcome back, Mochi!` | Pass |
| Feed again at hunger 0 (two names) | Full-pet feedback, hunger stays 0 | Fixed message on both runs; base gave misleading success | Pass |
| New CLI actions `rename`, `heal`, `clean`, `bathe`, `minigame` | Correct dispatch | Unknown-command responses in tested coordinator | Blocked by integration |
| Breed prompt, startup restoration and game over | Interactive new/restore/restart flow | Not available in tested coordinator | Pending final verification |
| Breed-specific needs and hygiene over time, extra shortcuts | Observable changes and aliases | Module logic available; final time coordinator/aliases not supplied | Pending final verification |

[Actual CLI transcripts](evidence/cli-transcript.txt) · [Before/after full-pet feeding output](evidence/feed-full-before-after.txt).

## Release acceptance

Run the [acceptance checklist](acceptance-checklist.md) against the final merged revision. Record the full commit hash, OS/Python, actual output and pass/fail for each remaining scenario. Update the README's final acceptance placeholder only after this run. No coverage percentage, GitLab CI status or unsupported pass rate is claimed.
