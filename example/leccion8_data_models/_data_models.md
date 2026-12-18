# 08. Modelos con dataclasses

[Español](_data_models.md) · [English](_data_models.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

class, dataclass, atributos, métodos y self.

Objetivos concretos al leer el código:

- dataclass genera métodos como __init__ a partir de los campos anotados.
- self representa la instancia que recibe la llamada.

## Paso a paso

1. Abre el [código fuente](_data_models.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion8_data_models/_data_models.py
```

## Código comentado

```python
# dataclass genera métodos como __init__ a partir de los campos anotados.
from dataclasses import dataclass

@dataclass
class Task:
    title: str
    completed: bool = False

    # self representa la instancia que recibe la llamada.
    def complete(self) -> None:
        self.completed = True

if __name__ == "__main__":
    task = Task("Learn Python")
    task.complete()
    print(task)
    assert task.completed
```

## Practica y enseña

Agrega una prioridad y un método para cambiarla.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
