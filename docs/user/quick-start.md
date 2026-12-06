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

1. If `savegame.json` exists, answer `y` to restore it or press Enter to create a new pet. Skip steps 2–3 if restoration succeeds.
2. Enter a name such as `Mochi` (1–15 letters, digits, spaces or hyphens).
3. Choose a breed from the numbered menu; see [Breed selection](features/breed.md).
4. Type `help`, then `status` to see your pet. Type each command on a separate line.
5. Follow [First session](first-session.md). Use `save` before `quit` to keep progress.

A fresh game prompts for both name and breed. The restore prompt appears only when a save exists in the working directory. If the breed menu is missing, verify that you are running the integrated version. See [Troubleshooting](troubleshooting.md).
