# Feeding and Sleeping — `src/care.py`

**Maintainer:** Telman. **Issues:** #21 feeding, #24 sleeping.

## Purpose and integration

The module implements feeding and sleeping on the **shared `Pet` object**. It is independent of terminal I/O; `src/game.py` dispatches the `feed` and `sleep` commands and stores `sleep_remaining` in `GameSession`.

## Configuration

| Constant | Value | Purpose |
| --- | ---: | --- |
| `FEED_HUNGER_REDUCTION` | 25 | Hunger removed by one permitted feeding |
| `SLEEP_TICKS` | 3 | Initial nap duration |
| `ENERGY_PER_SLEEP_TICK` | 20 | Maximum energy gained per applied sleep tick |

## Function contracts

### `feed(pet: Pet) -> str`

Returns an action response. If the pet is alive and awake, decreases hunger by 25 without going below zero. If dead or asleep, returns an explanation without changing hunger.

### `start_sleep(pet: Pet) -> str`

Sets `pet.sleeping = True` and returns the nap message when the pet is alive, awake and below full energy. Otherwise returns an explanation. **No energy is restored until simulation ticks pass.** When this succeeds, `GameSession.command` initializes `sleep_remaining` to `SLEEP_TICKS`.

### `advance_sleep(pet: Pet, ticks: int, remaining: int) -> tuple[int, str]`

| Parameter | Description |
| --- | --- |
| `pet` | Shared pet whose energy may increase |
| `ticks` | Nonnegative elapsed simulation ticks |
| `remaining` | Nonnegative ticks left in the ongoing nap |

Returns `(new_remaining, wake_message)` where the message is empty unless waking. It restores up to 20 energy per applied tick, capped at 100; sleep ends when duration expires **or** energy is full. Invalid negative counts raise `ValueError`; non-sleeping or dead pets are not modified.

## Design decisions

Sleep initiation and time-based recovery are separate to prevent instant restoration. The session—not the pet module—owns countdown duration so the care functions remain independently testable. Feeding and sleep actions are blocked when inconsistent with pet state.

## Tests and limitations

`tests/test_care.py` tests feeding, sleep restrictions, restoration and bounds; `tests/test_integration.py` checks CLI behavior. This feature does not model illness, vet costs, offline recovery or automatic needs decay.
