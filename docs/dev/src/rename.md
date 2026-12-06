# Renaming — src/rename.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`rename_pet(pet, requested_name)` delegates validation to `validate_name`. On success, changes only `pet.name` and returns confirmation. Dead pets and blank or invalid names are rejected without mutation. The CLI should preserve case and internal spaces in the argument rather than lowercasing the entire input line.

[Source](../../../src/rename.py) · [Tests](../../../tests/test_rename_pet.py)
