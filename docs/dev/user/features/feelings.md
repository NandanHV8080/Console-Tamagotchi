# Hear Your Pet's Feelings — Issue #26

Enter `feelings` or `feel` to hear a first-person message based on the current pet state. This is a read-only action: it does not change needs or time.

The message considers whether the pet is dead, sleeping, sick, hungry, tired, bored, sad, or happy. Multiple needs can appear together, so the answer may change after feeding, playing or sleeping.

```text
> feelings
I'm feeling happy and full of life!
```

That example assumes a healthy and happy pet. The exact message depends on the current stats. The expanded context-aware scope requires maintainer agreement; basic action-success messages belong to their own care features.
