"""Validate notebook structure and ordinary Python syntax without executing cells."""
import ast
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
paths = sorted((root / "notebooks").glob("*.ipynb"))
assert len(paths) == 2, f"Expected 2 notebooks; found {len(paths)}"
count = 0
for path in paths:
    notebook = json.loads(path.read_text(encoding="utf-8"))
    assert notebook["nbformat"] == 4
    assert notebook["cells"]
    for index, cell in enumerate(notebook["cells"], 1):
        assert cell["cell_type"] in {"code", "markdown", "raw"}
        if cell["cell_type"] == "code":
            code = "".join(cell["source"])
            lines = [line for line in code.splitlines() if not line.lstrip().startswith(("!", "%"))]
            ast.parse("\n".join(lines), filename=f"{path.name}:cell{index}")
            count += 1
    print(f"OK {path.name}: {len(notebook['cells'])} cells")
print(f"Validated {count} code cells (syntax only; notebooks not executed).")
