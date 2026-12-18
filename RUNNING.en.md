# Running each lesson

[Español](GUIA_EJECUCION.md) · [English](RUNNING.en.md)

Install [Python](https://www.python.org/downloads/) (3.10 or newer).

Open a terminal in the repository root. Run the following commands from there.

```powershell
cd C:\Users\kevin\Repositories\python-paso-a-paso
```

| Lesson | Command |
| --- | --- |
| leccion1_variables | `python example/leccion1_variables/_variables.py` |
| leccion2_types | `python example/leccion2_types/_types.py` |
| leccion3_functions | `python example/leccion3_functions/_functions.py` |
| leccion4_control_flow | `python example/leccion4_control_flow/_control_flow.py` |
| leccion5_collections | `python example/leccion5_collections/_collections.py` |
| leccion6_strings | `python example/leccion6_strings/_strings.py` |
| leccion7_references | `python example/leccion7_references/_references.py` |
| leccion8_data_models | `python example/leccion8_data_models/_data_models.py` |
| leccion9_modules | `python example/leccion9_modules/_modules.py` |
| leccion10_exceptions | `python example/leccion10_exceptions/_exceptions.py` |
| leccion11_files | `python example/leccion11_files/_files.py` |
| leccion12_typing | `python example/leccion12_typing/_typing.py` |
| leccion13_iterators | `python example/leccion13_iterators/_iterators.py` |
| leccion14_context_managers | `python example/leccion14_context_managers/_context_managers.py` |
| leccion15_concurrency | `python example/leccion15_concurrency/_concurrency.py` |
| leccion16_testing | `python example/leccion16_testing/_testing.py` |
| leccion17_areas | `python example/leccion17_areas/_areas.py` |
| leccion18_oop | `python example/leccion18_oop/_oop.py` |

Lesson 17 requests a choice from 1–4 and positive dimensions in meters. Use a decimal dot. Other lessons finish without requesting input.

```sh
python -m unittest discover -s example/leccion17_areas -v
python -m compileall -q example
python tools/verify.py
```

Normal execution does not replace tests. Lesson 16 teaches unit tests; lesson 17 also tests complete menu sessions. If the command is unavailable, install the language and reopen your terminal.

[README](README.md)
