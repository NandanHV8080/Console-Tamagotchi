"""Rename an existing pet using the same rules as initial naming (#35)."""

from src.naming import validate_name
from src.tamagotchi_status import Pet


def rename_pet(pet: Pet, requested_name: str) -> str:
    """Change only the pet's name; return a clear result or validation error."""
    if not pet.is_alive:
        return f"{pet.name} has died. Start a new pet to choose a new name."
    if not requested_name.strip():
        return "Please enter a name. Usage: rename <new name>"
    try:
        new_name = validate_name(requested_name)
    except ValueError as exc:
        return f"Invalid name: {exc}"
    pet.name = new_name
    return f"Your pet is now called {new_name}."
