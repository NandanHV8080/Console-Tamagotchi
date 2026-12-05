"""Cleanliness, bathing and health loss from neglect (#47)."""

from src.tamagotchi_status import Pet, STAT_MAX, STAT_MIN

CLEAN_GAIN = 30
BATH_ENERGY_COST = 10
DIRT_PER_TICK = 1
DIRTY_THRESHOLD = 20
HEALTH_LOSS_PER_DIRTY_TICK = 1


def clean(pet: Pet) -> str:
    """Increase a living, awake pet's cleanliness without using energy."""
    if not pet.is_alive:
        return f"{pet.name} has died and cannot be cleaned."
    if pet.sleeping:
        return f"{pet.name} is sleeping. Wait until it wakes up."
    if pet.cleanliness == STAT_MAX:
        return f"{pet.name} is already spotless. No cleaning needed."
    pet.cleanliness = min(STAT_MAX, pet.cleanliness + CLEAN_GAIN)
    return f"{pet.name} is tidier now. Cleanliness is {pet.cleanliness}/100."


def bathe(pet: Pet) -> str:
    """Restore cleanliness fully, provided the pet has enough energy."""
    if not pet.is_alive:
        return f"{pet.name} has died and cannot be bathed."
    if pet.sleeping:
        return f"{pet.name} is sleeping. Wait until it wakes up."
    if pet.cleanliness == STAT_MAX:
        return f"{pet.name} is already spotless. No cleaning needed."
    if pet.energy < BATH_ENERGY_COST:
        return f"{pet.name} is too tired for a bath."
    pet.energy -= BATH_ENERGY_COST
    pet.cleanliness = STAT_MAX
    return f"Splash! {pet.name} is squeaky clean. Cleanliness is 100/100."


def advance_hygiene(pet: Pet, ticks: int) -> None:
    """Decrease cleanliness once per tick and slowly harm a very dirty pet.

    Health damage is calculated per tick: bulk subtraction would overcharge
    ticks that occurred before the dirty threshold was crossed.
    """
    if ticks < 0:
        raise ValueError("ticks must not be negative")
    for _ in range(ticks):
        if not pet.is_alive:
            break
        pet.cleanliness = max(STAT_MIN, pet.cleanliness - DIRT_PER_TICK)
        if pet.cleanliness < DIRTY_THRESHOLD:
            pet.health = max(STAT_MIN,
                             pet.health - HEALTH_LOSS_PER_DIRTY_TICK)
