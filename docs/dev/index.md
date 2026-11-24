# Console Tamagotchi — Developer Guide

## Architecture

One shared `Pet` dataclass in `src/tamagotchi_status.py` owns the current pet state. The CLI entry point `src/game.py` creates a `GameSession` containing the pet, an `AgingClock`, and the remaining sleep duration. Feature modules read or update the same pet; no module should create a second persistent state model.

| Module | Maintainer | Role |
| --- | --- | --- |
| `src/tamagotchi_status.py` | Nandan | `Pet`, `Stage`, mood and read-only status formatting |
| `src/aging.py` | Nandan | Tick accumulation, life-stage thresholds, age export/restore helpers |
| `src/game.py` | Nandan (integration) | Command dispatch, session and elapsed-time handling |
| `src/naming.py` | Chao | Name validation, pet creation and startup prompt |
| `src/care.py` | Telman | Feeding, sleep initiation and energy recovery |
| `src/play.py` | Antu | Happiness, boredom and energy changes from play |
| `src/feelings.py` | Antu | Read-only context-aware emotional messages |

## Setup and testing

Use Python 3.12, following [Setup](../setup.md) and [Environment](../environment.md). From the repository root:

```bash
python -m pip install -r requirements-dev.txt
python -m pytest -v
python -m src.game
```

The project's `.gitlab-ci.yml` runs pytest in a Python 3.12 image. Check the actual GitLab pipeline status before reporting CI success.

## Behavior contracts

- `GameSession.command(raw)` returns text rather than printing; `main()` handles interactive I/O.
- `GameSession.advance(ticks)` advances aging and active sleep; negative tick counts are rejected.
- `status` and `feelings` inspect state without changing it. The interactive loop independently catches up elapsed time before dispatch.
- Playing, feeding and sleeping enforce state restrictions and keep statistics within allowed limits.
- `AgingClock` counts 24 ticks per in-game day by default. The CLI converts elapsed time to one tick per 10 seconds, evaluated on the next input.
- Existing test modules under `tests/` cover feature behavior and the integrated CLI; keep previous regression tests when updating interfaces.

## Module documentation

- [Status implementation](src/tamagotchi_status.md)
- [Aging implementation](src/aging.md)
- [Integrated CLI](src/game.md)
- [Naming](src/naming.md)
- [Playing and feelings](src/play-feelings.md)
- [Feeding and sleeping](src/care.md)
- [Status/aging overview](src/status-aging.md)

## Documentation evidence required for course review

Public functions/classes should have clear docstrings describing parameters, return values, exceptional inputs and side effects. Inline comments should explain non-obvious decisions rather than narrate syntax. **After committing the reviewed source**, use GitLab's **Copy permalink** action on an actual docstring and an actual explanatory comment and insert their commit-pinned URLs into the related issue or this guide. Do not use placeholder or unverified GitLab links as evidence.

## Branch, review and merge workflow

1. Start from up-to-date `main` on a feature branch.
2. Link the work to its corresponding GitLab feature issue.
3. Update source, tests and user/developer documentation together.
4. Run `python -m pytest -v`, verify the CLI manually, and check `git diff --check`.
5. Push the branch, open an MR to `main`, and include actual test results, behavior demonstration, and any known limits.
6. Obtain peer review and a successful CI pipeline before merging; only close feature issues when acceptance criteria and required maintainer approval are satisfied.

## Current scope limits

The seven original features are integrated. The separate automatic needs-progression feature, restart/game-over workflow, saving/loading, pet selection, renaming, and vet care remain proposed. There is no background terminal refresh and no cross-session time progression or persistence. The expanded feelings scope still needs maintainer confirmation.


## Source Documentation Evidence

### Example 1 — Public Function Docstring

The `format_status()` function explains its purpose,
input and return value.

[View the format_status docstring in GitLab](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/b1deceabc34b125b7ea4e337de678312700f4365/src/tamagotchi_status.py#L124)

### Example 2 — Meaningful Inline Comment

The status module documents why a deceased pet is
displayed differently from a living pet.

[View the explanatory inline comment in GitLab](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/b1deceabc34b125b7ea4e337de678312700f4365/src/tamagotchi_status.py#L134)
