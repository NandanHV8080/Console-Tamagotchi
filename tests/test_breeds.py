"""Issue #33: selectable breed presets and invalid choices."""

from src.breeds import BREEDS, choose_breed, create_breed_pet, rates_for


def test_each_breed_has_distinct_rates_and_correct_initial_state():
    assert len(BREEDS) == 5
    assert len({rates_for(create_breed_pet("Mochi", b)) for b in BREEDS}) == 5
    for breed in BREEDS:
        pet = create_breed_pet("Mochi", breed)
        assert pet.breed == breed.name
        assert (pet.hunger, pet.happiness, pet.energy) == (
            breed.hunger, breed.happiness, breed.energy)


def test_invalid_choices_retry_without_crashing():
    replies = iter(["", "zero", "8", "2"])
    output = []
    selected = choose_breed(lambda _: next(replies), output.append)
    assert selected == BREEDS[1]
    assert len([s for s in output if "Choose a number" in s]) == 3
