# 06. Texto y Unicode

[Español](_strings.md) · [English](_strings.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

str, slicing, caracteres Unicode y codificación UTF-8.

Objetivos concretos al leer el código:

- str es texto Unicode inmutable; bytes almacena los bytes codificados.
- El límite final de un slice se excluye; no modifica el texto original.

## Paso a paso

1. Abre el [código fuente](_strings.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion6_strings/_strings.py
```

## Código comentado

```python
# str es texto Unicode inmutable; bytes almacena los bytes codificados.
text = "café"
encoded = text.encode("utf-8")
# El límite final de un slice se excluye; no modifica el texto original.
print(text[:3], len(text), len(encoded))
assert len(text) == 4 and len(encoded) == 5
```

## Practica y enseña

Compara len(text) y len(text.encode("utf-8")) con otros acentos.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
