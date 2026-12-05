"""Terminal entry point for the seven original Console Tamagotchi features.

Commands operate on a single Pet object. Manual ``wait`` ticks are supported
for predictable demos and tests; real elapsed ticks are also caught up when
the player submits the next command in the interactive application.
"""

from dataclasses import dataclass
import time

from src.aging import TICKS_PER_DAY, AgingClock
from src.care import SLEEP_TICKS, advance_sleep, feed, start_sleep
from src.feelings import express_feelings
from src.naming import prompt_for_pet
from src.play import play
from src.persistence import load_game, save_game
from src.tamagotchi_status import Pet, format_status

TICK_SECONDS = 10.0
WAIT_USAGE = "Usage: wait [number of ticks]"
GAME_HELP = (
    "Available commands:\n"
    "  status  - show the current pet state\n"
    "  feed    - reduce hunger\n"
    "  play    - improve happiness at an energy cost\n"
    "  sleep   - start sleeping; use wait or elapsed time to recover energy\n"
    "  feelings - hear what the pet needs\n"
    f"  wait [n] - advance n ticks (default 1); {TICKS_PER_DAY} ticks make one day\n"
    "  save    - save the current pet\n"
    "  load    - restore the saved pet\n"
    "  help    - show this message\n"
    "  quit    - exit the game"
)


@dataclass
class GameSession:
    """Store the pet, its aging clock and the remaining sleep duration.

    Args:
        pet: Pet shared by all seven features.
        clock: Tick clock used by aging.
        sleep_remaining: Ticks left until the current sleep session ends.
    """

    pet: Pet
    clock: AgingClock
    sleep_remaining: int = 0

    def advance(self, ticks: int) -> list[str]:
        """Advance game time and any active sleep, returning event messages.

        Args:
            ticks: Nonnegative simulation ticks to process.

        Raises:
            ValueError: When ticks is negative.

        Side effects:
            Updates the aging clock, age/stage, energy and sleep state.
        """
        if ticks < 0:
            raise ValueError("ticks must not be negative")
        events = self.clock.tick(self.pet, ticks)
        self.sleep_remaining, waking = advance_sleep(
            self.pet, ticks, self.sleep_remaining
        )
        if waking:
            events.append(waking)
        return events

    def command(self, raw: str) -> str:
        """Dispatch one user command and return output without printing."""
        parts = raw.strip().lower().split()
        if not parts:
            return ""
        action = parts[0]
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
            return "\n".join(events) if events else "Time passes."
        if len(parts) > 1:
            return f"Unknown command '{raw.strip()}'. Type 'help' to see available commands."
        if action == "save":
            try:
                save_game(self.pet, self.clock, self.sleep_remaining)
            except (OSError, ValueError) as exc:
                return f"Could not save game: {exc}"
            return "Game saved."
        if action == "load":
            try:
                pet, clock, remaining = load_game()
            except FileNotFoundError:
                return "No saved game found."
            except (OSError, ValueError, RecursionError) as exc:
                return f"Could not load game: {exc}"
            self.pet, self.clock, self.sleep_remaining = pet, clock, remaining
            return f"Game loaded. Welcome back, {pet.name}!"
        if action == "help":
            return GAME_HELP
        if action == "status":
            return format_status(self.pet)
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
        return f"Unknown command '{raw.strip()}'. Type 'help' to see available commands."


def handle_game_command(pet: Pet, clock: AgingClock, raw: str) -> str:
    """Compatibility wrapper for the former game command API.

    The wrapper does not retain sleeping duration between calls; callers
    using sleeping should keep a ``GameSession`` instead.
    """
    return GameSession(pet, clock).command(raw)


def main() -> None:
    """Prompt for a pet name and start the interactive game loop.

    Wall time is converted into accumulated ticks on each new command.
    This avoids background threads and keeps the input loop deterministic.
    """
    try:
        pet = prompt_for_pet()
    except (EOFError, KeyboardInterrupt):
        print("\nGoodbye!")
        return
    session = GameSession(pet=pet, clock=AgingClock())
    print(f"Welcome! {pet.name} is waiting for you. Type 'help' for commands.")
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
        # Catch-up happens outside status rendering, so status remains read-only.
        for event in session.advance(ticks):
            print(event)
        if raw.strip().lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        previous_pet = session.pet
        response = session.command(raw)
        if session.pet is not previous_pet:
            # A restored or replaced pet starts with a fresh wall-time baseline.
            partial_seconds = 0.0
            last_time = time.monotonic()
        if response:
            print(response)


if __name__ == "__main__":
    main()
