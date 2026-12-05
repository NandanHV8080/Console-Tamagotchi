# Troubleshooting

[User Guide](index.md) · [Quick Start](quick-start.md)

| Problem | What to do |
| --- | --- |
| `python: command not found` | Use Python 3.12 and activate the environment. If the folder was moved, create a fresh environment. |
| `No module named src` | Change to the project root and run `python -m src.game`. |
| `No module named pytest` | Install `requirements.txt` in the environment you use for tests. |
| Invalid name or breed | Enter 1–15 permitted characters or a number 1–5 at the breed prompt. |
| Cannot feed, play or heal | Check health and sleeping state. Play needs at least 15 energy; a healthy pet needs no vet visit. |
| No apparent passage of time | Enter `wait 1` or `wait 24`; idle time is caught up when input arrives in the reviewed loop. |
| `No saved game found.` | Save from the same project directory first. |
| Invalid save | Keep a backup of any valuable save before overwriting it; create a new pet if needed. |
| Unknown command | Use `help`; verify the version with your team if an expected feature is absent. |

Use a new game or disposable save for testing rather than overwriting valued progress.
