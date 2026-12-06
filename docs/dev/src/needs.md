# Needs progression — src/needs.py (#42)

[Developer Guide](../index.md) · [User guide](../../user/features/needs-progression.md)

`advance_needs(pet, ticks, sleeping_ticks=0)` mutates the shared living pet. It validates `0 <= sleeping_ticks <= ticks`, rejects invalid tick counts with `ValueError`, and leaves a dead pet or a zero-tick interval unchanged. `rates_for(pet)` in `breeds.py` supplies the three signed rates; the Chill Pug rates are the fallback.

Hunger and happiness change for every elapsed tick; energy changes for `ticks - sleeping_ticks`. All three values are clamped to 0–100. Sleep recovery belongs to `care.advance_sleep`; aging and health loss from dirtiness are handled by the clock and hygiene modules, respectively. Boredom is not changed by this function.

The game coordinator calls this function once per processed tick. In revision `50de9c5`, a batch that starts while sleeping suppresses energy drain for the whole batch, even after waking; split waits can therefore differ. See [CLI coordinator](game.md) for the current ordering and limitation.

[Source](../../../src/needs.py) · [Tests](../../../tests/test_needs_progress.py) · [Breed presets](breed.md)
