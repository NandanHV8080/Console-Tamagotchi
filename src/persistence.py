"""Versioned local save files for the shared pet and simulation clock."""

import json
import os
from dataclasses import fields
from enum import Enum
from pathlib import Path
from tempfile import NamedTemporaryFile
from typing import get_type_hints

from src.aging import AgingClock
from src.naming import validate_name
from src.tamagotchi_status import Pet, STAT_MAX, STAT_MIN

SAVE_PATH = Path("savegame.json")
SAVE_VERSION = 1
PET_FIELDS = {"name", "stage", "age_days", "hunger", "happiness", "energy",
              "health", "sleeping", "boredom"}
CLOCK_FIELDS = {"ticks_per_day", "ticks_into_day"}


def _encode(model):
    """Store dataclass fields, including new scalar or Enum fields."""
    data = {}
    for field in fields(model):
        if not field.init:
            continue
        value = getattr(model, field.name)
        if isinstance(value, Enum):
            value = value.name
        if type(value) not in (str, int, bool):
            raise ValueError(f"Unsupported save field: {field.name}")
        data[field.name] = value
    return data


def _decode(model, data, required):
    """Validate fields before constructing a replacement model."""
    if not isinstance(data, dict):
        raise ValueError("Invalid save data structure.")
    known = {field.name for field in fields(model) if field.init}
    if not required <= data.keys() or not data.keys() <= known:
        raise ValueError("Missing or unsupported save fields.")
    hints = get_type_hints(model)
    values = {}
    for key, value in data.items():
        expected = hints.get(key)
        if isinstance(expected, type) and issubclass(expected, Enum):
            if not isinstance(value, str) or value not in expected.__members__:
                raise ValueError(f"Invalid {key}.")
            values[key] = expected[value]
        elif expected in (str, int, bool) and type(value) is expected:
            values[key] = value
        else:
            raise ValueError(f"Invalid or unsupported {key}.")
    # Reject invalid values before Pet.__post_init__ can silently clamp them.
    if model is Pet:
        if validate_name(values["name"]) != values["name"]:
            raise ValueError("Invalid pet name.")
        if values["age_days"] < 0:
            raise ValueError("Invalid pet age.")
        for key in ("hunger", "happiness", "energy", "health", "boredom", "cleanliness"):
            if key in values and not STAT_MIN <= values[key] <= STAT_MAX:
                raise ValueError(f"Invalid {key}.")
        if "breed" in values:
            from src.breeds import BREEDS_BY_NAME
            if values["breed"] and values["breed"] not in BREEDS_BY_NAME:
                raise ValueError("Invalid breed.")
    try:
        return model(**values)
    except TypeError as exc:
        raise ValueError("Missing or incompatible model fields.") from exc


def _restore(data):
    """Validate an entire snapshot before returning any restored state."""
    if not isinstance(data, dict) or set(data) != {
        "version", "pet", "clock", "sleep_remaining"
    }:
        raise ValueError("Invalid save file structure.")
    if type(data["version"]) is not int or data["version"] != SAVE_VERSION:
        raise ValueError("Unsupported save file version.")
    pet = _decode(Pet, data["pet"], PET_FIELDS)
    clock = _decode(AgingClock, data["clock"], CLOCK_FIELDS)
    remaining = data["sleep_remaining"]
    if type(remaining) is not int or remaining < 0:
        raise ValueError("Invalid remaining sleep duration.")
    if pet.sleeping != (remaining > 0):
        raise ValueError("Inconsistent sleep state.")
    return pet, clock, remaining


def save_game(pet: Pet, clock: AgingClock, sleep_remaining: int,
              path: Path = SAVE_PATH) -> None:
    """Atomically replace a local save after validating the snapshot."""
    path = Path(path)
    data = {"version": SAVE_VERSION, "pet": _encode(pet),
            "clock": _encode(clock), "sleep_remaining": sleep_remaining}
    _restore(data)
    temporary = None
    try:
        with NamedTemporaryFile(mode="w", encoding="utf-8", dir=path.parent,
                                prefix=f".{path.name}.", delete=False) as file:
            temporary = Path(file.name)
            json.dump(data, file, indent=2, ensure_ascii=False)
            file.write("\n")
            file.flush()
            os.fsync(file.fileno())
        os.replace(temporary, path)
    finally:
        if temporary is not None:
            temporary.unlink(missing_ok=True)


def load_game(path: Path = SAVE_PATH) -> tuple[Pet, AgingClock, int]:
    """Read and validate a save without touching the current game."""
    with Path(path).open(encoding="utf-8") as file:
        data = json.load(file)
    return _restore(data)
