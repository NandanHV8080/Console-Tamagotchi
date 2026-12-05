# Breed presets — src/breeds.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`Breed` is a frozen dataclass with starting hunger/happiness/energy, signed per-awake-tick rates and a description. `BREEDS` defines five presets; `BREEDS_BY_NAME` indexes them for validation and persistence. `choose_breed(input_fn, output_fn)` retries invalid choices and returns a selected `Breed`; `create_breed_pet(name, breed)` validates both and returns an egg. `rates_for(pet)` returns the three signed rates; a blank or unknown breed uses the Chill Pug fallback. This module does not apply ticks itself.

See the [user breed table](../../user/features/breed.md). [Source](../../../src/breeds.py) · [Tests](../../../tests/test_breeds.py)
