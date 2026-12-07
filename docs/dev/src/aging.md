# `src/aging.py`

## Overview

This module implements the **"Let the pet age"** feature. Age is driven by an internal tick clock, not by player input: every `AgingClock.tick()` call advances the clock, each full day of ticks adds one day to the pet's age, and the pet moves through the life stages when it reaches the configured ages. A dead pet does not age.

It builds on `Pet` and `Stage` from [tamagotchi_status.md](tamagotchi_status.md) and uses the standard library only (Python 3.12+).

## Configuration constants

| Constant | Value | Meaning |
|---|---|---|
| `TICKS_PER_DAY` | `24` | Ticks that make one day (for example, one tick = one in-game hour). |
| `STAGE_START_DAYS` | `((EGG, 0), (BABY, 1), (CHILD, 5), (ADULT, 12))` | Each stage with the age in days at which it begins. |

Rules for `STAGE_START_DAYS`: it must start at day 0, be strictly increasing, and list the stages in life order. Changing these two constants is the only edit needed to retune aging.

## Reference

### `stage_for_age(age_days: int) -> Stage`

Returns the stage a pet of the given age belongs to. A stage begins exactly on its threshold day (day 5 is already `CHILD`). Very old pets stay in the last stage.

- **Raises** `ValueError` if `age_days` is negative.

### `grown_message(name: str, stage: Stage) -> str`

Builds the message shown on reaching a new stage, with the correct article (`a`/`an`).

```python
grown_message("Mochi", Stage.CHILD)  # "Mochi has grown into a child!"
grown_message("Mochi", Stage.ADULT)  # "Mochi has grown into an adult!"
```

### `advance_age(pet: Pet, days: int = 1) -> list[str]`

Ages the pet by `days` days and returns one message per **new** stage reached, in order. If several stages are skipped at once, every one is reported.

- Returns `[]` and changes nothing if the pet is dead or `days == 0`.
- Never moves the stage backwards.
- Updates `pet.age_days` and `pet.stage` in place.
- **Raises** `ValueError` if `days` is negative.

### `AgingClock` (dataclass)

Counts ticks and converts them into days of pet age.

| Field | Type | Default | Description |
|---|---|---|---|
| `ticks_per_day` | `int` | `TICKS_PER_DAY` | Ticks per day. Must be at least 1. |
| `ticks_into_day` | `int` | `0` | Progress into the current day, `0 <= value < ticks_per_day`. |

Creating a clock with invalid values raises `ValueError`.

#### `AgingClock.tick(pet: Pet, ticks: int = 1) -> list[str]`

Advances the clock by `ticks` and ages the pet by every full day completed. Leftover ticks carry over to the next call. Returns the stage-change messages (see `advance_age`).

- A dead pet neither ages nor advances the clock; the result is `[]`.
- **Raises** `ValueError` if `ticks` is negative.

### `aging_to_dict(pet: Pet, clock: AgingClock) -> dict[str, int | str]`

Returns the aging state as plain data that can be written to a save file (for example as JSON):

```python
{"age_days": 6, "stage": "CHILD", "ticks_into_day": 5}
```

### `restore_aging(pet: Pet, clock: AgingClock, data: Mapping[str, object]) -> None`

Restores `age_days` and `ticks_into_day` from saved data and **derives the stage from the age**. The saved `"stage"` value is ignored on restore.

- **Raises** `ValueError` if `age_days` or `ticks_into_day` is missing, not an integer (booleans are rejected too), if `age_days` is negative, or if `ticks_into_day` is outside `0..ticks_per_day - 1`.
- If it raises, the pet and clock are left unchanged.

## Usage example

```python
from src.aging import AgingClock
from src.tamagotchi_status import Pet, Stage

pet = Pet("Mochi", stage=Stage.EGG)
clock = AgingClock()

print(clock.tick(pet, 12))   # []  (half a day, nobody ages)
print(clock.tick(pet, 12))   # ['Mochi has grown into a baby!']
print(pet.age_days)          # 1
```

Saving and loading:

```python
data = aging_to_dict(pet, clock)      # store this in your save file
restore_aging(new_pet, new_clock, data)
```

## Design notes

- **A tick clock instead of wall-clock time** keeps aging deterministic and easy to test: tests can advance a year of game time instantly. The real game loop only has to call `tick()` regularly.
- **The stage is derived from the age** by `restore_aging`. The full persistence format stores a stage field and validates its Enum value separately. The aging-only restore helper therefore recalculates stage from age.
- **Validation happens before any change** in `restore_aging`, so corrupt save data cannot leave the pet half-updated.
- **Thresholds live in constants** so the aging curve can be tuned without changing logic.

## Known limitations

- Aging only changes age and stage. Stage-specific behaviour (such as different ASCII art or faster hunger for babies) is out of scope for this version.
- Nothing in this module calls `tick()` automatically. The caller (the game loop) decides what drives time; `game.py` advances the clock for both explicit `wait` commands and real-time catch-up on submitted input.



[Developer Guide](../index.md) · [Source](../../../src/aging.py) · [Tests](../../../tests/test_aging.py)
