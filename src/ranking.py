import pandas as pd


def rank_aging_opposition(table, score_col="aging_opposition_score", ascending=False):
    return pd.DataFrame(table).sort_values(score_col, ascending=ascending).reset_index(drop=True)


def top_candidates(table, n=25, score_col="aging_opposition_score"):
    return rank_aging_opposition(table, score_col=score_col).head(n)
