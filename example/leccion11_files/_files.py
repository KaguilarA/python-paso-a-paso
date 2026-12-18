# ES: Archivos y JSON — _files.md
# EN: Files and JSON — _files.en.md

import json
from pathlib import Path
from tempfile import TemporaryDirectory

# ES: with garantiza limpieza del directorio temporal al terminar el bloque.
# EN: with ensures temporary-directory cleanup when the block ends.
with TemporaryDirectory() as directory:
    path = Path(directory) / "task.json"
    task = {"title": "Learn Python", "completed": False}
    # ES: JSON es texto: elegimos UTF-8 al escribir y al leer.
    # EN: JSON is text: choose UTF-8 for both writing and reading.
    path.write_text(json.dumps(task), encoding="utf-8")
    loaded = json.loads(path.read_text(encoding="utf-8"))
    print(loaded)
    assert loaded == task
