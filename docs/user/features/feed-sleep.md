# Feeding and Sleeping

## Feed your pet — issue #21

1. Run the game and name your pet.
2. Enter `status` to inspect hunger (higher numbers mean hungrier).
3. Enter `feed`. The CLI displays `Yum! Thank you! I feel much better.`
4. Enter `status` to verify hunger decreased by **25 points**, with a minimum of zero.

Feeding cannot be performed while the pet is asleep or dead; the game explains the restriction.

## Let your pet sleep — issue #24

1. Enter `sleep` when energy is below 100. The response is `I'm sleepy. Time for a nap!`.
2. Enter `play` during sleep to see the action blocked.
3. Enter `wait 3` to advance a full three-tick nap.
4. The game announces `I feel refreshed! I'm ready to play.` and restores up to **20 energy per sleep tick** without exceeding 100.

The pet can wake earlier if energy reaches 100. Sleeping is unavailable if the pet is already sleeping, has full energy, or is dead. Time also progresses when the next input is submitted after real elapsed time.
