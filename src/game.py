"""Integrated terminal entry point for the status and aging features.

Run from the repository root with ``python -m src.game``. Time progresses
only when the player uses ``wait``; real-time ticking and care actions are
not part of this implementation.
"""

from src.aging import TICKS_PER_DAY, AgingClock
from src.tamagotchi_status import HELP_TEXT, Pet, Stage, handle_command


WAIT_USAGE = "Usage: wait [number of ticks]"
GAME_HELP = (
    f"{HELP_TEXT}\n"
    f"  wait [n] - let n ticks pass (default 1); {TICKS_PER_DAY} ticks make one day"
)


def _wait(pet: Pet, clock: AgingClock, args: list[str]) -> str:
    """Execute a validated wait request or return its usage message."""
    if len(args) > 1:
        return WAIT_USAGE
    try:
        ticks = int(args[0]) if args else 1
    except ValueError:
        return WAIT_USAGE
    if ticks < 1:
        return WAIT_USAGE
    if not pet.is_alive:
        return f"{pet.name} has died and no longer ages."

    messages = clock.tick(pet, ticks)
    return "\n".join(messages) if messages else "Time passes."


def handle_game_command(pet: Pet, clock: AgingClock, raw: str) -> str:
    """Dispatch one CLI command without printing anything.

    Args:
        pet: Pet whose status can be read or whose age can change.
        clock: Tick clock used by the ``wait`` command.
        raw: Full user-entered command, treated case-insensitively.

    Returns:
        Output text for ``wait``, ``help``, ``status``, or invalid input.
        Empty input returns an empty string.

    Side effects:
        Only ``wait`` can advance the clock and change the pet's age/stage.
        Other commands are delegated to the read-only status handler.
    """
    parts = raw.strip().lower().split()
    if not parts:
        return ""
    if parts[0] == "wait":
        return _wait(pet, clock, parts[1:])
    if parts == ["help"]:
        return GAME_HELP
    # Delegate status and unknown commands so they share one response policy.
    return handle_command(pet, raw)


def main() -> None:
    """Start a sample egg and run the interactive command loop.

    The process exits on ``quit``, ``exit``, EOF, or Ctrl+C. There is no
    persistence in this initial CLI version.
    """
    pet = Pet(name="Mochi", stage=Stage.EGG)
    clock = AgingClock()
    print(f"Welcome! {pet.name} is waiting for you. Type 'help' for commands.")
    while True:
        try:
            raw = input("> ")
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if raw.strip().lower() in ("quit", "exit"):
            print("Goodbye!")
            break
        output = handle_game_command(pet, clock, raw)
        if output:
            print(output)


if __name__ == "__main__":
    main()
