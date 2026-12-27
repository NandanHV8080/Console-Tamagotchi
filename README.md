# Console Tamagotchi

**A modular Python virtual-pet simulator for the command line.**

University of Szeged · BSc Computer Science · Project Work I · 2026/27 · Team Backend Forge

Console Tamagotchi is a terminal-based game where players create, raise and care for a digital pet. Its simple text interface is backed by a stateful simulation with breed-specific behaviors, time-based needs, life-stage transitions, interactive minigames and persistent saves.

This collaborative academic project demonstrates **Python backend development, state management, modular architecture, file persistence, automated testing and software integration**.

[Quick start](#quick-start) · [Gameplay](#features) · [Architecture](#architecture) · [Testing](#testing-and-quality-assurance) · [My contributions](#my-contributions)

## Project at a glance

| Area | Implemented |
| --- | --- |
| Runtime | Python 3.12; standard library only |
| Application | Interactive command-line interface |
| Simulation | Tick-based clock, four life stages and five breed presets |
| Persistence | Versioned local JSON saves with validation and atomic replacement |
| Testing | 155 passing automated cases across 19 test files in the recorded integrated run |
| Development | Five-person team, modular features, Git version control and documented integration |

## Product demonstration

**[Watch the gameplay demonstration (Google Drive)](https://drive.google.com/drive/folders/1aId7kTBeNk37J6gqmqnTOsyYRiH5mGKG)** — a publicly shared folder containing 17 video clips (19 minutes, 57 seconds total), showcasing the core gameplay and additional features.

A sample from the integrated terminal interface:

```text
Name your pet (1-15 characters): Mochi
Choose your pet's breed:
1. Sausage Dachshund — Always hungry
2. Crying Husky — Needs plenty of play
3. Lazy Corgi — Sleeps often
4. Chill Pug — Balanced
5. Grumpy Tabby — Hard mode
Breed (1-5): 4

> status
Name: Mochi
Stage: Egg | Age: 0 days
Hunger: 50/100
Happiness: 50/100
Energy: 50/100
Health: 100/100
Breed: Chill Pug
Cleanliness: 100/100
Mood: Happy
Day progress: 0/24 ticks. Next day in: 24 ticks.

> feed
Yum! Thank you! I feel much better.
> play
That was fun! I feel happier.
> sleep
I'm sleepy. Time for a nap!
> wait 3
I feel refreshed! I'm ready to play.
Time passes. Day progress: 3/24 ticks. Next day in: 21 ticks.
> save
Game saved.
```

Actual values vary with the chosen breed and elapsed time. The [first-session walkthrough](docs/user/first-session.md) explains how to play, save and resume.

## Features

| Feature | Behavior | Documentation |
| --- | --- | --- |
| Create and personalize | Name a pet and select one of five breeds with distinct starting needs and progression rates. Rename it later. | [Naming](docs/user/features/naming.md), [breeds](docs/user/features/breed.md), [rename](docs/user/features/rename.md) |
| Pet status and feelings | Inspect age, life stage, condition, mood, needs and partial-day progress. | [Status](docs/user/features/status.md), [feelings](docs/user/features/feelings.md) |
| Care actions | Feed, play and sleep to manage hunger, happiness, energy and boredom. | [Feeding](docs/user/features/feed.md), [play](docs/user/features/play.md), [sleep](docs/user/features/sleep.md) |
| Aging and changing needs | Advance a simulation clock that changes needs and progresses the pet through four life stages. | [Aging](docs/user/features/aging.md), [needs progression](docs/user/features/needs-progression.md) |
| Hygiene and health | Clean or bathe the pet, manage health loss from poor hygiene, and visit the vet when needed. | [Hygiene](docs/user/features/cleanliness.md), [vet](docs/user/features/vet.md) |
| Interactive minigames | Guess the number or play rock-paper-scissors; completed rounds affect energy and happiness. | [Minigames](docs/user/features/minigames.md) |
| Save and resume | Save the pet, clock and sleep progress locally; restore at startup or through the CLI. | [Save/load](docs/user/features/save-load.md) |
| Game over and restart | Detect death, display a game-over message and start a fresh pet. | [Game over](docs/user/features/game-over.md) |

### Simulation design

The clock advances in steps of **10 real seconds**; a game day consists of **24 ticks**. The terminal catches up elapsed time when the next input is submitted, rather than running a background timer. Players can also advance time explicitly using `wait [n]`.

| Life stage | Starting age (game days) |
| --- | ---: |
| Egg | 0 |
| Baby | 1 |
| Child | 5 |
| Adult | 12 |

Breed presets define different hunger, happiness and energy rates. Stats are bounded to 0–100 by the model at construction and by feature actions during updates. Poor hygiene can gradually damage health, and zero health ends the session.

## Quick start

Requirements: **Python 3.12**, Git and a terminal. No third-party libraries are required to play; pytest is used for testing.

### Linux / macOS

```bash
git clone https://github.com/NandanHV8080/Console-Tamagotchi.git
cd Console-Tamagotchi
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.game
```

### Windows (PowerShell)

```powershell
git clone https://github.com/NandanHV8080/Console-Tamagotchi.git
cd Console-Tamagotchi
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.game
```

See the [setup guide](docs/setup.md) for additional environment instructions.

### Command reference

| Command | Action |
| --- | --- |
| `status` | Inspect pet condition and time progress |
| `feed`, `play`, `sleep` | Care for your pet |
| `feelings` / `feel` | Read emotional feedback |
| `wait [n]` | Advance one or more simulation ticks |
| `clean`, `bathe`, `heal` | Manage hygiene and health |
| `minigame` | Open the interactive minigame menu; use `back` to cancel |
| `rename Biscuit` | Change the pet's name |
| `save`, `load` | Save or restore local progress |
| `new` | Create a fresh pet after game over |
| `help`, `quit` / `exit` | List commands or leave the game |

## Architecture

The project separates terminal input/output from simulation and domain logic. The central `GameSession` coordinates a single shared `Pet` dataclass, an `AgingClock`, sleep progress and transient minigame state. Feature modules receive the same pet instance instead of maintaining separate copies of its state.

```mermaid
flowchart TD
    CLI["Terminal CLI"] --> SESSION["GameSession"]
    SESSION --> CLOCK["AgingClock"]
    SESSION --> CARE["Care, Play, Hygiene, Vet"]
    SESSION --> NEEDS["Breed-specific Needs"]
    SESSION --> MINI["Minigame State"]
    SESSION --> VIEW["Status and Feelings"]
    SESSION --> SAVE["Persistence"]
    CLOCK --> PET["Shared Pet Model"]
    CARE --> PET
    NEEDS --> PET
    MINI --> PET
    VIEW --> PET
    SAVE --> PET
    SAVE --> JSON["savegame.json"]
    SAVE --> CLOCK
```

### Engineering highlights

- **Deterministic simulation:** explicit integer ticks, configurable ticks per day, retained partial-day progress and ordered life-stage transitions. The clock can be tested independently of wall time.
- **Shared state and guarded actions:** domain functions enforce action preconditions, such as preventing care for dead or sleeping pets, and clamp statistics after updates.
- **Safe local persistence:** the complete JSON snapshot is validated before replacement. The save writer uses a temporary file, flushes it and calls `os.replace` to avoid destroying an existing save on failure.
- **Testable interfaces:** command handlers return text independently of terminal printing; minigame random number generation can be injected for deterministic testing.
- **Backward-compatible save handling:** older version-1 saves can use model defaults for later breed and cleanliness fields; invalid saves are rejected without replacing the active session.

See the full [architecture and integration documentation](docs/dev/architecture.md) and [developer guide](docs/dev/index.md).

### Repository structure

```text
Console-Tamagotchi/
├── src/
│   ├── game.py                  # CLI and integrated GameSession
│   ├── tamagotchi_status.py      # Shared Pet model and status rendering
│   ├── aging.py                 # Tick clock and life-stage transitions
│   ├── needs.py                 # Needs progression
│   ├── breeds.py                # Breed presets
│   ├── care.py                   # Feeding and sleep
│   ├── play.py / feelings.py     # Interaction and emotional feedback
│   ├── hygiene.py / vet.py       # Cleanliness and health
│   ├── minigames.py             # Stateful interactive games
│   ├── naming.py / rename.py    # Identity validation
│   └── persistence.py           # JSON save/load
├── tests/                       # 19 automated test modules
├── docs/
│   ├── user/                    # Gameplay and feature guides
│   ├── dev/                     # Architecture, module docs and test evidence
│   ├── setup.md
│   └── environment.md
├── requirements.txt
└── README.md
```

## My contributions

**Nandan Hanumanthappa Veena — Simulation, Status and Integration**

My documented responsibilities within Team Backend Forge focused on the core simulation and integrating the separate feature modules into the shared application.

- Aging rules and life-stage transitions using a configurable tick-based clock.
- Shared pet state, status rendering, mood determination and day-progress feedback.
- Simulation integration, including elapsed-tick processing and coordination of lifecycle behavior.
- Integration of independently developed features through the central game session.
- Technical documentation and automated verification of status, aging and integration behavior.

Key implementation and test references:

| Area | Source | Tests |
| --- | --- | --- |
| Aging and simulation clock | [aging.py](src/aging.py) | [test_aging.py](tests/test_aging.py) |
| Pet model and status | [tamagotchi_status.py](src/tamagotchi_status.py) | [test_tamagotchi_status.py](tests/test_tamagotchi_status.py) |
| Integrated session and commands | [game.py](src/game.py) | [test_game.py](tests/test_game.py), [integration tests](tests/test_integration.py) |
| Needs and time feedback | [needs.py](src/needs.py) | [test_needs_progress.py](tests/test_needs_progress.py) |

This was a team project; the responsibilities above describe my documented work rather than claiming sole authorship of every feature.

## Testing and quality assurance

```bash
python -m pytest -v
```

For Windows without activating the environment, run `.\.venv\Scripts\python.exe -m pytest -v`.

The recorded integrated test run on 6 December 2026 used Python 3.12.3 and pytest 9.2.0 on Linux Mint.

| Metric | Recorded result |
| --- | ---: |
| Automated test modules | 19 |
| Automated cases passed | **155** |
| Failed cases | 0 |
| Execution time | 0.31 seconds |

The source and test files in the current repository match the tested revision [345de6f](https://github.com/NandanHV8080/Console-Tamagotchi/commit/345de6f7cdb82f41b5d4ed961fcdb1c880753bd4). The suite covers lifecycle boundaries, command parsing, shared state, care, minigames, persistence validation, startup restoration and regression scenarios.

Selected regression evidence includes already-full feeding feedback, invalid name handling and partial-day progress reporting. The [test report](docs/dev/tests/test-results.md) contains the detailed test breakdown and [full pytest output](docs/dev/tests/evidence/pytest-results.txt).

### Known limitations

- The batch-level sleep protection can suppress energy drain after a pet wakes within the same multi-tick advance.
- Active minigame state and fractional wall-clock time are not stored in saves; there is no offline time simulation.
- Final manual end-to-end acceptance results have not been recorded in the supplied test documentation. The automatic test results are historical evidence, not a claim of full manual acceptance, code coverage or CI success.

Further detail is documented in [integration notes](docs/dev/architecture.md) and the [acceptance checklist](docs/dev/tests/acceptance-checklist.md).

## Documentation

| Resource | Purpose |
| --- | --- |
| [User guide](docs/user/index.md) | Commands, gameplay and feature walkthroughs |
| [Setup and environment](docs/setup.md) | Cross-platform installation and development setup |
| [Developer guide](docs/dev/index.md) | Source/test map, module contracts and development workflow |
| [Architecture](docs/dev/architecture.md) | Component relationships and simulation boundaries |
| [Test report](docs/dev/tests/test-results.md) | Recorded test results and execution evidence |
| [Regression evidence](docs/dev/tests/bug-fixes.md) | Defect investigation and regression checks |
| [Project planning](docs/dev/project-plan.md) | Historical scope, priorities and project risks |
| [Commit history](https://github.com/NandanHV8080/Console-Tamagotchi/commits/main/) | Development and integration history |

## Team and contributions

Developed collaboratively for the Project Work I course at the University of Szeged.

| Team member | Documented responsibilities |
| --- | --- |
| **Nandan Hanumanthappa Veena** | Aging, status, simulation and integration |
| Antu Das | Play, feelings, save/load and veterinary care |
| Telman Hashizade | Feeding, sleeping, breeds and feeding regression |
| Chao Zhiyu | CLI, naming and renaming |
| Hamidov Alikhan | Cleaning, bathing and interactive minigames |

The repository preserves the team source, development history and technical evidence while presenting the implementation through publicly accessible documentation.
