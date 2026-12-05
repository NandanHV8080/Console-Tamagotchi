# Play and feelings — src/play.py and src/feelings.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`play(pet)` requires a living, awake pet with energy at least 15. It spends 15 energy, adds up to 20 happiness, and reduces boredom by up to 20. Death, sleep or insufficient energy are non-mutating guards. The existing message is returned even at maximum happiness; see the [bug notes](../tests/bug-fixes.md).

`express_feelings(pet)` is read-only. Death, sleep and health below 40 take priority; hunger ≥70, energy <30, boredom ≥70 and happiness <30 are combined. Otherwise happiness ≥50 produces positive feedback, and lower values produce neutral feedback. This differs from an action-success message because it reflects current combined needs.

[Play source](../../../src/play.py) · [Feelings source](../../../src/feelings.py) · [Play tests](../../../tests/test_play.py) · [Feelings tests](../../../tests/test_feelings.py)
