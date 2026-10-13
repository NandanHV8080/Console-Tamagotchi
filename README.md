# Console Tamagotchi

**Team Backend Forge** | Project Work I (IE1081LA)

A virtual pet that lives in your terminal. It gets hungry, bored and a little dramatic, and it's up to you to keep it alive. No graphics, no apps, no excuses. Just a command line and a creature that judges you when you forget to feed it.

## The Team
| Member | Role | Unofficial title |
|--------|------|------------------|
| Nandan Hanumanthappa Veena | Project Leader and DevOps Specialist | Keeper of the pipelines and chaser of deadlines |
| Antu Das | Backend Specialist | Architect of the pet's moods |
| Telman Hashimazade | Backend Specialist | Master of timers and things that go tick |
| Chao Zhiyu | Quality Assurance (QA) Engineer | Professional pet-breaker (it's a job, we checked) |

Details, owners and backups are in [Responsibilities](Responsibilities.md).

## Why we chose Console Tamagotchi
Console Tamagotchi gives us a simple but engaging way to explore state management, event-driven behaviour, simulation, and CLI design. The idea is playful, but the engineering underneath is real: designing predictable states, handling user interactions, and managing changes that happen over time. A pet that is happy at 10:00 and starving at 10:05 is a fun bug to find and a very satisfying one to fix. It lets us build something approachable while still applying proper software engineering practices: version control, code review, testing and CI/CD.

## Candidates we considered
| # | Candidate | Short description |
|---|-----------|-------------------|
| 1 | **Console Tamagotchi (selected)** | CLI virtual pet whose needs change over time |
| 2 | Console Expense Tracker | CLI tool to log and summarise personal spending |
| 3 | Text-Based Dungeon Crawler | CLI adventure game with rooms, items and enemies |

## How we decided
We scored each candidate from 1 (weak) to 5 (strong) on criteria we agreed as a team.

| Criterion | Console Tamagotchi | Expense Tracker | Dungeon Crawler |
|-----------|--------------------|-----------------|-----------------|
| Fits the course scope and timeline | 5 | 4 | 4 |
| Every member has meaningful work (backend, QA, DevOps) | 5 | 3 | 3 |
| Supports CI/CD, testing and containerization | 5 | 4 | 3 |
| Clear, demonstrable features at each milestone | 4 | 3 | 3 |
| Low risk (known technology, manageable scope) | 4 | 5 | 2 |
| **Total (max 25)** | **23** | **19** | **15** |

## Why we selected it over the others
Console Tamagotchi scored highest because its core idea is small enough to finish but rich enough to keep four people busy. It naturally splits into backend work (the pet's state model and timers), quality work (lots of edge cases to test) and DevOps work (pipelines and containers). It also gives us something fun to show at every milestone, which our tutor and our own motivation will both appreciate.

- **Console Expense Tracker:** Useful, but most of the work is data entry and summaries, so it offers less variety for backend and QA work, and it's hard to make a demo exciting.
- **Text-Based Dungeon Crawler:** Great fun, but the scope grows quickly (maps, items, combat), and we'd risk spending the semester building a world instead of good software.

## Scope for Milestone #1
- Team organized in a GitLab group, with the project created in it
- Project chosen and justified (you are reading it)
- Responsibilities assigned and visible (see [Responsibilities](Responsibilities.md))
- Issues, labels and milestones set up so the board is not an empty room
- Repository ready for everyone to commit

## Technology (planned)
- Language: Python
- Version control and CI/CD: GitLab, GitLab CI
- Containerization: Docker
- Testing: pytest

## Repository workflow
- Every task is a GitLab issue, grouped by milestone and labels
- Changes go through merge requests, and nobody merges their own work
- A reviewer checks that the tests pass before merging

## How to run
Instructions will appear here as soon as there is a pet to run. Until then, the pet is theoretical and perfectly healthy.