from pathlib import Path


def test_required_layout_exists():
    root = Path(__file__).resolve().parents[1]
    for path in ["README.md", "AGENTS.md", "configs/pipeline_config.yaml", "src/data.py", "notebooks"]:
        assert (root / path).exists()


def test_result_directories_exist():
    root = Path(__file__).resolve().parents[1]
    for name in ["metrics", "programs", "networks", "simulations", "rankings", "embeddings", "figures"]:
        assert (root / "results" / name).exists()
