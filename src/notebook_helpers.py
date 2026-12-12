from pathlib import Path

import pandas as pd

from src.data import load_config, source_path


def project_root_from_notebook():
    return Path.cwd().resolve().parents[0] if Path.cwd().name in {"notebooks", "presentation_demo"} else Path.cwd().resolve()


def setup_project():
    pd.set_option("display.max_colwidth", None)
    root = project_root_from_notebook()
    config = load_config(root / "configs" / "pipeline_config.yaml")
    return root, config


def list_files(path, patterns=("*.csv", "*.json", "*.md", "*.png"), limit=10):
    path = Path(path)
    files = []
    for pattern in patterns:
        files.extend(path.glob(pattern))
    return pd.DataFrame({"path": [str(p) for p in sorted(files)[:limit]]})


def list_source_files(config, key, patterns=("*.csv", "*.json", "*.md", "*.png"), limit=10):
    return list_files(source_path(config, key), patterns=patterns, limit=limit)


def read_first_csv(path):
    path = Path(path)
    csv_files = sorted(path.glob("*.csv"))
    if not csv_files:
        return pd.DataFrame()
    return pd.read_csv(csv_files[0]), csv_files[0]


def preview_source_csv(config, key, n=5):
    table, path = read_first_csv(source_path(config, key))
    if table.empty:
        return table, None
    return table.head(n), path
