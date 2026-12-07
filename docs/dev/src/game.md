# CLI coordinator — src/game.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

The entry point is `python -m src.game`. `main()` uses `time.monotonic()` to catch up elapsed ticks before each submitted input, carrying fractional seconds forward. `TICK_SECONDS = 10.0`; `AgingClock` defaults to 24 ticks per day. Explicit `wait` adds simulation ticks separately.

| Interface | Contract |
| --- | --- |
| `GameSession(pet, clock, sleep_remaining=0, game_over_announced=False, minigame=None)` | Owns the shared pet, simulation progress and transient interaction state. |
| `command(raw)` | Parses one command or active minigame input and returns response text. |
| `advance(ticks)` | Processes elapsed simulation time and returns event messages. Negative ticks raise `ValueError`. |
| `day_progress()` | Reports elapsed and remaining ticks without modifying the clock. |
| `handle_game_command(pet, clock, raw)` | Legacy wrapper for older tests; does not preserve sleeping or minigame state and strips day-progress text from legacy responses. |
| `main()` | Startup restoration or creation, terminal input, time catch-up, interactive restart and exit. |

## Command delegation

| Command | Implementation |
| --- | --- |
| `status` | `format_status` plus `day_progress()` for living pets |
| `feed`, `play`, `sleep` | `feed`, `play`, `start_sleep` (starts sleep countdown) |
| `feelings`, `feel` | `express_feelings` |
| `wait [n]` | Validates positive tick count, calls `advance`, reports day progress |
| `clean`, `bathe`, `heal` | `clean`, `bathe`, `heal` |
| `rename <name>` | `rename_pet` with original argument case |
| `minigame` | `begin`; subsequent input goes to `respond` until completion or `back` |
| `save`, `load` | `save_game`, `load_game`; successful load clears active minigame and replaces pet, clock and sleep countdown |
| `new` | After death, outer loop prompts for name and breed, then resets session; rejected while alive |
| `help` | `GAME_HELP` |
| `quit`, `exit` | Outer loop exits when no minigame is active |

At startup, `main` offers restoration when `savegame.json` exists. A failed startup restoration falls back to fresh name/breed selection. Direct calls to `GameSession.command("new")` instead create a Chill Pug with the old name (the noninteractive path used in tests). The terminal path asks for both values. Loading or creating a replacement resets fractional wall-clock tracking; save files do not simulate offline time.

## Tick ordering and limitations

Each living tick advances the aging clock, calls `advance_needs`, applies `advance_sleep`, and calls `advance_hygiene`. Death produces a single game-over event and ends the batch. The current sleep protection is latched at the start of `advance`, so energy drain can remain suppressed after waking within the same batch. This is a known consistency limitation, not a feature guarantee. Use small waits when testing sleep. The `feel` and `exit` aliases are accepted but omitted from `GAME_HELP`. Active minigames are not saved and their inputs bypass normal command dispatch; use `back` to cancel.

[Source](../../../src/game.py) · [Command tests](../../../tests/test_game.py) · [Core integration tests](../../../tests/test_integration.py) · [New integration tests](../../../tests/test_new_integration.py) · [Game-over tests](../../../tests/test_game_over.py)
