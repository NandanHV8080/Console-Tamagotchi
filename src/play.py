"""Play interaction with predictable changes to happiness and energy."""

from src.tamagotchi_status import Pet, STAT_MAX, STAT_MIN

PLAY_ENERGY_COST = 15
PLAY_HAPPINESS_GAIN = 20
PLAY_BOREDOM_REDUCTION = 20
# Boredom is separate from the displayed happiness stat, as the issue requires.


def play(pet: Pet) -> str:
    """Play with an awake pet when it has enough energy.

    Args:
        pet: Shared pet object to interact with.

    Returns:
        Success message, or a non-mutating unavailable-action explanation.

    Side effects:
        Raises happiness, lowers boredom, and reduces energy on success.
    """
    if not pet.is_alive:
        return f"{pet.name} has died and cannot play."
    if pet.sleeping:
        return f"{pet.name} is sleeping and cannot play."
    if pet.energy < PLAY_ENERGY_COST:
        return f"{pet.name} is too tired to play. Let it sleep."
    pet.energy -= PLAY_ENERGY_COST
    pet.happiness = min(STAT_MAX, pet.happiness + PLAY_HAPPINESS_GAIN)
    pet.boredom = max(STAT_MIN, pet.boredom - PLAY_BOREDOM_REDUCTION)
    return "That was fun! I feel happier."
