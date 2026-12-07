# Console Tamagotchi — Developer Guide

[README](../../README.md) · [Setup](../setup.md) · [Environment](../environment.md) · [User Guide](../user/index.md) · [Test report](tests/test-results.md)

## Architecture

The game entry point manages terminal I/O and delegates actions to feature functions. A single `Pet` dataclass represents mutable pet state; `GameSession` owns it, the aging clock, sleep countdown, game-over notification flag and active minigame state. Independent modules perform care, naming, breed selection, hygiene, veterinary treatment and minigame logic, while read-only functions describe condition. Persistence serializes the shared state and clock and returns a replacement session state only after validation.

## Source and test map

| Source | Responsibility | Developer notes | Test module |
| --- | --- | --- | --- |
| [game.py](../../src/game.py) | CLI and simulation coordinator | [Guide](src/game.md) | [Tests](../../tests/test_game.py) |
| [tamagotchi_status.py](../../src/tamagotchi_status.py) | Shared pet state and status | [Guide](src/tamagotchi_status.md) | [Tests](../../tests/test_tamagotchi_status.py) |
| [aging.py](../../src/aging.py) | Life stages and clock | [Guide](src/aging.md) | [Tests](../../tests/test_aging.py) |
| [care.py](../../src/care.py) | Feeding and sleeping | [Guide](src/care.md) | [Tests](../../tests/test_care.py) |
| [naming.py](../../src/naming.py) | Name validation | [Guide](src/naming.md) | [Tests](../../tests/test_naming.py) |
| [play.py](../../src/play.py) | Play | [Guide](src/play-feelings.md) | [Tests](../../tests/test_play.py) |
| [feelings.py](../../src/feelings.py) | Emotional feedback | [Guide](src/play-feelings.md) | [Tests](../../tests/test_feelings.py) |
| [breeds.py](../../src/breeds.py) | Breed presets and rates | [Guide](src/breed.md) | [Tests](../../tests/test_breeds.py) |
| [needs.py](../../src/needs.py) | Breed-specific needs progression | [Guide](src/needs.md) | [Tests](../../tests/test_needs_progress.py) |
| [rename.py](../../src/rename.py) | Renaming | [Guide](src/rename.md) | [Tests](../../tests/test_rename_pet.py) |
| [vet.py](../../src/vet.py) | Veterinary care | [Guide](src/vet.md) | [Tests](../../tests/test_vet.py) |
| [hygiene.py](../../src/hygiene.py) | Hygiene | [Guide](src/cleanliness.md) | [Tests](../../tests/test_hygiene.py) |
| [minigames.py](../../src/minigames.py) | Minigames | [Guide](src/minigames.md) | [Tests](../../tests/test_minigames.py) |
| [persistence.py](../../src/persistence.py) | Save/load | [Guide](src/save-load-compatibility.md) | [Tests](../../tests/test_persistence.py) |

Cross-feature tests: [Core integration](../../tests/test_integration.py), [New command integration and startup restoration](../../tests/test_new_integration.py), [Game over and restart](../../tests/test_game_over.py), [Feeding regression](../../tests/test_feeding_full_bug.py).

Additional references: [Architecture and integration](architecture.md), [Project planning and course evidence](project-plan.md), [Source documentation evidence](source-evidence.md), [Test guide and results](tests/index.md), [Bug fix evidence](tests/bug-fixes.md).

## Run and modify safely

```bash
python -m pip install -r requirements.txt
python -m pytest -v
python -m src.game
```

1. Update `main` and create a feature branch.
2. Reuse shared model fields and public feature interfaces; coordinate new timers, commands or fields with integration and persistence owners.
3. Add a regression test for new behavior and update its user and developer guide.
4. Run targeted tests, the full suite, then actual terminal scenarios. `git diff --check` checks whitespace only.
5. Push only intended files; link the issue in the MR and obtain a teammate review. Do not mark an acceptance criterion passed until verified.

The runtime depends on the standard library, and pytest is listed in `requirements.txt`. No GitLab CI configuration was present in the reviewed snapshot; do not infer CI success from a local run. See the [integration notes](architecture.md) for current integration behavior and remaining edge cases.
