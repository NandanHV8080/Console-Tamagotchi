"""Issue #47: clean, bathe and dirty health consequences."""

from src.hygiene import advance_hygiene, bathe, clean
from src.tamagotchi_status import Pet, describe_mood, format_status


def test_clean_clamps_and_bath_uses_energy():
    pet = Pet("Mochi", cleanliness=80, energy=40)
    assert "100/100" in clean(pet)
    assert "spotless" in clean(pet)
    pet.cleanliness = 10
    assert "squeaky clean" in bathe(pet)
    assert pet.cleanliness == 100 and pet.energy == 30


def test_bath_blocked_if_too_tired_and_dead():
    pet = Pet("Mochi", cleanliness=15, energy=9)
    assert "tired" in bathe(pet)
    assert pet.cleanliness == 15
    pet.health = 0
    assert "died" in clean(pet)
    assert "died" in bathe(pet)


def test_dirt_degrades_health_and_changes_mood():
    pet = Pet("Mochi", cleanliness=21, health=90)
    advance_hygiene(pet, 3)
    assert pet.cleanliness == 18
    assert pet.health == 88
    assert describe_mood(pet) == "Dirty"
    assert "Cleanliness: 18/100" in format_status(pet)


def test_dead_pet_does_not_get_dirtier():
    pet = Pet("Mochi", cleanliness=9, health=0)
    advance_hygiene(pet, 8)
    assert pet.cleanliness == 9
