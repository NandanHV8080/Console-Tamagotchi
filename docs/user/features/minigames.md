# Interactive minigames — #48

[User Guide](../index.md) · [Quick start](../quick-start.md)

A living, awake pet with at least 10 energy can play. Enter `minigame`, then select a number from the menu.

```text
Choose a minigame:
1. Guess the number
2. Rock, paper, scissors
(type 'back' to cancel)
```

**Guess the number:** choose `1`; guess a whole number from 1 to 10. You have three valid guesses, with higher/lower hints between them. Invalid input does not consume an attempt.

**Rock-paper-scissors:** choose `2`; enter `rock`, `paper` or `scissors`. One round ends with a win, loss or draw.

A completed round costs 10 energy. A win grants up to 15 happiness; a loss or draw grants up to 5. Type `back` before completion to cancel without the minigame reward or cost. Elapsed simulation time may still affect the pet independently. Use `status` afterwards.
