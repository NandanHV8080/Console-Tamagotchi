"""Tests for the CLI that combines status and aging. Run: python -m pytest -v"""

import pytest

from src.aging import STAGE_START_DAYS, TICKS_PER_DAY, AgingClock
from src.game import GAME_HELP, WAIT_USAGE, handle_game_command
from src.tamagotchi_status import Pet, Stage, format_status

START = dict(STAGE_START_DAYS)


def make_game():
    return Pet("Mochi", stage=Stage.EGG), AgingClock()


def test_wait_ages_the_pet_and_announces_a_new_stage():
    pet, clock = make_game()
    ticks = TICKS_PER_DAY * START[Stage.BABY]
    output = handle_game_command(pet, clock, f"wait {ticks}")
    assert output == "Mochi has grown into a baby!"
    assert pet.stage == Stage.BABY


def test_wait_without_number_passes_one_tick():
    pet, clock = make_game()
    output = handle_game_command(pet, clock, "wait")
    assert output == "Time passes."
    assert clock.ticks_into_day == 1
    assert pet.age_days == 0


def test_wait_is_case_insensitive():
    pet, clock = make_game()
    handle_game_command(pet, clock, "  WAIT 2 ")
    assert clock.ticks_into_day == 2


@pytest.mark.parametrize("raw", ["wait abc", "wait 0", "wait -3", "wait 1 2"])
def test_wait_with_invalid_arguments_shows_usage(raw):
    pet, clock = make_game()
    assert handle_game_command(pet, clock, raw) == WAIT_USAGE
    assert clock.ticks_into_day == 0


def test_dead_pet_cannot_be_aged_by_waiting():
    pet = Pet("Mochi", stage=Stage.BABY, age_days=3, health=0)
    clock = AgingClock()
    output = handle_game_command(pet, clock, "wait 100")
    assert "no longer ages" in output
    assert pet.age_days == 3
    assert clock.ticks_into_day == 0


def test_status_command_still_works():
    pet, clock = make_game()
    assert handle_game_command(pet, clock, "status") == format_status(pet)


def test_help_lists_the_wait_command():
    pet, clock = make_game()
    output = handle_game_command(pet, clock, "help")
    assert output == GAME_HELP
    assert "wait" in output


def test_empty_input_prints_nothing():
    pet, clock = make_game()
    assert handle_game_command(pet, clock, "   ") == ""


def test_unknown_command_shows_clear_error():
    pet, clock = make_game()
    output = handle_game_command(pet, clock, "dance")
    assert "Unknown command" in output