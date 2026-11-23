"""Validate pet names and create pets with their chosen identity."""

import re
from collections.abc import Callable

from src.tamagotchi_status import Pet, Stage

MAX_NAME_LENGTH = 15

# This shared rule prevents different validation in creation and future renaming.
_NAME_PATTERN = re.compile(r"[A-Za-z0-9 -]{1,15}\Z")


def validate_name(value: str) -> str:
    """Return a valid name, or raise ValueError with a user-facing reason.

    Args:
        value: Name entered by the player.

    Returns:
        The name with surrounding whitespace removed.

    Raises:
        ValueError: If the name is blank, too long, or contains forbidden characters.
    """
    name = value.strip()

    if not name:
        raise ValueError("Name cannot be empty.")

    if len(name) > MAX_NAME_LENGTH:
        raise ValueError(f"Name must be at most {MAX_NAME_LENGTH} characters.")

    if not _NAME_PATTERN.fullmatch(name):
        raise ValueError("Use only letters, digits, spaces, and hyphens.")

    return name


def create_pet(name: str) -> Pet:
    """Create a fresh egg-stage pet after validating the requested name."""
    return Pet(name=validate_name(name), stage=Stage.EGG)


def prompt_for_pet(
    input_fn: Callable[[str], str] = input,
    output_fn: Callable[[str], None] = print,
) -> Pet:
    """Ask until a valid name is entered, then return a newly created pet.

    Args:
        input_fn: Injectable input function for interactive use or tests.
        output_fn: Injectable output function for interactive use or tests.

    Returns:
        A pet with its validated player-selected name.
    """
    while True:
        name = input_fn("Name your pet (1-15 characters): ")

        try:
            return create_pet(name)
        except ValueError as exc:
            output_fn(str(exc))