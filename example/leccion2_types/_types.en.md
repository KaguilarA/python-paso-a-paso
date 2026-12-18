# 02. Types and conversions

[Español](_types.md) · [English](_types.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

int, float, bool, str, None, and explicit conversion.

Concrete goals while reading the code:

- Objects have types; annotations are unnecessary for creating them.
- int converts numeric text to an integer; type inspects the type.

## Step by step

1. Open the [source code](_types.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion2_types/_types.py
```

## Commented code

```python
# Objects have types; annotations are unnecessary for creating them.
age = 30
price = 9.5
active = True
missing = None
# int converts numeric text to an integer; type inspects the type.
parsed = int("42")
print(type(age).__name__, type(price).__name__, active, missing, parsed)
assert parsed == 42
```

## Practice and teach

Try converting nonnumeric text and observe ValueError.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
