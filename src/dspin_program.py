import numpy as np


def program_energy(states, j_matrix, h_vector=None):
    states = np.asarray(states)
    j_matrix = np.asarray(j_matrix)
    interaction = np.einsum("...i,ij,...j->...", states, j_matrix, states)
    if h_vector is None:
        return interaction
    return interaction + np.asarray(states) @ np.asarray(h_vector)


def fit_context_dspin(states, l1=0.01):
    """Lightweight pseudocorrelation proxy for a context-specific program J matrix."""
    states = np.asarray(states, dtype=float)
    centered = states - states.mean(axis=0, keepdims=True)
    cov = centered.T @ centered / max(states.shape[0] - 1, 1)
    j_matrix = np.sign(cov) * np.maximum(np.abs(cov) - l1, 0.0)
    np.fill_diagonal(j_matrix, 0.0)
    h_vector = states.mean(axis=0)
    return {"J": j_matrix, "h_control": h_vector}


def mcmc_dspin_placeholder(states, n_steps=1000, random_state=0):
    """Return a reproducible sampled state trace placeholder for notebook demos."""
    rng = np.random.default_rng(random_state)
    states = np.asarray(states)
    idx = rng.integers(0, states.shape[0], size=n_steps)
    return states[idx]


def delta_j(j_a, j_b):
    return np.asarray(j_b) - np.asarray(j_a)


def ranked_rewiring_edges(delta_matrix, program_names=None):
    delta_matrix = np.asarray(delta_matrix)
    if program_names is None:
        program_names = [f"program_{i}" for i in range(delta_matrix.shape[0])]
    rows = []
    for i in range(delta_matrix.shape[0]):
        for j in range(i + 1, delta_matrix.shape[1]):
            rows.append({
                "program_i": program_names[i],
                "program_j": program_names[j],
                "delta_j": float(delta_matrix[i, j]),
                "abs_delta_j": float(abs(delta_matrix[i, j])),
            })
    return sorted(rows, key=lambda row: row["abs_delta_j"], reverse=True)


def clamp_states(states, clamp):
    out = np.array(states, copy=True)
    for idx, value in clamp.items():
        out[..., idx] = value
    return out


def edge_sensitivity(j_matrix, edge, step=0.1):
    perturbed = np.array(j_matrix, copy=True, dtype=float)
    i, j = edge
    perturbed[i, j] += step
    perturbed[j, i] += step
    return perturbed
