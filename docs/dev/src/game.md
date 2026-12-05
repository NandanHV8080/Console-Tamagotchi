# CLI coordinator — src/game.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

The entry point is `python -m src.game`. `main()` handles input/output and elapsed time with `time.monotonic()`, carrying fractional seconds forward. `TICK_SECONDS = 10.0`; `AgingClock` defaults to 24 ticks per day.

| Interface | Contract |
| --- | --- |
| `GameSession(pet, clock, sleep_remaining=0)` | Owns one shared pet and its simulation progress. |
| `command(raw)` | Parses one command, returns response text. |
| `advance(ticks)` | Processes elapsed simulation time and returns event messages. Negative ticks raise `ValueError`. |
| `handle_game_command(pet, clock, raw)` | Legacy wrapper; does not preserve the sleep countdown between calls. |
| `main()` | Input loop, initial pet, clock catch-up, exit. |

## Command delegation

`status` → `format_status`; `feed` → `feed`; `play` → `play`; `sleep` → `start_sleep` / `advance_sleep`; `feelings` / `feel` → `express_feelings`; `wait [n]` → `advance`; `save` / `load` → persistence. `quit` / `exit` are handled by the outer loop. The load path replaces the pet, clock and sleep countdown only on success and resets the wall-time baseline.

Additional interfaces for the final CLI are `choose_breed` / `create_breed_pet`, `rename_pet`, `heal`, `clean` / `bathe`, and `minigames.begin` / `respond`. Breed rates and hygiene belong in the time coordinator; restart and additional aliases belong in the CLI. See [integration checks](../architecture.md) for the remaining verification. Do not use the legacy wrapper for ongoing sleep.

[Source](../../../src/game.py) · [Command tests](../../../tests/test_game.py) · [Integration tests](../../../tests/test_integration.py)
