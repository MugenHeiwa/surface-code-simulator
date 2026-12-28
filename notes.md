# Notes

Reasoning, decisions and mistakes behind this project, added as we go. Entries marked (Claude) were written by Claude, the AI assistant on this project. Alexander wrote the rest.

## The numbers we check against (Claude)

The target numbers for each stage come from an earlier test run and were supplied by Claude. We had seen them before running anything here, so they are checks, not predictions. The one real prediction is run C in stage 5, and it will be written here before that run.

## Decisions

**December 28, 2026: Python 3.14 (Claude).** Neither Stim 1.16.0 nor PyMatching 2.4.0 has a Windows build for Python 3.15, so we use 3.14. We checked this against the files listed on PyPI.

**December 28, 2026: exact package versions (Claude).** `requirements.txt` names the exact version of each package, so a rerun uses the same code that made our results. NumPy 2.5.5 and SciPy 1.18.1 need Python 3.12 or newer. We have only tested 3.14.

**December 28, 2026: plain loops in `repetition.py` (Claude).** Alexander wrote the simulation with plain loops instead of NumPy arrays. We kept them because they are easier to read, and a million runs still take only a few seconds.

**December 28, 2026: equal noise on copies and checks in stage 2 (Claude).** The published 10.3% comes from Wang, Harrington and Preskill ([arXiv:quant-ph/0207088](https://arxiv.org/abs/quant-ph/0207088)). They studied a square grid where every link fails with the same chance p and the decoder picks the most likely set of errors. They found that this stops working above 10.31% ± 0.01%. Our repetition code makes the same kind of grid, with copies across and rounds down, as long as copies flip and checks are misread equally often. Stim's depolarizing noise only flips a stored bit two thirds of the time, so its strength has to be 1.5p.

**December 28, 2026: where two lines cross (Claude).** Between neighbouring noise levels we treat each line as straight on a log scale. We report the lowest noise level where the bigger code starts failing more often, and ignore any later crossing. At high noise every line flattens out near 50%, so they can cross there by chance.

## Claude's mistakes that we caught

**December 28, 2026.** Claude's first version of the crossing finder reported every crossing, including chance ones near 14% noise. Testing caught this before any results were saved.
