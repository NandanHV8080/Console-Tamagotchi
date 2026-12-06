# Persistence and compatibility — src/persistence.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`save_game(pet, clock, sleep_remaining, path=SAVE_PATH)` writes version-1 JSON. `load_game(path=SAVE_PATH)` returns `(Pet, AgingClock, remaining_ticks)` only after validation. The default path is `savegame.json` in the current working directory. Errors are handled by the CLI.

## Format

```json
{
  "version": 1,
  "pet": {"name": "Mochi", "stage": "EGG", "age_days": 0,
          "hunger": 50, "happiness": 50, "energy": 50, "health": 100,
          "sleeping": false, "boredom": 50, "breed": "Chill Pug", "cleanliness": 100},
  "clock": {"ticks_per_day": 24, "ticks_into_day": 0},
  "sleep_remaining": 0
}
```

The encoder includes constructor fields of scalar or Enum type. Validation rejects unknown fields, missing required legacy fields, unsupported versions/types, invalid names, out-of-range stats, invalid breed names and inconsistent sleeping/countdown state. Missing optional breed/cleanliness fields use model defaults. A blank breed is allowed. The full format validates the stage Enum; it does not independently verify its consistency with age. New complex fields need explicit schema work.

The writer validates before writing, creates a temporary file in the same directory, flushes it, and replaces the previous save atomically using `os.replace`. A failed write must not destroy the previous save. Generated saves are ignored by Git. Active minigame state and fractional wall-clock time are not part of this format. The integrated coordinator supports both startup restoration when a save exists and the ordinary `load` handler. Invalid startup saves fall back to new-pet creation; an invalid in-session load preserves the active pet. See [CLI coordinator](game.md).

[Source](../../../src/persistence.py) · [Regression tests](../../../tests/test_persistence.py)
