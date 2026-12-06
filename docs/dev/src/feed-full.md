# Full-pet feeding regression — #50

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`feed(pet)` checks death and sleep first, then checks hunger equal to `STAT_MIN`. At zero it returns `I'm already full!` before mutating hunger. Ordinary feeding retains the original reduction and lower bound.

[Source](../../../src/care.py) · [Regression tests](../../../tests/test_feeding_full_bug.py) · [Before/after evidence](../tests/bug-fixes.md)
