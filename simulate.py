"""Build noisy error-correction circuits with Stim and count how often decoding fails."""

import pymatching
import stim


def repetition_circuit(d, p):
    """Store one bit across d qubits for 3*d rounds. Qubits flip and checks are misread with chance p."""
    return stim.Circuit.generated(
        "repetition_code:memory",
        distance=d,
        rounds=3 * d,
        # Depolarizing noise picks X, Y or Z equally often, and only X and Y flip the bit.
        # So a strength of 1.5 * p flips each qubit with chance 2/3 * 1.5 * p = p.
        before_round_data_depolarization=1.5 * p,
        before_measure_flip_probability=p,
    )


def count_failures(circuit, runs, seed=None):
    """Simulate the circuit many times and count the runs where the decoder guesses wrong."""
    err_model = circuit.detector_error_model(decompose_errors=True)
    decoder = pymatching.Matching.from_detector_error_model(err_model)
    sampler = circuit.compile_detector_sampler(seed=seed)
    detected, truth = sampler.sample(runs, separate_observables=True)
    bad_runs = 0
    guesses = decoder.decode_batch(detected)
    for i in range(runs): 
        if guesses[i] != truth[i]: 
            bad_runs = bad_runs + 1
    return bad_runs
