# 10. Errores y excepciones

[Español](_exceptions.md) · [English](_exceptions.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

try, except, ValueError, raise y validación.

Objetivos concretos al leer el código:

- int puede lanzar ValueError si el texto no representa un entero.
- Capturamos el error esperado, no todas las excepciones posibles.

## Paso a paso

1. Abre el [código fuente](_exceptions.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion10_exceptions/_exceptions.py
```

## Código comentado

```python
def positive_integer(text: str) -> int:
    # int puede lanzar ValueError si el texto no representa un entero.
    value = int(text)
    if value <= 0:
        raise ValueError("Expected positive integer / Se esperaba entero positivo")
    return value

if __name__ == "__main__":
    # Capturamos el error esperado, no todas las excepciones posibles.
    for text in ["42", "oops", "-2"]:
        try:
            print(positive_integer(text))
        except ValueError as error:
            print(f"Error: {error}")
```

## Practica y enseña

Rechaza también entradas vacías con un mensaje claro.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
