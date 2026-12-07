# Needs change over time — #42

[User Guide](../index.md) · [Quick start](../quick-start.md)

Time advances in ticks: every 10 seconds of elapsed real time is processed when you submit input, and `wait [n]` adds n ticks (one by default). A game day normally contains 24 ticks. `status` and `wait` show elapsed ticks and time until the next day, for example `Day progress: 1/24 ticks. Next day in: 23 ticks.`

- Hunger increases and happiness decreases according to the [breed table](breed.md) on every living tick, including sleep. Awake energy normally decreases at the breed's rate.
- A nap restores 20 energy per sleeping tick, for up to three ticks or until energy is full. Hunger, happiness and cleanliness still change during sleep.
- Cleanliness decreases by one per tick. When it drops below 20, health decreases by one per tick. Hunger, happiness and energy do not directly reduce health in this revision. See [hygiene](cleanliness.md).
- Needs stay within 0–100. When health reaches zero, time progression stops for that pet. Boredom changes through actions, not the elapsed-needs module.

Try a fresh Chill Pug: enter `status`, then `wait 1`, then `status` promptly. With no additional real-time ticks, hunger goes from 50 to 51, happiness from 50 to 49, energy from 50 to 49, and cleanliness from 100 to 99. Feed, play or rest as needed.

Use small waits while learning the game. In the current implementation, a long wait beginning during sleep may suppress energy drain even after the pet wakes; splitting the wait can produce different energy values. See [aging](aging.md) for stage timing.
