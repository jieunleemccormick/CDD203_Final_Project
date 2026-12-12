from pathlib import Path
import pandas as pd


def load_qc_table(path):
    return pd.read_csv(Path(path))


def filter_dspin_ready_targets(table, min_cells=25):
    count_cols = [c for c in table.columns if "cell" in c.lower() and pd.api.types.is_numeric_dtype(table[c])]
    if not count_cols:
        return table.copy()
    mask = table[count_cols].max(axis=1) >= min_cells
    return table.loc[mask].copy()
