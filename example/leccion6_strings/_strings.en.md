# 06. Text and Unicode

[Español](_strings.md) · [English](_strings.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

str, slicing, Unicode characters, and UTF-8 encoding.

Concrete goals while reading the code:

- str is immutable Unicode text; bytes holds encoded bytes.
- A slice excludes its endpoint; it does not change the original text.

## Step by step

1. Open the [source code](_strings.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion6_strings/_strings.py
```

## Commented code

```python
# str is immutable Unicode text; bytes holds encoded bytes.
text = "café"
encoded = text.encode("utf-8")
# A slice excludes its endpoint; it does not change the original text.
print(text[:3], len(text), len(encoded))
assert len(text) == 4 and len(encoded) == 5
```

## Practice and teach

Compare len(text) and len(text.encode("utf-8")) using other accents.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
