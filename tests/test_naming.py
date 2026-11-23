"""Acceptance tests for name selection (#20)."""

import pytest

from src.naming import create_pet, prompt_for_pet, validate_name
from src.tamagotchi_status import Stage


@pytest.mark.parametrize("name", ["Mochi", "Baby-2", "Mr Fluff", "X" * 15])
def test_valid_names(name):
    assert validate_name(name) == name


@pytest.mark.parametrize("name", ["", "   ", "a" * 16, "Cat!", "N🐱"])
def test_invalid_names(name):
    with pytest.raises(ValueError):
        validate_name(name)


def test_create_pet_keeps_name_and_starts_as_egg():
    pet = create_pet("Mochi")
    assert pet.name == "Mochi"
    assert pet.stage is Stage.EGG


def test_prompt_retries_invalid_name():
    answers = iter(["", "Mochi"])
    messages = []
    pet = prompt_for_pet(lambda _: next(answers), messages.append)
    assert pet.name == "Mochi"
    assert any("empty" in message for message in messages)