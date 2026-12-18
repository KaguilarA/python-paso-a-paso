# ES: Errores y excepciones — _exceptions.md
# EN: Errors and exceptions — _exceptions.en.md

def positive_integer(text: str) -> int:
    # ES: int puede lanzar ValueError si el texto no representa un entero.
    # EN: int can raise ValueError if the text does not represent an integer.
    value = int(text)
    if value <= 0:
        raise ValueError("Expected positive integer / Se esperaba entero positivo")
    return value

if __name__ == "__main__":
    # ES: Capturamos el error esperado, no todas las excepciones posibles.
    # EN: Catch the expected error rather than all possible exceptions.
    for text in ["42", "oops", "-2"]:
        try:
            print(positive_integer(text))
        except ValueError as error:
            print(f"Error: {error}")
