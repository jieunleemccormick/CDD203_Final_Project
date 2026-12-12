from pathlib import Path

import pandas as pd


def load_table(path):
    path = Path(path)
    if path.suffix == ".json":
        return pd.read_json(path)
    return pd.read_csv(path)


def load_zhu_qc_table(path):
    """Load a Zhu et al. processed QC or guide-coverage table."""
    return load_table(path)


def filter_guides(table, min_cells=25, off_target_col=None):
    """Keep guide/target rows with enough coverage and optional off-target filtering."""
    out = pd.DataFrame(table).copy()
    count_cols = [c for c in out.columns if "cell" in c.lower() and pd.api.types.is_numeric_dtype(out[c])]
    if count_cols:
        out = out.loc[out[count_cols].max(axis=1) >= min_cells].copy()
    if off_target_col and off_target_col in out.columns:
        out = out.loc[~out[off_target_col].astype(bool)].copy()
    return out.reset_index(drop=True)


def summarize_donor_context_coverage(table, donor_col="donor", context_col="context"):
    out = pd.DataFrame(table).copy()
    if donor_col not in out.columns or context_col not in out.columns:
        return pd.DataFrame()
    return out.groupby([donor_col, context_col], dropna=False).size().reset_index(name="n_rows")


def load_onek1k_aging_de(path, gene_col="gene"):
    """Load an external OneK1K CD4+ T-cell aging DE/signature table."""
    table = load_table(path)
    if gene_col not in table.columns:
        raise ValueError(f"Expected gene column '{gene_col}' in {path}")
    return table
