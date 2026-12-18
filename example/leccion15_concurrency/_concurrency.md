# 15. Concurrencia con threads

[Español](_concurrency.md) · [English](_concurrency.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

ThreadPoolExecutor, map, cierre de recursos y límites del ejemplo.

Objetivos concretos al leer el código:

- El pool distribuye trabajos; with espera a que terminen y libera los threads.
- map devuelve resultados en el orden de las entradas.
- Es una demostración de API, no un benchmark ni garantía de paralelismo de CPU.

## Paso a paso

1. Abre el [código fuente](_concurrency.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion15_concurrency/_concurrency.py
```

## Código comentado

```python
from concurrent.futures import ThreadPoolExecutor

def square(number: int) -> int:
    return number * number

if __name__ == "__main__":
    # El pool distribuye trabajos; with espera a que terminen y libera los threads.
    with ThreadPoolExecutor(max_workers=2) as executor:
        # map devuelve resultados en el orden de las entradas.
        result = list(executor.map(square, [1, 2, 3]))
    print(result)
    # Es una demostración de API, no un benchmark ni garantía de paralelismo de CPU.
    assert result == [1, 4, 9]
```

## Practica y enseña

Explica por qué este ejemplo no demuestra una mejora de rendimiento.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
