# 11. Files and JSON

[Español](_files.md) · [English](_files.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

pathlib, temporary directories, JSON, and UTF-8.

Concrete goals while reading the code:

- with ensures temporary-directory cleanup when the block ends.
- JSON is text: choose UTF-8 for both writing and reading.

## Step by step

1. Open the [source code](_files.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion11_files/_files.py
```

## Commented code

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory

# with ensures temporary-directory cleanup when the block ends.
with TemporaryDirectory() as directory:
    path = Path(directory) / "task.json"
    task = {"title": "Learn Python", "completed": False}
    # JSON is text: choose UTF-8 for both writing and reading.
    path.write_text(json.dumps(task), encoding="utf-8")
    loaded = json.loads(path.read_text(encoding="utf-8"))
    print(loaded)
    assert loaded == task
```

## Practice and teach

Add another property and check the object after reading it.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
