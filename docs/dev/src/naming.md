# Pet Naming Implementation

**Owner:** Chao — pet naming issue #20.

`validate_name` enforces 1–15 characters after trimming outer whitespace and permits English letters, digits, internal spaces, and hyphens. The validator raises `ValueError` with a simple explanation; `prompt_for_pet` catches it and retries without crashing. `create_pet` builds an egg-stage pet using the existing shared `Pet` model. The app calls `prompt_for_pet` once at startup and reuses the chosen name in all later messages and status output.

Future rename functionality should reuse `validate_name` instead of maintaining a second rule. Unicode/accented letters are not currently supported; confirm name-character expectations with the maintainer.

**Tests:** `tests/test_naming.py` and integrated status tests.

**Docstring evidence:** After merging, use GitLab Copy permalink for `validate_name`, `create_pet`, and `prompt_for_pet` and insert the actual commit-pinned links in the issue or developer guide.
