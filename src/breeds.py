"""Five configurable pet breeds and their initial needs (#33)."""

from dataclasses import dataclass
from collections.abc import Callable

from src.naming import validate_name
from src.tamagotchi_status import Pet, Stage


@dataclass(frozen=True)
class Breed:
    """Starting needs and per-tick changes for one selectable breed."""

    name: str
    hunger: int
    happiness: int
    energy: int
    hunger_rate: int
    happiness_rate: int
    energy_rate: int
    description: str


BREEDS: tuple[Breed, ...] = (
    Breed("Sausage Dachshund", 30, 70, 60, 3, -1, -1, "Always hungry"),
    Breed("Crying Husky", 40, 40, 80, 1, -3, -1, "Needs plenty of play"),
    Breed("Lazy Corgi", 40, 60, 40, 1, -1, -3, "Sleeps often"),
    Breed("Chill Pug", 50, 50, 50, 1, -1, -1, "Balanced"),
    Breed("Grumpy Tabby", 40, 40, 50, 2, -2, -2, "Hard mode"),
)
BREEDS_BY_NAME = {breed.name: breed for breed in BREEDS}


def choose_breed(input_fn: Callable[[str], str] = input,
                 output_fn: Callable[[str], None] = print) -> Breed:
    """Prompt until a numbered breed is chosen; rejects invalid input."""
    output_fn("Choose your pet's breed:")
    for number, breed in enumerate(BREEDS, 1):
        output_fn(f"{number}. {breed.name} — {breed.description}")
    while True:
        raw = input_fn("Breed (1-5): ").strip()
        if raw.isdigit() and 1 <= int(raw) <= len(BREEDS):
            return BREEDS[int(raw) - 1]
        output_fn("Choose a number from 1 to 5.")


def create_breed_pet(name: str, breed: Breed) -> Pet:
    """Create an egg-stage pet using the selected breed's starting needs."""
    if breed.name not in BREEDS_BY_NAME or BREEDS_BY_NAME[breed.name] != breed:
        raise ValueError("Unknown pet breed.")
    return Pet(name=validate_name(name), stage=Stage.EGG,
               hunger=breed.hunger, happiness=breed.happiness,
               energy=breed.energy, breed=breed.name)


def rates_for(pet: Pet) -> tuple[int, int, int]:
    """Return hunger, happiness and energy changes per awake tick."""
    breed = BREEDS_BY_NAME.get(pet.breed, BREEDS_BY_NAME["Chill Pug"])
    return breed.hunger_rate, breed.happiness_rate, breed.energy_rate
