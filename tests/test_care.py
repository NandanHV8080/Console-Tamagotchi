"""Acceptance tests for feeding (#21) and sleeping (#24)."""

import pytest

from src.care import advance_sleep, feed, start_sleep
from src.tamagotchi_status import Pet


def test_feeding_reduces_hunger_and_clamps_to_zero():
    pet = Pet("Mochi", hunger=15)
    assert "Yum" in feed(pet)
    assert pet.hunger == 0


def test_feeding_is_blocked_while_sleeping_or_dead():
    pet = Pet("Mochi", hunger=80, sleeping=True)
    assert "asleep" in feed(pet)
    assert pet.hunger == 80
    pet.sleeping = False
    pet.health = 0
    assert "died" in feed(pet)
    assert pet.hunger == 80


def test_sleep_starts_and_blocks_repeated_sleep():
    pet = Pet("Mochi", energy=30)
    assert "nap" in start_sleep(pet)
    assert pet.sleeping
    assert "already sleeping" in start_sleep(pet)


def test_sleep_recovers_energy_over_ticks_and_wakes():
    pet = Pet("Mochi", energy=20)
    start_sleep(pet)
    remaining, message = advance_sleep(pet, ticks=2, remaining=3)
    assert (pet.energy, remaining, message) == (60, 1, "")
    remaining, message = advance_sleep(pet, ticks=1, remaining=remaining)
    assert pet.energy == 80
    assert remaining == 0
    assert not pet.sleeping
    assert "refreshed" in message


def test_full_energy_or_dead_pet_cannot_sleep():
    full = Pet("Mochi", energy=100)
    assert "fully rested" in start_sleep(full)
    assert not full.sleeping
    dead = Pet("Mochi", health=0)
    assert "died" in start_sleep(dead)
    assert not dead.sleeping


def test_invalid_sleep_ticks_do_not_change_pet():
    pet = Pet("Mochi", energy=20, sleeping=True)
    with pytest.raises(ValueError):
        advance_sleep(pet, -1, 3)
    assert pet.energy == 20
