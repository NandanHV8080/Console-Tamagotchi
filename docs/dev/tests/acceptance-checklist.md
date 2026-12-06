# Final release acceptance checklist

[Testing guide](index.md) · [Test report](test-results.md)

Run on the actual integrated game using a fresh disposable save. Execute one command per line, record output and capture before/after statistics. Use small waits to avoid unintended death during other tests; time may advance when commands are entered. Expected numerical effects describe action deltas excluding elapsed-time changes. Where behavior is unspecified here, use the actual GitLab acceptance criteria.

| ID | Issue | Steps | Expected | Current evidence |
| --- | --- | --- | --- | --- |
| A01 | #20 | Start with invalid name `Cat!`, then `Mochi` | Retry then accept name | Core verified; final rerun |
| A02 | #33 | Choose invalid breed then 4; status | Retry then Chill Pug preset | Pending CLI |
| A03 | #23 | status twice in quick succession | Displays correct state, no direct mutation | Core verified; final rerun |
| A04 | #21 / #50 | Feed until hunger 0, feed again immediately | Hunger bounded; already-full feedback | Verified before/after; final rerun |
| A05 | #22 | Play with >=15 energy, then with <15 | Happiness +20 capped; energy -15; reject tired | Core verified; final rerun |
| A06 | #24 | sleep, try play, wait 3 | Play blocked during nap; wake with energy recovery | Core verified; final rerun |
| A07 | #25 / #44 | Advance a full day in small safe steps, inspect status | Age progresses and time feedback matches issue | Final rerun |
| A08 | #42 | Choose Chill Pug, note stats, wait 1 | Awake breed rates applied and bounded | Pending CLI |
| A09 | #26 | feelings before and after care | Feedback reflects needs, no direct mutation | Core verified; final rerun |
| A10 | #47 | Wait until dirty; clean, bathe, inspect status | +30 clean, bath to 100 and -10 energy | Pending CLI |
| A11 | #48 | minigame: guessing, invalid input, three attempts; RPS; back | Correct prompts/reward/cost; cancel without action cost | Pending CLI |
| A12 | #35 | rename Biscuit; try invalid name | Preserve case, stats unchanged; reject invalid | Pending CLI |
| A13 | #36 | Use heal with injured, healthy, sleeping and dead pet | Health +30 capped; inappropriate visits rejected | Pending CLI |
| A14 | #37 | Allow health to reach 0; enter `new`, then choose name and breed | Death feedback, fresh name/breed and state | Game-over/reset automated tests passed; interactive restart pending |
| A15 | #34 | Save non-default breed/hygiene; quit, restore; try corrupt save | All saved fields restored; invalid file handled | Core and startup restoration covered by passing automated tests; manual run pending |
| A16 | #45 | Run `help`, `feel`, and `exit` at the main prompt | Matches canonical command behavior | Both aliases implemented but omitted from help; manual rerun pending |

## Final run record (complete after merge)

- Commit: TBD
- OS / Python: TBD
- Tester and execution date: TBD
- Automated baseline: 155 passed on `345de6f` (see [test report](test-results.md)); rerun on final release commit.
- Per-scenario actual output and result: TBD (attach transcript or screenshots)
- Outstanding defects and limitations: TBD

The previously executed tests and transcripts are in [evidence](evidence/). Do not mark the pending rows as passed without executing them. Update the README and test report after the final run.
