# 16. Unit tests

[Español](_testing.md) · [English](_testing.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

Pure functions, unittest, assertTrue, and boundary cases.

Concrete goals while reading the code:

- A pure function produces a result from input without external effects.
- Run tests in test_testing.py using unittest.

## Step by step

1. Open the [source code](_testing.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion16_testing/_testing.py
```

## Commented code

```python
# A pure function produces a result from input without external effects.
def valid_title(title: str) -> bool:
    return bool(title.strip())

if __name__ == "__main__":
    print(valid_title("Learn Python"), valid_title(""))
    # Run tests in test_testing.py using unittest.
    assert valid_title("Learn Python")
```

## Practice and teach

Add a test for a whitespace-only title.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
