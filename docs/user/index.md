# Console Tamagotchi — User Guide

Console Tamagotchi is a virtual pet game played by typing commands in a terminal. Give your companion a name, choose its breed and keep it healthy as it grows. Feeding, playing, sleeping, hygiene and veterinary care help you manage its needs; minigames add interactive challenges. Save your progress so you can return to your pet later.

## Start playing

Follow the [Quick Start](quick-start.md) to install and launch the game, then use `help` to see the available commands. Use [the first-session walkthrough](first-session.md) to learn the care loop.

## Feature guides

| What you want to do | Guide |
| --- | --- |
| Create a pet | [Naming](features/naming.md) · [Choose breed](features/breed.md) |
| Understand its condition | [Status](features/status.md) · [Feelings](features/feelings.md) |
| Care for it | [Feed](features/feed.md) · [Play](features/play.md) · [Sleep](features/sleep.md) |
| Advance time | [Aging](features/aging.md) · [Needs progression](features/needs-progression.md) |
| Maintain hygiene and health | [Clean and bathe](features/cleanliness.md) · [Veterinary care](features/vet.md) |
| Play a minigame | [Guess the number and rock-paper-scissors](features/minigames.md) |
| Change identity | [Rename](features/rename.md) |
| Continue or restart | [Save/load](features/save-load.md) · [Save compatibility](features/save-load-compatibility.md) · [Game over](features/game-over.md) |
| Navigate commands | [Command shortcuts](features/shortcuts.md) |

## Quick command reference

| Command | Purpose |
| --- | --- |
| `status` | Inspect current state. |
| `feed` / `play` / `sleep` | Feed, entertain or rest the pet (enter one command at a time). |
| `feelings` (or `feel`) | Ask the pet how it feels. |
| `wait [n]` | Advance one or n ticks; n must be a positive whole number. |
| `clean` / `bathe` | Improve cleanliness. |
| `heal` | Restore health at the vet. |
| `minigame` | Open the game menu. |
| `rename Biscuit` | Rename the pet. |
| `save` / `load` | Save or restore local progress. |
| `new` | Create a fresh pet after game over. |
| `help` | List commands supported by the running version. |
| `quit` (or `exit`) | Exit the game. |

## Glossary

- **Tick:** one simulation time step (10 real seconds in the reviewed game); 24 ticks make a game day.
- **Stage:** egg, baby, child or adult.
- **Hunger/boredom:** higher values represent greater need; happiness, energy, health and cleanliness are better when higher.
- **Breed:** a preset with distinct starting needs and progression rates.
- **Save:** local snapshot of the pet and clock; a successful load replaces the current session.

See [Troubleshooting](troubleshooting.md) for setup or gameplay problems. See [shortcuts](features/shortcuts.md) for the two supported aliases, [save/load](features/save-load.md) for startup restoration, and [game over](features/game-over.md) for restarting. No pet breeding is part of the release.
