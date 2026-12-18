# ES: Pruebas unitarias — _testing.md
# EN: Unit tests — _testing.en.md

# ES: Una función pura produce el resultado a partir de la entrada, sin efectos externos.
# EN: A pure function produces a result from input without external effects.
def valid_title(title: str) -> bool:
    return bool(title.strip())

if __name__ == "__main__":
    print(valid_title("Learn Python"), valid_title(""))
    # ES: Ejecuta las pruebas del archivo test_testing.py con unittest.
    # EN: Run tests in test_testing.py using unittest.
    assert valid_title("Learn Python")
