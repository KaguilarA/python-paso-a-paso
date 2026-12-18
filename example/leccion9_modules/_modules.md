# 09. Módulos e importaciones

[Español](_modules.md) · [English](_modules.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

import, funciones de biblioteca y el guard de ejecución.

Objetivos concretos al leer el código:

- import carga un módulo; from importa un nombre concreto de él.
- PurePath manipula rutas sin crear archivos en el disco.
- Importar este archivo permite usar describe sin imprimir nada.

## Paso a paso

1. Abre el [código fuente](_modules.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion9_modules/_modules.py
```

## Código comentado

```python
# import carga un módulo; from importa un nombre concreto de él.
import math
from pathlib import PurePath

def describe() -> str:
    # PurePath manipula rutas sin crear archivos en el disco.
    return f"{PurePath('lessons') / 'python.py'}; sqrt(16)={math.sqrt(16)}"

# Importar este archivo permite usar describe sin imprimir nada.
if __name__ == "__main__":
    print(describe())
```

## Practica y enseña

Importa datetime y muestra una fecha fija.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
