"""Feeding and sleeping actions for the shared Console Tamagotchi pet."""

from src.tamagotchi_status import Pet, STAT_MAX, STAT_MIN

FEED_HUNGER_REDUCTION = 25
SLEEP_TICKS = 3
ENERGY_PER_SLEEP_TICK = 20


def feed(pet: Pet) -> str:
    """Feed a living, awake pet and decrease its hunger in place.

    Args:
        pet: Shared pet object to feed.

    Returns:
        A response describing successful feeding or why it was blocked.

    Side effects:
        Changes ``pet.hunger`` only if the action is permitted.
    """
    if not pet.is_alive:
        return f"{pet.name} has died and cannot be fed."
    if pet.sleeping:
        return f"{pet.name} is asleep. Wait until it wakes up."
    if pet.hunger == STAT_MIN:
        return "I'm already full!"
    pet.hunger = max(STAT_MIN, pet.hunger - FEED_HUNGER_REDUCTION)
    return "Yum! Thank you! I feel much better."


def start_sleep(pet: Pet) -> str:
    """Start a sleeping period without immediately restoring energy.

    Sleep recovery is applied by ``advance_sleep`` during simulation ticks.
    The CLI must block other care actions until the pet wakes.
    """
    if not pet.is_alive:
        return f"{pet.name} has died and cannot sleep."
    if pet.sleeping:
        return f"{pet.name} is already sleeping."
    if pet.energy >= STAT_MAX:
        return f"{pet.name} is already fully rested."
    pet.sleeping = True
    return "I'm sleepy. Time for a nap!"


def advance_sleep(pet: Pet, ticks: int, remaining: int) -> tuple[int, str]:
    """Apply sleep recovery and return (ticks left to sleep, message).

    Args:
        pet: Shared pet, potentially sleeping.
        ticks: Nonnegative number of elapsed simulation ticks.
        remaining: Number of ticks left in the current sleep session.

    Returns:
        Remaining sleep ticks and an optional wake-up message.

    Raises:
        ValueError: For negative tick counts or remaining duration.

    Side effects:
        Raises energy within 0–100 and wakes the pet when sleep finishes.
    """
    if ticks < 0 or remaining < 0:
        raise ValueError("sleep tick values must not be negative")
    if not pet.is_alive or not pet.sleeping or ticks == 0:
        return remaining, ""
    applied = min(ticks, remaining)
    pet.energy = min(STAT_MAX, pet.energy + applied * ENERGY_PER_SLEEP_TICK)
    remaining -= applied
    if remaining == 0 or pet.energy == STAT_MAX:
        pet.sleeping = False
        return 0, "I feel refreshed! I'm ready to play."
    return remaining, ""
