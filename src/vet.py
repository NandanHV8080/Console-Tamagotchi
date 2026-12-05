"""Veterinary health recovery for the CLI (#36)."""

from src.tamagotchi_status import Pet, STAT_MAX

HEAL_AMOUNT = 30


def heal(pet: Pet) -> str:
    """Restore a living pet's health; refuse unnecessary or invalid visits."""
    if not pet.is_alive:
        return f"{pet.name} has died and cannot be healed."
    if pet.sleeping:
        return f"{pet.name} is sleeping. Wait until it wakes up."
    if pet.health >= STAT_MAX:
        return f"{pet.name} is perfectly healthy. No vet visit needed."
    pet.health = min(STAT_MAX, pet.health + HEAL_AMOUNT)
    return f"The vet gave {pet.name} some medicine. Health is now {pet.health}/100."
