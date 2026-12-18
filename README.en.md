# Python paso a paso

[Español](README.md) · [English](README.en.md)

Learning Python in public with AI support: I ask questions, run examples, modify them, and document what I understand. These lessons are practice material for learning and teaching, not a claim of mastery.

## What is Python?

Python is a general-purpose, dynamically typed language with indentation-based syntax and automatic memory management. It supports experimentation, automation, and data work. Type annotations guide tools but do not automatically enforce types at runtime. [Official tutorial](https://docs.python.org/3/tutorial/).

Advantages we practice: readability, quick experimentation, and the standard library. Compared with Rust and Go, many checks happen at runtime, so tests and validation matter. Unlike JS/TS, it does not share the browser’s native environment. Language choice depends on the project rather than promises that one is always better.

## Getting started

Install [Python](https://www.python.org/downloads/) (3.10 or newer).

```sh
python example/leccion1_variables/_variables.py
```

[Guide to running each lesson](RUNNING.en.md) · [From zero](docs/en/00_start_here.md)

## Learning path

| Lesson | Code |
| --- | --- |
| [Variables and assignment](example/leccion1_variables/_variables.en.md) | [_variables.py](example/leccion1_variables/_variables.py) |
| [Types and conversions](example/leccion2_types/_types.en.md) | [_types.py](example/leccion2_types/_types.py) |
| [Functions and return values](example/leccion3_functions/_functions.en.md) | [_functions.py](example/leccion3_functions/_functions.py) |
| [Conditions and loops](example/leccion4_control_flow/_control_flow.en.md) | [_control_flow.py](example/leccion4_control_flow/_control_flow.py) |
| [Collections](example/leccion5_collections/_collections.en.md) | [_collections.py](example/leccion5_collections/_collections.py) |
| [Text and Unicode](example/leccion6_strings/_strings.en.md) | [_strings.py](example/leccion6_strings/_strings.py) |
| [References and mutability](example/leccion7_references/_references.en.md) | [_references.py](example/leccion7_references/_references.py) |
| [Models with dataclasses](example/leccion8_data_models/_data_models.en.md) | [_data_models.py](example/leccion8_data_models/_data_models.py) |
| [Modules and imports](example/leccion9_modules/_modules.en.md) | [_modules.py](example/leccion9_modules/_modules.py) |
| [Errors and exceptions](example/leccion10_exceptions/_exceptions.en.md) | [_exceptions.py](example/leccion10_exceptions/_exceptions.py) |
| [Files and JSON](example/leccion11_files/_files.en.md) | [_files.py](example/leccion11_files/_files.py) |
| [Type annotations](example/leccion12_typing/_typing.en.md) | [_typing.py](example/leccion12_typing/_typing.py) |
| [Iterators and generators](example/leccion13_iterators/_iterators.en.md) | [_iterators.py](example/leccion13_iterators/_iterators.py) |
| [Resource management](example/leccion14_context_managers/_context_managers.en.md) | [_context_managers.py](example/leccion14_context_managers/_context_managers.py) |
| [Concurrency with threads](example/leccion15_concurrency/_concurrency.en.md) | [_concurrency.py](example/leccion15_concurrency/_concurrency.py) |
| [Unit tests](example/leccion16_testing/_testing.en.md) | [_testing.py](example/leccion16_testing/_testing.py) |
| [Areas with a menu and validation](example/leccion17_areas/_areas.en.md) | [_areas.py](example/leccion17_areas/_areas.py) |
| [OOP and composition](example/leccion18_oop/_oop.en.md) | [_oop.py](example/leccion18_oop/_oop.py) |

## Verification

```sh
python -m compileall -q example
python -m unittest discover -s example/leccion17_areas -v
python tools/verify.py
```

Only the standard library is used. Lesson 17 requests terminal input and validates positive dimensions. The [learning log](docs/en/learning-log.md) starts empty so learning sessions are not invented.

[Rust](https://github.com/KaguilarA/rust-paso-a-paso) · [Go](https://github.com/KaguilarA/go-paso-a-paso) · [Python](https://github.com/KaguilarA/python-paso-a-paso) · [SQL](https://github.com/KaguilarA/sql-paso-a-paso)

## Object orientation

[OOP and composition](example/leccion18_oop/_oop.en.md) explains encapsulation, polymorphism, and composition with language-specific examples and limitations.

## Memory and resources

[Garbage collection and memory cleanup](MEMORY.en.md) explains what the runtime does and what you must release explicitly.
