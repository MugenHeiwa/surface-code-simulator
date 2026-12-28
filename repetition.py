"""A simple code from scratch: store one bit as d copies and read it back by majority vote."""

import math

import numpy as np


def simulate_failure(d, p, runs, seed):
    """Return the fraction of runs where the majority vote gives the wrong bit."""
    rng = np.random.default_rng(seed)
    fails = 0
    for i in range(runs):
        flips = 0
        for j in range(d): 
            if rng.random() < p:
                flips = flips + 1
        if flips > d/2: 
            fails = fails + 1
    return(fails/runs)
            


def exact_failure(d, p):
    """Return the exact chance that more than half of the d copies flip."""
    exact_chance = 0
    count = math.floor(d/2) + 1
    while count <= d: 
        exact_chance = exact_chance + pow(p, count)*pow(1-p, d - count)*math.comb(d, count)
        count = count + 1
    return(exact_chance)


if __name__ == "__main__":
    print("copies  simulated   exact")
    for d in (3, 5, 7):
        simulated = simulate_failure(d, p=0.10, runs=1_000_000, seed=1)
        exact = exact_failure(d, p=0.10)
        print(f"{d:6}  {simulated:9.3%}  {exact:.3%}")
