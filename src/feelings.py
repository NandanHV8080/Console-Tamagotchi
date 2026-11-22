"""Read-only emotional expression for the pet based on its current stats."""

from src.tamagotchi_status import (
    HAPPY_AT_OR_ABOVE,
    HUNGRY_AT_OR_ABOVE,
    LOW_BELOW,
    Pet,
    SICK_BELOW,
)

BORED_AT_OR_ABOVE = 70


def express_feelings(pet: Pet) -> str:
    """Return a first-person message describing how the pet currently feels.

    Args:
        pet: Shared pet object to inspect (never modified).

    Returns:
        A short first-person expression reflecting the pet's current state.
    """
    if not pet.is_alive:
        return f"{pet.name} has died and cannot express feelings."
    if pet.sleeping:
        return "Zzz... I am sleeping right now."
    if pet.health < SICK_BELOW:
        return "I don't feel so good... I think I'm sick."

    feelings: list[str] = []
    if pet.hunger >= HUNGRY_AT_OR_ABOVE:
        feelings.append("hungry")
    if pet.energy < LOW_BELOW:
        feelings.append("tired")
    if pet.boredom >= BORED_AT_OR_ABOVE:
        feelings.append("bored")
    if pet.happiness < LOW_BELOW:
        feelings.append("sad")

    if feelings:
        if len(feelings) == 1:
            joined = feelings[0]
        else:
            joined = ", ".join(feelings[:-1]) + " and " + feelings[-1]
        return f"I'm feeling {joined}!"

    if pet.happiness >= HAPPY_AT_OR_ABOVE:
        return "I'm feeling happy and full of life!"
    return "I'm feeling okay."
