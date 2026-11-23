# Console Tamagotchi — User Guide

Console Tamagotchi is a terminal-based virtual pet game. This guide covers the seven integrated features in the current release.

## Start the game

1. Install Python 3.12 and clone the repository.
2. Open a terminal in the repository root. On Windows, create a virtual environment once with `py -3.12 -m venv .venv`, then install development dependencies using `.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt`.
3. Run `python -m src.game` (or `.\.venv\Scripts\python.exe -m src.game` in PowerShell without activation).
4. Enter a valid pet name, then type `help` for commands.

For detailed Windows/Linux/macOS setup, see [Setup Guide](../setup.md).

## Commands

| Command | What happens |
| --- | --- |
| `status` | Shows the pet's name, stage, age, hunger, happiness, energy, health, and overall mood. |
| `play` | Increases happiness, decreases boredom, and costs energy when permitted. |
| `feed` | Reduces hunger when the pet is alive and awake. |
| `sleep` | Starts a nap; energy recovers as time passes. |
| `feelings` / `feel` | Displays a message based on the pet's current condition without changing it. |
| `wait` or `wait 3` | Advances one or three simulation ticks. |
| `help` | Lists available commands. |
| `quit` / `exit` | Ends the session. |

## Step-by-step feature guides

- [Name the pet](features/naming.md)
- [Show status](features/status.md)
- [Age and life stages](features/aging.md)
- [Play](features/play.md)
- [Feed](features/feed.md)
- [Sleep](features/sleep.md)
- [Express feelings](features/feelings.md)

## Suggested first session

```text
Name your pet (1-15 characters): Mochi
> status
> play
> feed
> sleep
> play
> wait 3
> feelings
> wait 24
> status
> quit
```

The pet starts as an egg. At day 1 it becomes a baby, at day 5 a child, and at day 12 an adult. One day equals 24 simulation ticks; one real-time tick equals 10 seconds. Real elapsed ticks are processed when you enter the next command, so the terminal does not update while it waits for input.

## Restrictions and limitations

- Pets cannot play, eat, or start a second nap while asleep. Playing also requires sufficient energy. A fully rested pet cannot start another nap.
- Dead pets cannot be cared for; their status shows a death message.
- Pet needs do **not** degrade automatically with time in this release; that is a separate proposed feature.
- There is no in-game save/load, restart, pet-type selection, renaming, or vet command. Closing the game ends the current session.

## Troubleshooting

| Problem | Solution |
| --- | --- |
| `No module named src` | Run from the repository root with `python -m src.game`. |
| `No module named pytest` | Install `requirements-dev.txt` into the selected Python environment (pytest is used for tests, not gameplay). |
| Invalid name | Use 1–15 English letters, digits, spaces, or hyphens; blank names are rejected. |
| Play fails | Check energy and whether the pet is asleep. |
| Sleep fails | Check if the pet is already asleep or has full energy. |
| No apparent aging | Use `wait 24` or allow real time to elapse and enter another command. |
