# Save and load the pet — Issue #34

Run `python -m src.game` from the repository root. After naming your pet,
use `save` to write the current game to `savegame.json`. Saving again
replaces the previous save. Use `load` to restore it, including after
quitting and restarting the program. The startup naming prompt is unchanged;
a temporary name entered at startup is replaced when loading succeeds.

Example:

```text
> feed
> save
> play
> load
> status
```

Loading restores the pet's name, life stage, age, hunger, happiness, energy,
health, boredom, sleeping state, remaining sleep ticks and partial-day
aging progress. It does not simulate time spent outside the program or
persist fractional wall-clock seconds. A missing, invalid or unsupported
save is reported without replacing the current pet. Unsaved changes are
lost on a successful load. The local save file is excluded from Git.

## Developer notes

`src/persistence.py` owns JSON encoding, validation and atomic replacement.
`src/game.py` dispatches the two commands and replaces the session state
only after a successful load. No care, naming, aging or playing rules are
changed. The format is versioned. New constructor fields on `Pet` and
`AgingClock` with scalar (string, integer, boolean) or Enum types are
included automatically when their annotations match; older saves can use
new field defaults. Any new complex state or session-level fields require
an explicit schema update and regression tests. Unknown fields are rejected
rather than silently discarded. Run `python -m pytest -v tests/test_persistence.py`
for the persistence regression tests.

Related issue: [#34 — Save and load the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/34).
