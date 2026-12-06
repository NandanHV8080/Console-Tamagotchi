# Naming and validation — src/naming.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`validate_name(value)` trims surrounding whitespace and returns a 1–15 character ASCII letter/digit/space/hyphen name, otherwise raises `ValueError`. `create_pet(name)` creates a legacy egg with validated identity. `prompt_for_pet(input_fn, output_fn)` retries invalid input and supports injected I/O for tests. The breed factory reuses validation for a breed-specific egg. `rename_pet` also reuses it so naming rules cannot diverge.

[Source](../../../src/naming.py) · [Tests](../../../tests/test_naming.py) · [Breed](breed.md) · [Rename](rename.md)
