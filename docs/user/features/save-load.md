# Save and load — #34

[User Guide](../index.md) · [Quick start](../quick-start.md)

Save your current pet before exiting. At the main prompt:

```text
> save
Game saved.
```

The game writes one local file named `savegame.json` in the working directory. Saving again replaces it. To restore, use `load` at the main prompt, or, when `savegame.json` exists at startup, answer `y` or `yes` to `Saved pet found. Load it? [y/N]:`. Any other answer starts fresh name and breed selection. A failed startup load reports the error and starts fresh selection. A successful load replaces the current pet and unsaved changes.

The save includes identity, breed, age, stage, needs, cleanliness, health, boredom, sleeping state, remaining sleep ticks and partial-day clock progress. The reviewed format does not save fractional wall-clock seconds or simulate offline time. Missing or invalid files leave the current session unchanged when using `load`. Do not edit the file manually; keep a copy before overwriting a valuable save.

See [Save compatibility](save-load-compatibility.md).
