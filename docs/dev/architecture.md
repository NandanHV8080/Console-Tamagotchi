# Architecture and integration

[Developer Guide](index.md)

```mermaid
flowchart TD
  CLI[Terminal main loop] --> SESSION[GameSession]
  SESSION --> PET[Shared Pet state]
  SESSION --> CLOCK[AgingClock]
  SESSION --> CARE[Care / Play / Feelings]
  SESSION --> NEW[Breed / Rename / Hygiene / Vet / Minigames]
  SESSION --> SAVE[Persistence]
  CARE --> PET
  NEW --> PET
  CLOCK --> PET
  SAVE --> PET
  SAVE --> FILE[savegame.json]
```

The diagram shows the intended integrated structure; individual feature modules and their contracts are available. The final CLI coordinator must connect them in one consistent dispatch path.

## Invariants and boundaries

- Stats are in 0–100; `Pet.__post_init__` clamps construction values, not every later assignment. Actions clamp their own changes. Health 0 means death.
- Aging uses integer ticks and retains partial-day progress. A deceased pet cannot age.
- Display and feelings functions are read-only; time catch-up is handled before command execution.
- Care actions operate on the shared pet, never a duplicate. Minigames keep transient round state in `MiniGame`; their rewards apply when a round finishes.
- Persistence validates an entire replacement snapshot before it is installed. New scalar/Enum model fields must retain compatible annotations and defaults or be explicitly migrated.

## Integration checks

Review the final `GameSession.advance` implementation for breed-specific needs, hygiene, sleep and death ordering, including large waits. Ensure `rename` preserves the supplied name's case, the minigame state routes choices and cancellation correctly, and the startup/restart flow initializes or restores all session state. Verify every alias in `help`, and ensure an invalid load does not replace the active pet. A long wait must not accidentally age a pet after death.

The supplied coordinator currently routes the original commands plus save/load. The additional feature functions are tested independently; exact new command routing, time rules and restart flow require the final integration revision. See [test results](tests/test-results.md).
