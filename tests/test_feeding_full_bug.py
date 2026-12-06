"""Regression: feeding an already-full pet must not claim improvement."""

from src.care import feed
from src.tamagotchi_status import Pet


def test_full_pet_receives_correct_feedback():
    pet = Pet("Mochi", hunger=0)
    assert "already full" in feed(pet)
    assert pet.hunger == 0


def test_normal_feeding_remains_unchanged():
    pet = Pet("Mochi", hunger=50)
    assert "Yum" in feed(pet)
    assert pet.hunger == 25
