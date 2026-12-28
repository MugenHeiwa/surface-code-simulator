"""A simple code from scratch: store one bit as d copies and read it back by majority vote."""

import math

import numpy as np


def simulate_failure(d, p, runs, seed):
    """Return the fraction of runs where the majority vote gives the wrong bit."""
    # TODO(human): write this function using the stage 1 guide.
    raise NotImplementedError("simulate_failure is not written yet")


def exact_failure(d, p):
    """Return the exact chance that more than half of the d copies flip."""
    # TODO(human): write this function using the stage 1 guide.
    raise NotImplementedError("exact_failure is not written yet")


if __name__ == "__main__":
    print("copies  simulated   exact")
    for d in (3, 5, 7):
        simulated = simulate_failure(d, p=0.10, runs=1_000_000, seed=1)
        exact = exact_failure(d, p=0.10)
        print(f"{d:6}  {simulated:9.3%}  {exact:.3%}")
