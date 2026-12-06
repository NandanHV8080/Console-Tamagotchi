"""Deterministic tick-by-tick changes to pet needs (#42)."""

from src.breeds import rates_for
from src.tamagotchi_status import Pet, STAT_MAX, STAT_MIN


def advance_needs(pet: Pet, ticks: int, sleeping_ticks: int = 0) -> None:
    """Apply configurable needs rates over elapsed ticks.

    Args:
        pet: Shared mutable pet state.
        ticks: Elapsed simulation ticks, nonnegative.
        sleeping_ticks: Subset of ticks spent sleeping; energy does not drain
            on those ticks because sleep recovery is owned by ``care``.

    Raises:
        ValueError: If the number of ticks is invalid.
    """
    if ticks < 0 or sleeping_ticks < 0 or sleeping_ticks > ticks:
        raise ValueError("Invalid tick counts.")
    if not pet.is_alive or ticks == 0:
        return
    hunger_rate, happiness_rate, energy_rate = rates_for(pet)
    pet.hunger = min(STAT_MAX, max(STAT_MIN, pet.hunger + hunger_rate * ticks))
    pet.happiness = min(STAT_MAX, max(STAT_MIN,
                                     pet.happiness + happiness_rate * ticks))
    awake_ticks = ticks - sleeping_ticks
    pet.energy = min(STAT_MAX, max(STAT_MIN,
                                   pet.energy + energy_rate * awake_ticks))
