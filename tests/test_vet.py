"""Issue #36: vet healing preserves health boundaries."""

from src.tamagotchi_status import Pet
from src.vet import heal


def test_healing_restores_up_to_100():
    pet = Pet("Mochi", health=90)
    assert "100/100" in heal(pet)
    assert pet.health == 100


def test_full_health_and_dead_pet_are_unchanged():
    full = Pet("Mochi", health=100)
    dead = Pet("Mochi", health=0)
    assert "perfectly healthy" in heal(full)
    assert "died" in heal(dead)
    assert full.health == 100 and dead.health == 0
