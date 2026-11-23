# Console Tamagotchi — User Guide

**Audience:** Players who can open a terminal and run a Python command.

## Start

1. Install Python 3.12.
2. Open a terminal in the repository root.
3. Run `python -m src.game`.
4. Enter a name containing 1–15 letters, digits, spaces, or hyphens.
5. Type `help` to see the complete command list.

## Core features

- [Name your pet](features/naming.md)
- [View status and age](features/status-aging.md)
- [Play and hear feelings](features/play-feelings.md)
- [Feed and sleep](features/feed-sleep.md)

## Commands

| Command | Purpose |
| --- | --- |
| `status` | Read name, stage, age, and current statistics |
| `play` | Improve happiness at an energy cost |
| `feed` | Decrease hunger |
| `sleep` | Start a nap; energy recovers as ticks pass |
| `feelings` | Hear how the pet feels based on its condition |
| `wait 3` | Advance three simulation ticks; `wait` defaults to one |
| `help` | Display available commands |
| `quit` / `exit` | Leave the game |

**Time behavior:** One in-game day is 24 ticks. The application counts elapsed time as ticks when you submit a command (10 seconds per tick) and also supports `wait`. The terminal does not print spontaneous updates while waiting for input. Current release has no saving and does not advance needs automatically between care actions; that is a separate proposed feature.

## Troubleshooting

- `No module named src`: run from the repository root using `python -m src.game`.
- `No module named pytest`: create/activate `.venv`, then install `requirements-dev.txt`.
- Can't play? Check energy or whether the pet is sleeping.
- Can't sleep? Your pet may already be sleeping or fully rested.
- An invalid name? Use 1–15 allowed characters and try again.
