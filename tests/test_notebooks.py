import json
from pathlib import Path


def test_notebooks_are_valid_json_and_have_code_cells():
    root = Path(__file__).resolve().parents[1]
    notebooks = sorted((root / "notebooks").glob("*.ipynb"))
    assert notebooks

    for notebook in notebooks:
        data = json.loads(notebook.read_text(encoding="utf-8"))
        code_cells = [cell for cell in data["cells"] if cell["cell_type"] == "code"]
        assert code_cells, f"Missing code cells: {notebook.name}"
        assert any("PROJECT_ROOT" in "".join(cell["source"]) for cell in code_cells)
