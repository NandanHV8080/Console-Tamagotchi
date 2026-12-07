# Architecture and integration

[Developer Guide](index.md)

```mermaid
flowchart TD
  CLI[Terminal main loop] --> SESSION[GameSession]
  SESSION --> PET[Shared Pet state]
  SESSION --> CLOCK[AgingClock]
  SESSION --> CARE[Care / Play / Feelings]
  SESSION --> NEW[Breed / Rename / Vet / Minigames]
  SESSION --> NEEDS[Needs and hygiene progression]
  NEEDS --> PET
  SESSION --> SAVE[Persistence]
  CARE --> PET
  NEW --> PET
  CLOCK --> PET
  SAVE --> PET
  SAVE --> FILE[savegame.json]
```

The diagram represents the integrated `GameSession` in the current release snapshot (`50de9c5`). The CLI creates or restores a pet, dispatches all implemented commands, and processes elapsed simulation ticks before handling each submitted input.

## Invariants and boundaries

- Stats are in 0–100; `Pet.__post_init__` clamps construction values, not every later assignment. Actions clamp their own changes. Health 0 means death.
- Aging uses integer ticks and retains partial-day progress. A deceased pet cannot age.
- Display and feelings functions are read-only; time catch-up is handled before command execution.
- Care actions operate on the shared pet, never a duplicate. Minigames keep transient round state in `MiniGame`; their rewards apply when a round finishes.
- Persistence validates an entire replacement snapshot before it is installed. New scalar/Enum model fields must retain compatible annotations and defaults or be explicitly migrated.

## Integration checks

`GameSession.advance` processes each tick in order: aging, breed-specific needs, sleep recovery, hygiene, then death notification. On death it clears sleep and minigame state and stops processing further ticks. The command handler preserves the case of rename arguments, routes active minigame input to `respond`, and installs a loaded snapshot only after validation. The outer CLI handles interactive name/breed selection on startup and after `new`, and resets wall-time tracking after replacement.

The integrated automated suite covers these paths; see [test results](tests/test-results.md) and [the CLI coordinator](src/game.md). Remaining edge cases include sleep energy drain after waking during a multi-tick advance, Unicode numeric input validation and minigame energy changes during a round. `feel` and `exit` work but are not listed in `help`. Final manual acceptance and GitLab issue verification remain separate from automated results.
