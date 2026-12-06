# View current state — #23

[User Guide](../index.md) · [Quick start](../quick-start.md)

Enter `status` to inspect the pet before and after care. A new Chill Pug has starting values like these (before elapsed ticks):

```text
Name: Mochi
Stage: Egg | Age: 0 days
Hunger: 50/100
Happiness: 50/100
Energy: 50/100
Health: 100/100
Breed: Chill Pug
Cleanliness: 100/100
Mood: Happy
Day progress: 0/24 ticks. Next day in: 24 ticks.
```

Higher hunger is worse; higher happiness, energy, health and cleanliness are better. Boredom is used in feelings. Mood summarizes the condition; sickness takes priority over dirtiness. The display itself does not mutate state, although elapsed time can be processed before it. A dead pet displays its name and age reached rather than normal statistics.
