# 13. Iterators and generators

[Español](_iterators.md) · [English](_iterators.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

yield, range, generator expressions, and consumption.

Concrete goals while reading the code:

- yield produces a value and pauses the function until the next iteration.
- list consumes the generator; even_numbers does not build a list internally.

## Step by step

1. Open the [source code](_iterators.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion13_iterators/_iterators.py
```

## Commented code

```python
# yield produces a value and pauses the function until the next iteration.
def even_numbers(limit: int):
    for number in range(limit):
        if number % 2 == 0:
            yield number

if __name__ == "__main__":
    # list consumes the generator; even_numbers does not build a list internally.
    result = list(even_numbers(6))
    doubled = [number * 2 for number in result]
    print(result, doubled)
    assert result == [0, 2, 4]
```

## Practice and teach

Generate squares of the first five integers.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
