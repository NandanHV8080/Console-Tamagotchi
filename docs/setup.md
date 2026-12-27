# Setup Guide

[README](../README.md) · [User quick start](user/quick-start.md) · [Development environment](environment.md)

Install Python 3.12 and Git before starting. The game uses Python's standard library; `requirements.txt` installs pytest for development and testing. Run commands from the repository root.

## Get the project

```bash
git clone https://github.com/NandanHV8080/Console-Tamagotchi.git
cd Console-Tamagotchi
```

The repository is public; no university account is required to clone it.

## Linux and macOS

```bash
python3 --version
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m src.game
```

Use Python 3.12 (use `python3.12` to create the environment if necessary). If `venv` is unavailable on Linux Mint/Ubuntu, install the matching Python venv package (`sudo apt install python3-venv`). On macOS install Python 3.12 from [python.org](https://www.python.org/downloads/) if needed.

## Windows (PowerShell)

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.game
```

Alternatively activate with `.\.venv\Scripts\Activate.ps1`. Direct interpreter execution works without changing PowerShell execution policy. If the `py` launcher is unavailable, use a verified Python 3.12 `python` command to create the environment.

## Return to an existing clone

Activate its environment or use the interpreter directly. Re-create the environment if the project directory was moved, because activation scripts may contain absolute paths. Do not copy environments between operating systems.

## Test and verify

```bash
python --version
python -m pytest --version
python -m pytest -v
```

On Windows without activation, replace `python` with `.\.venv\Scripts\python.exe`. See [test report](dev/tests/test-results.md) for verified runs. Do not include `.venv/`, `venv/`, Python caches or `savegame.json` in commits.
