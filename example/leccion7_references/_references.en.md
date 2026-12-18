# 07. References and mutability

[Español](_references.md) · [English](_references.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

Aliases, mutable objects, shallow copies, and identity.

Concrete goals while reading the code:

- Assignment does not clone a list: both names reference the same object.
- copy creates a different list, but does not deeply copy its elements.
- is compares identity, == compares value equality.

## Step by step

1. Open the [source code](_references.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion7_references/_references.py
```

## Commented code

```python
# Assignment does not clone a list: both names reference the same object.
original = [1, 2]
alias = original
alias.append(3)
# copy creates a different list, but does not deeply copy its elements.
copied = original.copy()
copied.append(4)
print(original, copied)
# is compares identity, == compares value equality.
assert alias is original and copied is not original
assert original == [1, 2, 3]
```

## Practice and teach

Try a nested list and explain the limitation of copy().

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
