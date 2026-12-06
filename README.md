# Console Tamagotchi

**Backend Forge | University of Szeged | Project Work I | 2026/27**

A Python command-line virtual pet game in which players raise and care for a digital pet. The project aims to deliver an accessible pet-care experience while practising modular development, collaborative software engineering, testing and documentation.

[User Guide](docs/user/index.md) · [Developer Guide](docs/dev/index.md) · [Work items](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items) · [Merge requests](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/merge_requests) · [Test report](docs/dev/tests/test-results.md)

## Product Demonstration

**YouTube:** [VIDEO LINK TO BE ADDED]

The 15–20 minute demonstration will cover the core gameplay and all agreed value-enhancing features. The video description will include feature timestamps and corresponding GitLab issue links, as required by the [course demonstration guidelines](https://okt.inf.szte.hu/projektmunka/en/task/project_demonstration.html).

## Quick Start

Requirements: Python 3.12, Git and a terminal.

```bash
git clone https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1.git
cd backend_devops_project_work_1
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.game
```

On Windows, use `py -3.12 -m venv .venv` and `.\.venv\Scripts\python.exe` instead of activating the environment and using `python`. See the [Setup Guide](docs/setup.md) for platform-specific instructions.

Create or load a pet, use `help` to discover commands, and monitor its condition with `status`. A typical session includes `feed`, `play`, `sleep`, `wait 3`, `feelings`, `save` and `quit`.

## Features

Features are listed in customer demonstration priority order.

| Feature | Issue | Purpose | Guide |
| --- | --- | --- | --- |
| Name the pet | [#20](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/20) | Create a named companion. | [Guide](docs/user/features/naming.md) |
| Show current state | [#23](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/23) | Inspect needs, age, health and mood. | [Guide](docs/user/features/status.md) |
| Play | [#22](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/22) | Increase happiness and reduce boredom. | [Guide](docs/user/features/play.md) |
| Feed | [#21](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/21) | Reduce hunger. | [Guide](docs/user/features/feed.md) |
| Sleep | [#24](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/24) | Restore energy. | [Guide](docs/user/features/sleep.md) |
| Aging | [#25](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/25) | Progress through four life stages. | [Guide](docs/user/features/aging.md) |
| Needs progression | [#42](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/42) | Needs change with time and breed. | [Guide](docs/user/features/needs-progression.md) |
| Feelings | [#26](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/26) | Receive feedback about the pet’s condition. | [Guide](docs/user/features/feelings.md) |
| Cleaning and bathing | [#47](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/47) | Maintain hygiene. | [Guide](docs/user/features/cleanliness.md) |
| Minigames | [#48](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/48) | Play number guessing or rock-paper-scissors. | [Guide](docs/user/features/minigames.md) |
| Breed selection | [#33](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/33) | Choose one of five breeds. | [Guide](docs/user/features/breed.md) |
| Rename | [#35](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/35) | Change the pet’s name. | [Guide](docs/user/features/rename.md) |
| Veterinary care | [#36](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/36) | Restore health using `heal`. | [Guide](docs/user/features/vet.md) |
| Game over and restart | [#37](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/37) | Start again after the pet dies. | [Guide](docs/user/features/game-over.md) |
| Save and load | [#34](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/34) | Restore progress, including breed and cleanliness. | [Guide](docs/user/features/save-load.md) · [Compatibility](docs/user/features/save-load-compatibility.md) |
| Command shortcuts | [#45](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/45) | Enter common actions more quickly. | [Guide](docs/user/features/shortcuts.md) |

Feature definitions, MoSCoW priorities, cost estimates and acceptance criteria are recorded in the [GitLab issues](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/issues). The optional pet breeding proposal ([#43](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/43)) is outside the project scope.

## Documentation

| Resource | Contents |
| --- | --- |
| [User Guide](docs/user/index.md) | Gameplay, commands, breeds and feature guides |
| [Setup Guide](docs/setup.md) · [Environment](docs/environment.md) | Installation and development tools |
| [Developer Guide](docs/dev/index.md) · [Module documentation](docs/dev/src/) | Architecture, shared state, interfaces and dependencies |
| [Test report](docs/dev/tests/test-results.md) · [Test source](tests/) | Automated and manual tests, defects and regression evidence |
| [Source code](src/) · [Commit history](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/commits/main) | Implementation and development evidence |

## Project Structure

```text
src/                 # Game loop, pet model and feature modules
tests/               # Unit, integration and regression tests
docs/
├── setup.md
├── environment.md
├── user/            # User guide and feature documentation
└── dev/             # Architecture, module documentation and test results
requirements.txt
README.md
```

The [game session](src/game.py) coordinates the [pet model](src/tamagotchi_status.py), [aging clock](src/aging.py) and independent care and interaction modules. [Persistence](src/persistence.py) preserves shared state across sessions. This structure limits coupling between features and supports independent testing.

## Testing and Quality Assurance

```bash
python -m pytest -v
```

The project uses `pytest` for unit, integration and regression testing. The suite covers pet state and aging, care actions, feelings, naming and renaming, breed selection, hygiene, minigames, veterinary care, command validation, save/load recovery and boundary conditions. The verified automated test run recorded **155 passed, 0 failed** across 19 test files on the integrated `main` revision `345de6f` (Python 3.12.3, pytest 9.2.0; 0.31 seconds). The automated integration tests verify the new command handlers, game-over flow, needs progression and startup save restoration. Final manual end-to-end acceptance testing remains to be recorded. The [full test report](docs/dev/tests/test-results.md) provides test scenarios, expected and actual results, execution evidence and defect verification.

Tracked bugs: time feedback ([#44](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/44)), naming ([#46](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/46)) and feeding a full pet ([#50](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/50)). See [bug-fix evidence](docs/dev/tests/bug-fixes.md) for local regression results; issue closure and posted evidence must be verified in GitLab.

## Team and Contributions

| Member | Responsibilities | Role issue |
| --- | --- | --- |
| Nandan Hanumanthappa Veena | Aging, status, simulation and integration | [#38](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/38) |
| Antu Das | Play, feelings, save/load and veterinary care | [#39](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/39) |
| Telman Hashizade | Feeding, sleeping, breeds and feeding bug fix | [#40](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/40) |
| Chao Zhiyu | CLI, naming and renaming | [#41](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/41) |
| Hamidov Alikhan | Cleaning, bathing and interactive minigames | [#49](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/49) |

## Project Work I — Course Evidence

| Area | Evidence |
| --- | --- |
| Team formation and selection | [Team group](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge) · [Project description](https://okt.inf.szte.hu/projektmunka/en/project/console_tamagotchi.html) |
| Responsibilities, requirements, priorities and estimates | [Team roles](#team-and-contributions) · [Feature register](#features) · [GitLab issues](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/issues) |
| Scaffolding and environment | [#27](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/27), [#28](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/28), [#29](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/29), [#30](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/30), [#31](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/31), [#32](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/32) · [Environment guide](docs/environment.md) |
| Working system and value-enhancing features | [Product Demonstration](#product-demonstration) · [Feature register](#features) |
| Bug fixing, documentation and collaboration | [Testing](#testing-and-quality-assurance) · [Documentation](#documentation) · [Merge requests](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/merge_requests) |

[Course website](https://okt.inf.szte.hu/projektmunka/en/index.html) · [Grading criteria](https://okt.inf.szte.hu/projektmunka/en/common/grading.html)
