"""Stateful, text-only guessing and rock-paper-scissors games (#48)."""

from dataclasses import dataclass
from random import Random

from src.tamagotchi_status import Pet, STAT_MAX

MINIGAME_ENERGY_COST = 10
WIN_HAPPINESS_GAIN = 15
LOSS_HAPPINESS_GAIN = 5
GUESS_LIMIT = 3
RPS_CHOICES = ("rock", "paper", "scissors")


@dataclass
class MiniGame:
    """One active minigame menu or round; progress persists across CLI input."""

    mode: str = "menu"
    secret: int | None = None
    tries: int = 0


def begin(pet: Pet) -> tuple[MiniGame | None, str]:
    """Open the minigame menu if the pet can afford a round."""
    if not pet.is_alive:
        return None, f"{pet.name} has died and cannot play minigames."
    if pet.sleeping:
        return None, f"{pet.name} is asleep and cannot play minigames."
    if pet.energy < MINIGAME_ENERGY_COST:
        return None, f"{pet.name} is too tired to play minigames."
    return MiniGame(), ("Choose a minigame:\n1. Guess the number\n"
                        "2. Rock, paper, scissors\n(type 'back' to cancel)")


def _finish(pet: Pet, won: bool) -> str:
    """Apply the one-time outcome; cancellation never calls this function."""
    pet.energy = max(0, pet.energy - MINIGAME_ENERGY_COST)
    gain = WIN_HAPPINESS_GAIN if won else LOSS_HAPPINESS_GAIN
    pet.happiness = min(STAT_MAX, pet.happiness + gain)
    return (f"{pet.name} loves this game!" if won else
            f"{pet.name} still had fun!") + f" Happiness +{gain}. Energy -{MINIGAME_ENERGY_COST}."


def respond(pet: Pet, game: MiniGame, raw: str,
            rng: Random | None = None) -> tuple[MiniGame | None, str]:
    """Process a menu selection or a round, returning next state and feedback.

    Random generation is injectable to keep tests deterministic.
    """
    rng = rng if rng is not None else Random()
    choice = raw.strip().lower()
    if choice == "back":
        return None, "Minigame cancelled. No stats changed."
    if game.mode == "menu":
        if choice == "1":
            return MiniGame("guess", rng.randint(1, 10)), (
                "I'm thinking of a number from 1 to 10. You have 3 tries!")
        if choice == "2":
            return MiniGame("rps"), "Rock, paper or scissors? (or 'back')"
        return game, "Choose 1, 2, or back."
    if game.mode == "guess":
        if not choice.isdigit() or not 1 <= int(choice) <= 10:
            return game, "Enter a whole number from 1 to 10, or back."
        game.tries += 1
        number = int(choice)
        if number == game.secret:
            return None, "You got it! " + _finish(pet, True)
        if game.tries >= GUESS_LIMIT:
            return None, f"Out of tries! The number was {game.secret}. " + _finish(pet, False)
        return game, ("Higher!" if number < game.secret else "Lower!")
    if choice not in RPS_CHOICES:
        return game, "Type rock, paper, scissors, or back."
    opponent = rng.choice(RPS_CHOICES)
    win = ((choice, opponent) in {("rock", "scissors"),
                                   ("paper", "rock"),
                                   ("scissors", "paper")})
    draw = choice == opponent
    return None, (f"{pet.name} chose {opponent}. " +
                  ("It's a draw! " if draw else "You win! " if win else "You lose! ") +
                  _finish(pet, win))
