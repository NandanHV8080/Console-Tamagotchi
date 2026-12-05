"""Pet state and read-only terminal status for Console Tamagotchi.

This module owns the shared ``Pet`` model, mood rules, and the basic status
and help commands. It neither advances game time nor implements care actions.

Store the state shared by the game's features.

Attributes:
    sleeping: Whether the pet is currently sleeping.
    boredom: Boredom level from 0 to 100;
        larger values indicate greater boredom.
    breed: Selected breed name, or blank for legacy pets.
    cleanliness: Hygiene level from 0 to 100; larger is cleaner.
"""

from dataclasses import dataclass
from enum import Enum


STAT_MIN = 0
STAT_MAX = 100
HUNGRY_AT_OR_ABOVE = 70
LOW_BELOW = 30
SICK_BELOW = 40
HAPPY_AT_OR_ABOVE = 50


class Stage(Enum):
    """Life stages displayed by the game, from egg through adulthood."""

    EGG = "Egg"
    BABY = "Baby"
    CHILD = "Child"
    ADULT = "Adult"


def _clamp(value: int) -> int:
    """Limit a stat to the game's inclusive 0–100 range."""
    return max(STAT_MIN, min(STAT_MAX, value))


@dataclass
class Pet:
    """Store the current state shared by the game's features.

    Args:
        name: Name displayed in terminal messages.
        stage: Current life stage; defaults to ``Stage.BABY``.
        age_days: Age in whole in-game days.
        hunger: Hunger level; larger values mean greater hunger.
        happiness: Happiness level; larger values mean greater happiness.
        energy: Energy level; larger values mean more energy.
        health: Health level; zero indicates death.

    Note:
        Numeric stats are clamped to 0–100 at construction time, not on
        subsequent direct attribute assignments.
    """

    name: str
    stage: Stage = Stage.BABY
    age_days: int = 0
    hunger: int = 50
    happiness: int = 50
    energy: int = 50
    health: int = 100
    sleeping: bool = False
    boredom: int = 50
    breed: str = ""
    cleanliness: int = 100

    def __post_init__(self) -> None:
        """Normalize initial stat values to the supported range."""
        self.cleanliness = _clamp(self.cleanliness)
        self.boredom = _clamp(self.boredom)
        self.hunger = _clamp(self.hunger)
        self.happiness = _clamp(self.happiness)
        self.energy = _clamp(self.energy)
        self.health = _clamp(self.health)

    @property
    def is_alive(self) -> bool:
        """Return whether this pet can still receive care (health above zero)."""
        return self.health > STAT_MIN


def _join_words(words: list[str]) -> str:
    """Combine condition words into a human-readable phrase."""
    if len(words) <= 1:
        return "".join(words)
    return ", ".join(words[:-1]) + " and " + words[-1]


def describe_mood(pet: Pet) -> str:
    """Describe the pet's current condition without changing its state.

    Args:
        pet: Pet whose current health, hunger, energy, and happiness are read.

    Returns:
        A condition such as ``"Happy"``, ``"Hungry and tired"``,
        ``"Sick"``, or ``"Dead"``.
    """
    if not pet.is_alive:
        return "Dead"
    # Sickness has priority over ordinary discomfort to avoid conflicting labels.
    if pet.health < SICK_BELOW:
        return "Sick"

    if pet.cleanliness < 20:
        return "Dirty"

    problems: list[str] = []
    if pet.hunger >= HUNGRY_AT_OR_ABOVE:
        problems.append("hungry")
    if pet.energy < LOW_BELOW:
        problems.append("tired")
    if pet.happiness < LOW_BELOW:
        problems.append("sad")

    # Multiple simultaneous needs are reported rather than hiding all but one.
    if problems:
        return _join_words(problems).capitalize()
    return "Happy" if pet.happiness >= HAPPY_AT_OR_ABOVE else "Okay"


def _format_age(days: int) -> str:
    """Return an age with its singular or plural day unit."""
    return f"{days} day" if days == 1 else f"{days} days"


def format_status(pet: Pet) -> str:
    """Render the pet's status for the terminal without mutating it.

    Args:
        pet: Pet to display.

    Returns:
        Multiline text with age, stage, stats, and mood for a living pet.
        A deceased pet receives a short death message instead of normal stats.
    """
    # A deceased pet should not appear to have actionable needs.
    if not pet.is_alive:
        return (
            f"Name: {pet.name}\n"
            f"{pet.name} has died. It lived for {_format_age(pet.age_days)}."
        )

    return (
        f"Name: {pet.name}\n"
        f"Stage: {pet.stage.value} | Age: {_format_age(pet.age_days)}\n"
        f"Hunger: {pet.hunger}/{STAT_MAX}\n"
        f"Happiness: {pet.happiness}/{STAT_MAX}\n"
        f"Energy: {pet.energy}/{STAT_MAX}\n"
        f"Health: {pet.health}/{STAT_MAX}\n"
        + (f"Breed: {pet.breed}\n" if pet.breed else "")
        + (f"Cleanliness: {pet.cleanliness}/{STAT_MAX}\n"
           if pet.breed or pet.cleanliness != 100 else "")
        + f"Mood: {describe_mood(pet)}"
    )


HELP_TEXT = (
    "Available commands:\n"
    "  status  - show your pet's current state\n"
    "  help    - show this message\n"
    "  quit    - exit the game"
)


def handle_command(pet: Pet, raw: str) -> str:
    """Respond to the status module's supported commands.

    Args:
        pet: Pet to inspect; it is never modified.
        raw: User input, case-insensitive with surrounding space ignored.

    Returns:
        Formatted status, help text, an unknown-command message, or an
        empty string for blank input.
    """
    command = raw.strip().lower()
    if command == "":
        return ""
    if command == "status":
        return format_status(pet)
    if command == "help":
        return HELP_TEXT
    return f"Unknown command '{raw.strip()}'. Type 'help' to see available commands."


def main() -> None:
    """Run the standalone status-only demonstration until the user exits.

    This entry point uses sample pet values. For the integrated aging game,
    run ``python -m src.game`` instead.
    """
    pet = Pet(
        name="Mochi",
        stage=Stage.BABY,
        age_days=2,
        hunger=40,
        happiness=80,
        energy=65,
        health=100,
    )
    print(f"Welcome! {pet.name} is waiting for you. Type 'help' for commands.")
    while True:
        try:
            raw = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if raw.strip().lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        output = handle_command(pet, raw)
        if output:
            print(output)


if __name__ == "__main__":
    main()
