"""Unit tests for the play interaction (Issue #22)."""

from src.play import (
    PLAY_BOREDOM_REDUCTION,
    PLAY_ENERGY_COST,
    PLAY_HAPPINESS_GAIN,
    play,
)
from src.tamagotchi_status import Pet, STAT_MAX, STAT_MIN


def test_play_updates_happiness_boredom_and_energy() -> None:
    """Playing with an awake, energetic pet adjusts stats predictably."""
    pet = Pet(name="Mochi", happiness=50, energy=50, boredom=40)

    message = play(pet)

    assert message == "That was fun! I feel happier."
    assert pet.happiness == 50 + PLAY_HAPPINESS_GAIN
    assert pet.energy == 50 - PLAY_ENERGY_COST
    assert pet.boredom == 40 - PLAY_BOREDOM_REDUCTION


def test_play_clamps_happiness_and_boredom_at_bounds() -> None:
    """Happiness does not exceed 100 and boredom does not drop below 0."""
    pet = Pet(name="Mochi", happiness=95, energy=30, boredom=10)

    play(pet)

    assert pet.happiness == STAT_MAX
    assert pet.boredom == STAT_MIN
    assert pet.energy == 30 - PLAY_ENERGY_COST


def test_play_succeeds_at_exact_energy_threshold() -> None:
    """A pet with energy exactly equal to PLAY_ENERGY_COST can still play."""
    pet = Pet(name="Mochi", happiness=40, energy=PLAY_ENERGY_COST, boredom=50)

    message = play(pet)

    assert message == "That was fun! I feel happier."
    assert pet.energy == 0
    assert pet.happiness == 40 + PLAY_HAPPINESS_GAIN
    assert pet.boredom == 50 - PLAY_BOREDOM_REDUCTION


def test_play_refuses_when_too_tired_without_mutating() -> None:
    """A pet with less energy than PLAY_ENERGY_COST refuses and keeps stats."""
    pet = Pet(name="Mochi", happiness=50, energy=PLAY_ENERGY_COST - 1, boredom=40)

    message = play(pet)

    assert message == "Mochi is too tired to play. Let it sleep."
    assert pet.energy == PLAY_ENERGY_COST - 1
    assert pet.happiness == 50
    assert pet.boredom == 40


def test_play_refuses_when_sleeping_without_mutating() -> None:
    """A sleeping pet cannot play and its stats remain unchanged."""
    pet = Pet(name="Mochi", happiness=50, energy=80, boredom=40, sleeping=True)

    message = play(pet)

    assert message == "Mochi is sleeping and cannot play."
    assert pet.energy == 80
    assert pet.happiness == 50
    assert pet.boredom == 40


def test_play_refuses_when_dead_without_mutating() -> None:
    """A deceased pet cannot play and its stats remain unchanged."""
    pet = Pet(name="Mochi", health=0, happiness=50, energy=80, boredom=40)

    message = play(pet)

    assert message == "Mochi has died and cannot play."
    assert pet.energy == 80
    assert pet.happiness == 50
    assert pet.boredom == 40
