# ES: OOP y composición — _oop.md
# EN: OOP and composition — _oop.en.md

from abc import ABC, abstractmethod
from dataclasses import dataclass

# ES: Una clase abstracta define un contrato; sus subclases implementan el comportamiento.
# EN: An abstract class defines a contract; subclasses implement the behavior.
class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> str:
        raise NotImplementedError

class ConsoleNotifier(Notifier):
    # ES: Herencia: ConsoleNotifier es un Notifier. No necesitamos una jerarquía profunda.
    # EN: Inheritance: ConsoleNotifier is a Notifier. No deep hierarchy is needed.
    def send(self, message: str) -> str:
        return f"Notice: {message}"

@dataclass
class Task:
    title: str
    completed: bool = False

    def complete(self) -> None:
        self.completed = True

# ES: Composición: el servicio tiene un notifier; no hereda de él.
# EN: Composition: the service has a notifier; it does not inherit from it.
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
    # ES: _notifier es una convención interna, no una barrera de seguridad.
    # EN: _notifier is an internal-use convention, not a security boundary.
    assert task.completed
