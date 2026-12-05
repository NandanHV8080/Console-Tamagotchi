# #35 — Rename the pet

## Why use it?

Rename a living pet using 1–15 letters, digits, spaces or hyphens. Invalid or blank names leave the pet unchanged. The new name appears in subsequent messages and status.

## How to use

1. Start the game using `python -m src.game`.
2. Enter your pet name and choose a breed.
3. Type `rename Biscuit` when prompted.
4. Observe the response and use `status` to check the updated values.

Example output:

```text
> rename Biscuit
Your pet is now called Biscuit.
```

Invalid commands display a message rather than crashing. Commands that require a living pet cannot be used after death.
