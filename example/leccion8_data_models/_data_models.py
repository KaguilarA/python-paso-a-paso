# ES: Modelos con dataclasses — _data_models.md
# EN: Models with dataclasses — _data_models.en.md

# ES: dataclass genera métodos como __init__ a partir de los campos anotados.
# EN: dataclass generates methods such as __init__ from annotated fields.
from dataclasses import dataclass

@dataclass
class Task:
    title: str
    completed: bool = False

    # ES: self representa la instancia que recibe la llamada.
    # EN: self represents the instance receiving the call.
    def complete(self) -> None:
        self.completed = True

if __name__ == "__main__":
    task = Task("Learn Python")
    task.complete()
    print(task)
    assert task.completed
