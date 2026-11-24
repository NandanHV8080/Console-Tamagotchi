# Playing and Emotional Feedback — `src/play.py`, `src/feelings.py`

**Maintainer:** Antu. **Issues:** #22 play, #26 feelings (expanded scope awaiting maintainer agreement).

## `play(pet: Pet) -> str`

Requires a living, awake pet with at least 15 energy. On success, energy decreases by **15**, happiness increases by **20** (maximum 100), and boredom decreases by **20** (minimum zero). Returns an action-success message. On death, sleep, or insufficient energy, returns a clear explanation without changing the pet.

The constants `PLAY_ENERGY_COST`, `PLAY_HAPPINESS_GAIN`, and `PLAY_BOREDOM_REDUCTION` are centralized in `src/play.py`.

## `express_feelings(pet: Pet) -> str`

This function **never changes the pet**. It reports death or sleeping first, then prioritizes sickness (health below 40). Otherwise it combines active needs using hunger at least 70, energy below 30, boredom at least 70, and happiness below 30. When no need is urgent, it returns a positive or neutral statement according to happiness.

The feature differs from a simple `play` or `feed` success message: it interprets the **current combination of needs**, even when no care action occurred. The professor's previously raised overlap concern should be resolved before describing this expanded scope as accepted.

## Integration and tests

`GameSession.command('play')` calls `play`; `feelings` or `feel` calls `express_feelings`. `tests/test_play.py` verifies state changes and unavailable actions; `tests/test_feelings.py` verifies state-dependent messages and non-mutation; `tests/test_integration.py` verifies command routing.

## Source documentation evidence

After the source is merged, add actual GitLab commit-specific permalinks to the `play` and `express_feelings` docstrings and to a meaningful design comment. Do not invent links.
