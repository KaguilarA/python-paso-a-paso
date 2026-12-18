# 17. Areas with a menu and validation

[Español](_areas.md) · [English](_areas.en.md)

[Execution guide](../../RUNNING.en.md)

## Exactly what this file teaches

Menu 1–4, input, numeric validation, functions, precision, and session tests.

Concrete goals while reading the code:

- Convert text and reject zero, negatives, NaN, and infinity.
- Pure functions: each formula returns an area; it does not read the terminal.
- Streams are parameters so tests can simulate the terminal.
- Catch only validation errors; EOFError must end the session.
- match chooses dimensions and the formula for the selected shape.
- Multiplication can overflow or underflow to zero even with finite inputs.
- .2f only changes presentation, not the calculated value.

## Step by step

1. Open the [source code](_areas.py) and read comments in your language.
2. Identify inputs, transformations, and results; predict output before running.
3. Run from the repository root:

```sh
python example/leccion17_areas/_areas.py
```

Select 1 square, 2 triangle, 3 circle, or 4 rectangle. Enter dimensions in meters, one per line, using a decimal dot. Text, zero, negatives, NaN, and infinities are rejected and requested again. End of input terminates with an error. Calculated areas must also be finite and positive.

| Shape | Formula | Input | Area |
| --- | --- | --- | --- |
| Square | side × side | 4 | 16.00 m² |
| Triangle | base × perpendicular height / 2 | 6, 3 | 9.00 m² |
| Circle | π × radius² | 2 | 12.57 m² |
| Rectangle | width × height | 5, 3 | 15.00 m² |

Triangle height is perpendicular; radius is not diameter. Two-decimal display does not change the calculated value. Very small positive values may display as 0.00 due to formatting.

## Commented code

```python
import math
import sys
from typing import TextIO

# Convert text and reject zero, negatives, NaN, and infinity.
def parse_positive(text: str) -> float:
    value = float(text.strip())
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Positive finite number required / Se requiere un número positivo y finito")
    return value

# Pure functions: each formula returns an area; it does not read the terminal.
def square_area(side: float) -> float:
    return side * side

def triangle_area(base: float, height: float) -> float:
    return base * height / 2.0

def circle_area(radius: float) -> float:
    return math.pi * radius * radius

def rectangle_area(width: float, height: float) -> float:
    return width * height

# Streams are parameters so tests can simulate the terminal.
def read_line(source: TextIO, target: TextIO, prompt: str) -> str:
    target.write(prompt)
    target.flush()
    line = source.readline()
    if line == "":
        raise EOFError("Input closed / Entrada cerrada")
    return line.strip()

def read_positive(source: TextIO, target: TextIO, prompt: str) -> float:
    while True:
        try:
            return parse_positive(read_line(source, target, prompt))
        except ValueError:
            # Catch only validation errors; EOFError must end the session.
            target.write("Invalid number / Número inválido: usa un positivo finito / use a positive finite number.\n")

def run(source: TextIO, target: TextIO) -> None:
    target.write("1. Cuadrado / Square\n2. Triángulo / Triangle\n3. Círculo / Circle\n4. Rectángulo / Rectangle\n")
    while True:
        choice = read_line(source, target, "Opción / Choice (1-4): ")
        if choice in {"1", "2", "3", "4"}:
            break
        target.write("Invalid choice / Opción inválida: 1, 2, 3, 4.\n")
    while True:
        # match chooses dimensions and the formula for the selected shape.
        match choice:
            case "1":
                side = read_positive(source, target, "Lado / Side (m): ")
                name, area = "Cuadrado / Square", square_area(side)
            case "2":
                base = read_positive(source, target, "Base (m): ")
                height = read_positive(source, target, "Altura perpendicular / Perpendicular height (m): ")
                name, area = "Triángulo / Triangle", triangle_area(base, height)
            case "3":
                radius = read_positive(source, target, "Radio / Radius (m): ")
                name, area = "Círculo / Circle", circle_area(radius)
            case "4":
                width = read_positive(source, target, "Ancho / Width (m): ")
                height = read_positive(source, target, "Altura / Height (m): ")
                name, area = "Rectángulo / Rectangle", rectangle_area(width, height)
        # Multiplication can overflow or underflow to zero even with finite inputs.
        if not math.isfinite(area) or area <= 0:
            target.write("Area out of range / Área fuera de rango; introduce otras medidas / enter other dimensions.\n")
            continue
        # .2f only changes presentation, not the calculated value.
        target.write(f"{name}: {area:.2f} m²\n")
        return

if __name__ == "__main__":
    try:
        run(sys.stdin, sys.stdout)
    except (EOFError, OSError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
```

## Practice and teach

Add a prompt to repeat calculations, along with tests.

Explain the result in your own words, change one thing, and rerun. Record an actual error and how you solved it in the learning log.

[Index](../../README.en.md)
