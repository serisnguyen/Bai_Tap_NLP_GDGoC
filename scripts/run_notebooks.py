"""Execute copies of the original notebooks with dependencies preinstalled."""
from pathlib import Path
import sys
import nbformat
from nbclient import NotebookClient

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
root = Path(__file__).resolve().parents[1]
output = root / "qa-output"
output.mkdir(exist_ok=True)
for path in sorted((root / "notebooks").glob("*.ipynb")):
    nb = nbformat.read(path, as_version=4)
    for cell in nb.cells:
        if cell.cell_type == "code":
            cell.source = "\n".join(line for line in cell.source.splitlines() if not line.lstrip().startswith("!pip install"))
    print("EXECUTING", path.name, flush=True)
    NotebookClient(nb, timeout=240, kernel_name="python3", resources={"metadata":{"path":str(root)}}).execute()
    nbformat.write(nb, output / path.name)
    for cell in nb.cells:
        for out in cell.get("outputs", []):
            if out.get("output_type") == "stream":
                for line in str(out.get("text", "")).splitlines():
                    if any(key in line for key in ("Accuracy:", "F1 Score", "Model 1", "Model 2")):
                        print(line)
    print("PASS", path.name, flush=True)
