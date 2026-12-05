"""Issue #35: rename using naming module validation rules."""

from src.rename import rename_pet
from src.tamagotchi_status import Pet, format_status


def test_rename_only_changes_name_and_status():
    pet = Pet("Mochi", hunger=72, energy=21)
    assert "Biscuit" in rename_pet(pet, "Biscuit")
    assert "Biscuit" in format_status(pet)
    assert (pet.hunger, pet.energy) == (72, 21)


def test_invalid_names_do_not_change_state():
    pet = Pet("Mochi")
    for value in ("", "!", "x" * 16):
        assert "name" in rename_pet(pet, value).lower()
        assert pet.name == "Mochi"
