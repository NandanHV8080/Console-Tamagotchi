"""Cross-feature behavior across the five team-owned modules."""

import json
from src.aging import AgingClock
from src.breeds import BREEDS, create_breed_pet
from src.game import GameSession
from src.persistence import load_game, save_game


def test_new_commands_work_together(tmp_path):
    pet = create_breed_pet("Mochi", BREEDS[0])
    game = GameSession(pet, AgingClock())
    assert "Sausage Dachshund" in game.command("status")
    assert "Day progress" in game.command("wait 2")
    assert game.pet.hunger == 36
    assert "Biscuit" in game.command("rename Biscuit")
    assert "tidier" in game.command("clean")
    game.pet.health = 50
    assert "medicine" in game.command("heal")
    assert "minigame" in game.command("minigame")
    assert "cancelled" in game.command("back")
    path = tmp_path / "save.json"
    save_game(game.pet, game.clock, game.sleep_remaining, path)
    loaded, clock, remaining = load_game(path)
    assert loaded.breed == "Sausage Dachshund"
    assert loaded.cleanliness == game.pet.cleanliness
    assert clock.ticks_into_day == 2 and remaining == 0


def test_corrupt_extra_save_field_rejected(tmp_path):
    pet = create_breed_pet("Mochi", BREEDS[3])
    path = tmp_path / "save.json"
    save_game(pet, AgingClock(), 0, path)
    data = json.loads(path.read_text())
    data["pet"]["cleanliness"] = 101
    path.write_text(json.dumps(data))
    try:
        load_game(path)
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid cleanliness was not rejected")


def test_main_can_continue_existing_save_at_startup(tmp_path, monkeypatch, capsys):
    from src.game import main
    monkeypatch.chdir(tmp_path)
    pet = create_breed_pet("Mochi", BREEDS[0])
    pet.age_days = 4
    save_game(pet, AgingClock(ticks_into_day=7), 0)
    answers = iter(["y", "status", "quit"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    main()
    output = capsys.readouterr().out
    assert "Mochi" in output
    assert "Next day in: 17 ticks" in output
    assert "Sausage Dachshund" in output


def test_startup_corrupt_save_falls_back_to_new_pet(tmp_path, monkeypatch, capsys):
    from src.game import main
    monkeypatch.chdir(tmp_path)
    (tmp_path / "savegame.json").write_text("not JSON")
    answers = iter(["y", "Mochi", "4", "quit"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    main()
    output = capsys.readouterr().out
    assert "Could not load saved pet" in output
    assert "Welcome! Mochi" in output
