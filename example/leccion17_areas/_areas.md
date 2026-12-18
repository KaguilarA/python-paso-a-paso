# 17. Áreas con menú y validación

[Español](_areas.md) · [English](_areas.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

Menú 1–4, lectura, validación numérica, funciones, precisión y pruebas de sesiones.

Objetivos concretos al leer el código:

- Convertimos texto y rechazamos cero, negativos, NaN e infinito.
- Funciones puras: cada fórmula devuelve un área; no lee la terminal.
- Los flujos se reciben como parámetros para simular la terminal durante las pruebas.
- Solo capturamos errores de validación; EOFError debe terminar la sesión.
- match elige las medidas y la fórmula de la figura seleccionada.
- Una multiplicación puede desbordar o caer a cero incluso con entradas finitas.
- .2f solo cambia la presentación, no el valor calculado.

## Paso a paso

1. Abre el [código fuente](_areas.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion17_areas/_areas.py
```

Selecciona 1 cuadrado, 2 triángulo, 3 círculo o 4 rectángulo. Introduce medidas en metros, una por línea, con punto decimal. Texto, cero, negativos, NaN e infinitos se rechazan y la pregunta se repite. El fin de entrada termina con error. Se comprueba también que el área calculada sea finita y positiva.

| Figura | Fórmula | Entrada | Área |
| --- | --- | --- | --- |
| Cuadrado | lado × lado | 4 | 16.00 m² |
| Triángulo | base × altura perpendicular / 2 | 6, 3 | 9.00 m² |
| Círculo | π × radio² | 2 | 12.57 m² |
| Rectángulo | ancho × altura | 5, 3 | 15.00 m² |

La altura del triángulo es perpendicular; el radio no es el diámetro. Los decimales se muestran con dos cifras sin cambiar el valor calculado. Valores positivos muy pequeños pueden mostrarse como 0.00 por el formato.

## Código comentado

```python
import math
import sys
from typing import TextIO

# Convertimos texto y rechazamos cero, negativos, NaN e infinito.
def parse_positive(text: str) -> float:
    value = float(text.strip())
    if not math.isfinite(value) or value <= 0:
        raise ValueError("Positive finite number required / Se requiere un número positivo y finito")
    return value

# Funciones puras: cada fórmula devuelve un área; no lee la terminal.
def square_area(side: float) -> float:
    return side * side

def triangle_area(base: float, height: float) -> float:
    return base * height / 2.0

def circle_area(radius: float) -> float:
    return math.pi * radius * radius

def rectangle_area(width: float, height: float) -> float:
    return width * height

# Los flujos se reciben como parámetros para simular la terminal durante las pruebas.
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
            # Solo capturamos errores de validación; EOFError debe terminar la sesión.
            target.write("Invalid number / Número inválido: usa un positivo finito / use a positive finite number.\n")

def run(source: TextIO, target: TextIO) -> None:
    target.write("1. Cuadrado / Square\n2. Triángulo / Triangle\n3. Círculo / Circle\n4. Rectángulo / Rectangle\n")
    while True:
        choice = read_line(source, target, "Opción / Choice (1-4): ")
        if choice in {"1", "2", "3", "4"}:
            break
        target.write("Invalid choice / Opción inválida: 1, 2, 3, 4.\n")
    while True:
        # match elige las medidas y la fórmula de la figura seleccionada.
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
        # Una multiplicación puede desbordar o caer a cero incluso con entradas finitas.
        if not math.isfinite(area) or area <= 0:
            target.write("Area out of range / Área fuera de rango; introduce otras medidas / enter other dimensions.\n")
            continue
        # .2f solo cambia la presentación, no el valor calculado.
        target.write(f"{name}: {area:.2f} m²\n")
        return

if __name__ == "__main__":
    try:
        run(sys.stdin, sys.stdout)
    except (EOFError, OSError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(1)
```

## Practica y enseña

Añade una pregunta para repetir el cálculo y sus pruebas.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
