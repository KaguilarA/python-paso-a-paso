# 10. Errors and exceptions

[Español](_exceptions.md) · [English](_exceptions.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

try, except, ValueError, raise, and validation.

Concrete goals while reading the code:

- int can raise ValueError if the text does not represent an integer.
- Catch the expected error rather than all possible exceptions.

## Step by step

1. Open the [source code](_exceptions.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion10_exceptions/_exceptions.py
```

## Commented code

```python
def positive_integer(text: str) -> int:
    # int can raise ValueError if the text does not represent an integer.
    value = int(text)
    if value <= 0:
        raise ValueError("Expected positive integer / Se esperaba entero positivo")
    return value

if __name__ == "__main__":
    # Catch the expected error rather than all possible exceptions.
    for text in ["42", "oops", "-2"]:
        try:
            print(positive_integer(text))
        except ValueError as error:
            print(f"Error: {error}")
```

## Practice and teach

Reject empty input with a clear message too.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
