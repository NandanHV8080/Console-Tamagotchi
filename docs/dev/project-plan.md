# Project planning and course evidence

[Developer Guide](index.md) · [README](../../README.md)

Historical planning record (preserved from the previous README). The approved README defines the intended release scope; exact priorities, estimates and approval decisions remain in GitLab.

## Project overview

Console Tamagotchi is a terminal-based virtual pet game in which players care for a pet through text commands. Our goal is to provide a clear, beginner-friendly command-line experience where a pet has a visible condition, grows through life stages, and eventually responds to feeding, play, and sleep. The project is built collaboratively with modular Python code, automated tests, documented development environments, and GitLab-based issue tracking. We aim to deliver a coherent, tested game rather than a collection of disconnected features.

### Why this project caught our attention

A virtual pet in the terminal seems simple, but it offers practical engineering challenges: sharing state safely across modules, designing time-based simulation rules, and making a text interface readable and engaging. It gives our group opportunities to contribute to backend logic, command-line UX, testing, documentation, and development workflows. Its relatively small scope also allows us to complete and demonstrate a useful end-to-end experience within the course.

### Semester goals

1. Deliver a working, user-friendly CLI with consistent pet state, pet-status reporting, and meaningful pet-care interactions.
2. Implement and test the approved features against their GitLab acceptance criteria, including age progression and safe error handling.
3. Maintain reproducible development setup, automated tests, traceable issues and contributions, and clear user and developer documentation.

### Non-goals for the initial release

The initial release is **not** intended to include a graphical or mobile interface, online multiplayer, cloud-based accounts, spoken dialogue, or a complex animation engine. Additional features awaiting maintainer approval are proposals, **not** commitments to the current release.

### Key risks and mitigations

| Risk | Mitigation |
| --- | --- |
| Conflicting changes to the pet's statistics | Use one shared pet-state model and coordinate interface changes. |
| Feature integration failures | Integrate incrementally and test the user journey, not just isolated functions. |
| Environment differences across teammates | Standardize on Python 3.12 and the documented virtual environment setup. |
| Ambiguous or overlapping feature scope | Define acceptance criteria and GitLab issue dependencies before coding. |
| Limited time | Prioritize a demonstrable core experience before optional enhancements. |


## Priority order — customer demonstration

The order below is the proposed demonstration sequence;

1. [Give the pet a name](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/20) — personalize the pet.
2. [Show current state](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/23) — reveal the pet's needs.
3. [Play with the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/22) — demonstrate state-changing interaction.
4. [Feed the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/21) — demonstrate care.
5. [Let the pet sleep](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/24) — recover energy.
6. [Let the pet age](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/25) — show progression.
7. [Let the pet's needs change over time](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/42) — show ongoing consequences as time passes.
8. [Express its feelings](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/26) — show context-sensitive feedback across actions.
9. [Clean and bathe the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/47) — add a new care need.
10. [Interactive minigames](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/48) — add active, game-based interaction.
11. [Choose the pet type](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/33) — add variety with breeds that have their own needs.
12. [Rename the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/35) — change the pet's name later.
13. [Take the pet to the vet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/36) — restore the pet's health.
14. [Game over and start a new pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/37) — show the consequences of neglect and restart.
15. [Save and load the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/34) — continue the same pet across sessions.


16. [Command shortcuts](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/45) — reduce repeated typing.

## Traceability

- [Work items](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items) — requirements, priorities, cost estimates and acceptance criteria.
- [Merge requests](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/merge_requests) — implementation and peer review.
- [Course assessment](https://okt.inf.szte.hu/projektmunka/en/common/grading.html) — grading criteria.
- [User documentation](https://okt.inf.szte.hu/projektmunka/en/task/user_documentation.html) and [developer documentation](https://okt.inf.szte.hu/projektmunka/en/task/developer_documentation.html).
- [Demonstration plan](demo.md) and [test results](tests/test-results.md).

Pet breeding (#43) is excluded from release scope. Do not invent missing cost estimates or approval dates; consult the actual issue records.
