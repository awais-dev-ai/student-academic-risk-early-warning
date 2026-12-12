"""Execute the notebook from top to bottom and confirm that no cell fails.

This is the check behind the claim "the notebook runs without errors":

    python scripts/verify_notebook.py

The executed notebook (with all outputs) is written back to the same file.
"""

from pathlib import Path

import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
NOTEBOOK = ROOT / "notebooks" / "01_student_risk_early_warning.ipynb"


def main() -> None:
    notebook = nbformat.read(NOTEBOOK, as_version=4)
    client = NotebookClient(
        notebook,
        timeout=600,
        kernel_name="python3",
        resources={"metadata": {"path": str(NOTEBOOK.parent)}},
    )
    client.execute()  # raises CellExecutionError on the first failing cell
    nbformat.write(notebook, NOTEBOOK)

    code_cells = [c for c in notebook.cells if c.cell_type == "code"]
    print(f"Executed {len(code_cells)} code cells without errors.")
    print(f"Saved executed notebook: {NOTEBOOK}")


if __name__ == "__main__":
    main()
