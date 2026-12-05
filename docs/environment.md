# Development Environment and Compatibility

## 1. Primary IDE / Editor

**Recommended IDE:** Visual Studio Code (VS Code)

VS Code is recommended as the primary development environment because it provides:
- Python syntax highlighting.
- Code completion and IntelliSense.
- Python debugging.
- Integrated terminal.
- Built-in Git version control.
- Cross-platform compatibility.

## 2. Programming Language and Runtime

**Programming Language:** Python

**Recommended Python Version:** Python 3.12.x

The project should be tested with a compatible Python version across all team members' operating systems.

Official website: https://www.python.org/downloads/

## 3. Recommended VS Code Extensions

The following extensions are recommended:

| Extension | Purpose |
|---|---|
| Python (Microsoft) | Python language support |
| Pylance | IntelliSense and type checking |
| Python Debugger | Debugging Python applications |

These extensions provide the essential tools for developing and troubleshooting the project.

## 4. Operating System Compatibility

The development environment supports the following operating systems:

| Operating System | IDE Support | Python Support | Git Support |
|---|---|---|---|
| Windows 10/11 | Supported | Supported | Supported |
| Linux | Supported | Supported | Supported |
| macOS | Supported | Supported | Supported |

VS Code, Python and Git are available on all three platforms.

Team members should use compatible Python versions and follow the same project instructions to minimize operating-system-related issues.

## 5. Git Integration

VS Code provides built-in Git integration.

Supported features include:
- Cloning repositories.
- Viewing file changes.
- Committing changes.
- Creating and switching branches.
- Managing source control.
- Pushing and pulling changes.

Git can also be accessed through the integrated terminal.

Official documentation: https://code.visualstudio.com/docs/sourcecontrol/overview

## 6. Python Interpreter and Environment Detection

VS Code supports Python interpreter selection and virtual environments.

Recommended practice:
- Use a Python virtual environment (`venv`) for project dependencies.
- Select the correct Python interpreter in VS Code.
- Install test dependencies from `requirements.txt` using `python -m pip install -r requirements.txt`.
- Avoid committing virtual environment folders to Git.

Official documentation: https://code.visualstudio.com/docs/python/environments

## 7. IDE Version Standardization

The team should use a compatible, stable version of Visual Studio Code.


All team members should report their versions through the [`IDE Environment Verified`](https://git-okt.sed.inf.szte.hu/project-work/one/2026/course-section-english/backend_forge/backend_devops_project_work_1/-/work_items?show=eyJpaWQiOiIzMCIsImZ1bGxfcGF0aCI6InByb2plY3Qtd29yay9vbmUvMjAyNi9jb3Vyc2Utc2VjdGlvbi1lbmdsaXNoL2JhY2tlbmRfZm9yZ2UvYmFja2VuZF9kZXZvcHNfcHJvamVjdF93b3JrXzEiLCJpZCI6NzAzNjB9) issue.

## 8. IDE Backup and Migration

VS Code provides Settings Sync, which allows users to synchronize:
- Settings.
- Extensions.
- Keyboard shortcuts.
- User snippets.
- UI state.

Users can enable Settings Sync through the Accounts menu in VS Code.

Documentation: https://code.visualstudio.com/docs/configure/settings-sync

## 9. Fallback Editor

**Recommended fallback:** Nano

Nano is a lightweight terminal-based text editor available on Linux and can be installed on other operating systems.

On Linux Mint:

```bash
sudo apt install nano
```

Open a file:

```bash
nano filename.py
```

Other alternatives include:
- Notepad on Windows.
- TextEdit on macOS.
- Xed on Linux Mint.
- Sublime Text on multiple platforms.

## 10. Compatibility Verification

Each team member should verify the following on their own machine and record the results in the linked GitLab issue. These are checklist items, not a claim that every machine has been tested.

- [ ] VS Code is installed and working.
- [ ] Python interpreter is detected.
- [ ] Python syntax highlighting works.
- [ ] Python debugging works.
- [ ] Git integration works.
- [ ] Integrated terminal works.
- [ ] The project runs successfully.
- [ ] The fallback editor is available.

Any compatibility problems or operating-system-specific workarounds should be reported to the team.

---

**Recommendation:** Use Visual Studio Code, Python 3.12.x and Git as the common development environment for the Console Tamagotchi project.

For actual project commands, see [Setup Guide](setup.md).
