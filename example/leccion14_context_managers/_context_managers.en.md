# 14. Resource management

[Español](_context_managers.md) · [English](_context_managers.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

with, contextmanager, yield, and finally.

Concrete goals while reading the code:

- yield hands the resource to the with block; cleanup continues on exit.

## Step by step

1. Open the [source code](_context_managers.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion14_context_managers/_context_managers.py
```

## Commented code

```python
from contextlib import contextmanager

@contextmanager
def tracked(events: list[str]):
    events.append("opened")
    try:
        # yield hands the resource to the with block; cleanup continues on exit.
        yield "resource"
    finally:
        events.append("closed")

if __name__ == "__main__":
    events: list[str] = []
    with tracked(events) as resource:
        print(resource)
    print(events)
    assert events == ["opened", "closed"]
```

## Practice and teach

Raise an exception inside the block and check that closed is recorded.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
