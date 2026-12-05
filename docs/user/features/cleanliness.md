# #47 — Clean and bathe the pet

## Why use it?

Cleanliness decreases as simulation time passes. `clean` restores 30 points; `bathe` restores cleanliness fully and costs 10 energy. Very low cleanliness makes the mood Dirty and slowly reduces health. Dead or sleeping pets cannot be cleaned; bathing needs energy.

## How to use

1. Start the game using `python -m src.game`.
2. Enter your pet name and choose a breed.
3. Type `clean` when prompted.
4. Observe the response and use `status` to check the updated values.

Example output:

```text
> clean
Mochi is tidier now. Cleanliness is 70/100.
```

Invalid commands display a message rather than crashing. Commands that require a living pet cannot be used after death.
