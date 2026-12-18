# 02. Tipos y conversiones

[Español](_types.md) · [English](_types.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

int, float, bool, str, None y conversión explícita.

Objetivos concretos al leer el código:

- Los objetos tienen tipo; las anotaciones no son necesarias para crearlos.
- int convierte texto numérico a entero; type permite inspeccionar el tipo.

## Paso a paso

1. Abre el [código fuente](_types.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion2_types/_types.py
```

## Código comentado

```python
# Los objetos tienen tipo; las anotaciones no son necesarias para crearlos.
age = 30
price = 9.5
active = True
missing = None
# int convierte texto numérico a entero; type permite inspeccionar el tipo.
parsed = int("42")
print(type(age).__name__, type(price).__name__, active, missing, parsed)
assert parsed == 42
```

## Practica y enseña

Prueba convertir un texto que no sea numérico y observa ValueError.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
