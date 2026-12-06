"""Integrated Console Tamagotchi command line and shared simulation state.

One ``GameSession`` owns the pet and clock. Feature modules receive the same
pet, while the CLI coordinates elapsed ticks and interactive minigame steps.
"""

from dataclasses import dataclass
import time

from src.aging import TICKS_PER_DAY, AgingClock
from src.breeds import BREEDS, choose_breed, create_breed_pet
from src.care import SLEEP_TICKS, advance_sleep, feed, start_sleep
from src.feelings import express_feelings
from src.hygiene import advance_hygiene, bathe, clean
from src.minigames import MiniGame, begin, respond
from src.naming import prompt_for_pet
from src.needs import advance_needs
from src.persistence import SAVE_PATH, load_game, save_game
from src.play import play
from src.rename import rename_pet
from src.tamagotchi_status import Pet, format_status
from src.vet import heal

TICK_SECONDS = 10.0
WAIT_USAGE = "Usage: wait [number of ticks]"
GAME_HELP = (
    "Available commands:\n"
    "  status  - show the current pet state and day progress\n"
    "  feed    - reduce hunger\n"
    "  play    - improve happiness at an energy cost\n"
    "  sleep   - recover energy during subsequent ticks\n"
    "  feelings - hear what your pet needs\n"
    "  clean   - increase cleanliness\n"
    "  bathe   - fully restore cleanliness (uses energy)\n"
    "  heal    - take a living, sick pet to the vet\n"
    "  rename <name> - change the pet's name\n"
    "  minigame - start a guessing or rock-paper-scissors game\n"
    f"  wait [n] - advance n ticks (default 1); {TICKS_PER_DAY} ticks/day\n"
    "  save    - save the current pet\n"
    "  load    - restore the saved pet\n"
    "  new     - start a new pet after game over\n"
    "  help    - show this message\n"
    "  quit    - exit the game"
)


@dataclass
class GameSession:
    """Store shared state and dispatch CLI actions.

    Args:
        pet: Shared mutable pet state.
        clock: Simulation ticks and stage transitions.
        sleep_remaining: Ticks left before waking.
        game_over_announced: Whether this pet's death was already reported.
        minigame: Current interactive minigame, if any.
    """

    pet: Pet
    clock: AgingClock
    sleep_remaining: int = 0
    game_over_announced: bool = False
    minigame: MiniGame | None = None

    def _death_message(self) -> str:
        """Announce death once, including life stage and age."""
        if self.pet.is_alive or self.game_over_announced:
            return ""
        self.game_over_announced = True
        self.minigame = None
        self.sleep_remaining = 0
        self.pet.sleeping = False
        return (f"Game over. {self.pet.name} has died at the age of "
                f"{self.pet.age_days} days ({self.pet.stage.value}). "
                "Type 'new' to start again or 'quit' to exit.")

    def advance(self, ticks: int) -> list[str]:
        """Advance aging, sleeping, needs and hygiene for a given tick count.

        Raises:
            ValueError: If ticks is negative.

        Returns:
            Stage, wake-up and game-over events, in chronological order.
        """
        if ticks < 0:
            raise ValueError("ticks must not be negative")
        events: list[str] = []
        sleep_protected = self.pet.sleeping
        for _ in range(ticks):
            if not self.pet.is_alive:
                break
            was_sleeping = self.pet.sleeping
            events.extend(self.clock.tick(self.pet, 1))
            # Sleep recovery and daytime energy drain must never apply together.
            advance_needs(self.pet, 1, sleeping_ticks=int(was_sleeping or sleep_protected))
            self.sleep_remaining, waking = advance_sleep(
                self.pet, 1, self.sleep_remaining
            )
            if waking:
                events.append(waking)
            advance_hygiene(self.pet, 1)
            if not self.pet.is_alive:
                notice = self._death_message()
                if notice:
                    events.append(notice)
                break
        return events

    def day_progress(self) -> str:
        """Show elapsed and remaining ticks without modifying the clock."""
        elapsed = self.clock.ticks_into_day
        total = self.clock.ticks_per_day
        return (f"Day progress: {elapsed}/{total} ticks. "
                f"Next day in: {total - elapsed} ticks.")

    def command(self, raw: str) -> str:
        """Apply one CLI input and return user-facing text without printing."""
        entered = raw.strip()
        if not entered:
            return ""
        if self.minigame is not None:
            self.minigame, message = respond(self.pet, self.minigame, entered)
            return message
        parts = entered.split()
        action = parts[0].lower()
        if action in ("quit", "exit"):
            return "Goodbye!"
        if action == "help":
            return GAME_HELP
        if action == "save" and len(parts) == 1:
            try:
                save_game(self.pet, self.clock, self.sleep_remaining)
            except (OSError, ValueError) as exc:
                return f"Could not save game: {exc}"
            return "Game saved."
        if action == "load" and len(parts) == 1:
            try:
                pet, clock, remaining = load_game()
            except FileNotFoundError:
                return "No saved game found."
            except (OSError, ValueError, RecursionError) as exc:
                return f"Could not load game: {exc}"
            self.pet, self.clock, self.sleep_remaining = pet, clock, remaining
            self.game_over_announced = not pet.is_alive
            self.minigame = None
            return f"Game loaded. Welcome back, {pet.name}!"
        if action == "new" and len(parts) == 1:
            if self.pet.is_alive:
                return "Your pet is still alive. 'new' is for starting over after game over."
            self.pet = create_breed_pet(self.pet.name, BREEDS[3])
            self.clock = AgingClock()
            self.sleep_remaining = 0
            self.game_over_announced = False
            self.minigame = None
            return f"A new pet named {self.pet.name} has started!"
        if action == "rename":
            if not self.pet.is_alive:
                return self._death_message() or f"{self.pet.name} has died and cannot be renamed."
            return rename_pet(self.pet, entered[len(parts[0]):].strip())
        if action == "wait":
            if len(parts) > 2:
                return WAIT_USAGE
            try:
                ticks = int(parts[1]) if len(parts) == 2 else 1
            except ValueError:
                return WAIT_USAGE
            if ticks < 1:
                return WAIT_USAGE
            if not self.pet.is_alive:
                return f"{self.pet.name} has died and no longer ages."
            events = self.advance(ticks)
            message = f"Time passes. {self.day_progress()}"
            return "\n".join(events + [message])
        if len(parts) > 1:
            return f"Unknown command '{entered}'. Type 'help' to see available commands."
        if action == "status":
            result = format_status(self.pet)
            if self.pet.is_alive:
                result += "\n" + self.day_progress()
            return result
        if action == "feed":
            return feed(self.pet)
        if action == "play":
            return play(self.pet)
        if action == "sleep":
            response = start_sleep(self.pet)
            if self.pet.sleeping and self.sleep_remaining == 0:
                self.sleep_remaining = SLEEP_TICKS
            return response
        if action in ("feelings", "feel"):
            return express_feelings(self.pet)
        if action == "clean":
            return clean(self.pet)
        if action == "bathe":
            return bathe(self.pet)
        if action == "heal":
            return heal(self.pet)
        if action == "minigame":
            self.minigame, response = begin(self.pet)
            return response
        if not self.pet.is_alive:
            notice = self._death_message()
            if notice:
                return notice
        return f"Unknown command '{entered}'. Type 'help' to see available commands."


def handle_game_command(pet: Pet, clock: AgingClock, raw: str) -> str:
    """Compatibility with the pre-integration status/aging module tests.

    This legacy stateless interface cannot preserve sleeping or minigame state.
    The main application uses a persistent ``GameSession`` instead.
    """
    game = GameSession(pet, clock)
    answer = game.command(raw)
    if raw.strip().lower() == "status":
        return format_status(pet)
    if raw.strip().lower().startswith("wait") and answer.startswith("Time passes."):
        return "Time passes."
    if raw.strip().lower().startswith("wait") and "\nTime passes." in answer:
        return answer.rsplit("\nTime passes.", 1)[0]
    return answer


def _new_player_pet() -> Pet:
    """Prompt for name and breed using the existing creation interface."""
    named = prompt_for_pet(input_fn=input)
    breed = choose_breed(input_fn=input)
    return create_breed_pet(named.name, breed)


def main() -> None:
    """Launch the CLI, catching up elapsed real time on submitted inputs."""
    try:
        session: GameSession | None = None
        if SAVE_PATH.is_file():
            answer = input("Saved pet found. Load it? [y/N]: ").strip().lower()
            if answer in ("y", "yes"):
                try:
                    pet, clock, remaining = load_game()
                except (OSError, ValueError, RecursionError) as exc:
                    print(f"Could not load saved pet: {exc}. Creating a new pet.")
                else:
                    session = GameSession(pet, clock, remaining,
                                          game_over_announced=not pet.is_alive)
        if session is None:
            session = GameSession(_new_player_pet(), AgingClock())
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
        return
    print(f"Welcome! {session.pet.name} is waiting for you. Type 'help' for commands.")
    last_time = time.monotonic()
    partial_seconds = 0.0
    while True:
        try:
            raw = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        now = time.monotonic()
        elapsed = max(0.0, now - last_time) + partial_seconds
        ticks = int(elapsed // TICK_SECONDS)
        partial_seconds = elapsed - ticks * TICK_SECONDS
        last_time = now
        for event in session.advance(ticks):
            print(event)
        if raw.strip().lower() in ("quit", "exit") and session.minigame is None:
            print("Goodbye!")
            break
        if raw.strip().lower() == "new" and not session.pet.is_alive:
            try:
                session.pet = _new_player_pet()
            except (EOFError, KeyboardInterrupt):
                print("\nGoodbye!")
                break
            session.clock = AgingClock()
            session.sleep_remaining = 0
            session.game_over_announced = False
            session.minigame = None
            partial_seconds = 0.0
            last_time = time.monotonic()
            print(f"New pet {session.pet.name} is ready!")
            continue
        old_pet = session.pet
        response = session.command(raw)
        if session.pet is not old_pet:
            # A restored or replaced pet starts its own wall-time baseline.
            partial_seconds = 0.0
            last_time = time.monotonic()
        if response:
            print(response)


if __name__ == "__main__":
    main()
