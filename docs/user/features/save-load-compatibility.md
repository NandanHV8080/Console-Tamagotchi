# Compatibility with earlier saves — #34

[User Guide](../index.md) · [Quick start](../quick-start.md)

Existing version-1 saves can be loaded even if they do not contain breed or cleanliness. The pet receives the default blank legacy breed and cleanliness 100 if those fields are missing. New saves retain both attributes.

1. Keep a backup of an earlier save, if available.
2. Start the game from the same project directory and load the save.
3. Check `status` and save again if you want to retain the current state.

A corrupt or unsupported file cannot be restored; the `load` command reports the error without replacing the current pet. If a startup restore option is offered, follow its prompt to begin a new pet instead when restoration fails.
