# Let Your Pet Sleep — Issue #24

Enter `sleep` when your pet is alive, awake, and has energy below 100. It begins a nap without instantly restoring energy.

```text
> sleep
I'm sleepy. Time for a nap!
> play
Mochi is sleeping and cannot play.
> wait 3
I feel refreshed! I'm ready to play.
```

A normal nap lasts up to three ticks; energy increases by 20 per tick, at most 100. The pet can wake earlier when its energy reaches 100. Feeding and playing are unavailable during sleep. If it is already sleeping, fully rested or dead, the game explains why sleep cannot start.
