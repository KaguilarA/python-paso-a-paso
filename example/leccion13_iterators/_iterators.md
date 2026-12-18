# 13. Iteradores y generadores

[Español](_iterators.md) · [English](_iterators.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

yield, range, expresiones generadoras y consumo.

Objetivos concretos al leer el código:

- yield produce un valor y pausa la función hasta la siguiente iteración.
- list consume el generador; no se construye una lista dentro de even_numbers.

## Paso a paso

1. Abre el [código fuente](_iterators.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion13_iterators/_iterators.py
```

## Código comentado

```python
# yield produce un valor y pausa la función hasta la siguiente iteración.
def even_numbers(limit: int):
    for number in range(limit):
        if number % 2 == 0:
            yield number

if __name__ == "__main__":
    # list consume el generador; no se construye una lista dentro de even_numbers.
    result = list(even_numbers(6))
    doubled = [number * 2 for number in result]
    print(result, doubled)
    assert result == [0, 2, 4]
```

## Practica y enseña

Genera los cuadrados de los primeros cinco enteros.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
