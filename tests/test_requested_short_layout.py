import importlib
from pathlib import Path


def test_requested_short_layout_exists():
    root = Path(__file__).resolve().parents[1]
    for path in [
        "src/data_qc.py",
        "src/onmf_programs.py",
        "src/dspin_program.py",
        "src/dspin_gene.py",
        "src/aging_projection.py",
        "src/eval_metrics.py",
        "notebooks/01_qc_and_onmf.ipynb",
        "notebooks/02_context_rewiring_dspin.ipynb",
        "notebooks/03_regulators_and_aging_ranking.ipynb",
    ]:
        assert (root / path).exists()


def test_requested_modules_import():
    for module in [
        "src.data_qc",
        "src.onmf_programs",
        "src.dspin_program",
        "src.dspin_gene",
        "src.aging_projection",
        "src.eval_metrics",
    ]:
        assert importlib.import_module(module)
