# Testing guide

[Developer Guide](../index.md) · [Test report](test-results.md) · [Bug fixes](bug-fixes.md)

The repository uses pytest for unit tests, command integration and regression tests. From the repository root in the selected Python environment:

```bash
python -m pip install -r requirements.txt
python -m pytest -v
```

Run an individual file with `python -m pytest -v tests/test_persistence.py`. Tests should use isolated pet objects, temporary save directories and deterministic random inputs. For black-box testing use the actual terminal (`python -m src.game`) with a disposable save; run the commands listed in the [acceptance checklist](acceptance-checklist.md) and record actual output. Do not equate passing module tests with a successful full user journey.

The [test report](test-results.md) links actual execution evidence and distinguishes passed checks from outstanding verification.
