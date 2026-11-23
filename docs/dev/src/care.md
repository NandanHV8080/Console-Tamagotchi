# `src/care.py`

## Overview

This module implements feeding and sleeping actions for the shared `Pet` object.

It provides functions for reducing hunger, starting a sleeping session, and restoring energy during sleep.

The module uses the shared `Pet` model and stat limits from `tamagotchi_status.py`.

## Configuration constants

| Constant | Value | Meaning |
|---|---:|---|
| `FEED_HUNGER_REDUCTION` | `25` | Hunger points removed by feeding. |
| `SLEEP_TICKS` | `3` | Intended duration of a normal sleeping session in ticks. |
| `ENERGY_PER_SLEEP_TICK` | `20` | Energy restored per sleep tick. |

## Reference

### `feed(pet: Pet) -> str`

Feeds a living, awake pet.

- Decreases `pet.hunger` by `FEED_HUNGER_REDUCTION`.
- Hunger cannot fall below `STAT_MIN`.
- Returns a success message if feeding is allowed.
- Returns an error message if the pet is dead or sleeping.

Only the hunger value is modified.

### `start_sleep(pet: Pet) -> str`

Starts a sleeping session.

The function checks the following conditions:

1. A dead pet cannot sleep.
2. A pet that is already sleeping cannot start another session.
3. A pet with maximum energy does not need to sleep.
4. Otherwise, `pet.sleeping` becomes `True`.

Starting sleep does not immediately restore energy.

The caller is responsible for tracking the remaining sleep duration. `SLEEP_TICKS` provides the intended initial duration.

### `advance_sleep(pet: Pet, ticks: int, remaining: int) -> tuple[int, str]`

Advances an active sleeping session.

**Parameters:**

| Parameter | Description |
| Parameter | Description |
| `pet` | Pet whose energy may be restored. |
| `ticks` | Number of elapsed simulation ticks. |
| `remaining` | Number of sleep ticks remaining before this call. |

**Returns:**

A tuple containing:
- The number of sleep ticks remaining.
- A wake-up message, or an empty string if the pet is still sleeping.

**Behaviour:**

- Restores `ENERGY_PER_SLEEP_TICK` energy per applied tick.
- Energy cannot exceed `STAT_MAX`.
- The pet wakes when the remaining duration reaches zero or energy reaches the maximum.
- Dead or non-sleeping pets are not modified.
- Zero elapsed ticks do not change the sleep session.
- Negative `ticks` or `remaining` values raise `ValueError`.

## Design notes

- Feeding and sleeping modify the shared `Pet` object directly.
- Sleeping is separated into starting a session and advancing it over time.
- Energy recovery is limited to the remaining duration of the current sleep session.
- Stat limits are reused from `tamagotchi_status.py` to keep values consistent.

## Known limitations

- This module does not implement terminal commands.
- The current `game.py` command loop does not integrate feeding or sleeping actions.
- The caller must manage the remaining sleep duration and call `advance_sleep()` during simulation ticks.
- The `SLEEP_TICKS` constant is defined here but is not automatically applied by `start_sleep()`.


