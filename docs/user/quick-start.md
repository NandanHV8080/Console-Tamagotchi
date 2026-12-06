# Quick Start

[User Guide](index.md)

Install Python 3.12 and Git. If you already have the project, open its root directory instead of cloning again.

## Linux / macOS

```bash
git clone https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1.git
cd backend_devops_project_work_1
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.game
```

## Windows PowerShell

```powershell
git clone https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1.git
cd backend_devops_project_work_1
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.game
```

## First launch

1. If offered a saved game, choose whether to continue it or create a new pet.
2. Enter a name such as `Mochi` (1–15 letters, digits, spaces or hyphens).
3. Choose a breed from the numbered menu; see [Breed selection](features/breed.md).
4. Type `help`, then `status` to see your pet. Type each command on a separate line.
5. Follow [First session](first-session.md). Use `save` before `quit` to keep progress.

If the game only asks for a name and does not display a breed or restore menu, the running version does not yet expose those startup features. See [Troubleshooting](troubleshooting.md).
