
"""Tests for shared fields required by pet-care features."""

from src.tamagotchi_status import Pet


def test_new_pet_is_awake():
    """A newly created pet must not start sleeping."""
    pet = Pet(name="Mochi")

    assert pet.sleeping is False


def test_default_boredom():
    """A new pet has the agreed initial boredom value."""
    pet = Pet(name="Mochi")

    assert pet.boredom == 50


def test_boredom_is_clamped_to_upper_limit():
    """Boredom above the maximum is clamped at creation."""
    pet = Pet(name="Mochi", boredom=150)

    assert pet.boredom == 100


def test_boredom_is_clamped_to_lower_limit():
    """Negative boredom is clamped at creation."""
    pet = Pet(name="Mochi", boredom=-20)

    assert pet.boredom == 0
