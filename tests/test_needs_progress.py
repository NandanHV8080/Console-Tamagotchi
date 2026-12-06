"""Issue #42: changing needs and elapsed tick regressions."""

import pytest
from src.aging import AgingClock
from src.breeds import BREEDS, create_breed_pet
from src.game import GameSession
from src.needs import advance_needs
from src.tamagotchi_status import Pet


def test_needs_change_per_tick_using_selected_breed():
    pet = create_breed_pet("Mochi", BREEDS[0])
    advance_needs(pet, 2)
    assert (pet.hunger, pet.happiness, pet.energy) == (36, 68, 58)


def test_clamp_and_dead_pet_unchanged():
    pet = Pet("Mochi", hunger=99, happiness=1, energy=0)
    advance_needs(pet, 20)
    assert (pet.hunger, pet.happiness, pet.energy) == (100, 0, 0)
    pet.health = 0
    before = (pet.hunger, pet.happiness, pet.energy)
    advance_needs(pet, 20)
    assert before == (pet.hunger, pet.happiness, pet.energy)


def test_sleep_does_not_consume_energy():
    pet = Pet("Mochi", energy=40)
    advance_needs(pet, 3, 3)
    assert pet.energy == 40


@pytest.mark.parametrize("ticks,sleep", [(-1, 0), (3, -1), (2, 3)])
def test_invalid_elapsed_time_rejected(ticks, sleep):
    with pytest.raises(ValueError):
        advance_needs(Pet("Mochi"), ticks, sleep)


def test_wait_reports_partial_day_progress_and_status_does_not_advance():
    game = GameSession(Pet("Mochi"), AgingClock())
    before = game.pet.hunger
    assert "12/24" in game.command("wait 12")
    assert game.pet.hunger > before
    snapshot = (game.pet.hunger, game.clock.ticks_into_day)
    assert "Next day in: 12 ticks" in game.command("status")
    assert snapshot == (game.pet.hunger, game.clock.ticks_into_day)


def test_invalid_wait_does_not_change_needs():
    game = GameSession(Pet("Mochi"), AgingClock())
    assert "Usage" in game.command("wait abc")
    assert game.pet.hunger == 50
