# 11. Archivos y JSON

[Español](_files.md) · [English](_files.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

pathlib, directorios temporales, JSON y UTF-8.

Objetivos concretos al leer el código:

- with garantiza limpieza del directorio temporal al terminar el bloque.
- JSON es texto: elegimos UTF-8 al escribir y al leer.

## Paso a paso

1. Abre el [código fuente](_files.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion11_files/_files.py
```

## Código comentado

```python
import json
from pathlib import Path
from tempfile import TemporaryDirectory

# with garantiza limpieza del directorio temporal al terminar el bloque.
with TemporaryDirectory() as directory:
    path = Path(directory) / "task.json"
    task = {"title": "Learn Python", "completed": False}
    # JSON es texto: elegimos UTF-8 al escribir y al leer.
    path.write_text(json.dumps(task), encoding="utf-8")
    loaded = json.loads(path.read_text(encoding="utf-8"))
    print(loaded)
    assert loaded == task
```

## Practica y enseña

Añade otra propiedad y comprueba el objeto al leerlo.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
