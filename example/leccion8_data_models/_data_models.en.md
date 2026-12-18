# 08. Models with dataclasses

[Español](_data_models.md) · [English](_data_models.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

class, dataclass, attributes, methods, and self.

Concrete goals while reading the code:

- dataclass generates methods such as __init__ from annotated fields.
- self represents the instance receiving the call.

## Step by step

1. Open the [source code](_data_models.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion8_data_models/_data_models.py
```

## Commented code

```python
# dataclass generates methods such as __init__ from annotated fields.
from dataclasses import dataclass

@dataclass
class Task:
    title: str
    completed: bool = False

    # self represents the instance receiving the call.
    def complete(self) -> None:
        self.completed = True

if __name__ == "__main__":
    task = Task("Learn Python")
    task.complete()
    print(task)
    assert task.completed
```

## Practice and teach

Add a priority and a method to change it.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
