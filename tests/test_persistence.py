"""Regression and integration tests for issue #34."""
import json

import pytest

from src.aging import AgingClock
from src.game import GameSession
from src.persistence import load_game, save_game
from src.tamagotchi_status import Pet, Stage


def session():
    return GameSession(Pet("Mochi", Stage.CHILD, 5, 25, 80, 30, 90, True, 15),
                       AgingClock(ticks_into_day=23), 2)


def test_round_trip(tmp_path):
    original = session()
    path = tmp_path / "save.json"
    save_game(original.pet, original.clock, original.sleep_remaining, path)
    assert load_game(path) == (original.pet, original.clock, 2)


def test_cli_restore_and_resume(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    game = session()
    assert game.command("SAVE") == "Game saved."
    other = GameSession(Pet("Other"), AgingClock())
    assert "Mochi" in other.command("load")
    assert other == game
    other.command("wait 1")
    assert other.pet.age_days == 6
    assert other.clock.ticks_into_day == 0
    assert other.pet.energy == 50
    assert other.sleep_remaining == 1
    other.command("wait 1")
    assert not other.pet.sleeping
    assert other.sleep_remaining == 0


def test_missing_file_does_not_change_session(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    game = session()
    assert game.command("load") == "No saved game found."
    assert game == session()


@pytest.mark.parametrize("bad", ["not JSON", "[]", '{"version": 2}', '\"x\"'])
def test_corrupt_file_does_not_change_session(tmp_path, monkeypatch, bad):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "savegame.json").write_text(bad)
    game = session()
    assert game.command("load").startswith("Could not load game:")
    assert game == session()


@pytest.mark.parametrize("field,value", [("hunger", 101), ("energy", -1),
    ("stage", "UNKNOWN"), ("age_days", True), ("sleeping", False),
    ("name", ""), ("boredom", None)])
def test_invalid_pet_data(tmp_path, monkeypatch, field, value):
    monkeypatch.chdir(tmp_path)
    game = session()
    game.command("save")
    path = tmp_path / "savegame.json"
    data = json.loads(path.read_text())
    data["pet"][field] = value
    path.write_text(json.dumps(data))
    assert game.command("load").startswith("Could not load game:")
    assert game == session()


def test_save_overwrites_and_failed_save_preserves_previous(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    game = session()
    game.command("save")
    game.pet.hunger = 40
    game.command("save")
    assert load_game()[0].hunger == 40
    game.pet.hunger = 101
    assert game.command("save").startswith("Could not save game:")
    assert load_game()[0].hunger == 40


def test_help_and_dead_pet(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    game = GameSession(Pet("Mochi", health=0), AgingClock())
    assert "save" in game.command("help") and "load" in game.command("help")
    assert game.command("save") == "Game saved."
    assert not load_game()[0].is_alive


def test_write_failure_preserves_previous_save(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    game = session()
    game.command("save")
    def fail(*args):
        raise OSError("simulated write failure")
    monkeypatch.setattr("src.persistence.os.replace", fail)
    game.pet.hunger = 40
    assert game.command("save").startswith("Could not save game:")
    assert load_game()[0].hunger == 25
    assert not list(tmp_path.glob(".savegame.json.*"))
