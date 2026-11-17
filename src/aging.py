"""Pet aging for Console Tamagotchi - the "Let the pet age" feature.

The pet's age is driven by an internal tick clock, not by player input.
Every AgingClock.tick() call advances the clock; each full day of ticks
adds one day to the pet's age, and the pet moves through the life stages
defined in STAGE_START_DAYS. A dead pet does not age.

Standard library only (Python 3.12+). No external dependencies.
"""

from collections.abc import Mapping
from dataclasses import dataclass

from src.tamagotchi_status import Pet, Stage

# ---------------------------------------------------------------------------
# Configuration (all aging thresholds live here so they are easy to change)
# ---------------------------------------------------------------------------
TICKS_PER_DAY = 24  # e.g. one tick = one in-game hour

# (stage, age in days at which the stage begins). Must start at day 0,
# be strictly increasing, and list the stages in life order.
STAGE_START_DAYS: tuple[tuple[Stage, int], ...] = (
    (Stage.EGG, 0),
    (Stage.BABY, 1),
    (Stage.CHILD, 5),
    (Stage.ADULT, 12),
)

_STAGE_ORDER: list[Stage] = [stage for stage, _ in STAGE_START_DAYS]


# ---------------------------------------------------------------------------
# Stage logic
# ---------------------------------------------------------------------------
def stage_for_age(age_days: int) -> Stage:
    """Return the life stage a pet of the given age belongs to."""
    if age_days < 0:
        raise ValueError("age_days must not be negative")
    current = STAGE_START_DAYS[0][0]
    for stage, start in STAGE_START_DAYS:
        if age_days >= start:
            current = stage
        else:
            break
    return current


def grown_message(name: str, stage: Stage) -> str:
    """Build the message shown when a pet reaches a new stage."""
    word = stage.value.lower()
    article = "an" if word[0] in "aeiou" else "a"
    return f"{name} has grown into {article} {word}!"


def advance_age(pet: Pet, days: int = 1) -> list[str]:
    """Age the pet by `days` days and return one message per new stage reached.

    A dead pet does not age. The stage never moves backwards.
    """
    if days < 0:
        raise ValueError("days must not be negative")
    if not pet.is_alive or days == 0:
        return []

    pet.age_days += days
    old_index = _STAGE_ORDER.index(pet.stage)
    new_stage = stage_for_age(pet.age_days)
    new_index = _STAGE_ORDER.index(new_stage)
    if new_index <= old_index:
        return []

    pet.stage = new_stage
    return [
        grown_message(pet.name, stage)
        for stage in _STAGE_ORDER[old_index + 1 : new_index + 1]
    ]


# ---------------------------------------------------------------------------
# Tick clock
# ---------------------------------------------------------------------------
@dataclass
class AgingClock:
    """Counts ticks and converts them into days of pet age."""

    ticks_per_day: int = TICKS_PER_DAY
    ticks_into_day: int = 0

    def __post_init__(self) -> None:
        if self.ticks_per_day < 1:
            raise ValueError("ticks_per_day must be at least 1")
        if not 0 <= self.ticks_into_day < self.ticks_per_day:
            raise ValueError("ticks_into_day must be between 0 and ticks_per_day - 1")

    def tick(self, pet: Pet, ticks: int = 1) -> list[str]:
        """Advance the clock and age the pet. Returns stage-change messages.

        A dead pet does not age and the clock does not advance for it.
        """
        if ticks < 0:
            raise ValueError("ticks must not be negative")
        if not pet.is_alive:
            return []

        days, self.ticks_into_day = divmod(
            self.ticks_into_day + ticks, self.ticks_per_day
        )
        return advance_age(pet, days) if days else []


# ---------------------------------------------------------------------------
# Saving and restoring
# ---------------------------------------------------------------------------
def aging_to_dict(pet: Pet, clock: AgingClock) -> dict[str, int | str]:
    """Return the aging state as plain data (JSON-friendly)."""
    return {
        "age_days": pet.age_days,
        "stage": pet.stage.name,
        "ticks_into_day": clock.ticks_into_day,
    }


def _read_int(data: Mapping[str, object], key: str) -> int:
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"invalid or missing '{key}' in aging save data")
    return value


def restore_aging(pet: Pet, clock: AgingClock, data: Mapping[str, object]) -> None:
    """Restore age, stage and clock progress from saved data.

    The stage is derived from the saved age, so a pet can never end up in a
    stage that contradicts its age (even if the thresholds were changed since
    saving). Invalid data raises ValueError and leaves the pet untouched.
    """
    age_days = _read_int(data, "age_days")
    ticks_into_day = _read_int(data, "ticks_into_day")
    if age_days < 0:
        raise ValueError("age_days must not be negative")
    if not 0 <= ticks_into_day < clock.ticks_per_day:
        raise ValueError("ticks_into_day is out of range")

    pet.age_days = age_days
    pet.stage = stage_for_age(age_days)
    clock.ticks_into_day = ticks_into_day
