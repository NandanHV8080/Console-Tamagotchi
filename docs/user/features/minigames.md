# #48 — Interactive minigames

## Why use it?

Type `minigame`, choose 1 or 2, and follow the prompts. In the guessing game you have three attempts and get higher/lower hints. Rock-paper-scissors plays one round. Games consume 10 energy and award 15 happiness for winning, 5 for losing. Type `back` at any time to cancel without changing stats.

## How to use

1. Start the game using `python -m src.game`.
2. Enter your pet name and choose a breed.
3. Type `minigame` when prompted.
4. Observe the response and use `status` to check the updated values.

Example output:

```text
> minigame
Choose a minigame: 1. Guess the number  2. Rock, paper, scissors
```

Invalid commands display a message rather than crashing. Commands that require a living pet cannot be used after death.
