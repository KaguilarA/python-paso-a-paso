# 03. Functions and return values

[Español](_functions.md) · [English](_functions.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

def, parameters, arguments, defaults, and return.

Concrete goals while reading the code:

- def creates the function; : starts an indentation-defined block.
- Annotations document types; Python does not automatically enforce them.
- The guard prevents running the example when another module imports it.

## Step by step

1. Open the [source code](_functions.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion3_functions/_functions.py
```

## Commented code

```python
# def creates the function; : starts an indentation-defined block.
def add(left: int, right: int = 1) -> int:
    # Annotations document types; Python does not automatically enforce them.
    return left + right

# The guard prevents running the example when another module imports it.
if __name__ == "__main__":
    print(add(2, 3), add(2))
    assert add(2, 3) == 5
```

## Practice and teach

Add a temperature-conversion function.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
