"""Tests for the "Let the pet age" feature. Run: python -m pytest -v"""

import pytest

from src.aging import (
    STAGE_START_DAYS,
    TICKS_PER_DAY,
    AgingClock,
    advance_age,
    aging_to_dict,
    grown_message,
    restore_aging,
    stage_for_age,
)
from src.tamagotchi_status import Pet, Stage, format_status

STAGES = [stage for stage, _ in STAGE_START_DAYS]
START = dict(STAGE_START_DAYS)


def make_pet(stage: Stage = Stage.EGG, age_days: int = 0, health: int = 100) -> Pet:
    return Pet("Mochi", stage=stage, age_days=age_days, health=health)


# --- configuration ---------------------------------------------------------
def test_thresholds_start_at_zero_and_strictly_increase():
    starts = [start for _, start in STAGE_START_DAYS]
    assert starts[0] == 0
    assert starts == sorted(set(starts))


def test_every_stage_has_exactly_one_threshold_in_life_order():
    assert STAGES == list(Stage)


# --- stage_for_age ---------------------------------------------------------
@pytest.mark.parametrize("stage, start", STAGE_START_DAYS)
def test_stage_begins_exactly_at_its_threshold(stage, start):
    assert stage_for_age(start) == stage


@pytest.mark.parametrize("index", range(1, len(STAGE_START_DAYS)))
def test_day_before_a_threshold_is_still_the_previous_stage(index):
    _, start = STAGE_START_DAYS[index]
    previous_stage, _ = STAGE_START_DAYS[index - 1]
    assert stage_for_age(start - 1) == previous_stage


def test_very_old_pet_is_in_the_last_stage():
    assert stage_for_age(10_000) == STAGES[-1]


def test_negative_age_is_rejected():
    with pytest.raises(ValueError):
        stage_for_age(-1)


# --- grown_message ---------------------------------------------------------
def test_message_uses_a_or_an_correctly():
    assert grown_message("Mochi", Stage.CHILD) == "Mochi has grown into a child!"
    assert grown_message("Mochi", Stage.ADULT) == "Mochi has grown into an adult!"


# --- advance_age -----------------------------------------------------------
def test_age_increases_by_one_day_by_default():
    pet = make_pet(Stage.BABY, START[Stage.BABY])
    advance_age(pet)
    assert pet.age_days == START[Stage.BABY] + 1


def test_message_is_returned_when_a_new_stage_is_reached():
    child_start = START[Stage.CHILD]
    pet = make_pet(Stage.BABY, child_start - 1)
    messages = advance_age(pet, 1)
    assert pet.age_days == child_start
    assert pet.stage == Stage.CHILD
    assert messages == ["Mochi has grown into a child!"]


def test_no_message_while_staying_in_the_same_stage():
    pet = make_pet(Stage.BABY, START[Stage.BABY])
    messages = advance_age(pet, 1)
    assert pet.stage == Stage.BABY
    assert messages == []


def test_skipping_several_stages_reports_each_one_in_order():
    pet = make_pet(Stage.EGG, 0)
    messages = advance_age(pet, START[Stage.ADULT])
    assert messages == [
        "Mochi has grown into a baby!",
        "Mochi has grown into a child!",
        "Mochi has grown into an adult!",
    ]
    assert pet.stage == Stage.ADULT


def test_dead_pet_does_not_age():
    pet = make_pet(Stage.BABY, 3, health=0)
    messages = advance_age(pet, 100)
    assert messages == []
    assert pet.age_days == 3
    assert pet.stage == Stage.BABY


def test_zero_days_changes_nothing():
    pet = make_pet(Stage.BABY, 3)
    assert advance_age(pet, 0) == []
    assert pet.age_days == 3


def test_negative_days_are_rejected():
    with pytest.raises(ValueError):
        advance_age(make_pet(), -1)


def test_stage_never_moves_backwards():
    pet = make_pet(Stage.ADULT, 0)
    messages = advance_age(pet, 1)
    assert pet.stage == Stage.ADULT
    assert messages == []


def test_status_shows_age_and_stage_after_aging():
    child_start = START[Stage.CHILD]
    pet = make_pet(Stage.BABY, child_start - 1)
    advance_age(pet, 1)
    output = format_status(pet)
    assert "Stage: Child" in output
    assert f"Age: {child_start} day" in output


# --- AgingClock ------------------------------------------------------------
def test_ticks_below_one_day_do_not_age_the_pet():
    pet = make_pet(Stage.BABY, 2)
    clock = AgingClock()
    messages = clock.tick(pet, TICKS_PER_DAY - 1)
    assert pet.age_days == 2
    assert clock.ticks_into_day == TICKS_PER_DAY - 1
    assert messages == []


def test_a_full_day_of_ticks_adds_one_day():
    pet = make_pet(Stage.BABY, 2)
    clock = AgingClock()
    clock.tick(pet, TICKS_PER_DAY)
    assert pet.age_days == 3
    assert clock.ticks_into_day == 0


def test_single_ticks_add_up_to_a_day():
    pet = make_pet(Stage.BABY, 2)
    clock = AgingClock()
    for _ in range(TICKS_PER_DAY):
        clock.tick(pet)
    assert pet.age_days == 3


def test_leftover_ticks_carry_over():
    pet = make_pet(Stage.BABY, 2)
    clock = AgingClock()
    clock.tick(pet, TICKS_PER_DAY + 3)
    assert (pet.age_days, clock.ticks_into_day) == (3, 3)
    clock.tick(pet, TICKS_PER_DAY - 3)
    assert (pet.age_days, clock.ticks_into_day) == (4, 0)


def test_custom_ticks_per_day():
    pet = make_pet(Stage.BABY, 2)
    clock = AgingClock(ticks_per_day=2)
    clock.tick(pet, 2)
    assert pet.age_days == 3


def test_clock_reports_stage_changes():
    pet = make_pet(Stage.BABY, START[Stage.CHILD] - 1)
    clock = AgingClock()
    messages = clock.tick(pet, TICKS_PER_DAY)
    assert messages == ["Mochi has grown into a child!"]


def test_dead_pet_neither_ages_nor_advances_the_clock():
    pet = make_pet(Stage.BABY, 3, health=0)
    clock = AgingClock()
    messages = clock.tick(pet, TICKS_PER_DAY * 5)
    assert messages == []
    assert pet.age_days == 3
    assert clock.ticks_into_day == 0


def test_negative_ticks_are_rejected():
    with pytest.raises(ValueError):
        AgingClock().tick(make_pet(), -1)


@pytest.mark.parametrize(
    "kwargs",
    [
        {"ticks_per_day": 0},
        {"ticks_per_day": -5},
        {"ticks_into_day": -1},
        {"ticks_into_day": TICKS_PER_DAY},
    ],
)
def test_invalid_clock_settings_are_rejected(kwargs):
    with pytest.raises(ValueError):
        AgingClock(**kwargs)


# --- saving and restoring --------------------------------------------------
def test_save_data_contains_age_stage_and_clock_progress():
    age = START[Stage.CHILD] + 1
    pet = make_pet(Stage.CHILD, age)
    clock = AgingClock(ticks_into_day=5)
    assert aging_to_dict(pet, clock) == {
        "age_days": age,
        "stage": "CHILD",
        "ticks_into_day": 5,
    }


def test_round_trip_restores_age_stage_and_clock():
    pet = make_pet(Stage.CHILD, START[Stage.CHILD] + 2)
    clock = AgingClock(ticks_into_day=7)
    data = aging_to_dict(pet, clock)

    new_pet = make_pet()
    new_clock = AgingClock()
    restore_aging(new_pet, new_clock, data)

    assert new_pet.age_days == pet.age_days
    assert new_pet.stage == pet.stage
    assert new_clock.ticks_into_day == 7


def test_restore_derives_the_stage_from_the_age():
    pet = make_pet()
    clock = AgingClock()
    data = {"age_days": START[Stage.ADULT], "stage": "EGG", "ticks_into_day": 0}
    restore_aging(pet, clock, data)
    assert pet.stage == Stage.ADULT


@pytest.mark.parametrize(
    "bad_data",
    [
        {},
        {"age_days": 1},
        {"ticks_into_day": 0},
        {"age_days": -1, "ticks_into_day": 0},
        {"age_days": 1, "ticks_into_day": -1},
        {"age_days": 1, "ticks_into_day": TICKS_PER_DAY},
        {"age_days": "3", "ticks_into_day": 0},
        {"age_days": 1.5, "ticks_into_day": 0},
        {"age_days": True, "ticks_into_day": 0},
    ],
)
def test_invalid_save_data_is_rejected_and_changes_nothing(bad_data):
    pet = make_pet(Stage.BABY, 2)
    clock = AgingClock(ticks_into_day=4)
    with pytest.raises(ValueError):
        restore_aging(pet, clock, bad_data)
    assert pet.age_days == 2
    assert pet.stage == Stage.BABY
    assert clock.ticks_into_day == 4