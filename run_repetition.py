"""Stage 2: find where bigger repetition codes stop helping when the checks can be misread."""

from concurrent.futures import ProcessPoolExecutor

from analysis import find_crossing, save_rows
from simulate import count_failures, repetition_circuit

DISTANCES = (7, 9, 11)
NOISE_LEVELS = (0.06, 0.07, 0.08, 0.09, 0.10, 0.11, 0.12, 0.13, 0.14)
RUNS = 100_000


def run_point(point):
    """Simulate one distance at one noise level and return its row for the CSV."""
    d, p, seed = point
    failures = count_failures(repetition_circuit(d, p), RUNS, seed=seed)
    return {"d": d, "p": p, "rounds": 3 * d, "runs": RUNS, "seed": seed, "failures": failures}


def main():
    # Every point gets its own seed, so no two points share random numbers.
    points = []
    for d in DISTANCES:
        for p in NOISE_LEVELS:
            points.append((d, p, len(points) + 1))

    # The points don't depend on each other, so run 8 of them at a time.
    with ProcessPoolExecutor(max_workers=8) as pool:
        rows = list(pool.map(run_point, points))
    save_rows("results/repetition.csv", rows)

    rates = {}
    for d in DISTANCES:
        rates[d] = [row["failures"] / row["runs"] for row in rows if row["d"] == d]
        print(f"d = {d:2}:", "  ".join(f"{rate:6.2%}" for rate in rates[d]))
    for small, big in ((7, 9), (9, 11)):
        crossing = find_crossing(NOISE_LEVELS, rates[small], rates[big])
        if crossing is None:
            print(f"d = {small} and {big} don't cross")
        else:
            print(f"d = {small} and {big} cross at {crossing:.2%} noise")


if __name__ == "__main__":
    main()
