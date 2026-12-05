# `src/tamagotchi_status.py`

## Overview

This module implements the **"Show current state of the pet"** feature. It defines the pet's data model (`Stage`, `Pet`), turns that data into the text shown by the `status` command, and contains the basic command handler. The status display is **read-only**: it never changes a stat and never advances time.

It uses the Python standard library only (Python 3.12+).

## Configuration constants

All thresholds are defined once at the top of the file, so they can be changed in one place.

| Constant | Value | Meaning |
|---|---|---|
| `STAT_MIN` | `0` | Lowest value of any stat. |
| `STAT_MAX` | `100` | Highest value of any stat. |
| `HUNGRY_AT_OR_ABOVE` | `70` | Hunger at or above this counts as "hungry" (higher hunger is worse). |
| `LOW_BELOW` | `30` | Energy or happiness below this counts as "tired" or "sad". |
| `SICK_BELOW` | `40` | Health below this means the pet is "Sick". |
| `HAPPY_AT_OR_ABOVE` | `50` | Happiness needed for a plain "Happy" mood. |

## Reference

### `Stage` (Enum)

Life stages of the pet, in life order.

| Member | `.value` |
|---|---|
| `Stage.EGG` | `"Egg"` |
| `Stage.BABY` | `"Baby"` |
| `Stage.CHILD` | `"Child"` |
| `Stage.ADULT` | `"Adult"` |

### `Pet` (dataclass)

The pet's state.

| Field | Type | Default | Description |
|---|---|---|---|
| `name` | `str` | required | The pet's name. |
| `stage` | `Stage` | `Stage.BABY` | Current life stage. |
| `age_days` | `int` | `0` | Age in whole days. |
| `hunger` | `int` | `50` | 0 to 100, higher is worse. |
| `happiness` | `int` | `50` | 0 to 100, higher is better. |
| `energy` | `int` | `50` | 0 to 100, higher is better. |
| `health` | `int` | `100` | 0 to 100. At 0 the pet is dead. |
| `boredom` | `int` | `50` | Boredom level, from 0 to 100. |
| `sleeping` | `bool` | `False` | Whether the pet is currently sleeping. |
| `breed` | `str` | `""` | Chosen breed; blank denotes a legacy pet. |
| `cleanliness` | `int` | `100` | 0 to 100, higher is cleaner. |

- Numeric stats, including boredom and cleanliness, are clamped into `0..100` when the object is created (`150` becomes `100`, `-10` becomes `0`).
- `Pet.is_alive` (property, `bool`): `True` while `health > 0`.

### `describe_mood(pet: Pet) -> str`

Returns a short mood or condition summary that always matches the stats. Rules are checked in this order:

1. Pet is dead: `"Dead"`.
2. `health < SICK_BELOW`: `"Sick"`.
3. If cleanliness is below 20: `"Dirty"`.
4. Otherwise collect problems: hungry (`hunger >= HUNGRY_AT_OR_ABOVE`), tired (`energy < LOW_BELOW`), sad (`happiness < LOW_BELOW`). If there are any, return them joined in natural language, for example `"Hungry"`, `"Hungry and tired"` or `"Hungry, tired and sad"`.
5. No problems: `"Happy"` if `happiness >= HAPPY_AT_OR_ABOVE`, otherwise `"Okay"`.

### `format_status(pet: Pet) -> str`

Builds the multi-line text for the `status` command.

- **Living pet:** name, stage and age, the four core stats as `value/100`, breed if nonblank, cleanliness if breed is present or cleanliness is not 100, and mood.
- **Dead pet:** the name and a "has died" line with the age reached. Normal stats are not shown.
- Age is written as `1 day` or `N days`.
- Does not modify `pet`.

### `handle_command(pet: Pet, raw: str) -> str`

Processes one line of user input and returns the text to print.

| Input (case-insensitive, surrounding spaces ignored) | Result |
|---|---|
| empty or whitespace | `""` (nothing to print) |
| `status` | `format_status(pet)` |
| `help` | `HELP_TEXT` (list of commands) |
| anything else | `Unknown command '<input>'. Type 'help' to see available commands.` |

Only the exact word `status` matches, so `status now` is an unknown command. The commands `quit` and `exit` are handled by the input loop in `main()` (and in `game.py`), not here.

### `main() -> None`

Runs a minimal standalone loop with a hard-coded demo pet ("Mochi"). The combined game is run through `game.py` instead (see [game.md](game.md)).

## Usage example

```python
from src.tamagotchi_status import Pet, Stage, format_status

pet = Pet("Mochi", Stage.BABY, 2, hunger=40, happiness=80, energy=65, health=100)
print(format_status(pet))
```

Output:

```
Name: Mochi
Stage: Baby | Age: 2 days
Hunger: 40/100
Happiness: 80/100
Energy: 65/100
Health: 100/100
Mood: Happy
```

## Design notes

- **Mood is computed, not stored.** Deriving it from the stats each time means the mood can never contradict the stats shown next to it.
- **Display and state are separate.** `format_status` only reads the pet, which keeps the "status must not change anything" rule easy to guarantee and to test.
- **Thresholds are constants** so tuning the game does not require touching any logic.

## Known limitations

- `Pet` defaults to `Stage.BABY` at age 0. For aging to start from the beginning, create the pet with `stage=Stage.EGG` (as `game.py` does).
- `handle_command` does not know about `wait`; use `handle_game_command` from `game.py` for the full command set.


[Developer Guide](../index.md) · [Source](../../../src/tamagotchi_status.py) · [Tests](../../../tests/test_tamagotchi_status.py)
