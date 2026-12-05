# Naming and renaming

`src/naming.py:validate_name(value)` is the single authority for allowed names: one to fifteen characters, ASCII letters, digits, spaces and hyphens, not blank. `create_pet` creates an egg-stage pet and `prompt_for_pet` obtains a valid name interactively. `src/rename.py:rename_pet` reuses exactly the same validation and does not change any other stat.

New game creation asks for a breed after naming, using `src/breeds.py:choose_breed` and `create_breed_pet`. Tests: `python -m pytest -q tests/test_naming.py tests/test_rename_pet.py tests/test_breeds.py`.