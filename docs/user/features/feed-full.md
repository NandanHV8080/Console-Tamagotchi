# Feeding an already full pet — #50

[User Guide](../index.md) · [Quick start](../quick-start.md)

Start with a living, awake pet. Feed until `status` shows hunger 0/100, then enter `feed` again immediately.

```text
> feed
I'm already full!
```

Hunger stays at zero. This avoids claiming improvement when no food is needed. If time has elapsed and hunger has increased, a normal feeding response is appropriate.
