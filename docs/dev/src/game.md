# `src/game.py`

## Overview

`game.py` is the playable command-line interface. It combines the two features, status ([tamagotchi_status.md](tamagotchi_status.md)) and aging ([aging.md](aging.md)), into one command loop. It adds one command, `wait`, which lets ticks pass so aging can be seen in the terminal. Every other command is passed on to `handle_command` from `tamagotchi_status.py`.

It uses the standard library only (Python 3.12+).

## How to run

From the project root (the folder containing `src/` and `tests/`):

```
python -m src.game
```

## Commands

| Command | Effect |
|---|---|
| `status` | Shows the pet's current state. |
| `wait` | Lets 1 tick pass. |
| `wait <n>` | Lets `n` ticks pass (`n` is a whole number of at least 1). 24 ticks make one day. |
| `help` | Lists all commands. |
| `quit` / `exit` | Leaves the game. |

Commands are case-insensitive and surrounding spaces are ignored.

## Reference

### Constants

| Constant | Description |
|---|---|
| `WAIT_USAGE` | The text `Usage: wait [number of ticks]`, shown for invalid `wait` input. |
| `GAME_HELP` | The help text: the base commands plus the `wait` command. |

### `handle_game_command(pet: Pet, clock: AgingClock, raw: str) -> str`

Processes one line of input and returns the text to print (an empty string means nothing to print).

- Empty or whitespace-only input: `""`.
- `wait ...`: handled by the internal `_wait` function (below).
- Exactly `help`: returns `GAME_HELP`.
- Anything else, including `status` and unknown commands: passed to `handle_command(pet, raw)`.

### `_wait(pet, clock, args) -> str` (internal)

Implements the `wait` command. Checks run in this order:

1. More than one argument, a non-integer, or a number below 1: returns `WAIT_USAGE` and changes nothing.
2. Pet is dead: returns `"<name> has died and no longer ages."` and changes nothing.
3. Otherwise calls `clock.tick(pet, ticks)` and returns the stage-change messages, one per line, or `"Time passes."` if there were none.

### `main() -> None`

Creates the pet `Mochi` as an egg (`Stage.EGG`, age 0) and a default `AgingClock`, then runs the input loop until the player types `quit` or `exit`, or the input ends (Ctrl+D or Ctrl+C).

## Example session

```
Welcome! Mochi is waiting for you. Type 'help' for commands.
> wait 24
Mochi has grown into a baby!
> status
Name: Mochi
Stage: Baby | Age: 1 day
Hunger: 50/100
Happiness: 50/100
Energy: 50/100
Health: 100/100
Mood: Happy
> wait 120
Mochi has grown into a child!
> wait abc
Usage: wait [number of ticks]
> quit
Goodbye!
```

## Design notes

- **`handle_game_command` returns text instead of printing.** The input loop in `main()` is then the only place that does I/O, which makes the command logic easy to test without simulating a terminal.
- **Delegation to `handle_command`** means the status feature keeps working unchanged. New commands can be added in `handle_game_command` without touching it.
- **`wait` is a stand-in for real time.** The issue requires aging to be tied to a clock, not to player input; the `wait` command exists so that the clock can be driven and observed manually. A timed game loop could call `clock.tick()` itself instead.

## Known limitations

- The pet's stats (hunger, happiness, energy, health) do not change over time yet; only age and stage do.
- The pet is not saved between runs. `aging_to_dict` and `restore_aging` provide the aging part of a future save file.

