# Let the pet age — #25

[User Guide](../index.md) · [Quick start](../quick-start.md)

The pet starts at day 0 as an egg. Enter `wait 24` to advance a full day, then `status` to see its stage if the pet remains alive.

| Age in game days | Stage |
| --- | --- |
| 0 | Egg |
| 1–4 | Baby |
| 5–11 | Child |
| 12 and above | Adult |

A stage-change message looks like `Mochi has grown into a baby!`. One day contains 24 ticks; the game processes 10 real seconds per tick. Time is caught up on input, not continuously redrawn in the terminal. Dead pets stop aging. Long waits can be harmful because needs and hygiene progress with time, so care for the pet between waits.
