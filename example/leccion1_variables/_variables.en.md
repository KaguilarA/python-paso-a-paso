# 01. Variables and assignment

[Español](_variables.md) · [English](_variables.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

Names, assignment, reassignment, and f-strings.

Concrete goals while reading the code:

- Python has no let: = binds a name to an object.
- += computes another integer and rebinds the name; integers are immutable.
- f before the string inserts expressions inside braces.

## Step by step

1. Open the [source code](_variables.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion1_variables/_variables.py
```

## Commented code

```python
# Python has no let: = binds a name to an object.
count = 1
# += computes another integer and rebinds the name; integers are immutable.
count += 1
# f before the string inserts expressions inside braces.
print(f"count={count}")
assert count == 2
```

## Practice and teach

Change the counter and explain why mut is unnecessary.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
