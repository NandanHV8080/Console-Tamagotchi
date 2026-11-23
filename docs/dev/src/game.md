# Integrated CLI — `src/game.py`

**Maintainer:** Nandan (integration). **Related original features:** issues #20–#26.

## Purpose

`game.py` provides the executable application (`python -m src.game`). It owns the terminal interaction and coordinates feature modules using the same `Pet` state object. It does not reimplement feeding, playing, naming, or emotions.

## Main interfaces

| Interface | Responsibility |
| --- | --- |
| `GameSession(pet, clock, sleep_remaining=0)` | Holds the shared Pet, aging clock, and ongoing nap countdown. |
| `GameSession.command(raw) -> str` | Parses commands and returns output without printing. |
| `GameSession.advance(ticks) -> list[str]` | Advances aging and sleep recovery; returns stage-change or wake messages. |
| `handle_game_command(pet, clock, raw) -> str` | Legacy wrapper; does not preserve sleep duration across separate calls. |
| `main()` | Prompts for a name, enters the CLI, advances elapsed time before command dispatch, prints output, handles exit. |

## Commands and delegated behavior

| Command | Implementation |
| --- | --- |
| `status` | `format_status` in `tamagotchi_status.py` |
| `feed` | `feed` in `care.py` |
| `play` | `play` in `play.py` |
| `sleep` | `start_sleep` and saved countdown from `care.py` |
| `feelings` / `feel` | `express_feelings` in `feelings.py` |
| `wait [n]` | `GameSession.advance`; defaults to one positive tick |
| `help` | `GAME_HELP` |
| `quit` / `exit` | Handled by `main()` |

## Timing decisions

`TICK_SECONDS = 10.0`; `TICKS_PER_DAY = 24`. The CLI measures time using `time.monotonic()` and carries fractional seconds forward. When input arrives, it applies completed ticks **before** interpreting that input. This preserves the read-only contract of `format_status` and avoids threads. `wait` can add ticks explicitly for demos/tests. No spontaneous output occurs during an idle input prompt.

## Tests and review

`tests/test_game.py` verifies the previous command contract; `tests/test_integration.py` exercises the combined care loop. Run these with the full suite, especially after modifying command names, sleep countdown ownership, or age progression.

## Limitations

No automatic hunger/mood/energy decay; no persistence or restart. The legacy `handle_game_command` wrapper is not suitable for maintaining sleep countdown between calls; use `GameSession` for integrated gameplay.
