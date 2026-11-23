# Status and Aging Implementation

**Owner:** Nandan — core status issue #23, aging issue #25.

`Pet` in `src/tamagotchi_status.py` holds age, stage, numeric stats, and sleeping state. `format_status` and `describe_mood` are read-only, so merely checking status cannot change gameplay. `AgingClock` in `src/aging.py` accumulates partial ticks and turns 24 ticks into one in-game day. `stage_for_age` uses configurable thresholds and `advance_age` reports each crossed stage. Dead pets never advance. Existing `test_aging.py` and `test_tamagotchi_status.py` should be preserved and run alongside `test_integration.py`.

**Integration:** `GameSession.advance()` is the sole coordinator of aging and sleep recovery. There is no separate `Pet` implementation per feature. `GameSession.command('status')` never advances time; the interactive `main()` catches up elapsed ticks before dispatch, preserving read-only status rendering.

**Docstring evidence:** After merge, insert actual commit-pinned GitLab links to `Pet`, `format_status`, `AgingClock.tick` and the reason comment describing stage-transition ordering.
