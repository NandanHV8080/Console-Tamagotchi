# Test results — Console Tamagotchi

[README](../../../README.md#testing-and-quality-assurance) · [Testing guide](index.md) · [Bug fix evidence](bug-fixes.md) · [Acceptance checklist](acceptance-checklist.md)

## Summary

The integrated `main` revision `345de6f` passed **155 of 155 automated pytest cases across 19 files, with 0 failures (100% pass rate)**. Tests cover aging, shared state, naming, command dispatch, care, feelings, persistence, breeds, renaming, hygiene, veterinary care, minigames, game over, needs progression and startup save restoration. The new integration tests verify combined commands and save recovery. Earlier direct assertions and terminal transcripts provide additional historical evidence. Final manual end-to-end acceptance testing remains to be recorded.

## Environment and scope

| Item | Recorded value |
| --- | --- |
| Tested repository | `345de6f7cdb82f41b5d4ed961fcdb1c880753bd4` (`main`) |
| Test date | 2026-12-06 |
| OS | Linux Mint (Linux) |
| Python | 3.12.3 |
| pytest | 9.2.0 |
| Command | `python -m pytest -v` |
| Result | `155 passed in 0.31s` |
| Baseline | 124 passed on the unmodified base archive |

The latest result is from the integrated main branch on a team member’s Linux Mint laptop. A previous local combined snapshot passed 140 tests; the additional 15 tests cover game over, needs progression and new integration scenarios. Earlier module checks and black-box transcripts below relate to that earlier snapshot, not the current main revision.

## Automated tests by file

| Test file | Coverage focus | Passed | Failed |
| --- | --- | ---: | ---: |
| [test_aging.py](../../../tests/test_aging.py) | Stages, clock and aging restore validation | 45 | 0 |
| [test_breeds.py](../../../tests/test_breeds.py) | Presets, initial needs and invalid menu choices | 2 | 0 |
| [test_care.py](../../../tests/test_care.py) | Feed, sleep and recovery restrictions | 6 | 0 |
| [test_feeding_full_bug.py](../../../tests/test_feeding_full_bug.py) | Full pet message and ordinary feeding regression | 2 | 0 |
| [test_feelings.py](../../../tests/test_feelings.py) | Contextual feedback and non-mutation | 7 | 0 |
| [test_game.py](../../../tests/test_game.py) | Wait, help and input validation | 12 | 0 |
| [test_game_over.py](../../../tests/test_game_over.py) | Neglect, game-over message and new pet reset | 3 | 0 |
| [test_hygiene.py](../../../tests/test_hygiene.py) | Cleaning, bathing, decay, dirty mood and death guard | 4 | 0 |
| [test_integration.py](../../../tests/test_integration.py) | Core command routing and care loop | 7 | 0 |
| [test_minigames.py](../../../tests/test_minigames.py) | Win/loss, invalid input, cancellation and entry guards | 4 | 0 |
| [test_naming.py](../../../tests/test_naming.py) | Name boundaries and retries | 11 | 0 |
| [test_needs_progress.py](../../../tests/test_needs_progress.py) | Breed-specific needs, elapsed time, sleep and wait validation | 8 | 0 |
| [test_new_integration.py](../../../tests/test_new_integration.py) | Combined commands, startup restore and invalid saves | 4 | 0 |
| [test_persistence.py](../../../tests/test_persistence.py) | Save/load, corrupt files, rollback and sleep restoration | 17 | 0 |
| [test_play.py](../../../tests/test_play.py) | Energy cost, clamps and blocked actions | 6 | 0 |
| [test_rename_pet.py](../../../tests/test_rename_pet.py) | Name changes and invalid input | 2 | 0 |
| [test_shared_pet_state.py](../../../tests/test_shared_pet_state.py) | Shared defaults and boredom bounds | 4 | 0 |
| [test_tamagotchi_status.py](../../../tests/test_tamagotchi_status.py) | Read-only status, mood and ranges | 9 | 0 |
| [test_vet.py](../../../tests/test_vet.py) | Healing cap, full-health and dead-pet guards | 2 | 0 |
| **Total** | **19 test files** | **155** | **0** |

[Full verbose pytest output](evidence/pytest-results.txt) · [Baseline test output](evidence/baseline-pytest.txt)

## Additional module verification (earlier snapshot)

Six direct assertion scenarios passed separately from the pytest count: breed/cleanliness and clock round trip, legacy defaults, invalid breed, invalid cleanliness, 30-point vet recovery plus sleeping guard, and hygiene-induced death. [Exact script and output](evidence/additional-module-checks.txt).

## Black-box evidence (earlier snapshot)

These observations describe the earlier tested snapshot. The final integrated automated suite now passes; the table is retained as historical evidence, not as the current status of the CLI.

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

Run the [acceptance checklist](acceptance-checklist.md) against the final merged revision. Record the full commit hash, OS/Python, actual output and pass/fail for each remaining scenario. Update the README's manual acceptance status only after this run. No coverage percentage, GitLab CI status or unsupported pass rate is claimed.
