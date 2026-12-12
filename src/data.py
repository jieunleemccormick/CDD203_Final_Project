from pathlib import Path
import yaml


def load_config(path="configs/pipeline_config.yaml"):
    with open(path, "r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def source_path(config, key):
    return Path(config["source_project"]) / config["source_locations"][key]


def require_existing(path):
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(f"Missing required path: {path}")
    return path
