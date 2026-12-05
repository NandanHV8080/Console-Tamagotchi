# Needs change over time — #42

[User Guide](../index.md) · [Quick start](../quick-start.md)

Time passing is intended to make ongoing care necessary. The [breed table](breed.md) lists the available awake-tick rates for hunger, happiness and energy. [Hygiene](cleanliness.md) explains cleanliness decay and health effects.

1. Check `status` and note hunger, happiness, energy and cleanliness.
2. Enter `wait 1` while the pet is awake.
3. Enter `status` immediately and compare the values. For example, the Chill Pug preset specifies +1 hunger, −1 happiness and −1 energy per awake tick.
4. Feed, play or rest as appropriate before allowing more time to pass.

The exact health-loss rules beyond hygiene, sleep interaction and time-feedback wording are controlled by the final game loop. Use small waits while learning the game; large waits may cause serious neglect. The [age guide](aging.md) explains life-stage timing.
