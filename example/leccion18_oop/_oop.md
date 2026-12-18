# 18. OOP y composición

[Español](_oop.md) · [English](_oop.en.md)

## Qué enseña exactamente este archivo

Objeto, estado, comportamiento, encapsulación, polimorfismo y composición. El ejemplo completa una tarea mediante un servicio que recibe una abstracción de notificación. El servicio tiene un colaborador: no hereda de él. La prueba reemplaza el colaborador para demostrar intercambiabilidad.

Python tiene clases y herencia. `Notifier(ABC)` define un contrato abstracto; ConsoleNotifier lo implementa por herencia. TaskService usa composición e inyección de dependencias. `self` es la instancia actual y `_notifier` indica uso interno por convención, no privacidad forzada. Preferir composición puede reducir acoplamiento; heredar es apropiado cuando existe una relación de sustitución coherente. Las anotaciones no validan tipos por sí solas.

[Clases en la documentación oficial](https://docs.python.org/3/tutorial/classes.html).

No todo necesita una clase o interfaz. Para transformar datos simples puede bastar una función; para invariantes y colaboradores una API con métodos puede ayudar. DOP centra el diseño en datos y transformaciones: no es sinónimo de mayor velocidad ni incompatible con usar objetos.


## Ejecutar y enseñar

```sh
python example/leccion18_oop/_oop.py
```

Identifica quién posee el estado, quién lo modifica y qué contrato permite sustituir un comportamiento. Predice la salida y explica por qué el servicio o informe contiene otro valor en lugar de heredar de él.

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass

# Una clase abstracta define un contrato; sus subclases implementan el comportamiento.
class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> str:
        raise NotImplementedError

class ConsoleNotifier(Notifier):
    # Herencia: ConsoleNotifier es un Notifier. No necesitamos una jerarquía profunda.
    def send(self, message: str) -> str:
        return f"Notice: {message}"

@dataclass
class Task:
    title: str
    completed: bool = False

    def complete(self) -> None:
        self.completed = True

# Composición: el servicio tiene un notifier; no hereda de él.
class TaskService:
    def __init__(self, notifier: Notifier):
        self._notifier = notifier

    def complete(self, task: Task) -> str:
        task.complete()
        return self._notifier.send(task.title)

if __name__ == "__main__":
    task = Task("Learn OOP")
    service = TaskService(ConsoleNotifier())
    print(service.complete(task), task.completed)
    # _notifier es una convención interna, no una barrera de seguridad.
    assert task.completed
```

## Practica

Añade una segunda implementación del contrato sin modificar el consumidor. Compara esa solución con una función que transforme datos explícitos; describe qué invariantes protege cada diseño.

[README](../../README.md) · [Guía de ejecución](../../GUIA_EJECUCION.md)
