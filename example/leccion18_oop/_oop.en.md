# 18. OOP and composition

[Español](_oop.md) · [English](_oop.en.md)

## Exactly what this file teaches

Objects, state, behavior, encapsulation, polymorphism, and composition. The example completes a task through a service receiving a notification abstraction. The service has a collaborator rather than inheriting from it. A test replaces the collaborator to demonstrate interchangeability.

Python has classes and inheritance. `Notifier(ABC)` defines an abstract contract; ConsoleNotifier implements it through inheritance. TaskService uses composition and dependency injection. `self` is the current instance, and `_notifier` indicates internal use by convention rather than enforced privacy. Composition can reduce coupling; inheritance fits a coherent substitution relationship. Annotations do not enforce types on their own.

[Classes in the official documentation](https://docs.python.org/3/tutorial/classes.html).

Not everything needs a class or interface. A function may suffice for transforming simple data; methods can help with invariants and collaborators. DOP centers design on data and transformations: it is neither a synonym for faster code nor incompatible with objects.


## Run and teach

```sh
python example/leccion18_oop/_oop.py
```

Identify who owns state, who changes it, and which contract allows replacing behavior. Predict output and explain why the service or report holds another value rather than inheriting from it.

```python
from abc import ABC, abstractmethod
from dataclasses import dataclass

# An abstract class defines a contract; subclasses implement the behavior.
class Notifier(ABC):
    @abstractmethod
    def send(self, message: str) -> str:
        raise NotImplementedError

class ConsoleNotifier(Notifier):
    # Inheritance: ConsoleNotifier is a Notifier. No deep hierarchy is needed.
    def send(self, message: str) -> str:
        return f"Notice: {message}"

@dataclass
class Task:
    title: str
    completed: bool = False

    def complete(self) -> None:
        self.completed = True

# Composition: the service has a notifier; it does not inherit from it.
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
    # _notifier is an internal-use convention, not a security boundary.
    assert task.completed
```

## Practice

Add another implementation without changing the consumer. Compare it with a function transforming explicit data; describe which invariants each design protects.

[README](../../README.en.md) · [Execution guide](../../RUNNING.en.md)
