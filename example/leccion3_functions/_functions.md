# 03. Funciones y retornos

[Español](_functions.md) · [English](_functions.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

def, parámetros, argumentos, valores por defecto y return.

Objetivos concretos al leer el código:

- def crea la función; : abre un bloque definido por la indentación.
- Las anotaciones documentan tipos; Python no los valida automáticamente.
- El guard evita ejecutar el ejemplo cuando otro módulo lo importa.

## Paso a paso

1. Abre el [código fuente](_functions.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion3_functions/_functions.py
```

## Código comentado

```python
# def crea la función; : abre un bloque definido por la indentación.
def add(left: int, right: int = 1) -> int:
    # Las anotaciones documentan tipos; Python no los valida automáticamente.
    return left + right

# El guard evita ejecutar el ejemplo cuando otro módulo lo importa.
if __name__ == "__main__":
    print(add(2, 3), add(2))
    assert add(2, 3) == 5
```

## Practica y enseña

Añade una función de conversión de temperaturas.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
