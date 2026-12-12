import numpy as np


def apply_response(control_state_mean, h_vector, scale=1.0):
    return np.asarray(control_state_mean) + scale * np.tanh(np.asarray(h_vector))


def rank_state_shift(control_state_mean, response_vectors):
    control = np.asarray(control_state_mean)
    return {name: float(np.linalg.norm(np.asarray(vec) - control)) for name, vec in response_vectors.items()}
