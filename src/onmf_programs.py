import numpy as np
from sklearn.cluster import KMeans
from sklearn.decomposition import NMF


def nb_cv_filter(expression, gene_names=None, top_n=2000):
    expression = np.asarray(expression, dtype=float)
    mean = expression.mean(axis=0)
    variance = expression.var(axis=0)
    cv2 = variance / np.maximum(mean, 1e-8) ** 2
    keep_idx = np.argsort(cv2)[::-1][: min(top_n, expression.shape[1])]
    if gene_names is None:
        return keep_idx
    return np.asarray(gene_names)[keep_idx]


def fit_onmf(expression, n_programs=20, random_state=0, max_iter=500):
    expression = np.asarray(expression, dtype=float)
    model = NMF(
        n_components=n_programs,
        init="nndsvda",
        random_state=random_state,
        max_iter=max_iter,
    )
    usage = model.fit_transform(np.maximum(expression, 0))
    programs = model.components_
    return usage, programs, model


def consensus_onmf(expression, n_programs=20, seeds=(0, 1, 2), max_iter=500):
    fits = []
    for seed in seeds:
        usage, programs, _ = fit_onmf(expression, n_programs=n_programs, random_state=seed, max_iter=max_iter)
        fits.append({"seed": seed, "usage": usage, "programs": programs})
    consensus_programs = np.mean([fit["programs"] for fit in fits], axis=0)
    return {"fits": fits, "consensus_programs": consensus_programs}


def discretize_program_scores(scores, random_state=0):
    scores = np.asarray(scores)
    labels = np.zeros_like(scores, dtype=int)
    for col in range(scores.shape[1]):
        km = KMeans(n_clusters=3, n_init="auto", random_state=random_state)
        cluster = km.fit_predict(scores[:, [col]])
        order = np.argsort(km.cluster_centers_.ravel())
        mapping = {order[0]: -1, order[1]: 0, order[2]: 1}
        labels[:, col] = [mapping[x] for x in cluster]
    return labels


def kmeans_discretization(scores, random_state=0):
    return discretize_program_scores(scores, random_state=random_state)
