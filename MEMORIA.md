# Memoria, garbage collector y limpieza

[Español](MEMORIA.md) · [English](MEMORY.en.md)

## Qué queremos enseñar

Distinguir tres cosas: dejar de usar un valor, recuperar su memoria y cerrar sus recursos externos. Un archivo abierto, una conexión o una suscripción no se resuelven necesariamente al recoger el objeto que los representa.

## Quién administra la memoria

En CPython, el conteo de referencias se complementa con un recolector de ciclos. Otras implementaciones pueden gestionar memoria de otra manera. Un objeto deja de estar disponible para tu código cuando ya no tienes referencias útiles, pero no debes depender de un instante universal de destrucción.

## Cómo limpiar correctamente

Usa with para archivos y otros context managers. Cierra conexiones según la API. del nombre elimina un enlace, no equivale a free(objeto), y no cierra recursos de forma portable.

```python
items = [1, 2, 3]
alias = items
del items
# alias mantiene viva la lista / alias keeps the list alive.
assert alias == [1, 2, 3]
# Para un archivo real / For a real file:
# with open("notes.txt", encoding="utf-8") as handle:
#     text = handle.read()
```

El fragmento ilustra la idea; si muestra una función o un método, debe colocarse en el contexto y con los imports del lenguaje. Consulta las lecciones de recursos para ejemplos completos.

## Qué puede salir mal

Listas globales, cachés sin límite y closures pueden retener objetos. No llames gc.collect en cada operación: investiga primero con tracemalloc y mediciones. La memoria reservada por el intérprete no siempre baja inmediatamente en el monitor del sistema.

## Ejercicio para enseñar

Dibuja quién conserva cada referencia y quién posee cada recurso. Agrega un alias, una salida temprana o una excepción y explica qué se libera, cuándo y qué puede seguir vivo. Distingue los bytes lógicos, la capacidad reservada y la memoria que muestra el sistema operativo: no siempre bajan al mismo tiempo. No uses sleeps ni una llamada forzada al GC para demostrar una garantía inexistente.

## Referencias

[GC de Python](https://docs.python.org/3/library/gc.html) · [with](https://docs.python.org/3/reference/compound_stmts.html#the-with-statement)

[README](README.md)
