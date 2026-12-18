# 05. Collections

[Español](_collections.md) · [English](_collections.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

list, tuple, set, dict, append, and lookups.

Concrete goals while reading the code:

- A list keeps order and allows changes.
- Tuple: immutable sequence; set: unique elements; dict: keys and values.
- get provides a default value when a key is missing.

## Step by step

1. Open the [source code](_collections.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion5_collections/_collections.py
```

## Commented code

```python
# A list keeps order and allows changes.
topics = ["variables", "functions"]
topics.append("collections")
# Tuple: immutable sequence; set: unique elements; dict: keys and values.
point = (2, 3)
unique = {"Rust", "Go", "Rust"}
counts = {"Python": 1}
# get provides a default value when a key is missing.
print(topics, point, sorted(unique), counts.get("SQL", 0))
assert len(unique) == 2
```

## Practice and teach

Count repeated words using a dictionary.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
