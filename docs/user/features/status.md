# View Your Pet's Status — Issue #23

Enter `status` after starting the game. The screen displays the name, life stage, age in days, hunger, happiness, energy, health, and overall mood. Higher hunger means a greater need for food; higher happiness, energy, and health are better.

Example:

```text
> status
Name: Mochi
Stage: Egg | Age: 0 days
Hunger: 50/100
Happiness: 50/100
Energy: 50/100
Health: 100/100
Mood: Happy
```

The command does not change the pet or advance simulation time by itself. If the pet is dead, a death message appears instead of normal living stats. See [Aging](aging.md) for life stages.
