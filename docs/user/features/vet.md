# Take the pet to the vet — #36

[User Guide](../index.md) · [Quick start](../quick-start.md)

If the pet is alive, awake and injured, enter `heal` to restore up to 30 health points. For a pet named Mochi at 60 health, the response is:

```text
> heal
The vet gave Mochi some medicine. Health is now 90/100.
```

Use `status` to compare health before and after. Recovery is capped at 100. A fully healthy pet receives `Mochi is perfectly healthy. No vet visit needed.` Sleeping pets must wake first; dead pets cannot be revived. Veterinary care restores health but does not fix hunger or dirtiness.
