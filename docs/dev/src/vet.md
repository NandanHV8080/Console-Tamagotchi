# Veterinary care — src/vet.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`heal(pet)` returns user-facing feedback and restores at most `HEAL_AMOUNT = 30`, capped at 100. It changes only health and refuses treatment for dead, sleeping or fully healthy pets. A successful visit does not reset other needs.

[Source](../../../src/vet.py) · [Tests](../../../tests/test_vet.py)
