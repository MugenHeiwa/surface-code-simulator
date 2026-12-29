# Notes

Reasoning, decisions and mistakes behind this project, added as we go. Entries marked (Claude) were written by Claude, the AI assistant on this project. Alexander wrote the rest.

## The numbers we check against (Claude)

The target numbers for each stage come from an earlier test run and were supplied by Claude. We had seen them before running anything here, so they are checks, not predictions. The one real prediction is run C in stage 5, and it will be written here before that run.

## Decisions

**December 28, 2026: Python 3.14 (Claude).** Neither Stim 1.16.0 nor PyMatching 2.4.0 has a Windows build for Python 3.15, so we use 3.14. We checked this against the files listed on PyPI.

**December 28, 2026: exact package versions (Claude).** `requirements.txt` names the exact version of each package, so a rerun uses the same code that made our results. NumPy 2.5.5 and SciPy 1.18.1 need Python 3.12 or newer. We have only tested 3.14.

**December 28, 2026: plain loops in `repetition.py` (Claude).** Alexander wrote the simulation with plain loops instead of NumPy arrays. We kept them because they are easier to read, and a million runs still take only a few seconds.

**December 28, 2026: equal noise on qubits and checks in stage 2 (Claude).** The published 10.3% comes from Wang, Harrington and Preskill ([arXiv:quant-ph/0207088](https://arxiv.org/abs/quant-ph/0207088)). They studied a square grid where every link fails with the same chance p and the decoder picks the most likely set of errors. They found that this stops working above 10.31% ± 0.01%. Our repetition code makes the same kind of grid, with qubits across and rounds down, as long as qubits flip and checks are misread equally often. Stim's depolarizing noise only flips a stored bit two thirds of the time, so its strength has to be 1.5p.

**December 28, 2026: where two lines cross (Claude).** Between neighbouring noise levels we treat each line as straight on a log scale. We report the lowest noise level where the bigger code starts failing more often, and ignore any later crossing. At high noise every line flattens out near 50%, so they can cross there by chance.

## Claude's mistakes that we caught

**December 28, 2026.** Claude's first version of the crossing finder reported every crossing, including chance ones near 14% noise. Testing caught this before any results were saved.

**December 29, 2026.** Claude called the stage 2 qubits "copies", in `simulate.py` and in these notes. The bit in stage 1 really is copied, but an unknown quantum state can't be, so the code spreads one state over d entangled qubits instead. Alexander questioned the word, and both files now say qubits.

## Threshold Argument 

**December 29, 2026** Given d = 2m + 1 copies of our bit we have that the probability of m being flipped (given that bits are flipped with 
probability p) is C(d, m) p^m(1 - p)^{m + 1}, and the probability of m + 1 being flipped is C(d, m + 1) p^{m  + 1}(1-p)^{m}. Now 
recognizing that C(d, m) = C(d, m + 1) (choosing m from the set leaves out m + 1, so the bijection between choices is clear) and 
the probability of two flipped bits being added is p^2 while two correct bits is (1-p)^2 we can compare the probability of being 
on the edge of correct and then being turned wrong, versus being on the edge of wrong and being turned correct. Adding 
copies becomes detrimental when  C(d, m + 1) p^{m  + 1}(1-p)^{m}(1 - p)^2 < C(d, m) p^m(1 - p)^{m + 1}p^2 which when simplified 
gives [p(1-p)]^{m + 1}((1 - p) - p) < 0 and given we are considering 0 < p < 1 we have one final simplification to 1 - 2p < 0 or when 
p > 1/2. It is clear that below 1/2 more copies help, and that we only need to consider these cases as the state of the two additional 
copies don't matter otherwise.