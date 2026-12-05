# Care actions — `src/care.py`

`feed(pet)` reduces the hunger of a living, awake pet by `FEED_HUNGER_REDUCTION` (25). If the pet has hunger 0, it now returns `I'm already full!` and leaves hunger unchanged. Dead and sleeping pets cannot eat.

`start_sleep(pet)` begins a sleep period if energy is not already full. `GameSession` sets the countdown to `SLEEP_TICKS` (3). `advance_sleep(pet, ticks, remaining)` restores energy up to 100 and returns the new countdown and a wake-up message. The coordinator handles elapsed ticks; this module does not read user input.

Test with `python -m pytest -q tests/test_care.py tests/test_feeding_full_bug.py`. For the complete care loop and other new actions, see [Hygiene](cleanliness.md) and [Vet](vet.md).


[Developer Guide](../index.md) · [Source](../../../src/care.py) · [Tests](../../../tests/test_care.py)
