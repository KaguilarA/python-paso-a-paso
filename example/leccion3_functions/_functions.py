# ES: Funciones y retornos — _functions.md
# EN: Functions and return values — _functions.en.md

# ES: def crea la función; : abre un bloque definido por la indentación.
# EN: def creates the function; : starts an indentation-defined block.
def add(left: int, right: int = 1) -> int:
    # ES: Las anotaciones documentan tipos; Python no los valida automáticamente.
    # EN: Annotations document types; Python does not automatically enforce them.
    return left + right

# ES: El guard evita ejecutar el ejemplo cuando otro módulo lo importa.
# EN: The guard prevents running the example when another module imports it.
if __name__ == "__main__":
    print(add(2, 3), add(2))
    assert add(2, 3) == 5
