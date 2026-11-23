# View Pet Status and Age

1. Start the game with `python -m src.game` and name your pet.
2. Enter `status` to view name, life stage, age, hunger, happiness, energy, health, and overall mood.
3. Enter `wait 24` to simulate a full in-game day.
4. Enter `status` again to see the new age and stage.

An egg reaches the baby stage on day 1, child on day 5, and adult on day 12. Stage-change messages appear when crossing thresholds. `status` itself does not modify the pet. When a pet's health is zero, status shows the death message instead of normal living statistics.

The normal game also catches up elapsed time when a command is entered; it does not refresh on screen automatically while input is idle.
