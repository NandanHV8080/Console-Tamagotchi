# Let the pet sleep — #24

[User Guide](../index.md) · [Quick start](../quick-start.md)

Enter `sleep` when the pet is alive, awake and not fully rested. Enter `wait 3` to advance a normal nap.

```text
> sleep
I'm sleepy. Time for a nap!
> wait 3
I feel refreshed! I'm ready to play.
```

Sleep recovers up to 20 energy per tick, with a maximum of 100. A nap lasts at most three ticks and can end earlier at full energy. Feeding and playing are blocked while asleep. If the pet is already fully rested or sleeping, another nap is unnecessary. Use `status` or `feelings` to inspect the pet.
