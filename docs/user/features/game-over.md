# Game over and a new pet — #37

[User Guide](../index.md) · [Quick start](../quick-start.md)

A pet dies when health reaches zero. `status` displays its name and age reached. Ordinary care cannot revive it, and elapsed simulation time no longer changes it.

When death occurs during gameplay, the terminal announces game over once and offers `new` or `quit`. To restart:

1. Enter `new` at the main prompt.
2. Enter a valid name and choose a breed (1–5).
3. The game prints `New pet <name> is ready!`. Enter `status` to see the new egg-stage pet at day 0 with its breed's starting needs.
4. Use `save` only if you intend to replace your previous save.

`new` is rejected while a pet is alive. If you load a deceased pet, you can still enter `new` even if the death announcement is not repeated. The new pet does not inherit the previous pet's age, needs or clock progress.
