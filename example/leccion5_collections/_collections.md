# 05. Colecciones

[Español](_collections.md) · [English](_collections.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

list, tuple, set, dict, append y búsquedas.

Objetivos concretos al leer el código:

- Una lista mantiene orden y permite modificaciones.
- Tupla: secuencia inmutable; set: elementos únicos; dict: claves y valores.
- get ofrece un valor por defecto si la clave falta.

## Paso a paso

1. Abre el [código fuente](_collections.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion5_collections/_collections.py
```

## Código comentado

```python
# Una lista mantiene orden y permite modificaciones.
topics = ["variables", "functions"]
topics.append("collections")
# Tupla: secuencia inmutable; set: elementos únicos; dict: claves y valores.
point = (2, 3)
unique = {"Rust", "Go", "Rust"}
counts = {"Python": 1}
# get ofrece un valor por defecto si la clave falta.
print(topics, point, sorted(unique), counts.get("SQL", 0))
assert len(unique) == 2
```

## Practica y enseña

Cuenta palabras repetidas usando un diccionario.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
