# Status and Aging Overview

**Maintainer:** Nandan. **Issues:** #23 status, #25 aging.

The shared `Pet` lives in `src/tamagotchi_status.py`. `format_status` and `describe_mood` read its current condition without mutation. `AgingClock` in `src/aging.py` accumulates ticks and advances age after full in-game days; the stage thresholds are egg at day 0, baby at day 1, child at day 5, and adult at day 12. Large jumps report each stage crossed. Dead pets no longer age.

`GameSession.advance()` coordinates aging and sleeping using the same pet. Interactive elapsed-time catch-up occurs **before** status rendering, not inside it. `tests/test_aging.py`, `tests/test_tamagotchi_status.py`, `tests/test_game.py`, and `tests/test_integration.py` contain relevant checks.

Detailed documentation is available in [Aging](aging.md) and [Status](tamagotchi_status.md). Add actual commit-pinned GitLab source permalinks to these documents after the related implementation is merged.
