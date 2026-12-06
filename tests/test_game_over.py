"""Issue #37: death notification and fresh restart."""

from src.aging import AgingClock
from src.game import GameSession
from src.tamagotchi_status import Pet, Stage


def test_dirty_neglect_causes_one_game_over_message():
    game = GameSession(Pet("Mochi", stage=Stage.CHILD, age_days=5,
                           health=2, cleanliness=1), AgingClock())
    events = game.advance(5)
    assert len([message for message in events if "Game over" in message]) == 1
    assert "Mochi" in "".join(events) and "Child" in "".join(events)
    assert not game.pet.is_alive
    assert game.advance(20) == []
    assert "died" in game.command("feed")
    assert "died" in game.command("play")
    assert "died" in game.command("heal")


def test_new_resets_pet_and_clock():
    game = GameSession(Pet("Mochi", health=0, hunger=100, age_days=9),
                       AgingClock(ticks_into_day=13))
    assert "new pet" in game.command("new").lower()
    assert game.pet.is_alive
    assert game.pet.age_days == 0
    assert game.clock.ticks_into_day == 0
    assert game.pet.hunger == 50


def test_new_cannot_replace_living_pet():
    game = GameSession(Pet("Mochi"), AgingClock())
    old_pet = game.pet
    assert "still alive" in game.command("new")
    assert game.pet is old_pet
