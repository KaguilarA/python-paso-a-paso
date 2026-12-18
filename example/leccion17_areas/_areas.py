# ES: Áreas con menú y validación — _areas.md
# EN: Areas with a menu and validation — _areas.en.md

import math
import sys
from typing import TextIO

# ES: Convertimos texto y rechazamos cero, negativos, NaN e infinito.
# EN: Convert text and reject zero, negatives, NaN, and infinity.
def parse_positive(text: str) -> float:
    value = float(text.strip())
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Positive finite number required / Se requiere un número positivo y finito")
    return value

# ES: Funciones puras: cada fórmula devuelve un área; no lee la terminal.
# EN: Pure functions: each formula returns an area; it does not read the terminal.
def square_area(side: float) -> float:
    return side * side

def triangle_area(base: float, height: float) -> float:
    return base * height / 2.0

def circle_area(radius: float) -> float:
    return math.pi * radius * radius

def rectangle_area(width: float, height: float) -> float:
    return width * height

# ES: Los flujos se reciben como parámetros para simular la terminal durante las pruebas.
# EN: Streams are parameters so tests can simulate the terminal.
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
            # ES: Solo capturamos errores de validación; EOFError debe terminar la sesión.
            # EN: Catch only validation errors; EOFError must end the session.
            target.write("Invalid number / Número inválido: usa un positivo finito / use a positive finite number.\n")

def run(source: TextIO, target: TextIO) -> None:
    target.write("1. Cuadrado / Square\n2. Triángulo / Triangle\n3. Círculo / Circle\n4. Rectángulo / Rectangle\n")
    while True:
        choice = read_line(source, target, "Opción / Choice (1-4): ")
        if choice in {"1", "2", "3", "4"}:
            break
        target.write("Invalid choice / Opción inválida: 1, 2, 3, 4.\n")
    while True:
        # ES: match elige las medidas y la fórmula de la figura seleccionada.
        # EN: match chooses dimensions and the formula for the selected shape.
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
        # ES: Una multiplicación puede desbordar o caer a cero incluso con entradas finitas.
        # EN: Multiplication can overflow or underflow to zero even with finite inputs.
        if not math.isfinite(area) or area <= 0:
            target.write("Area out of range / Área fuera de rango; introduce otras medidas / enter other dimensions.\n")
            continue
        # ES: .2f solo cambia la presentación, no el valor calculado.
        # EN: .2f only changes presentation, not the calculated value.
        target.write(f"{name}: {area:.2f} m²\n")
        return

if __name__ == "__main__":
    try:
        run(sys.stdin, sys.stdout)
    except (EOFError, OSError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
