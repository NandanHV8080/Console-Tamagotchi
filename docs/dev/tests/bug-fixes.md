# Bug tracking and regression evidence

[Testing guide](index.md) · [Test report](test-results.md)

## [#50](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/50) — Feeding a fully fed pet

**Environment:** Linux, Python 3.13.5; base commit `56e370c4bd4fedf6c81ced6f672d0da1ec3d10e8`; comparison against the combined source with the corrected care module.

**Steps:** Start a pet named Mochi, feed twice from hunger 50, enter `status` to confirm hunger 0, feed again and inspect status. Repeat with Biscuit. Use consecutive commands to avoid elapsed-time changes.

**Expected:** An already-full message with hunger unchanged at 0. **Before fix:** `Yum! Thank you! I feel much better.` despite unchanged hunger. **After fix:** `I'm already full!`, hunger remains 0 in both runs.

**Root cause:** `feed` clamped hunger to zero but returned the ordinary success message even if no reduction was possible. The new zero-hunger guard returns accurate feedback before changing the pet.

**Regression:** [tests/test_feeding_full_bug.py](../../../tests/test_feeding_full_bug.py) checks full and normal feeding. [Two before/after terminal runs](evidence/feed-full-before-after.txt) confirm the observed fix. [Implementation notes](../src/feed-full.md). Both regression cases passed in the integrated 155-test run. Confirm that the evidence is posted in the original issue and that closure follows the team's review process.

## [#46](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/46) — Player cannot choose a name

Earlier team reproduction identified a difference between the old `feature/play-and-feelings` branch and integrated `main`, not a confirmed Linux/macOS incompatibility. The current reviewed CLI prompts for a name and retries invalid input. All 11 [naming tests](../../../tests/test_naming.py) passed in the integrated run; [CLI evidence](evidence/cli-transcript.txt) shows naming on both launches. Confirm the latest remote issue state before closure.

## [#44](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/44) — Time feedback between days

The integrated CLI reports partial-day progress in both `wait` and living-pet `status`, in addition to stage-change events. For example, after `wait 12` from a fresh clock, it reports `Day progress: 12/24 ticks. Next day in: 12 ticks.` The regression `test_wait_reports_partial_day_progress_and_status_does_not_advance` in [test_needs_progress.py](../../../tests/test_needs_progress.py) passed in the 155-test run. The older compatibility wrapper deliberately retains legacy response formatting. Verify the private issue criteria and posted evidence before closure.

## Additional observation

At maximum happiness, ordinary `play` still says `I feel happier` while happiness is capped and energy is spent. This is a feedback inconsistency rather than incorrect stat arithmetic; no fix has been supplied. Whether to track it as a defect depends on the agreed criteria. Do not close an issue without reproduction evidence.
