"""End-to-end command-dispatch tests for the seven original features."""

from src.aging import AgingClock
from src.game import GameSession, handle_game_command
from src.naming import create_pet
from src.tamagotchi_status import Pet


def new_session():
    return GameSession(create_pet("Mochi"), AgingClock())


def test_complete_care_loop():
    session = new_session()
    assert "Mochi" in session.command("status")
    assert "fun" in session.command("play")
    assert "Yum" in session.command("feed")
    assert "nap" in session.command("sleep")
    assert "sleeping" in session.command("play")
    output = session.command("wait 3")
    assert "refreshed" in output
    assert not session.pet.sleeping
    assert session.pet.energy > 35
    assert "feeling" in session.command("feelings") or "hungry" in session.command("feelings")


def test_wait_advances_age_and_stage():
    session = new_session()
    result = session.command("wait 24")
    assert "baby" in result.lower()
    assert session.pet.age_days == 1


def test_status_has_no_side_effect():
    session = new_session()
    before = (session.pet.age_days, session.pet.hunger, session.pet.energy, session.clock.ticks_into_day)
    session.command("status")
    assert (session.pet.age_days, session.pet.hunger, session.pet.energy, session.clock.ticks_into_day) == before


def test_bad_wait_keeps_game_unchanged():
    session = new_session()
    assert "Usage" in session.command("wait -5")
    assert session.clock.ticks_into_day == 0


def test_compatibility_wrapper_retains_status_and_wait():
    pet = Pet("Mochi")
    clock = AgingClock()
    assert "Mochi" in handle_game_command(pet, clock, "status")
    assert "Time passes" in handle_game_command(pet, clock, "wait")
    assert clock.ticks_into_day == 1


def test_dead_pet_cannot_play_or_feed_or_age():
    session = new_session()
    session.pet.health = 0
    assert "died" in session.command("feed")
    assert "died" in session.command("play")
    assert "died" in session.command("wait 24")
    assert session.pet.age_days == 0


def test_sleep_energy_stops_at_100():
    session = new_session()
    session.pet.energy = 90
    session.command("sleep")
    session.command("wait 3")
    assert session.pet.energy == 100
    assert not session.pet.sleeping
