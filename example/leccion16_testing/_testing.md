# 16. Pruebas unitarias

[Español](_testing.md) · [English](_testing.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

Funciones puras, unittest, assertTrue y casos límite.

Objetivos concretos al leer el código:

- Una función pura produce el resultado a partir de la entrada, sin efectos externos.
- Ejecuta las pruebas del archivo test_testing.py con unittest.

## Paso a paso

1. Abre el [código fuente](_testing.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion16_testing/_testing.py
```

## Código comentado

```python
# Una función pura produce el resultado a partir de la entrada, sin efectos externos.
def valid_title(title: str) -> bool:
    return bool(title.strip())

if __name__ == "__main__":
    print(valid_title("Learn Python"), valid_title(""))
    # Ejecuta las pruebas del archivo test_testing.py con unittest.
    assert valid_title("Learn Python")
```

## Practica y enseña

Añade una prueba para un título con espacios.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
