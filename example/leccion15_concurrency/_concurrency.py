# ES: Concurrencia con threads — _concurrency.md
# EN: Concurrency with threads — _concurrency.en.md

from concurrent.futures import ThreadPoolExecutor

def square(number: int) -> int:
    return number * number

if __name__ == "__main__":
    # ES: El pool distribuye trabajos; with espera a que terminen y libera los threads.
    # EN: The pool distributes work; with waits for completion and releases threads.
    with ThreadPoolExecutor(max_workers=2) as executor:
        # ES: map devuelve resultados en el orden de las entradas.
        # EN: map returns results in input order.
        result = list(executor.map(square, [1, 2, 3]))
    print(result)
    # ES: Es una demostración de API, no un benchmark ni garantía de paralelismo de CPU.
    # EN: This demonstrates an API, not a benchmark or a guarantee of CPU parallelism.
    assert result == [1, 4, 9]
