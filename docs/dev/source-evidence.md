# Source documentation evidence

[Developer Guide](index.md)

The archived Git commit is `56e370c4bd4fedf6c81ced6f672d0da1ec3d10e8`. The following lines were checked in its source files (the live private GitLab URLs require university access).

| Type | Explanation | Commit-specific link |
| --- | --- | --- |
| Public docstring | `format_status` describes inputs, returned text and non-mutating behavior. | [Status docstring](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/56e370c4bd4fedf6c81ced6f672d0da1ec3d10e8/src/tamagotchi_status.py#L132-141) |
| Internal comment | Explains why deceased pets do not show actionable needs. | [Status comment](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/56e370c4bd4fedf6c81ced6f672d0da1ec3d10e8/src/tamagotchi_status.py#L142) |
| Public docstring | `AgingClock.tick` describes elapsed ticks, return values, errors and side effects. | [Clock docstring](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/56e370c4bd4fedf6c81ced6f672d0da1ec3d10e8/src/aging.py#L123-139) |
| Internal comment | Explains retaining partial-day ticks with `divmod`. | [Clock comment](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/56e370c4bd4fedf6c81ced6f672d0da1ec3d10e8/src/aging.py#L145) |

## Integrated revision evidence

The archive comment identifies commit `50de9c51547cfa9eff8c2d1280cb9c35d3d88e30`. These line ranges were checked in that archive.

| Type | Explanation | Commit-specific link |
| --- | --- | --- |
| Public docstring | `GameSession.advance` defines tick processing, errors and returned events. | [Source](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/50de9c51547cfa9eff8c2d1280cb9c35d3d88e30/src/game.py#L77-85) |
| Internal comment | Explains why sleep recovery and energy drain must not overlap. The current batch-level protection has a known limitation. | [Source](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/50de9c51547cfa9eff8c2d1280cb9c35d3d88e30/src/game.py#L89-99) |
| Public docstring | `day_progress` documents non-mutating feedback. | [Source](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/50de9c51547cfa9eff8c2d1280cb9c35d3d88e30/src/game.py#L110-115) |
| Internal comment | Explains resetting real-time tracking for a replaced pet. | [Source](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/50de9c51547cfa9eff8c2d1280cb9c35d3d88e30/src/game.py#L285-290) |
| Public docstring | `advance_needs` documents shared state, sleeping ticks and invalid inputs. | [Source](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/50de9c51547cfa9eff8c2d1280cb9c35d3d88e30/src/needs.py#L7-18) |
| Public docstring | `advance_hygiene` explains tick-by-tick damage at the dirty threshold. | [Source](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/blob/50de9c51547cfa9eff8c2d1280cb9c35d3d88e30/src/hygiene.py#L40-44) |

These are existing source comments, not new contributions by the documentation author. Each contributor should still link their own actual docstring and explanatory comment to the relevant issue, using GitLab's Copy permalink action. The [module map](index.md#source-and-test-map) gives local source links for the other modules. No unpushed commit hash has been invented.
