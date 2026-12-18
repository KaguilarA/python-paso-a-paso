# 01. Variables y asignación

[Español](_variables.md) · [English](_variables.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

Nombres, asignación, reasignación y f-strings.

Objetivos concretos al leer el código:

- let no existe en Python: = enlaza un nombre con un objeto.
- += calcula otro entero y vuelve a enlazar el nombre; los enteros son inmutables.
- f antes del texto permite insertar expresiones entre llaves.

## Paso a paso

1. Abre el [código fuente](_variables.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion1_variables/_variables.py
```

## Código comentado

```python
# let no existe en Python: = enlaza un nombre con un objeto.
count = 1
# += calcula otro entero y vuelve a enlazar el nombre; los enteros son inmutables.
count += 1
# f antes del texto permite insertar expresiones entre llaves.
print(f"count={count}")
assert count == 2
```

## Practica y enseña

Cambia el contador y explica por qué no necesitas mut.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
