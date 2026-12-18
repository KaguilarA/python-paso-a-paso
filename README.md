# Python paso a paso

[Español](README.md) · [English](README.en.md)

Aprendiendo Python en público con ayuda de la IA: hago preguntas, ejecuto ejemplos, los modifico y documento lo que voy entendiendo. Estas lecciones son material de práctica para aprender y enseñar, no una afirmación de dominio.

## Qué es Python

Python es un lenguaje de propósito general y tipado dinámico, con una sintaxis basada en indentación y gestión automática de memoria. Permite explorar ideas, automatizar tareas y trabajar con datos. Sus anotaciones orientan a las herramientas, pero no validan tipos automáticamente al ejecutar. [Tutorial oficial](https://docs.python.org/3/tutorial/).

Ventajas que practicamos: legibilidad, experimentación rápida y biblioteca estándar. Frente a Rust y Go, muchas comprobaciones ocurren al ejecutar; hacen falta pruebas y validación. Frente a JS/TS, no comparte el entorno nativo del navegador. La elección depende del proyecto, no de promesas de que un lenguaje siempre sea mejor.

## Cómo empezar

Instala [Python](https://www.python.org/downloads/) (3.10 o posterior).

```sh
python example/leccion1_variables/_variables.py
```

[Guía para ejecutar cada lección](GUIA_EJECUCION.md) · [Desde cero](docs/es/00_start_here.md)

## Ruta de aprendizaje

| Lección | Código |
| --- | --- |
| [Variables y asignación](example/leccion1_variables/_variables.md) | [_variables.py](example/leccion1_variables/_variables.py) |
| [Tipos y conversiones](example/leccion2_types/_types.md) | [_types.py](example/leccion2_types/_types.py) |
| [Funciones y retornos](example/leccion3_functions/_functions.md) | [_functions.py](example/leccion3_functions/_functions.py) |
| [Condiciones y bucles](example/leccion4_control_flow/_control_flow.md) | [_control_flow.py](example/leccion4_control_flow/_control_flow.py) |
| [Colecciones](example/leccion5_collections/_collections.md) | [_collections.py](example/leccion5_collections/_collections.py) |
| [Texto y Unicode](example/leccion6_strings/_strings.md) | [_strings.py](example/leccion6_strings/_strings.py) |
| [Referencias y mutabilidad](example/leccion7_references/_references.md) | [_references.py](example/leccion7_references/_references.py) |
| [Modelos con dataclasses](example/leccion8_data_models/_data_models.md) | [_data_models.py](example/leccion8_data_models/_data_models.py) |
| [Módulos e importaciones](example/leccion9_modules/_modules.md) | [_modules.py](example/leccion9_modules/_modules.py) |
| [Errores y excepciones](example/leccion10_exceptions/_exceptions.md) | [_exceptions.py](example/leccion10_exceptions/_exceptions.py) |
| [Archivos y JSON](example/leccion11_files/_files.md) | [_files.py](example/leccion11_files/_files.py) |
| [Anotaciones de tipos](example/leccion12_typing/_typing.md) | [_typing.py](example/leccion12_typing/_typing.py) |
| [Iteradores y generadores](example/leccion13_iterators/_iterators.md) | [_iterators.py](example/leccion13_iterators/_iterators.py) |
| [Gestión de recursos](example/leccion14_context_managers/_context_managers.md) | [_context_managers.py](example/leccion14_context_managers/_context_managers.py) |
| [Concurrencia con threads](example/leccion15_concurrency/_concurrency.md) | [_concurrency.py](example/leccion15_concurrency/_concurrency.py) |
| [Pruebas unitarias](example/leccion16_testing/_testing.md) | [_testing.py](example/leccion16_testing/_testing.py) |
| [Áreas con menú y validación](example/leccion17_areas/_areas.md) | [_areas.py](example/leccion17_areas/_areas.py) |
| [OOP y composición](example/leccion18_oop/_oop.md) | [_oop.py](example/leccion18_oop/_oop.py) |

## Comprobación

```sh
python -m compileall -q example
python -m unittest discover -s example/leccion17_areas -v
python tools/verify.py
```

Solo usamos la biblioteca estándar. La lección 17 pide datos por terminal y valida medidas positivas. La bitácora conserva [experimentos reales](docs/es/learning-log.md); empieza vacía para no inventar aprendizaje.

[Rust](https://github.com/KaguilarA/rust-paso-a-paso) · [Go](https://github.com/KaguilarA/go-paso-a-paso) · [Python](https://github.com/KaguilarA/python-paso-a-paso) · [SQL](https://github.com/KaguilarA/sql-paso-a-paso)

## Orientación a objetos

[OOP y composición](example/leccion18_oop/_oop.md) explica encapsulación, polimorfismo y composición, con ejemplos y límites propios del lenguaje.

## Memoria y recursos

[Garbage collector y limpieza de memoria](MEMORIA.md) explica qué hace el runtime y qué debes liberar explícitamente.
