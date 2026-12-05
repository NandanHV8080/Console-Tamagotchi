# CONSOLE TAMAGOTCHI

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

### Test runner
- `pytest`, installed from `requirements-dev.txt`.

### Environment Documentation
For detailed development environment information, compatibility, and fallback editors, see:
- [Development Environment](docs/environment.md)
- [Setup Guide](docs/setup.md)

### Environment Verification
Team members should report their IDE, IDE version, operating system, Python version, and Git version in the **IDE Environment Verified** issue.

## Project Issues

### Core Features
- [Give the pet a name](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/20)
- [Show current state](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/23)
- [Play with the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/22)
- [Feed the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/21)
- [Let the pet sleep](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/24)
- [Let the pet age](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/25)
- [Let the pet's needs change over time](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/42)
- [Express its feelings](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/26)
- [Clean and bathe the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/47)
- [Interactive minigames](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/48)
- [Choose the pet type](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/33)
- [Rename the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/35)
- [Take the pet to the vet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/36)
- [Game over and start a new pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/37)
- [Save and load the pet](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/34)


## Project Structure

The project is organized into separate directories to make development easier and improve navigation.

### Directory Overview

- `src/` – Contains the main Python source code of the game.
- `tests/` – Contains automated tests for game functionality.
- `docs/` – Contains project documentation and technical information.
- `docs/user/` – Contains user guides and instructions for playing the game.
- `docs/dev/src/` – Contains the source code documentation after creating a feature by the developer
- `docs/dev/tests/` – Contains the test code documentation after testing the respective source code and results by the testers
- `resources/` – Reserved for future ASCII art and other optional resources (not present in the current repository).

### Why This Structure?

We chose this structure to keep the project organized and easy to maintain.

Separating source code, tests, documentation, and resources allows all four team members to work on different parts of the project without creating unnecessary confusion.

This structure also makes it easier to expand the game with new features in the future.

### Clone the repository

In a terminal, run (replace the URL if your GitLab clone URL differs):

```bash
git clone https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1.git
cd backend_devops_project_work_1
```

If the project requires authentication, use your university GitLab credentials and the supported HTTPS token or SSH method. If you already have a local clone, simply open the repository root in your terminal.


### Windows PowerShell — create and use a virtual environment

From the repository root:

```powershell
# Check Python 3.12 is installed
py -3.12 --version

# Create an isolated environment (do this once per local clone)
py -3.12 -m venv .venv

# Activate it
.\.venv\Scripts\Activate.ps1

# Update pip and install the project's development dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt

# Confirm the interpreter and pytest
python --version
python -m pytest --version
```

If PowerShell blocks activation, **you do not need to change the system execution policy**. Use the virtual environment's interpreter directly:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements-dev.txt
.\.venv\Scripts\python.exe -m pytest -v
.\.venv\Scripts\python.exe -m src.game
```

If `py -3.12` is unavailable but `python --version` reports Python 3.12, you can create the environment with `python -m venv .venv` instead.

To leave an activated virtual environment:

```powershell
deactivate
```

Linux and macOS — create and use a virtual environment

Open a terminal at the repository root:

```bash
# Ensure Python 3.12 is installed
python3.12 --version

# Create and activate the environment
python3.12 -m venv .venv
source .venv/bin/activate

# Install dependencies
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt

# Verify tools
python --version
python -m pytest --version
```

To leave the environment, run `deactivate`. On some Linux distributions you may first need to install the system package that provides Python's `venv` module.

### Returning to the project later

Do **not** recreate `.venv` every time you open the project. Navigate to the repository root, activate the existing environment, and run the game or tests:

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
python -m pytest -v
python -m src.game
```

**Linux/macOS:**

```bash
source .venv/bin/activate
python -m pytest -v
python -m src.game
```

If activation is unavailable, invoke the `.venv` Python executable directly as shown above.

### VS Code interpreter selection

1. Open the project root in VS Code.
2. Open the Command Palette (`Ctrl+Shift+P`, or `Cmd+Shift+P` on macOS).
3. Choose **Python: Select Interpreter**.
4. Select the interpreter inside this project's `.venv` directory.
5. Open a new integrated terminal and verify `python --version`.

Using the project virtual environment prevents local dependencies from being confused with globally installed Python packages.

## Running the game and tests

### Start the current CLI

```bash
python -m src.game
```

### Run automated tests

```bash
python -m pytest -v
```

Run individual test modules when investigating failures:

```bash
python -m pytest -v tests/test_aging.py
python -m pytest -v tests/test_game.py
python -m pytest -v tests/test_tamagotchi_status.py
```

A zero exit status and a passing pytest summary indicate the tests run successfully. A green test suite does **not** by itself prove every user-story acceptance criterion or end-to-end interaction is complete.

### Syntax check

```bash
python -m py_compile src/aging.py src/game.py src/tamagotchi_status.py src/care.py src/play.py src/feelings.py src/naming.py
```

## Team roles and responsibilities


| Member | Primary responsibility | Secondary responsibility | Responsibility issue |
| --- | --- | --- | --- |
| **Nandan Hanumanthappa Veena** | Aging, status, shared simulation coordination | Source documentation, integration assistance | [#38](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/38) |
| **Antu Das** | Play interactions and emotional feedback | Feature planning and acceptance criteria | [#39](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/39) |
| **Telman Hashizade** | Feeding, sleeping, care-action integration | Debugging and technical coordination | [#40](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/40) |
| **Chao Zhiyu** | CLI experience and pet naming | User documentation and usability checks | [#41](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/41) |
| **Hamidov Alikhan** | Interactive minigames and cleaning/bathing interactions | Automated tests for the new features and integration checks with the shared pet state | [#49](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items/49) |



## Current Development Status

Seven of the fifteen features are integrated in the CLI and covered by automated tests. The other eight have been approved and are planned, but are not yet implemented. Final issue closure remains subject to maintainer review.

### Development Progress

The latest uploaded snapshot passed 107 tests; rerun pytest locally and confirm GitLab CI before merging. One tick is 10 seconds, and 24 ticks equal one in-game day. The CLI catches up elapsed time when another command is submitted; `wait` advances ticks manually. Pet needs do not yet decay automatically over time; this is planned in the needs-over-time feature (#42).

## Documentation

- [Development Environment](docs/environment.md)
- [Setup Guide](docs/setup.md)
- [User Guide](docs/user/index.md)
- [Developer Guide](docs/dev/index.md)

## Feature dependencies and integration

The game must use **one coherent source of truth** for name, age, stage, hunger, happiness, energy, health, and cleanliness. Changes to shared state or command interfaces must be reviewed across feature owners.

| Feature | Important dependency or integration requirement |
| --- | --- |
| Status | Read the current shared state without modifying it. |
| Aging | Use a consistent simulation clock; do not age dead pets. |
| Play | Modify happiness and energy through the shared state; block invalid actions. |
| Feed | Reduce hunger within valid limits and update the state displayed by status. |
| Sleep | Restore energy while preventing incompatible actions. |
| Needs over time | Apply configurable per-tick changes to hunger, happiness, and energy through the shared state, using the agreed clock; keep values within limits and give a dead pet no further updates. |
| Feelings | Derive reactions from actual needs and action outcomes, without contradictory messages. |
| Naming | Validate and store one name used consistently throughout the CLI. |
| Clean and bathe | Add a cleanliness value to the shared pet state and show it in status; block cleaning when already clean, bathing when energy is too low, and both for a dead pet. |
| Interactive minigames | Modify happiness and energy through the shared state; block games when energy is too low or the pet is dead; keep random choices controllable in tests. |
| Game over | Depends on health/death rules; prevent further care and aging. |
| Save/load | Restore shared pet state and clock progress consistently. |
| Choose the Pet type | Configure initial values and per-tick needs progression. |
| Rename the pet | Reuse the original naming validation. |
| Take the pet to Vet | Depends on health changes, maximum values, and death rules. |

**Time behavior:** The CLI catches up real elapsed ticks when the next command is submitted and supports manual `wait` ticks. Time does not progress across closed sessions or refresh the terminal while idle. Changes to the pet's needs are applied per tick by the needs-over-time feature, using the same clock.

## Contribution and maintenance guidelines

Before submitting code:

```bash
python -m pytest -v
```

Make sure your change has a relevant GitLab issue, passes appropriate tests, updates necessary documentation, and does not break the integrated CLI. Review the modified files before committing so local virtual environments, compiled caches, and unrelated files are not included.

For example, to commit a README update:

```bash
git add README.md
git commit -m "docs: expand project README and development setup"
git push
```

Use your normal feature branch and merge request where the team's GitLab workflow requires it.
