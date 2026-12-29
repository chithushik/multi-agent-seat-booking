"""Runs 04_Agent_Ontology.ipynb as a Streamlit app:  streamlit run app.py"""
import json
import os
from pathlib import Path

notebook = Path(__file__).with_name("04_Agent_Ontology.ipynb")
namespace = {"__name__": "notebook_app"}

# Look for booking.owl in the same folder as this file, wherever streamlit was started
os.chdir(notebook.resolve().parent)

for cell in json.loads(notebook.read_text(encoding="utf-8"))["cells"]:
    if cell["cell_type"] != "code":
        continue
    # Skip install / magic lines, which only work inside Jupyter
    code = "".join(
        line for line in "".join(cell["source"]).splitlines(True)
        if not line.lstrip().startswith(("pip ", "%", "!"))
    )
    exec(compile(code, notebook.name, "exec"), namespace)
