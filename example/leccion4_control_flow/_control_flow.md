# 04. Condiciones y bucles

[Español](_control_flow.md) · [English](_control_flow.en.md)

[Guía de ejecución](../../GUIA_EJECUCION.md)

## Qué enseña exactamente este archivo

if/else, for, range, while y acumuladores.

Objetivos concretos al leer el código:

- range excluye el extremo final; range(1, 6) produce 1 a 5.
- La condición decide cuál de los bloques indentados se ejecuta.
- El contador cambia para que while termine.

## Paso a paso

1. Abre el [código fuente](_control_flow.py). Lee los comentarios en tu idioma.
2. Identifica entradas, transformaciones y resultados; predice la salida antes de ejecutar.
3. Ejecuta desde la raíz del repositorio:

```sh
python example/leccion4_control_flow/_control_flow.py
```

## Código comentado

```python
# range excluye el extremo final; range(1, 6) produce 1 a 5.
total = 0
for number in range(1, 6):
    total += number
# La condición decide cuál de los bloques indentados se ejecuta.
if total > 10:
    print("large / grande", total)
else:
    print("small / pequeño", total)
# El contador cambia para que while termine.
remaining = 2
while remaining > 0:
    remaining -= 1
assert total == 15 and remaining == 0
```

## Practica y enseña

Suma únicamente los pares del 1 al 10.

Explica el resultado con tus propias palabras, cambia una sola cosa y vuelve a ejecutar. Registra un error real y cómo lo resolviste en la bitácora.

[Índice](../../README.md)
