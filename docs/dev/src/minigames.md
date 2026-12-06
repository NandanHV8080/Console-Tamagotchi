# Minigames — src/minigames.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`begin(pet)` returns `(MiniGame | None, message)`, rejecting dead, sleeping or low-energy pets. `MiniGame` holds menu mode, secret and guesses used. `respond(pet, game, raw, rng=None)` returns the next round state or `None` when finished, plus feedback. Random generation can be injected for deterministic tests.

Guessing uses values 1–10 and three valid attempts. Rock-paper-scissors ends after one valid choice. Completion charges 10 energy and grants 15 happiness for a win or 5 for a loss/draw, with clamping. `back` cancels without applying rewards. Invalid entries retain round state. The CLI owns round state and must route inputs to `respond` while a game is active. If time advances during a round, verify the final coordinator rechecks whether the pet can still participate before awarding results.

[Source](../../../src/minigames.py) · [Tests](../../../tests/test_minigames.py)
