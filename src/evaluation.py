import numpy as np


def cosine_similarity(a, b):
    a = np.asarray(a)
    b = np.asarray(b)
    denom = np.linalg.norm(a) * np.linalg.norm(b)
    if denom == 0:
        return np.nan
    return float(a @ b / denom)


def moment_error(observed, predicted):
    observed = np.asarray(observed)
    predicted = np.asarray(predicted)
    mean_error = np.linalg.norm(observed.mean(axis=0) - predicted.mean(axis=0))
    var_error = np.linalg.norm(observed.var(axis=0) - predicted.var(axis=0))
    return {"mean_error": float(mean_error), "var_error": float(var_error)}
