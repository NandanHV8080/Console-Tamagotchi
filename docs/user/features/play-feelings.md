# Playing and Pet Feelings

## Play with your pet — issue #22

1. Start the game and enter a pet name.
2. Enter `status` to see energy and happiness.
3. Enter `play`. The pet responds: `That was fun! I feel happier.`
4. Enter `status` again. Playing costs **15 energy**, adds **20 happiness**, and reduces **boredom by 20**, each within the 0–100 range.

Playing is unavailable when energy is below 15, while sleeping, or after death. The CLI reports why without changing the stats.

## Hear how it feels — issue #26

Enter `feelings` (or `feel`) to ask the pet about its condition. This command does **not** change stats. The response prioritizes death, sleep, and sickness, then combines applicable needs such as hunger, tiredness, boredom, and sadness. A healthy and happy pet responds positively.

Example:

```text
> play
That was fun! I feel happier.
> feelings
I'm feeling happy and full of life!
```

The example assumes the pet has sufficiently high happiness and no urgent needs. The exact message depends on the pet's state. Context-aware feelings are separate from simple success messages, and the revised feature scope is awaiting maintainer agreement.
