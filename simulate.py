"""Build noisy error-correction circuits with Stim and count how often decoding fails."""

import pymatching
import stim


def repetition_circuit(d, p):
    """Store one bit in d copies for 3*d rounds. Copies flip and checks are misread with chance p."""
    return stim.Circuit.generated(
        "repetition_code:memory",
        distance=d,
        rounds=3 * d,
        # Depolarizing noise picks X, Y or Z equally often, and only X and Y flip the bit.
        # So a strength of 1.5 * p flips each copy with chance 2/3 * 1.5 * p = p.
        before_round_data_depolarization=1.5 * p,
        before_measure_flip_probability=p,
    )


def count_failures(circuit, runs, seed=None):
    """Simulate the circuit many times and count the runs where the decoder guesses wrong."""
    # TODO(human): write this function using the stage 2 guide.
    raise NotImplementedError("count_failures is not written yet")
