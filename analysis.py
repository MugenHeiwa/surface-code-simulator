"""Save failure counts and find where bigger codes stop helping."""

import csv
import math


def save_rows(path, rows):
    """Write a list of result rows to a CSV file, with the column names on top."""
    with open(path, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def find_crossing(noise_levels, small_code, big_code):
    """Return the lowest noise level where the bigger code starts failing more often.

    Between neighbouring noise levels, each line is treated as straight on a log scale.
    Later crossings are ignored, because at high noise the lines nearly touch and can
    cross by chance.
    """
    gaps = [math.log(big / small) for small, big in zip(small_code, big_code)]
    for i in range(len(gaps) - 1):
        if gaps[i] < 0 <= gaps[i + 1]:
            step = gaps[i] / (gaps[i] - gaps[i + 1])
            return noise_levels[i] + step * (noise_levels[i + 1] - noise_levels[i])
    return None
