"""Console Tamagotchi - "Show current state of the pet" feature.

Run the game from the project root:  python -m src.tamagotchi_status

Standard library only (Python 3.12+). No external dependencies.
"""

from dataclasses import dataclass
from enum import Enum

# ---------------------------------------------------------------------------
# Configuration (all thresholds in one place so they are easy to change)
# ---------------------------------------------------------------------------
STAT_MIN = 0
STAT_MAX = 100

HUNGRY_AT_OR_ABOVE = 70   # hunger: higher is worse
LOW_BELOW = 30            # energy / happiness below this is a problem
SICK_BELOW = 40           # health below this means the pet is sick
HAPPY_AT_OR_ABOVE = 50    # happiness needed for a plain "Happy" mood


# ---------------------------------------------------------------------------
# Pet model
# ---------------------------------------------------------------------------
class Stage(Enum):
    EGG = "Egg"
    BABY = "Baby"
    CHILD = "Child"
    ADULT = "Adult"


def _clamp(value: int) -> int:
    return max(STAT_MIN, min(STAT_MAX, value))


@dataclass
class Pet:
    name: str
    stage: Stage = Stage.BABY
    age_days: int = 0
    hunger: int = 50
    happiness: int = 50
    energy: int = 50
    health: int = 100

    def __post_init__(self) -> None:
        self.hunger = _clamp(self.hunger)
        self.happiness = _clamp(self.happiness)
        self.energy = _clamp(self.energy)
        self.health = _clamp(self.health)

    @property
    def is_alive(self) -> bool:
        return self.health > STAT_MIN


# ---------------------------------------------------------------------------
# Status display (read-only: never modifies the pet or advances time)
# ---------------------------------------------------------------------------
def _join_words(words: list[str]) -> str:
    if len(words) <= 1:
        return "".join(words)
    return ", ".join(words[:-1]) + " and " + words[-1]


def describe_mood(pet: Pet) -> str:
    """Return a mood/condition summary that always matches the stats."""
    if not pet.is_alive:
        return "Dead"
    if pet.health < SICK_BELOW:
        return "Sick"

    problems: list[str] = []
    if pet.hunger >= HUNGRY_AT_OR_ABOVE:
        problems.append("hungry")
    if pet.energy < LOW_BELOW:
        problems.append("tired")
    if pet.happiness < LOW_BELOW:
        problems.append("sad")

    if problems:
        return _join_words(problems).capitalize()
    return "Happy" if pet.happiness >= HAPPY_AT_OR_ABOVE else "Okay"


def _format_age(days: int) -> str:
    return f"{days} day" if days == 1 else f"{days} days"


def format_status(pet: Pet) -> str:
    """Build the status text for the pet."""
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
        f"Mood: {describe_mood(pet)}"
    )


# ---------------------------------------------------------------------------
# CLI
# ---------------------------------------------------------------------------
HELP_TEXT = (
    "Available commands:\n"
    "  status  - show your pet's current state\n"
    "  help    - show this message\n"
    "  quit    - exit the game"
)


def handle_command(pet: Pet, raw: str) -> str:
    """Process one command and return the text to print."""
    command = raw.strip().lower()
    if command == "":
        return ""
    if command == "status":
        return format_status(pet)
    if command == "help":
        return HELP_TEXT
    return f"Unknown command '{raw.strip()}'. Type 'help' to see available commands."


def main() -> None:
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

#python -m src.tamagotchi_status -> In order to run the code

#Validate everything once by running the source code and also by checking the unittest in order to ensure code accuracy and everything works first
