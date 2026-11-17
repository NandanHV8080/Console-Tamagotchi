
from dataclasses import dataclass
from enum import Enum


# ---------------------------------------------------------------------------
# Configuration
# All stat thresholds and limits are defined here for easy maintenance.
# ---------------------------------------------------------------------------
STAT_MIN = 0
STAT_MAX = 100

HUNGRY_AT_OR_ABOVE = 70   # Hunger at or above this value indicates hunger.
LOW_BELOW = 30            # Energy or happiness below this value is a problem.
SICK_BELOW = 40           # Health below this value indicates sickness.
HAPPY_AT_OR_ABOVE = 50    # Minimum happiness required for a Happy mood.


# ---------------------------------------------------------------------------
# Pet model
# ---------------------------------------------------------------------------
class Stage(Enum):
    """Define the possible life stages of the pet."""

    EGG = "Egg"
    BABY = "Baby"
    CHILD = "Child"
    ADULT = "Adult"


def _clamp(value: int) -> int:
    """Keep a stat value within the minimum and maximum allowed limits."""
    return max(STAT_MIN, min(STAT_MAX, value))


@dataclass
class Pet:
    """Represent the pet and store its current attributes and statistics."""

    name: str
    stage: Stage = Stage.BABY
    age_days: int = 0
    hunger: int = 50
    happiness: int = 50
    energy: int = 50
    health: int = 100

    def __post_init__(self) -> None:
        """Clamp all pet statistics after initialization."""
        self.hunger = _clamp(self.hunger)
        self.happiness = _clamp(self.happiness)
        self.energy = _clamp(self.energy)
        self.health = _clamp(self.health)

    @property
    def is_alive(self) -> bool:
        """Check whether the pet is alive based on its health value."""
        return self.health > STAT_MIN


# ---------------------------------------------------------------------------
# Status display
# Read-only functionality that never modifies pet statistics or advances time.
# ---------------------------------------------------------------------------
def _join_words(words: list[str]) -> str:
    """Join multiple condition descriptions using commas and 'and'."""
    if len(words) <= 1:
        return "".join(words)
    return ", ".join(words[:-1]) + " and " + words[-1]


def describe_mood(pet: Pet) -> str:
    """Determine and return the pet's current mood based on its statistics."""

    # Check whether the pet has died or is currently sick.
    if not pet.is_alive:
        return "Dead"
    if pet.health < SICK_BELOW:
        return "Sick"

    # Collect all conditions affecting the pet's mood.
    problems: list[str] = []

    if pet.hunger >= HUNGRY_AT_OR_ABOVE:
        problems.append("hungry")
    if pet.energy < LOW_BELOW:
        problems.append("tired")
    if pet.happiness < LOW_BELOW:
        problems.append("sad")

    # Return the combined conditions if any problems are detected.
    if problems:
        return _join_words(problems).capitalize()

    # Otherwise, determine whether the pet is Happy or Okay.
    return "Happy" if pet.happiness >= HAPPY_AT_OR_ABOVE else "Okay"


def _format_age(days: int) -> str:
    """Format the pet's age with the correct singular or plural unit."""
    return f"{days} day" if days == 1 else f"{days} days"


def format_status(pet: Pet) -> str:
    """Generate a readable text summary of the pet's current state."""

    # Display a special message if the pet has died.
    if not pet.is_alive:
        return (
            f"Name: {pet.name}\n"
            f"{pet.name} has died. It lived for {_format_age(pet.age_days)}."
        )

    # Display the pet's complete current statistics and mood.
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
# Command-line interface for interacting with the Tamagotchi game.
# ---------------------------------------------------------------------------
HELP_TEXT = (
    "Available commands:\n"
    "  status  - show your pet's current state\n"
    "  help    - show this message\n"
    "  quit    - exit the game"
)


def handle_command(pet: Pet, raw: str) -> str:
    """Process a user command and return the appropriate response."""

    # Normalize the command by removing whitespace and converting to lowercase.
    command = raw.strip().lower()

    if command == "":
        return ""

    # Display the current pet status.
    if command == "status":
        return format_status(pet)

    # Display the available commands.
    if command == "help":
        return HELP_TEXT

    # Return a message for commands that are not recognized.
    return f"Unknown command '{raw.strip()}'. Type 'help' to see available commands."


def main() -> None:
    """Initialize the pet and run the interactive command-line game."""

    # Create the default pet with its initial statistics.
    pet = Pet(
        name="Mochi",
        stage=Stage.BABY,
        age_days=2,
        hunger=40,
        happiness=80,
        energy=65,
        health=100,
    )

    # Display the welcome message.
    print(f"Welcome! {pet.name} is waiting for you. Type 'help' for commands.")

    # Continuously accept and process commands until the user exits.
    while True:
        try:
            raw = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break

        # Handle exit commands separately.
        if raw.strip().lower() in ("quit", "exit"):
            print("Goodbye!")
            break

        # Process the command and display its response when available.
        output = handle_command(pet, raw)

        if output:
            print(output)


# Run the game when this module is executed directly.
if __name__ == "__main__":
    main()
