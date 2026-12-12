import numpy as np
import pandas as pd

from src.evaluation import cosine_similarity


def project_onek1k_to_programs(signature, loadings, gene_col="gene", score_col="score"):
    signature = pd.DataFrame(signature)
    loadings = pd.DataFrame(loadings)
    program_cols = [c for c in loadings.columns if c != gene_col]
    merged = loadings.merge(signature[[gene_col, score_col]], on=gene_col, how="inner")
    values = merged[program_cols].multiply(merged[score_col], axis=0).sum(axis=0)
    return values.rename("aging_projection").reset_index(names="program")


def score_perturbation_vs_aging(h_vectors, aging_projection, perturbation_col="perturbation"):
    h_vectors = pd.DataFrame(h_vectors)
    aging = pd.Series(aging_projection).astype(float)
    program_cols = [c for c in h_vectors.columns if c != perturbation_col]
    rows = []
    for _, row in h_vectors.iterrows():
        effect = row[program_cols].astype(float).to_numpy()
        score = -cosine_similarity(effect, aging.loc[program_cols].to_numpy())
        rows.append({perturbation_col: row[perturbation_col], "aging_opposition_score": score})
    return pd.DataFrame(rows).sort_values("aging_opposition_score", ascending=False)


def rank_perturbations(score_table, score_col="aging_opposition_score"):
    table = pd.DataFrame(score_table).copy()
    table["rank"] = table[score_col].rank(ascending=False, method="min").astype(int)
    return table.sort_values(["rank", score_col], ascending=[True, False]).reset_index(drop=True)


def pert2state_baseline(program_state_means, aging_projection):
    means = pd.DataFrame(program_state_means).copy()
    aging = pd.Series(aging_projection).astype(float)
    program_cols = [c for c in means.columns if c not in {"perturbation", "context", "donor"}]
    means["pert2state_aging_opposition_score"] = [
        -cosine_similarity(row[program_cols].astype(float).to_numpy(), aging.loc[program_cols].to_numpy())
        for _, row in means.iterrows()
    ]
    return means
