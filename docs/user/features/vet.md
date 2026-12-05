# #36 — Take the pet to the vet

## Why use it?

`heal` restores up to 30 health points (capped at 100). A fully healthy pet, dead pet or sleeping pet cannot visit the vet.

## How to use

1. Start the game using `python -m src.game`.
2. Enter your pet name and choose a breed.
3. Type `heal` when prompted.
4. Observe the response and use `status` to check the updated values.

Example output:

```text
> heal
The vet gave Mochi some medicine. Health is now 90/100.
```

Invalid commands display a message rather than crashing. Commands that require a living pet cannot be used after death.
