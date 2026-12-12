import numpy as np
import pandas as pd

from src.evaluation import cosine_similarity, moment_error


def heldout_cosine(observed, predicted):
    return cosine_similarity(np.ravel(observed), np.ravel(predicted))


def optimal_transport_distance(observed, predicted):
    try:
        import ot
    except ImportError as exc:
        raise ImportError("Install POT to use optimal_transport_distance") from exc

    observed = np.asarray(observed, dtype=float)
    predicted = np.asarray(predicted, dtype=float)
    a = np.ones(observed.shape[0]) / observed.shape[0]
    b = np.ones(predicted.shape[0]) / predicted.shape[0]
    cost = ot.dist(observed, predicted)
    return float(ot.emd2(a, b, cost))


def heldout_moment_errors(observed, predicted):
    return moment_error(observed, predicted)


def edge_prior_enrichment(edges, prior_edges, source_col="source", target_col="target"):
    edge_pairs = set(zip(edges[source_col], edges[target_col]))
    prior_pairs = set(zip(prior_edges[source_col], prior_edges[target_col]))
    overlap = len(edge_pairs & prior_pairs)
    expected = max(len(edge_pairs) * len(prior_pairs), 1)
    return {"overlap": overlap, "n_edges": len(edge_pairs), "n_prior_edges": len(prior_pairs), "epr_proxy": overlap / expected}


def auroc_from_scores(labels, scores):
    from sklearn.metrics import roc_auc_score

    labels = np.asarray(labels)
    if len(np.unique(labels)) < 2:
        return np.nan
    return float(roc_auc_score(labels, scores))


def chipseq_string_summary(edges, chipseq_edges=None, string_edges=None):
    rows = []
    if chipseq_edges is not None:
        rows.append({"prior": "chipseq", **edge_prior_enrichment(pd.DataFrame(edges), pd.DataFrame(chipseq_edges))})
    if string_edges is not None:
        rows.append({"prior": "string", **edge_prior_enrichment(pd.DataFrame(edges), pd.DataFrame(string_edges))})
    return pd.DataFrame(rows)
