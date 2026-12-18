# ES: Anotaciones de tipos — _typing.md
# EN: Type annotations — _typing.en.md

# ES: Las anotaciones orientan al lector y las herramientas; no fuerzan tipos por sí solas.
# EN: Annotations guide readers and tools; they do not enforce types on their own.
def first(items: list[str]) -> str | None:
    return items[0] if items else None

if __name__ == "__main__":
    values: list[str] = ["Python", "Go"]
    print(first(values), first([]))
    assert first([]) is None
