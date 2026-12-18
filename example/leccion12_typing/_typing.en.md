# 12. Type annotations

[Español](_typing.md) · [English](_typing.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

Annotations, collection types, unions with None, and actual validation.

Concrete goals while reading the code:

- Annotations guide readers and tools; they do not enforce types on their own.

## Step by step

1. Open the [source code](_typing.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion12_typing/_typing.py
```

## Commented code

```python
# Annotations guide readers and tools; they do not enforce types on their own.
def first(items: list[str]) -> str | None:
    return items[0] if items else None

if __name__ == "__main__":
    values: list[str] = ["Python", "Go"]
    print(first(values), first([]))
    assert first([]) is None
```

## Practice and teach

Explain why running Python is not equivalent to using a static type checker.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
