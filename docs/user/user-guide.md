# Console Tamagotchi - User Guide
## Overview
Console Tamagotchi is a command-line virtual pet game.
## Requirements
- Python 3.12 or compatible version.
- Windows PowerShell or another terminal.
## Starting the Game
Run from the project root:
``powershell``
.\.venv\Scripts\python.exe -m src.game
``
## Available Commands
| Command | Description |
|---|---|
| status | Displays pet status. |
| wait | Advances time by one tick. |
| wait <n> | Advances time by n ticks. |
| help | Displays available commands. |
| quit / exit | Exits the game. |
## Important Notes
- One in-game day consists of 24 ticks.
- Progress is not saved between sessions.
- Feeding and sleeping are not yet available as terminal commands.
