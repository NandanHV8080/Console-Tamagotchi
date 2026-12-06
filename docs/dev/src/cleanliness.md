# Hygiene — src/hygiene.py

[Developer Guide](../index.md) · [Test report](../tests/test-results.md)

`clean(pet)` restores up to 30 cleanliness with no energy cost. `bathe(pet)` sets cleanliness to 100 and spends 10 energy. Both reject dead, sleeping or already spotless pets; bathing additionally checks energy.

`advance_hygiene(pet, ticks)` decreases cleanliness by one per tick and reduces health by one on each tick where cleanliness is below 20. It stops on death, rejects negative ticks and clamps stats. Applying damage tick by tick avoids charging damage for ticks before the threshold is crossed. Call this from the simulation coordinator rather than from status rendering.

[Source](../../../src/hygiene.py) · [Tests](../../../tests/test_hygiene.py)
