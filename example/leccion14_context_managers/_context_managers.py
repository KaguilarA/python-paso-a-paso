# ES: Gestión de recursos — _context_managers.md
# EN: Resource management — _context_managers.en.md

from contextlib import contextmanager

@contextmanager
def tracked(events: list[str]):
    events.append("opened")
    try:
        # ES: yield entrega el recurso al bloque with; al salir continúa la limpieza.
        # EN: yield hands the resource to the with block; cleanup continues on exit.
        yield "resource"
    finally:
        events.append("closed")

if __name__ == "__main__":
    events: list[str] = []
    with tracked(events) as resource:
        print(resource)
    print(events)
    assert events == ["opened", "closed"]
