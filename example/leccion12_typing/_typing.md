# 12. Anotaciones de tipos

[Español](_typing.md) · [English](_typing.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

Anotaciones, tipos de colecciones, unión con None y validación real.

Objetivos concretos al leer el código:

- Las anotaciones orientan al lector y las herramientas; no fuerzan tipos por sí solas.

## Paso a paso

1. Abre el [código fuente](_typing.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion12_typing/_typing.py
```

## Código comentado

```python
# Las anotaciones orientan al lector y las herramientas; no fuerzan tipos por sí solas.
def first(items: list[str]) -> str | None:
    return items[0] if items else None

if __name__ == "__main__":
    values: list[str] = ["Python", "Go"]
    print(first(values), first([]))
    assert first([]) is None
```

## Practica y enseña

Explica por qué ejecutar Python no equivale a usar un comprobador estático.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
