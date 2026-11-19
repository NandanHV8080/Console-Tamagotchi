"""Tests for the "Show current state of the pet" feature.

Run from the project root:  python -m unittest discover -v
"""

import copy
import unittest

from src.tamagotchi_status import (
    Pet,
    Stage,
    describe_mood,
    format_status,
    handle_command,
)


class StatusTests(unittest.TestCase):
    def test_healthy_pet_matches_issue_example(self):
        pet = Pet("Mochi", Stage.BABY, 2, hunger=40, happiness=80, energy=65, health=100)
        expected = (
            "Name: Mochi\n"
            "Stage: Baby | Age: 2 days\n"
            "Hunger: 40/100\n"
            "Happiness: 80/100\n"
            "Energy: 65/100\n"
            "Health: 100/100\n"
            "Mood: Happy"
        )
        self.assertEqual(format_status(pet), expected)

    def test_neglected_pet_matches_issue_example(self):
        pet = Pet("Mochi", Stage.BABY, 2, hunger=90, happiness=30, energy=20, health=60)
        expected = (
            "Name: Mochi\n"
            "Stage: Baby | Age: 2 days\n"
            "Hunger: 90/100\n"
            "Happiness: 30/100\n"
            "Energy: 20/100\n"
            "Health: 60/100\n"
            "Mood: Hungry and tired"
        )
        self.assertEqual(format_status(pet), expected)

    def test_sick_pet_mood(self):
        pet = Pet("Mochi", health=20)
        self.assertEqual(describe_mood(pet), "Sick")

    def test_dead_pet_says_so_instead_of_showing_stats(self):
        pet = Pet("Mochi", Stage.CHILD, 5, health=0)
        output = format_status(pet)
        self.assertIn("has died", output)
        self.assertNotIn("Hunger", output)
        self.assertNotIn("Mood", output)

    def test_status_does_not_change_pet(self):
        pet = Pet("Mochi", Stage.BABY, 2, hunger=90, happiness=30, energy=20, health=60)
        before = copy.deepcopy(pet)
        format_status(pet)
        handle_command(pet, "status")
        self.assertEqual(pet, before)

    def test_age_singular_and_plural(self):
        self.assertIn("Age: 1 day\n", format_status(Pet("Mochi", age_days=1)))
        self.assertIn("Age: 0 days\n", format_status(Pet("Mochi", age_days=0)))

    def test_stats_are_clamped(self):
        pet = Pet("Mochi", hunger=150, happiness=-10)
        self.assertEqual(pet.hunger, 100)
        self.assertEqual(pet.happiness, 0)

    def test_status_command_is_case_insensitive(self):
        pet = Pet("Mochi")
        self.assertEqual(handle_command(pet, "  STATUS "), format_status(pet))

    def test_unknown_command_shows_clear_error(self):
        output = handle_command(Pet("Mochi"), "dance")
        self.assertIn("Unknown command", output)
        self.assertIn("help", output)


if __name__ == "__main__":
    unittest.main()