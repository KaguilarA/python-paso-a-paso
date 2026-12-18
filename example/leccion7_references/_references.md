# 07. Referencias y mutabilidad

[Español](_references.md) · [English](_references.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

Alias, objetos mutables, copias superficiales e identidad.

Objetivos concretos al leer el código:

- La asignación no clona una lista: ambos nombres apuntan al mismo objeto.
- copy crea otra lista, pero no copia profundamente sus elementos.
- is compara identidad, == compara igualdad de valores.

## Paso a paso

1. Abre el [código fuente](_references.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion7_references/_references.py
```

## Código comentado

```python
# La asignación no clona una lista: ambos nombres apuntan al mismo objeto.
original = [1, 2]
alias = original
alias.append(3)
# copy crea otra lista, pero no copia profundamente sus elementos.
copied = original.copy()
copied.append(4)
print(original, copied)
# is compara identidad, == compara igualdad de valores.
assert alias is original and copied is not original
assert original == [1, 2, 3]
```

## Practica y enseña

Prueba una lista anidada y explica el límite de copy().

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
