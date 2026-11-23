# Console Tamagotchi — Developer Guide

The application shares one `Pet` dataclass defined in `src/tamagotchi_status.py`. `src/aging.py` owns the clock and stage thresholds, while `src/game.py` coordinates the single `GameSession` used by the CLI. Feature modules `naming.py`, `care.py`, `play.py`, and `feelings.py` perform small, independently testable operations on the pet. Tests under `tests/` verify both acceptance criteria and the integrated command loop.

## Start and test

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
python -m src.game
```

## Source contracts and responsibilities

| Module | Owner | Responsibilities |
| --- | --- | --- |
| `tamagotchi_status.py` | Nandan | `Pet`, `Stage`, status/mood rendering; no mutation while rendering |
| `aging.py` | Nandan | `AgingClock`, stage thresholds, tick accounting |
| `game.py` | Nandan (integration) | `GameSession`, command dispatch, CLI entry point |
| `naming.py` | Chao | Name validation and pet creation |
| `care.py` | Telman | Feeding, sleep start, sleep recovery |
| `play.py` | Antu | Playing rules and stat effects |
| `feelings.py` | Antu | Read-only state-based reactions |

The `Pet` object is the only shared state. Feature modules must not import `src.game` to avoid cycles. `GameSession` owns sleep duration; `care.py` is independent of the CLI. `status` is read-only. `wait` advances the same `AgingClock` as elapsed-time catch-up.

## Code documentation

Public functions and classes should have docstrings describing inputs, outputs, exceptions, and side effects; inline comments should explain **why**, not repeat obvious syntax. Documentation must be kept consistent with implementation. For course evidence, replace the following with real **commit-pinned GitLab source line permalinks** after merge:

- [Pet status docstring](REPLACE_WITH_GITLAB_COMMIT_PERMALINK)
- [Aging reason comment](REPLACE_WITH_GITLAB_COMMIT_PERMALINK)
- [Play function docstring](REPLACE_WITH_GITLAB_COMMIT_PERMALINK)
- [Sleep decision comment](REPLACE_WITH_GITLAB_COMMIT_PERMALINK)
- [Name validator docstring](REPLACE_WITH_GITLAB_COMMIT_PERMALINK)

## Further guides

- [Status and aging](src/status-aging.md)
- [Playing and feelings](src/play-feelings.md)
- [Feeding and sleeping](src/feed-sleep.md)
- [Naming](src/naming.md)

## Known limits

Needs do not automatically decay over time in this delivery; the separate needs-progression issue awaits approval. Death/reset and persistence are also proposed features and not included. Wall-time ticks are processed when the next input is submitted, so an idle terminal does not autonomously repaint. The integration team must compare this implementation with the live GitLab branch and resolve any pre-existing tests that expect different CLI startup behavior.
