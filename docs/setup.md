[Setup guide for installing VS code](https://code.visualstudio.com/docs/getstarted/overview)

[Download links for vs code](https://code.visualstudio.com/download)

Recomended extensions on vs code:
1. Python by microsoft# Development Environment Setup Guide

This document explains how to set up the development environment for the Console Tamagotchi project.

## 1. Required Software

| Software | Purpose |
|---|---|
| Visual Studio Code | Primary IDE |
| Python 3.12.x | Programming language/runtime |
| Git | Version control |
| Python Extension | Python support in VS Code |
| Pylance | Code completion and type checking |
| Python Debugger | Debugging Python programs |

## 2. Install Visual Studio Code

Download VS Code for your operating system:

https://code.visualstudio.com/download

### Windows
1. Download the Windows installer.
2. Run the installer.
3. Follow the installation instructions.
4. Open Visual Studio Code.

### Linux (Ubuntu / Linux Mint)
1. Download the `.deb` package.
2. Open a terminal in the download directory.
3. Run:

```bash
sudo apt install ./code_*.deb
```

4. Open VS Code from the applications menu.

### macOS
1. Download the macOS `.dmg` installer.
2. Open the downloaded file.
3. Drag Visual Studio Code into the Applications folder.
4. Launch VS Code.

Official installation documentation:
https://code.visualstudio.com/docs/setup/setup-overview

## 3. Install Python

Download Python:

https://www.python.org/downloads/

### Windows
1. Download the Python installer.
2. Run the installer.
3. Enable "Add Python to PATH".
4. Complete the installation.

Verify:

```bash
py --version
```

### Linux
Install Python and the required tools:

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

Verify:

```bash
python3 --version
```

### macOS
Install Python using the official installer or Homebrew:

```bash
brew install python
```

Verify:

```bash
python3 --version
```

## 4. Install VS Code Extensions

Open Visual Studio Code and navigate to Extensions (`Ctrl + Shift + X`).

Install the following extensions:

1. Python (Microsoft)
   https://marketplace.visualstudio.com/items?itemName=ms-python.python

2. Pylance (Microsoft)
   https://marketplace.visualstudio.com/items?itemName=ms-python.vscode-pylance

3. Python Debugger (Microsoft)
   https://marketplace.visualstudio.com/items?itemName=ms-python.debugpy

These extensions provide Python language support, IntelliSense, debugging, and code analysis.

## 5. Install Git

Download Git:

https://git-scm.com/downloads

### Windows
Download and install Git for Windows.

### Linux

```bash
sudo apt update
sudo apt install git
```

### macOS

```bash
brew install git
```

Verify the installation:

```bash
git --version
```

## 6. Clone the Project Repository

Open a terminal and execute:

```bash
git clone <REPOSITORY_URL>
```

Navigate into the project directory:

```bash
cd <PROJECT_FOLDER>
```

Open the project in VS Code:

```bash
code .
```

Replace the placeholders with the actual GitLab repository URL and project folder name.

## 7. Configure the Python Environment

It is recommended to use a virtual environment for the project.

Create a virtual environment:

```bash
python3 -m venv .venv
```

Activate it on Linux/macOS:

```bash
source .venv/bin/activate
```

Activate it on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

If the project contains a `requirements.txt` file, install its dependencies:

```bash
python -m pip install -r requirements.txt
```

In VS Code, select the project interpreter:

1. Press `Ctrl + Shift + P`.
2. Search for `Python: Select Interpreter`.
3. Select the interpreter inside `.venv`.

## 8. Run the Project

Follow the execution instructions in the project's README.

For a standard Python entry-point file, the command is:

```bash
python main.py
```

The actual filename or execution command may differ depending on the project structure.

## 9. Verify the Environment

Run the following commands to verify the installations:

```bash
code --version
python3 --version
git --version
```

Check that:
- VS Code opens the project successfully.
- Python files have syntax highlighting.
- The Python interpreter is detected.
- Git commands work.
- The project runs successfully.

## 10. Official Resources

- VS Code Download: https://code.visualstudio.com/download
- VS Code Installation: https://code.visualstudio.com/docs/setup/setup-overview
- Python Downloads: https://www.python.org/downloads/
- Python in VS Code: https://code.visualstudio.com/docs/python/python-tutorial
- Git Downloads: https://git-scm.com/downloads
- Git Documentation: https://git-scm.com/doc

---

**Recommended development environment:** Visual Studio Code, Python 3.12.x, and Git.

**Note:** Installation commands and project execution instructions may vary depending on the operating system and project dependencies.