# 15. Concurrency with threads

[Español](_concurrency.md) · [English](_concurrency.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

ThreadPoolExecutor, map, resource cleanup, and example limitations.

Concrete goals while reading the code:

- The pool distributes work; with waits for completion and releases threads.
- map returns results in input order.
- This demonstrates an API, not a benchmark or a guarantee of CPU parallelism.

## Step by step

1. Open the [source code](_concurrency.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion15_concurrency/_concurrency.py
```

## Commented code

```python
from concurrent.futures import ThreadPoolExecutor

def square(number: int) -> int:
    return number * number

if __name__ == "__main__":
    # The pool distributes work; with waits for completion and releases threads.
    with ThreadPoolExecutor(max_workers=2) as executor:
        # map returns results in input order.
        result = list(executor.map(square, [1, 2, 3]))
    print(result)
    # This demonstrates an API, not a benchmark or a guarantee of CPU parallelism.
    assert result == [1, 4, 9]
```

## Practice and teach

Explain why this example does not demonstrate a performance improvement.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
