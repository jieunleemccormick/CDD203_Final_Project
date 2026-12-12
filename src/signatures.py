import pandas as pd


def load_aging_signature(path):
    return pd.read_csv(path)


def project_signature_to_programs(signature, loadings, gene_col="gene", score_col="score"):
    merged = loadings.merge(signature[[gene_col, score_col]], on=gene_col, how="inner")
    program_cols = [c for c in loadings.columns if c != gene_col]
    projection = merged[program_cols].multiply(merged[score_col], axis=0).sum(axis=0)
    return projection.sort_values(ascending=False)
