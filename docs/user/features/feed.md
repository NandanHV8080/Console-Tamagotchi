# Feed your pet — #21

[User Guide](../index.md) · [Quick start](../quick-start.md)

Use `status` to check hunger. Enter `feed` while the pet is alive and awake. Each successful action reduces hunger by 25, never below zero.

```text
> feed
Yum! Thank you! I feel much better.
```

Check `status` again. At zero hunger the response is `I'm already full!` and no feeding change occurs. If asleep, wait until the pet wakes; dead pets cannot eat. See [full-pet feedback](feed-full.md).
