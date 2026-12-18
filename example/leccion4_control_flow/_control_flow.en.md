# 04. Conditions and loops

[Español](_control_flow.md) · [English](_control_flow.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

if/else, for, range, while, and accumulators.

Concrete goals while reading the code:

- range excludes its endpoint; range(1, 6) produces 1 through 5.
- The condition decides which indented block runs.
- The counter changes so while terminates.

## Step by step

1. Open the [source code](_control_flow.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion4_control_flow/_control_flow.py
```

## Commented code

```python
# range excludes its endpoint; range(1, 6) produces 1 through 5.
total = 0
for number in range(1, 6):
    total += number
# The condition decides which indented block runs.
if total > 10:
    print("large / grande", total)
else:
    print("small / pequeño", total)
# The counter changes so while terminates.
remaining = 2
while remaining > 0:
    remaining -= 1
assert total == 15 and remaining == 0
```

## Practice and teach

Sum only even numbers from 1 to 10.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
