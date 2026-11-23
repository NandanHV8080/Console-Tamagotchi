"""Unit tests for pet feelings expression (Issue #26)."""

from copy import deepcopy

from src.feelings import BORED_AT_OR_ABOVE, express_feelings
from src.tamagotchi_status import (
    HAPPY_AT_OR_ABOVE,
    HUNGRY_AT_OR_ABOVE,
    LOW_BELOW,
    Pet,
    SICK_BELOW,
)


def test_express_feelings_when_dead() -> None:
    """A deceased pet reports death instead of emotional states."""
    pet = Pet(name="Mochi", health=0, hunger=90, energy=10)

    assert express_feelings(pet) == "Mochi has died and cannot express feelings."


def test_express_feelings_when_sleeping() -> None:
    """A sleeping pet reports that it is sleeping."""
    pet = Pet(name="Mochi", sleeping=True, hunger=90, energy=10)

    assert express_feelings(pet) == "Zzz... I am sleeping right now."


def test_express_feelings_when_sick_takes_priority() -> None:
    """Sickness overrides ordinary discomfort such as hunger or boredom."""
    pet = Pet(
        name="Mochi",
        health=SICK_BELOW - 1,
        hunger=HUNGRY_AT_OR_ABOVE,
        boredom=BORED_AT_OR_ABOVE,
    )

    assert express_feelings(pet) == "I don't feel so good... I think I'm sick."


def test_express_feelings_single_need() -> None:
    """Each threshold triggers its corresponding single feeling."""
    hungry_pet = Pet(name="Mochi", hunger=HUNGRY_AT_OR_ABOVE, boredom=20)
    tired_pet = Pet(name="Mochi", energy=LOW_BELOW - 1, boredom=20)
    bored_pet = Pet(name="Mochi", boredom=BORED_AT_OR_ABOVE)
    sad_pet = Pet(name="Mochi", happiness=LOW_BELOW - 1, boredom=20)

    assert express_feelings(hungry_pet) == "I'm feeling hungry!"
    assert express_feelings(tired_pet) == "I'm feeling tired!"
    assert express_feelings(bored_pet) == "I'm feeling bored!"
    assert express_feelings(sad_pet) == "I'm feeling sad!"


def test_express_feelings_combines_multiple_needs() -> None:
    """Multiple simultaneous needs are joined with commas and 'and'."""
    pet = Pet(
        name="Mochi",
        hunger=HUNGRY_AT_OR_ABOVE,
        energy=LOW_BELOW - 1,
        boredom=BORED_AT_OR_ABOVE,
        happiness=LOW_BELOW - 1,
    )

    assert (
        express_feelings(pet)
        == "I'm feeling hungry, tired, bored and sad!"
    )


def test_express_feelings_happy_and_okay() -> None:
    """A healthy pet with no unmet needs reports happy or okay."""
    happy_pet = Pet(
        name="Mochi",
        hunger=HUNGRY_AT_OR_ABOVE - 1,
        energy=LOW_BELOW,
        boredom=BORED_AT_OR_ABOVE - 1,
        happiness=HAPPY_AT_OR_ABOVE,
    )
    okay_pet = Pet(
        name="Mochi",
        hunger=HUNGRY_AT_OR_ABOVE - 1,
        energy=LOW_BELOW,
        boredom=BORED_AT_OR_ABOVE - 1,
        happiness=HAPPY_AT_OR_ABOVE - 1,
    )

    assert express_feelings(happy_pet) == "I'm feeling happy and full of life!"
    assert express_feelings(okay_pet) == "I'm feeling okay."


def test_express_feelings_does_not_mutate_pet() -> None:
    """Inspecting feelings never modifies any field on Pet."""
    pet = Pet(name="Mochi", hunger=80, energy=20, boredom=75, happiness=25)
    before = deepcopy(pet)

    express_feelings(pet)

    assert pet == before
