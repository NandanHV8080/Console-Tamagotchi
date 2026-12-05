# #34 — Save/load compatibility with new fields

## Why use it?

The existing save/load feature still uses the local `savegame.json`. This update keeps the prior format compatible while retaining the new breed and cleanliness fields in fresh saves. At startup, if a save file exists, the player is asked whether to load it before creating a new pet. Missing or corrupt files are handled without crashing; corrupt saves fall back to new-pet creation.

## How to use

1. Start the game using `python -m src.game`.
2. Enter your pet name and choose a breed.
3. Type `save` when prompted.
4. Observe the response and use `status` to check the updated values.

Example output:

```text
> save
Game saved.
```

Invalid commands display a message rather than crashing. Commands that require a living pet cannot be used after death.
