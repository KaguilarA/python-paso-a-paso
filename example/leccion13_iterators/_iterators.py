# ES: Iteradores y generadores — _iterators.md
# EN: Iterators and generators — _iterators.en.md

# ES: yield produce un valor y pausa la función hasta la siguiente iteración.
# EN: yield produces a value and pauses the function until the next iteration.
def even_numbers(limit: int):
    for number in range(limit):
        if number % 2 == 0:
            yield number

if __name__ == "__main__":
    # ES: list consume el generador; no se construye una lista dentro de even_numbers.
    # EN: list consumes the generator; even_numbers does not build a list internally.
    result = list(even_numbers(6))
    doubled = [number * 2 for number in result]
    print(result, doubled)
    assert result == [0, 2, 4]
