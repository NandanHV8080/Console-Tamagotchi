**CONSOLE TAMAGOTCHI**

**DESCRIPTION:**
Console Tamagotchi is a terminal-based virtual pet game where players keep a pet alive by feeding, playing with,
and caring for it through text commands. Built by a team of four, it simulates hunger, mood, and energy that
change over time, with the pet growing through life stages or dying if neglected.

**WHAT CONSOLE TAMAGOTCHI STOLE OUR ATTENTION:**
A virtual pet that lives in the terminal looked simple, but it turned out to be a great fit for a team of four
with different strengths. For our two backend developers, it’s a real challenge in state management, event-driven
logic, and time-based simulation: hunger, mood, and energy all change even when nobody is playing. Our UI/UX member
saw a different puzzle, making a text-only interface feel alive through clear commands, readable output, and
expressive ASCII art. On the DevOps side, a small project like this still needs a proper pipeline for version
control, automated testing, CI/CD, and easy packaging, so anyone can run the pet with one command. It’s also fun,
and that kept us motivated from the first brainstorm.

** Priority order for the features:**
1. Show the current state of the pet - Must have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/23)

2. Let the pet age - Should have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/25)

3. Play with the pet - Must have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/22)

4. Let the pet express it's feelings - Should have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/26)

5. Feed the pet - Should have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/21)
 
6. Give the pet a name - Should have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/20)

7. Let the pet sleep  - Should have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/24)


** Features waiting for approval by the maintainers for production: **
1. Game over and start a new pet - Must have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/37)

2. Save and load the pet - Should have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/34)

3. Choose the pet type - Should have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/33)

4. Rename the pet - Could have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/35)

5. Take the pet to the vet - Could have [](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/36)


## Development Environment

### Primary IDE
Visual Studio Code (VS Code) is the recommended IDE for this project.

### Programming Language
- Python 3.12.x

### Recommended Extensions
- Python (Microsoft)
- Pylance
- Python Debugger

### Version Control
- Git for version control.
- GitLab for repository hosting and collaboration.

### Supported Operating Systems
- Windows 10/11
- Linux
- macOS

### Environment Documentation
For detailed development environment information, compatibility, and fallback editors, see:
- [Development Environment](docs/environment.md)
- [Setup Guide](docs/setup.md)

### Environment Verification
Team members should report their IDE, IDE version, operating system, Python version, and Git version in the **IDE Environment Verified** issue.

## Project Issues

### Core Features
- [Give the pet a name](../../issues/20)
- [Feed the pet](../../issues/21)
- [Play with the pet](../../issues/22)
- [Show current state of the pet](../../issues/23)
- [Let the pet sleep](../../issues/24)
- [Let the pet age](../../issues/25)
- [Let the pet express its feelings through messages](../../issues/26)

## Project Structure

The project is organized into separate directories to make development easier and improve navigation.

### Directory Overview

- `src/` – Contains the main Python source code of the game.
- `tests/` – Contains automated tests for game functionality.
- `docs/` – Contains project documentation and technical information.
- `docs/user/` – Contains user guides and instructions for playing the game.
- `docs/dev/src/` – Contains the source code documentation after creating a feature by the developer
- `docs/dev/tests/` – Contains the test code documentation after testing the respective source code and results by the testers
- `resources/` – Stores game resources, including ASCII art and other visual elements.

### Why This Structure?

We chose this structure to keep the project organized and easy to maintain.

Separating source code, tests, documentation, and resources allows all four team members to work on different parts of the project without creating unnecessary confusion.

This structure also makes it easier to expand the game with new features in the future.


**ROLES:**
The group roles involved in this project are as follows:

**Roles**               |     **Assignee/s**
Game Developer                Antu Das, Nandan HV
Software engineer             Telman Hashimazade
CLI UX Designer               Chao Zhiyu, Alikhan Hamidov
Narrative designer            Nandan HV, Chao Zhiyu
Casual Gamer/end user         Maintainers
Tester                        Alikhan Hamidov
