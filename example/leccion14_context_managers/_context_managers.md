# 14. Gestión de recursos

[Español](_context_managers.md) · [English](_context_managers.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

with, contextmanager, yield y finally.

Objetivos concretos al leer el código:

- yield entrega el recurso al bloque with; al salir continúa la limpieza.

## Paso a paso

1. Abre el [código fuente](_context_managers.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion14_context_managers/_context_managers.py
```

## Código comentado

```python
from contextlib import contextmanager

@contextmanager
def tracked(events: list[str]):
    events.append("opened")
    try:
        # yield entrega el recurso al bloque with; al salir continúa la limpieza.
        yield "resource"
    finally:
        events.append("closed")

if __name__ == "__main__":
    events: list[str] = []
    with tracked(events) as resource:
        print(resource)
    print(events)
    assert events == ["opened", "closed"]
```

## Practica y enseña

Lanza una excepción dentro del bloque y comprueba que se registra closed.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
