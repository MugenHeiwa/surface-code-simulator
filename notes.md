# Notes

Reasoning, decisions and mistakes behind this project, added as we go. Entries marked (Claude) were written by Claude, the AI assistant on this project. Alexander wrote the rest.

## The numbers we check against (Claude)

The target numbers for each stage come from an earlier test run and were supplied by Claude. We had seen them before running anything here, so they are checks, not predictions. The one real prediction is run C in stage 5, and it will be written here before that run.

## Decisions

**December 28, 2026: Python 3.14 (Claude).** Neither Stim 1.16.0 nor PyMatching 2.4.0 has a Windows build for Python 3.15, so we use 3.14. We checked this against the files listed on PyPI.

**December 28, 2026: exact package versions (Claude).** `requirements.txt` names the exact version of each package, so a rerun uses the same code that made our results. NumPy 2.5.5 and SciPy 1.18.1 need Python 3.12 or newer. We have only tested 3.14.

## Claude's mistakes that we caught

None so far.
