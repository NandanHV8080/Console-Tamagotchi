"""Issue #48: deterministic interactive games and cancellation."""

from src.minigames import MiniGame, begin, respond
from src.tamagotchi_status import Pet


class FixedRandom:
    def randint(self, left, right):
        return 7

    def choice(self, possibilities):
        return "scissors"


def test_guess_winning_costs_energy_and_rewards_happiness():
    pet = Pet("Mochi", energy=50, happiness=50)
    game, menu = begin(pet)
    assert "Choose a minigame" in menu
    game, _ = respond(pet, game, "1", FixedRandom())
    game, prompt = respond(pet, game, "5")
    assert "Higher" in prompt
    game, result = respond(pet, game, "7")
    assert game is None and "You got it" in result
    assert pet.energy == 40 and pet.happiness == 65


def test_guess_losing_and_invalid_inputs():
    pet = Pet("Mochi", energy=50, happiness=50)
    game = MiniGame("guess", 7)
    state, msg = respond(pet, game, "not-a-number")
    assert state is game and "whole number" in msg
    for guess in ("1", "2"):
        game, _ = respond(pet, game, guess)
    game, result = respond(pet, game, "3")
    assert game is None and "Out of tries" in result
    assert pet.energy == 40 and pet.happiness == 55


def test_rps_win_and_menu_cancel():
    pet = Pet("Mochi", energy=50, happiness=50)
    menu, _ = begin(pet)
    state, invalid = respond(pet, menu, "9")
    assert state is menu and "Choose 1" in invalid
    state, _ = respond(pet, state, "2")
    state, result = respond(pet, state, "rock", FixedRandom())
    assert state is None and "You win" in result
    assert pet.energy == 40 and pet.happiness == 65
    menu, _ = begin(pet)
    state, msg = respond(pet, menu, "back")
    assert state is None and "No stats changed" in msg
    assert pet.energy == 40 and pet.happiness == 65


def test_tired_sleeping_and_dead_block_game():
    pet = Pet("Mochi", energy=9)
    assert begin(pet)[0] is None
    pet.energy = 50
    pet.sleeping = True
    assert begin(pet)[0] is None
    pet.sleeping = False
    pet.health = 0
    assert begin(pet)[0] is None
